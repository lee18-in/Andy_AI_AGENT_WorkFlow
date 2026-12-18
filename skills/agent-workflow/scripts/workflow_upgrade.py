#!/usr/bin/env python3
"""Deterministic Branch C upgrader for agent-workflow ([套WF]).

Safely upgrades Online (Git) Playbook workflow directories to the latest
bundled AGENTS.md Template 1 while strictly enforcing Branch C rules:
  - Byte-identical AGENTS.md overwrite (auto-strips template notice line)
  - 保留 LOCAL／變體／未提交防呆；依 D42 自動覆蓋，保留舊 Git hash
  - Strict LLM_MEMORY.md preservation (never overwrites stage or active tasks)
  - Pending-review push-down (<待審下壓保護>) and baseline preservation
  - Pre-write anti-bloat gate (<10 KB log, <16 KB LLM_MEMORY/COMPONENT_MAP,
    ARCHIVE.md >16 KB index check, <=1200 B log entry)
  - Default dry-run mode; pass --apply to write files (never auto-commits/pushes)

Exit codes:
  0  All targets upgraded (or previewed ready) / already up-to-date, zero holds
  2  CLI / environment error (invalid target or missing bundled playbook)
  3  One or more targets held for manual/strong-model attention ([HOLD:*])
"""

from __future__ import annotations

import argparse
import datetime as _dt
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
_SCRIPTS_DIR = str(Path(__file__).resolve().parent)
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

import _workflow_lib as _wl  # noqa: E402
import _l1_migrate as _mig  # noqa: E402

SKIP_DIRS = _wl.SKIP_DIRS
RE_VER = _wl.RE_VER
RE_VAR = _wl.RE_VAR
RE_LOG_SEC = _wl.RE_LOG_SEC
RE_ARCHIVE_IDX = _wl.RE_ARCHIVE_IDX
RE_TOP_ENTRY = _wl.RE_TOP_ENTRY
RE_ENTRY_DT = _wl.RE_ENTRY_DT

LLM_MAX_BYTES = _wl.LLM_MAX_BYTES
LOG_MAX_BYTES = _wl.LOG_MAX_BYTES
CMAP_MAX_BYTES = _wl.CMAP_MAX_BYTES
ARCHIVE_MAX_BYTES = _wl.ARCHIVE_MAX_BYTES
ENTRY_MAX_BYTES = _wl.ENTRY_WARN_BYTES

run_git = _wl.run_git
configure_utf8_stdio = _wl.configure_utf8_stdio
find_git_root = _wl.find_git_root
memory_field = _wl.memory_field


def _atomic_write(path: Path, data: bytes) -> None:
    """同 dir 暫存檔寫入→逐 byte 驗→os.replace；失敗清暫存並 raise OSError。"""
    tmp = path.with_name(f".{path.name}.upgrade-tmp")
    try:
        tmp.write_bytes(data)
        if tmp.read_bytes() != data:
            raise OSError(f"temp byte-identity failed: {tmp.name}")
        os.replace(tmp, path)
    except OSError:
        try:
            tmp.unlink()
        except OSError:
            pass
        raise
    if path.read_bytes() != data:
        raise OSError(f"post-replace byte-identity failed: {path.name}")


def format_cmd(argv: list[str]) -> str:
    if os.name == "nt":
        return subprocess.list2cmdline(argv)
    return " ".join(shlex.quote(a) for a in argv)


def find_workflow_dirs(root: Path) -> list[Path]:
    found = _wl.find_workflow_dirs(root, include_root=False)
    return found if found else [root]


def extract_online_template(skill_dir: Path) -> tuple[bytes, int, int]:
    """讀 bundled Online 憲法模板（v22 起為實體檔 templates/online/AGENTS.md.tmpl，逐 byte 生效，無擷取）。"""
    tpl = skill_dir / "templates" / "online" / "AGENTS.md.tmpl"
    if not tpl.is_file():
        raise FileNotFoundError(f"Bundled template not found: {tpl}")
    raw = tpl.read_bytes().replace(b"\r\n", b"\n")
    final_text = raw.decode("utf-8")
    m_ver = RE_VER.search(final_text[:512])
    m_var = RE_VAR.search(final_text[:512])
    if not m_ver or not m_var or m_var.group(1).lower() != "online":
        raise ValueError("Template missing online version/variant markers")
    return raw, int(m_ver.group(1)), len(final_text.splitlines())


def bundled_hook(name: str) -> bytes:
    """模板 6 hooks SSOT 副本（templates/online/hooks/*，去 CR）。"""
    p = Path(__file__).resolve().parent.parent / "templates" / "online" / "hooks" / name
    if not p.is_file():
        raise ValueError(f"missing bundled hook: {name}")
    return p.read_bytes().replace(b"\r\n", b"\n")


def detect_custom_agents(old_bytes: bytes, old_text: str) -> str | None:
    if len(old_bytes) < 4000 or len(old_bytes) > 18000:
        return f"size={len(old_bytes)}B outside standard range (4000-18000B)"

    m_s5 = re.search(
        r"^##\s+5\.\s*專案技術脈絡.*?(?=^##\s+|\Z)", old_text, re.M | re.S
    )
    if m_s5:
        body = m_s5.group(0)
        if "COMPONENT_MAP.md" not in body and "LLM_MEMORY.md" not in body:
            return "legacy §5 may contain un-migrated project context"

    return None


HOOK_SIGNATURES = {
    'pre-commit': '強制要求每次 commit 都要更新',
    'commit-msg': '驗證 commit 訊息是否符合 AGENTS.md §3 格式',
}
RE_HOOK_REV = re.compile(r'^# hook-rev: (\d+)', re.M)


def hook_rev(text: str) -> int:
    """模板 6 修訂號；無標記視為 0。"""
    m = RE_HOOK_REV.search(text)
    return int(m.group(1)) if m else 0


def check_auxiliary_bloat(wf_dir: Path) -> list[str]:
    issues: list[str] = []
    cmap = wf_dir / "COMPONENT_MAP.md"
    if cmap.is_file():
        cb = cmap.stat().st_size
        if cb > CMAP_MAX_BYTES:
            issues.append(f"COMPONENT_MAP={cb}B(>16KB)")
    arch = wf_dir / "ARCHIVE.md"
    if arch.is_file():
        ab = arch.stat().st_size
        if ab > ARCHIVE_MAX_BYTES:
            head = arch.read_text(encoding="utf-8", errors="replace")[:4096]
            if not RE_ARCHIVE_IDX.search(head):
                issues.append(f"ARCHIVE={ab}B(NO_INDEX)")
    return issues


def auxiliary_plan(wf_dir: Path, git_root: Path) -> tuple[dict[Path, bytes], bool, list[str]]:
    """先規劃缺件；dry-run、HOLD 不寫 file/config。"""
    writes: dict[Path, bytes] = {}
    warnings: list[str] = []
    for name in ('CLAUDE.md', 'GEMINI.md'):
        path = wf_dir / name
        if not path.exists() and not path.is_symlink():
            writes[path] = b'@./AGENTS.md\n'
    if not (wf_dir / 'COMPONENT_MAP.md').is_file():
        warnings.append('NO_COMPONENT_MAP')
    # 子工作流不越界寫 parent；repo 根若有工作流，由根目錄那輪補件。
    if wf_dir != git_root:
        if not all((git_root / 'scripts/hooks' / n).is_file() for n in ('pre-commit', 'commit-msg')):
            warnings.append('ROOT_HOOKS_MISSING:run_at_repo_root')
        return writes, False, warnings

    for name in ('pre-commit', 'commit-msg'):
        path = git_root / 'scripts/hooks' / name
        bundled = bundled_hook(name)
        if not path.exists() and not path.is_symlink():
            writes[path] = bundled
        elif path.is_file() and not path.is_symlink():
            cur_txt = path.read_text(encoding='utf-8', errors='replace')
            # 僅自動升級帶標準簽名且 hook-rev 落後（含無 hook-rev 之舊版）之 Playbook hook；自訂 hook 保留不動。
            if HOOK_SIGNATURES[name] in cur_txt and hook_rev(cur_txt) < hook_rev(bundled.decode('utf-8')):
                writes[path] = bundled
    attrs = git_root / '.gitattributes'
    rule = 'scripts/hooks/* text eol=lf'
    if attrs.is_symlink():
        warnings.append('ATTRIBUTES_SYMLINK:preserved')
    elif not attrs.exists():
        writes[attrs] = (rule + '\n').encode()
    else:
        raw = attrs.read_bytes()
        if rule not in raw.decode('utf-8').splitlines():
            writes[attrs] = raw + (b'' if not raw or raw.endswith(b'\n') else b'\n') + (rule + '\n').encode()
    rc, hp = run_git(git_root, 'config', '--get', 'core.hooksPath')
    if rc not in (0, 1):
        raise ValueError('cannot read core.hooksPath')
    enable = False
    if hp:
        if hp != 'scripts/hooks':
            warnings.append(f'CUSTOM_HOOKSPATH:{hp}')
    else:
        rc, hook_dir = run_git(git_root, 'rev-parse', '--git-path', 'hooks')
        if rc or not hook_dir:
            raise ValueError('cannot locate default hooks')
        default_hooks = Path(hook_dir)
        if not default_hooks.is_absolute():
            default_hooks = git_root / default_hooks
        existing = default_hooks.exists() and any(
            p.is_file() and not p.name.endswith('.sample') for p in default_hooks.iterdir()
        )
        if existing:
            warnings.append('EXISTING_GIT_HOOKS:hooksPath_unchanged')
        elif all(p in writes or p.is_file() for p in (
            git_root / 'scripts/hooks/pre-commit', git_root / 'scripts/hooks/commit-msg'
        )):
            enable = True
    return writes, enable, warnings


def has_symlink_in_repo_path(git_root: Path, parent: Path) -> bool:
    """Check symlinks from git_root through parent without failing on OS ancestor symlinks (e.g. macOS /var -> /private/var)."""
    if git_root.is_symlink():
        return True
    try:
        rel_parent = parent.relative_to(git_root)
    except ValueError:
        return True
    cur = git_root
    for part in rel_parent.parts:
        cur = cur / part
        if cur.is_symlink():
            return True
    try:
        return parent.resolve() != git_root.resolve() / rel_parent
    except OSError:
        return True


def process_dir(
    wf_dir: Path,
    git_root: Path | None,
    template_bytes: bytes,
    latest_ver: int,
    latest_lines: int,
    args: argparse.Namespace,
    now_str: str,
    upgraded_hook_repos: set[Path] | None = None,
) -> tuple[str, str, str, list[str]]:
    """Return (status_code, label, detail, modified_rel_paths)."""
    git_root = find_git_root(wf_dir)
    if git_root is not None:
        rel = "." if wf_dir == git_root else wf_dir.relative_to(git_root).as_posix()
        label = git_root.name if rel == "." else f"{git_root.name}/{rel}"
    else:
        rel = "."
        label = wf_dir.name

    agents_path = wf_dir / "AGENTS.md"
    llm_path = wf_dir / "LLM_MEMORY.md"

    if git_root is None:
        return (
            "HOLD:LOCAL",
            label,
            "LOCAL dir requires manual pre-upgrade snapshot under _handover/snapshots/ first",
            [],
        )

    if not agents_path.is_file() or not llm_path.is_file():
        return ("HOLD:SETUP", label, "missing AGENTS.md or LLM_MEMORY.md (use Branch A/B)", [])

    old_bytes = agents_path.read_bytes()
    old_text = old_bytes.decode("utf-8", errors="replace")
    head = old_text[:512]
    m_ver = RE_VER.search(head)
    m_var = RE_VAR.search(head)

    if not m_ver:
        return ("HOLD:NOT_PLAYBOOK", label, "AGENTS.md lacks Playbook-Version (use Branch B)", [])

    if not m_var:
        return ("HOLD:NO_VARIANT", label, "missing Playbook-Variant (pre-v6; confirm with user)", [])

    old_var = m_var.group(1).lower()
    if old_var != "online":
        return (
            "HOLD:MISMATCH",
            label,
            f"variant={old_var} conflicts with Git repo (NEVER cross-variant upgrade)",
            [],
        )

    old_ver = int(m_ver.group(1))
    try:
        aux_writes, enable_hooks, aux_warnings = auxiliary_plan(wf_dir, git_root)
        for path in aux_writes:
            # 不沿 repo 內既有 symlink parent 寫到另一管轄或 repo 外（忽略 OS 上層 symlink 如 macOS /var）。
            if has_symlink_in_repo_path(git_root, path.parent):
                return ('HOLD:AUX', label, f'symlink parent requires manual handling: {path}', [])
    except (OSError, ValueError) as exc:
        return ('HOLD:AUX', label, str(exc), [])
    if old_ver >= latest_ver:
        if old_bytes.replace(b"\r\n", b"\n") == template_bytes and not aux_writes and not enable_hooks:
            eol_tag = "byte-identical" if old_bytes == template_bytes else "CRLF-equivalent"
            return ("UP_TO_DATE", label, f"online v{old_ver} ({eol_tag}) | WARN={','.join(aux_warnings) or 'none'}", [])
        if old_bytes.replace(b"\r\n", b"\n") != template_bytes:
            return (
                "HOLD:DRIFT",
                label,
                f"already marked v{old_ver} but bytes differ from bundled template ({len(old_bytes)}B vs {len(template_bytes)}B)",
                [],
            )

    a_rel = "AGENTS.md" if rel == "." else f"{rel}/AGENTS.md"
    llm_rel = "LLM_MEMORY.md" if rel == "." else f"{rel}/LLM_MEMORY.md"

    rc_st, a_status = run_git(git_root, "status", "--porcelain", "--", a_rel)
    rc_ah, a_hash = run_git(git_root, "log", "-1", "--format=%h", "--", a_rel)
    if rc_st != 0 or a_status or rc_ah != 0 or not a_hash:
        return (
            "HOLD:DIRTY_AGENTS",
            label,
            "AGENTS.md is uncommitted or untracked (commit first so git history preserves pre-overwrite version)",
            [],
        )

    custom_reason = detect_custom_agents(old_bytes, old_text)
    if custom_reason:
        return (
            "HOLD:CUSTOM",
            label,
            f"manual migration required ({custom_reason})",
            [],
        )

    # v21→v22（修憲草案 r11 §3）：非純憲法同步；須 [plan]、先遷移 ①～④＋確認，--finalize 全驗才覆蓋 AGENTS.md
    migrating = _mig.needs_migration(old_ver, latest_ver)
    mig_cleanup = None
    mig_evidence, mig_files = "", []
    if migrating:
        stage_now = _wl.parse_stage(llm_path.read_bytes().decode("utf-8", errors="replace").replace("\r\n", "\n"))
        if stage_now != "plan":
            return ("HOLD:NEED_PLAN", label, f"v{old_ver}->v{latest_ver} L1 migration requires stage plan (now {stage_now}); ask user to switch", [])
        try:
            rec_path = _mig.record_path(git_root, wf_dir)
            if getattr(args, "confirm_item", None):
                # 未帶 --apply＝只預覽，不寫遷移紀錄（防 dry-run 偷寫確認）
                msg = _mig.confirm(wf_dir, git_root, rec_path, args.confirm_item, args.confirm_result or "",
                                   args.confirm_basis or "", [f for f in (args.l2_files or "").split(",") if f],
                                   apply=bool(args.apply))
                return ("MIGRATING", label, msg, [])
            if not getattr(args, "finalize", False):
                detail, changed = _mig.migrate(wf_dir, git_root, rec_path, args.apply)
                return ("MIGRATING", label, ("" if args.apply else "[dry-run] ") + detail, changed)
            rec = _mig.verify_finalize(wf_dir, rec_path)
            mig_evidence, mig_files = _mig.finalize_evidence(rec, rel)
            if (wf_dir / "ARCHIVE.md").is_file():
                mig_files = sorted(set(mig_files + [("" if rel == "." else rel + "/") + "ARCHIVE.md"]))
            mig_cleanup = rec_path
        except _mig.MigrateHold as exc:
            return ("HOLD:L1_MIGRATE", label, str(exc), [])

    llm_raw_orig = llm_path.read_bytes()
    orig_crlf = b"\r\n" in llm_raw_orig
    llm_text = llm_raw_orig.decode("utf-8").replace("\r\n", "\n")

    # D45/v19：僅異動 AGENTS.md／單行轉接頭，且目標倉實際啟用 v19 scripts/hooks/pre-commit 時，不碰 LLM_MEMORY.md。
    adapter_paths = {wf_dir / 'CLAUDE.md', wf_dir / 'GEMINI.md'}
    non_adapter_writes = [p for p in aux_writes if p not in adapter_paths]
    rc_hp, active_hp = run_git(git_root, 'config', '--get', 'core.hooksPath')
    hook_pre = git_root / 'scripts/hooks/pre-commit'
    hook_has_v19 = (
        hook_pre.is_file()
        and 'AGENTS.md|CLAUDE.md|GEMINI.md' in hook_pre.read_text(encoding='utf-8', errors='replace')
    )
    hook_exempt = (
        (rc_hp == 0 and active_hp == 'scripts/hooks' and hook_has_v19)
        or (upgraded_hook_repos is not None and git_root in upgraded_hook_repos)
    )
    needs_memory = bool(non_adapter_writes or enable_hooks or not hook_exempt or migrating)

    m_stage = re.search(
        r'^- 目前階段:[ \t]*(?:\*\*)?(?:\[(plan|build|maintain)\]|(plan|build|maintain))(?:\*\*)?(?:$|[ \t]*[（(]|[ \t]+(?!/)[^\n]*)',
        llm_text, re.M,
    )

    if not needs_memory:
        stage = (m_stage.group(1) or m_stage.group(2)) if m_stage else 'maintain'
        aux_bloat = check_auxiliary_bloat(wf_dir)
        all_warns = aux_warnings + aux_bloat
        detail = (
            f"online v{old_ver} -> v{latest_ver} | a_hash={a_hash} | "
            f"memory=untouched(v19_exempt) | stage={stage} | "
            f"aux={len(aux_writes)} hooksPath=keep | WARN={','.join(all_warns) or 'none'}"
        )
        rel_files = [a_rel] + [p.relative_to(git_root).as_posix() for p in aux_writes]
        if not args.apply:
            return ("DRY-RUN", label, detail, rel_files)
        for path, data in aux_writes.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        agents_path.write_bytes(template_bytes)
        if agents_path.read_bytes() != template_bytes:
            return ("HOLD:WRITE_ERR", label, "byte-identity verification failed after write", [])
        return ("UPGRADED", label, detail, rel_files)

    m_log = RE_LOG_SEC.search(llm_text)
    m_upd = re.search(r"^(- 最後更新:[ \t]*)(.*)$", llm_text, re.M)
    m_base = re.search(r"^(- 交接基準 commit:[ \t]*)(.*)$", llm_text, re.M)
    m_blk = memory_field(llm_text, '阻塞點')
    if not (m_log and m_upd and m_base and m_blk and m_stage):
        return (
            "HOLD:MEM_FORMAT",
            label,
            "LLM_MEMORY.md missing/invalid required section/fields (目前階段/最後更新/交接基準 commit/阻塞點/交接日誌)",
            [],
        )
    stage = m_stage.group(1) or m_stage.group(2)

    log_sec = m_log.group(1)
    top_m = RE_TOP_ENTRY.search(log_sec)
    top_txt = top_m.group(1) if top_m else ""
    top_hdr = top_txt.splitlines()[0] if top_txt else ""
    m_dt = RE_ENTRY_DT.match(top_hdr)
    if m_dt and now_str <= m_dt.group(1):
        return (
            "HOLD:TIME_ORDER",
            label,
            f"system time {now_str} <= top log timestamp {m_dt.group(1)}",
            [],
        )

    rc_hd, repo_head = run_git(git_root, "log", "-1", "--format=%h %s")
    if rc_hd != 0 or not repo_head:
        return ("HOLD:NO_COMMIT", label, "repo has no commits yet", [])
    repo_head_short = repo_head.split()[0]

    blk_val = m_blk.group(2).strip()
    top_rev = "需要審閱" in top_txt
    blk_rev = (
        ("需要審閱" in blk_val)
        or ("審閱不通過" in blk_val)
        or any('待審' in line and not line.strip().startswith('無') for line in blk_val.splitlines())
    )
    has_unresolved = top_rev or blk_rev

    cur_base_val = m_base.group(2).strip()
    m_bhash = re.match(r"([0-9a-f]{7,40})\b", cur_base_val)
    if has_unresolved and not m_bhash:
        return ('HOLD:BASELINE', label, 'pending review with invalid baseline; manual recovery required', [])
    base_short = m_bhash.group(1) if m_bhash else repo_head_short
    path_suffix = "" if rel == "." else f" -- {rel}"

    new_llm = llm_text
    new_llm = re.sub(
        r"^(- 最後更新:[ \t]*).*$",
        lambda m: f"{m.group(1)}{now_str} / 當時階段: {stage}",
        new_llm,
        count=1,
        flags=re.M,
    )

    if not has_unresolved:
        new_llm = re.sub(
            r"^(- 交接基準 commit:[ \t]*).*$",
            lambda m: m.group(1) + repo_head,
            new_llm,
            count=1,
            flags=re.M,
        )
        diff_base = repo_head_short
        base_note = f"無待審已覆蓋交接基準為 `{repo_head_short}`"
    else:
        diff_base = base_short
        base_note = "守原交接基準"

    if top_rev:
        top_dt = m_dt.group(1) if m_dt else ""
        ref_note = f"基準 `{diff_base}..HEAD{path_suffix}`"
        new_llm, _ = _wl.push_down_pending_review(new_llm, top_txt, top_dt, ref_note)
        push_note = f"；原首筆待審依 §0 下壓入〈阻塞點〉並{base_note}"
    else:
        push_note = f"；{base_note}"

    _, repo_st = run_git(git_root, "status", "--porcelain")
    has_untracked = any(ln.startswith("?? ") for ln in repo_st.splitlines())
    untracked_warn = "；工作樹既有 untracked 檔未納入" if has_untracked else ""

    verify_txt = (
        f"`head -n 2 AGENTS.md` 為 `Playbook-Version: {latest_ver}`/`Playbook-Variant: online`，全文 `{len(template_bytes):,} B`/{latest_lines} 行與 bundled 模板逐 byte 一致；日誌 `<10 KB`、本檔 `<16 KB`、本筆 `<=1200 B`。"
        if not migrating else
        f"①③ finalize 已驗；{mig_evidence}；AGENTS.md 與 bundled v{latest_ver} 逐 byte 一致（{len(template_bytes):,} B）。"
    )
    entry = (
        f"### {now_str} [{stage}] {args.tool}\n\n"
        f"- 完成了什麼: {args.reason}；依 D42 整份覆蓋 Online v{old_ver}→v{latest_ver}（舊版留存 Git hash `{a_hash}`）；補配套 {len(aux_writes)} 檔{push_note}。\n"
        f"- 驗證方式: {verify_txt}\n"
        f"- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff {diff_base}..HEAD{path_suffix}` 核對 Online v{latest_ver} 條文一致且 A 區進行中任務未改寫。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。\n"
        f"- 地雷警告: 禁自審；未經 user 明示不 push{untracked_warn}；配套警告 {','.join(aux_warnings) or '無'}；hooksPath {'將啟用 scripts/hooks' if enable_hooks else '保留'}。\n"
    )
    entry_b = len(entry.encode("utf-8"))
    if entry_b > ENTRY_MAX_BYTES:
        return (
            "HOLD:BLOAT",
            label,
            f"generated log entry {entry_b}B > {ENTRY_MAX_BYTES}B (shorten --reason/--tool)",
            [],
        )

    m_log2 = RE_LOG_SEC.search(new_llm)
    assert m_log2 is not None
    ls_start = m_log2.start(1)
    ls_txt = m_log2.group(1)
    m_first = re.search(r"^### ", ls_txt, re.M)
    if m_first:
        ins_pos = ls_start + m_first.start()
        new_llm = new_llm[:ins_pos] + entry + "\n" + new_llm[ins_pos:]
    else:
        ins_pos = m_log2.end(1)
        new_llm = new_llm[:ins_pos] + "\n\n" + entry + new_llm[ins_pos:]

    out_llm_text = new_llm.replace("\n", "\r\n") if orig_crlf else new_llm
    proj_llm_b = len(out_llm_text.encode("utf-8"))
    m_log3 = RE_LOG_SEC.search(new_llm)
    assert m_log3 is not None
    log_out = m_log3.group(1).replace("\n", "\r\n") if orig_crlf else m_log3.group(1)
    proj_log_b = len(log_out.encode("utf-8"))

    bloat_issues = check_auxiliary_bloat(wf_dir)
    if proj_llm_b > LLM_MAX_BYTES:
        bloat_issues.insert(0, f"LLM_MEMORY={proj_llm_b}B(>16KB)")
    if proj_log_b > LOG_MAX_BYTES:
        bloat_issues.insert(0, f"LOG={proj_log_b}B(>10KB)")

    if bloat_issues and not args.allow_bloat:
        return (
            "HOLD:BLOAT",
            label,
            "semantic trim/routing required first: " + ", ".join(bloat_issues),
            [],
        )

    detail = (
        f"online v{old_ver} -> v{latest_ver} | a_hash={a_hash} | "
        f"base={'keep:'+diff_base if has_unresolved else 'set:'+diff_base} | "
        f"push_down={'yes' if top_rev else 'no'} | "
        f"stage={stage} | llm={proj_llm_b}B log={proj_log_b}B entry={entry_b}B | "
        f"aux={len(aux_writes)} hooksPath={'enable' if enable_hooks else 'keep'} | "
        f"WARN={','.join(aux_warnings) or 'none'}"
    )
    if has_unresolved:
        detail += ' | PENDING_REVIEW:baseline_preserved'
    if migrating:
        detail += f" | MIGRATION: {mig_evidence} | files={','.join(mig_files)}"
    if bloat_issues:
        detail += " | WARN_BLOAT=" + ",".join(bloat_issues)

    will_have_v19_hook = (
        (hook_pre in aux_writes and b'AGENTS.md|CLAUDE.md|GEMINI.md' in aux_writes[hook_pre])
        or hook_has_v19
    )
    will_use_std_hooks = enable_hooks or (rc_hp == 0 and active_hp == 'scripts/hooks')

    rel_files = [a_rel, llm_rel] + mig_files + [p.relative_to(git_root).as_posix() for p in aux_writes]
    if not args.apply:
        if upgraded_hook_repos is not None and wf_dir == git_root and will_have_v19_hook and will_use_std_hooks:
            upgraded_hook_repos.add(git_root)
        return ("DRY-RUN", label, detail, rel_files)

    for path, data in aux_writes.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        if path.parent == git_root / 'scripts/hooks':
            path.chmod(path.stat().st_mode | 0o111)
    if enable_hooks:
        rc, _ = run_git(git_root, 'config', 'core.hooksPath', 'scripts/hooks')
        if rc:
            return ('HOLD:WRITE_ERR', label, 'could not enable hooksPath; inspect auxiliary files', rel_files)
    # 先寫交接日誌（暫存＋os.replace）成功，才原子替換 AGENTS.md；任一失敗版號不動（LLM 回滾原檔）。
    llm_out = out_llm_text.encode("utf-8")
    try:
        _atomic_write(llm_path, llm_out)
    except OSError as exc:
        return ("HOLD:WRITE_ERR", label, f"LLM_MEMORY.md write failed, AGENTS.md untouched ({exc.__class__.__name__})", [])
    try:
        _atomic_write(agents_path, template_bytes)
    except OSError as exc:
        try:
            _atomic_write(llm_path, llm_raw_orig)
            rb = "LLM_MEMORY.md rolled back"
        except OSError:
            rb = "LLM_MEMORY.md rollback FAILED (inspect manually)"
        return ("HOLD:WRITE_ERR", label, f"AGENTS.md replace failed ({exc.__class__.__name__}); version unchanged; {rb}", [])
    if mig_cleanup is not None:
        warn = _mig.clear_record(mig_cleanup)
        if warn:
            detail += " | " + warn
    if upgraded_hook_repos is not None and wf_dir == git_root and will_have_v19_hook and will_use_std_hooks:
        upgraded_hook_repos.add(git_root)
    return ("UPGRADED", label, detail, rel_files)


def main() -> int:
    configure_utf8_stdio()
    parser = argparse.ArgumentParser(
        description="Deterministic Branch C Online Playbook upgrader for [套WF]."
    )
    parser.add_argument(
        "target",
        nargs="?",
        default=".",
        help="Target repo, nested workflow dir, or parent workspace dir (default: CWD)",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Write upgrades to disk (omit for safe --dry-run preview)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview planned upgrades without modifying files (default)",
    )
    parser.add_argument(
        "--tool",
        default="Agent",
        help="Tool/model label for handover log title (default: Agent)",
    )
    parser.add_argument(
        "--reason",
        default="依 [套WF] 執行 Branch C 升級",
        help="Short reason recorded in handover log (keep concise)",
    )
    parser.add_argument(
        "--force-overwrite-custom",
        action="store_true",
        help="Deprecated compatibility flag; D42 overwrites normally, size/legacy safeguards always apply",
    )
    parser.add_argument(
        "--allow-bloat",
        action="store_true",
        help="Apply even if memory thresholds are breached (for immediate manual trim)",
    )
    parser.add_argument(
        "--finalize",
        action="store_true",
        help="v21->v22: verify ①～④ + confirmations, then overwrite AGENTS.md (requires --apply to write)",
    )
    parser.add_argument("--confirm-item", choices=("2", "4"), help="v21->v22: record ②/④ semantic confirmation")
    parser.add_argument("--confirm-result", choices=("完成", "不適用"), help="confirmation result")
    parser.add_argument("--confirm-basis", default="", help="confirmation basis (range + anchors)")
    parser.add_argument("--l2-files", default="", help="comma-separated L2 subfiles (relative) to hash with confirmation")
    parser.add_argument(
        "--now",
        default="",
        help="Override local timestamp YYYY-MM-DD HH:MM (testing only)",
    )
    args = parser.parse_args()
    if args.apply and args.dry_run:
        print("ERROR: cannot combine --apply and --dry-run", file=sys.stderr)
        return 2

    target = Path(args.target).resolve()
    if not target.is_dir():
        print(f"ERROR: directory not found: {target}", file=sys.stderr)
        return 2

    skill_dir = Path(__file__).resolve().parent.parent
    try:
        template_bytes, latest_ver, latest_lines = extract_online_template(skill_dir)
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    if args.now:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}", args.now):
            print("ERROR: --now must match 'YYYY-MM-DD HH:MM'", file=sys.stderr)
            return 2
        now_str = args.now
    else:
        now_str = _dt.datetime.now().strftime("%Y-%m-%d %H:%M")

    mode_str = "APPLY" if args.apply else "DRY-RUN"
    print(
        f"=== Agent Workflow Upgrader ({mode_str}) | Target: {target} | "
        f"Bundled Online: v{latest_ver} ({len(template_bytes)}B/{latest_lines}L) ==="
    )

    if args.confirm_item:
        if not ((target / "AGENTS.md").is_file() and (target / "LLM_MEMORY.md").is_file()):
            print(
                f"ERROR: --confirm-item requires a single workflow directory "
                f"(containing AGENTS.md and LLM_MEMORY.md): {target}",
                file=sys.stderr,
            )
            return 2
        wf_targets = [target]
    else:
        if (target / ".git").exists() or (target / "AGENTS.md").is_file():
            roots = [target]
        else:
            children = sorted(
                p
                for p in target.iterdir()
                if p.is_dir()
                and p.name not in SKIP_DIRS
                and ((p / ".git").exists() or (p / "AGENTS.md").is_file())
            )
            roots = children if children else [target]
        wf_targets = [wf_dir for root in roots for wf_dir in find_workflow_dirs(root)]

    counts = {"UPGRADED": 0, "DRY-RUN": 0, "UP_TO_DATE": 0, "HOLD": 0, "MIGRATING": 0}
    repo_files: dict[Path, list[str]] = {}
    repo_stages: dict[Path, set[str]] = {}
    upgraded_hook_repos: set[Path] = set()

    for wf_dir in wf_targets:
        git_root = find_git_root(wf_dir)
        status, label, detail, rel_files = process_dir(
            wf_dir,
            git_root,
            template_bytes,
            latest_ver,
            latest_lines,
            args,
            now_str,
            upgraded_hook_repos=upgraded_hook_repos,
        )
        print(f"  [{status:17s}] {label:42s} | {detail}")
        if status.startswith("HOLD:"):
            counts["HOLD"] += 1
        else:
            counts[status] += 1
        if rel_files and git_root is not None:
            repo_files.setdefault(git_root, []).extend(rel_files)
            stage_match = re.search(r'\bstage=(plan|build|maintain)\b', detail)
            if stage_match:
                repo_stages.setdefault(git_root, set()).add(stage_match.group(1))

    print(
        f"--- Summary ({mode_str}): UPGRADED={counts['UPGRADED']} | "
        f"DRY-RUN={counts['DRY-RUN']} | UP_TO_DATE={counts['UP_TO_DATE']} | "
        f"MIGRATING={counts['MIGRATING']} | HOLD={counts['HOLD']} ---"
    )

    if args.apply and repo_files:
        print("\nSafe per-repo staging commands (NEVER use 'git add -A'):")
        for rpath, files in repo_files.items():
            uniq = sorted(set(files))
            stages = repo_stages.get(rpath, set())
            if len(stages) != 1:
                print(f'  {rpath}: mixed stages; split staging/commits by governing workflow: {uniq}')
                continue
            print("  " + format_cmd(["git", "-C", str(rpath), "add", "--", *uniq]))
            stage = next(iter(stages))
            print(
                "  "
                + format_cmd(
                    [
                        "git",
                        "-C",
                        str(rpath),
                        "commit",
                        "-m",
                        f"[{stage}] 升級 AI agent 工作流憲法至 Online v{latest_ver}",
                    ]
                )
            )

    return 3 if counts["HOLD"] > 0 or counts["MIGRATING"] > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
