#!/usr/bin/env python3
"""Handover helper for agent-workflow (P1: start / log).

Hard-separates baseline overwrite (`start`, pre-work only) from log skeleton
generation/prepend (`log`, NEVER modifies baseline commit per AGENTS.md §2 D25).
Default mode is read-only dry-run; pass `--write` for atomic update.

Exit codes:
  0  Success
  2  Argument / directory / missing workflow file error
  3  Safety HOLD (zero writes performed)
"""

from __future__ import annotations

import argparse
import datetime as _dt
import os
import re
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
_SCRIPTS_DIR = str(Path(__file__).resolve().parent)
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

import _workflow_lib as _wl  # noqa: E402

RE_NOW = re.compile(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}$")
RE_HEX = re.compile(r"^([0-9a-f]{7,40})\b")


def atomic_write_bytes(path: Path, data: bytes) -> None:
    fd, tmp = tempfile.mkstemp(prefix=".handover-", dir=str(path.parent))
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def _parse_now(now_arg: str) -> str:
    if not now_arg:
        return _dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    if not RE_NOW.fullmatch(now_arg):
        raise ValueError("--now must match 'YYYY-MM-DD HH:MM'")
    return now_arg


def _diff_pathspec(wf_dir: Path, git_root: Path | None) -> str:
    if git_root is None:
        return ""
    rel = "." if wf_dir == git_root else wf_dir.relative_to(git_root).as_posix()
    children = _wl.find_nested_workflows(wf_dir)
    excludes = [f"':!{c.relative_to(git_root).as_posix()}'" for c in children]
    if rel == "." and not excludes:
        return ""
    parts = [rel] + excludes
    return " -- " + " ".join(parts)


def _status_pathspecs(wf_dir: Path, git_root: Path) -> list[str]:
    rel = "." if wf_dir == git_root else wf_dir.relative_to(git_root).as_posix()
    children = _wl.find_nested_workflows(wf_dir)
    specs = [rel]
    for c in children:
        specs.append(f":!{c.relative_to(git_root).as_posix()}")
    return specs


def _parse_porcelain_paths(raw: str) -> list[str]:
    paths: list[str] = []
    for ln in raw.splitlines():
        if len(ln) < 4:
            continue
        p = ln[3:].strip()
        if " -> " in p:
            p = p.split(" -> ", 1)[1].strip()
        if p.startswith('"') and p.endswith('"'):
            p = p[1:-1]
        paths.append(p)
    return paths


def _health_tag(size: int, limit: int) -> str:
    if size > limit:
        return "ARCHIVE_NEEDED"
    if size * 100 >= limit * 85:
        return "NEAR"
    return "OK"


def _size_health_line(wf_dir: Path, llm_bytes: int, log_bytes: int) -> str:
    parts = [
        f"LLM={llm_bytes}B({_health_tag(llm_bytes, _wl.LLM_MAX_BYTES)})",
        f"LOG={log_bytes}B({_health_tag(log_bytes, _wl.LOG_MAX_BYTES)})",
    ]
    cmap = wf_dir / "COMPONENT_MAP.md"
    if cmap.is_file():
        cb = cmap.stat().st_size
        parts.append(f"CMAP={cb}B({_health_tag(cb, _wl.CMAP_MAX_BYTES)})")
    else:
        parts.append("CMAP=MISSING")
    arch = wf_dir / "ARCHIVE.md"
    if arch.is_file():
        ab = arch.stat().st_size
        if ab > _wl.ARCHIVE_MAX_BYTES:
            head = arch.read_text(encoding="utf-8", errors="replace")[:4096]
            idx_tag = "OK" if _wl.RE_ARCHIVE_IDX.search(head) else "NO_INDEX"
            parts.append(f"ARCHIVE={ab}B({idx_tag})")
    return " ".join(parts)


def cmd_start(args: argparse.Namespace) -> int:
    wf_dir = Path(args.dir).resolve()
    if not wf_dir.is_dir():
        print(f"ERROR: directory not found: {wf_dir}", file=sys.stderr)
        return 2
    agents_path = wf_dir / "AGENTS.md"
    llm_path = wf_dir / "LLM_MEMORY.md"
    if not agents_path.is_file() or not llm_path.is_file():
        print(f"ERROR: missing AGENTS.md or LLM_MEMORY.md in {wf_dir}", file=sys.stderr)
        return 2
    try:
        now_str = _parse_now(args.now)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    git_root = _wl.find_git_root(wf_dir)
    is_online = git_root is not None
    hooks_st = _wl.check_hooks(git_root) if git_root is not None else "LOCAL"

    raw_orig = llm_path.read_bytes()
    orig_crlf = b"\r\n" in raw_orig
    llm_text = raw_orig.decode("utf-8", errors="replace").replace("\r\n", "\n")

    m_log = _wl.RE_LOG_SEC.search(llm_text)
    log_b = len(m_log.group(1).encode("utf-8")) if m_log else 0
    pending = _wl.detect_pending_review(llm_text)

    # Check dirty tree (Online only, respecting nested workflow boundaries)
    mem_only_dirty = False
    outside_dirty = False
    dirty_block_files: list[str] = []
    if is_online and git_root is not None:
        llm_rel = (
            "LLM_MEMORY.md"
            if wf_dir == git_root
            else f"{wf_dir.relative_to(git_root).as_posix()}/LLM_MEMORY.md"
        )
        specs = _status_pathspecs(wf_dir, git_root)
        rc_s, scope_out = _wl.run_git(git_root, "status", "--porcelain", "--", *specs, strip=False)
        _, all_out = _wl.run_git(git_root, "status", "--porcelain", strip=False)
        scope_files = _parse_porcelain_paths(scope_out) if rc_s == 0 else []
        all_files = _parse_porcelain_paths(all_out)
        other_scope = [f for f in scope_files if f != llm_rel]
        if other_scope:
            dirty_block_files = other_scope
        elif llm_rel in scope_files:
            mem_only_dirty = True
        scope_set = set(scope_files)
        if any(f not in scope_set for f in all_files):
            outside_dirty = True

    # Baseline inspection (Online)
    m_base = re.search(r"^(- 交接基準 commit:[ \t]*)(.*)$", llm_text, re.M)
    cur_base_val = m_base.group(2).strip() if m_base else ""
    m_hex = RE_HEX.match(cur_base_val)
    base_short = m_hex.group(1) if m_hex else ""
    base_valid = True
    repo_head = ""
    if is_online and git_root is not None:
        _, repo_head = _wl.run_git(git_root, "log", "-1", "--format=%h %s")
        if base_short:
            rc_cat, _ = _wl.run_git(git_root, "cat-file", "-e", f"{base_short}^{{commit}}")
            base_valid = rc_cat == 0
        else:
            base_valid = False

    # Print compact status header
    print(f"now={now_str} | mode={'online' if is_online else 'local'} | hooks={hooks_st}")
    if is_online:
        print(f"head={repo_head or '<none>'}")
    print(f"health: {_size_health_line(wf_dir, len(raw_orig), log_b)}")
    if mem_only_dirty:
        print("[WARN:MEMORY_UNCOMMITTED] LLM_MEMORY.md has uncommitted edits (allowed)")
    if outside_dirty:
        print("[WARN:OUTSIDE_DIRTY] dirty files exist outside this workflow scope")
    if is_online and not base_valid:
        print("[WARN:BASELINE_INVALID] current baseline hash invalid; inspect via: git log --oneline -10")

    # Safety HOLD checks (zero writes)
    if dirty_block_files:
        print(f"[HOLD:DIRTY_TREE] uncommitted files in scope: {', '.join(dirty_block_files[:5])}")
        return 3

    if pending["has_unresolved"]:
        if is_online and not base_valid:
            print("[HOLD:BASELINE] pending review exists with invalid baseline; inspect git log --oneline -10")
            return 3
        if pending["backlog_count"] >= 2:
            print(f"[WARN:BACKLOG>=2] {pending['backlog_count']} unresolved pending reviews")
        if is_online:
            diff_spec = _diff_pathspec(wf_dir, git_root)
            print(f"[HOLD:PENDING_REVIEW] review first: git diff {base_short}..HEAD{diff_spec}")
        else:
            print("[HOLD:PENDING_REVIEW] review pending snapshot/log first (see _handover/HOWTO.md)")
        return 3

    if not args.write:
        if is_online:
            print(f"dry-run: baseline would be set to '{repo_head}'")
        else:
            print("LOCAL mode: no git baseline to overwrite")
        return 0

    if not is_online:
        print("LOCAL mode: no git baseline to overwrite")
        return 0

    if not m_base:
        print("ERROR: LLM_MEMORY.md missing '- 交接基準 commit:' field", file=sys.stderr)
        return 2
    if not repo_head:
        print("ERROR: git repo has no commits yet", file=sys.stderr)
        return 2
    if cur_base_val == repo_head:
        print(f"baseline already up-to-date: {repo_head}")
        return 0

    new_llm = (
        llm_text[: m_base.start(2)]
        + repo_head
        + llm_text[m_base.end(2) :]
    )
    out_text = new_llm.replace("\n", "\r\n") if orig_crlf else new_llm
    atomic_write_bytes(llm_path, out_text.encode("utf-8"))
    print(f"baseline updated: {repo_head}")
    return 0


def cmd_log(args: argparse.Namespace) -> int:
    wf_dir = Path(args.dir).resolve()
    if not wf_dir.is_dir():
        print(f"ERROR: directory not found: {wf_dir}", file=sys.stderr)
        return 2
    agents_path = wf_dir / "AGENTS.md"
    llm_path = wf_dir / "LLM_MEMORY.md"
    if not agents_path.is_file() or not llm_path.is_file():
        print(f"ERROR: missing AGENTS.md or LLM_MEMORY.md in {wf_dir}", file=sys.stderr)
        return 2
    if args.push_down and args.resolved:
        print("ERROR: cannot combine --push-down and --resolved", file=sys.stderr)
        return 2
    try:
        now_str = _parse_now(args.now)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    git_root = _wl.find_git_root(wf_dir)
    is_online = git_root is not None

    raw_orig = llm_path.read_bytes()
    orig_crlf = b"\r\n" in raw_orig
    llm_text = raw_orig.decode("utf-8", errors="replace").replace("\r\n", "\n")

    declared_stage = _wl.parse_stage(llm_text)
    if not declared_stage:
        print("ERROR: LLM_MEMORY.md missing valid '- 目前階段:'", file=sys.stderr)
        return 2
    if args.stage:
        if args.stage != "takeover" and args.stage != declared_stage:
            print(
                f"[HOLD:STAGE_MISMATCH] --stage {args.stage} != declared stage {declared_stage}"
            )
            return 3
        entry_stage = args.stage
    else:
        entry_stage = declared_stage

    m_log = _wl.RE_LOG_SEC.search(llm_text)
    if not m_log:
        print("ERROR: LLM_MEMORY.md missing 交接日誌 section", file=sys.stderr)
        return 2

    pending = _wl.detect_pending_review(llm_text)
    top_dt = pending["top_dt"]
    if top_dt and now_str <= top_dt:
        print(f"[HOLD:TIME_ORDER] now {now_str} <= top log timestamp {top_dt}")
        return 3

    # Read baseline/snapshot ONLY for reference text (NEVER overwrite baseline here!)
    m_base = re.search(r"^(- 交接基準 commit:[ \t]*)(.*)$", llm_text, re.M)
    cur_base_val = m_base.group(2).strip() if m_base else ""
    m_hex = RE_HEX.match(cur_base_val)
    base_short = m_hex.group(1) if m_hex else ""

    m_snap = re.search(r"^(- 上一次交接快照:[ \t]*)(.*)$", llm_text, re.M)
    snap_val = m_snap.group(2).strip() if m_snap else ""

    diff_spec = _diff_pathspec(wf_dir, git_root)
    done_txt = args.done or "<待填：完成了什麼>"
    verify_txt = args.verify or "<待填：驗證方式>"
    warn_txt = args.warn or "無"
    if args.review:
        chk = args.next or "<待填：檢查點>"
        if is_online:
            ref_base = base_short or "<待填：交接基準>"
            next_txt = (
                f"本次改動需要審閱：`git diff {ref_base}..HEAD{diff_spec}`（{chk}）。"
                "等待 new session（或 /clear 清空 context，建議換模型）審閱。"
            )
        else:
            next_txt = (
                f"本次改動需要審閱：依 `_handover/HOWTO.md` 比對快照（{chk}）。"
                "等待 new session（或 /clear 清空 context，建議換模型）審閱。"
            )
    else:
        next_txt = args.next or "<待填：下一個 agent 該做什麼>"

    entry = (
        f"### {now_str} [{entry_stage}] {args.tool}\n\n"
        f"- 完成了什麼: {done_txt}\n"
        f"- 驗證方式: {verify_txt}\n"
        f"- 下一個 agent 該做什麼: {next_txt}\n"
        f"- 地雷警告: {warn_txt}\n"
    )

    # Push-down handling
    new_llm = llm_text
    if pending["top_rev"]:
        if is_online:
            ref_note = f"基準 `{base_short}..HEAD{diff_spec}`" if base_short else "基準未知"
        else:
            ref_note = f"快照 `{snap_val or '未記錄'}`"

        if not args.write:
            print(
                f"[WARN:PUSH_DOWN_REQUIRED] top entry ({top_dt}) has pending review; "
                f"pass --push-down or --resolved with --write",
                file=sys.stderr,
            )
            print(f"  - {top_dt or '前筆'} 需要審閱（{ref_note}）", file=sys.stderr)
        else:
            if not args.push_down and not args.resolved:
                print(
                    "[HOLD:PUSH_DOWN_REQUIRED] top entry has pending review; "
                    "pass --push-down or --resolved"
                )
                return 3
            if args.push_down:
                if is_online and not base_short:
                    print("[HOLD:BASELINE] cannot push down with invalid baseline hash")
                    return 3
                new_llm, pushed = _wl.push_down_pending_review(
                    new_llm, pending["top_txt"], top_dt, ref_note
                )
                if not pushed:
                    print("[INFO] pending review already present in 阻塞點 (idempotent skip)", file=sys.stderr)
            elif args.resolved:
                print(
                    "[INFO] --resolved: clear 阻塞點 if needed, then run `handover.py start --write`",
                    file=sys.stderr,
                )

    if not args.write:
        print(entry, end="")
        return 0

    # Update '- 最後更新:' (using declared_stage even when --stage takeover)
    new_llm = re.sub(
        r"^(- 最後更新:[ \t]*).*$",
        lambda m: f"{m.group(1)}{now_str} / 當時階段: {declared_stage}",
        new_llm,
        count=1,
        flags=re.M,
    )

    m_log2 = _wl.RE_LOG_SEC.search(new_llm)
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

    out_text = new_llm.replace("\n", "\r\n") if orig_crlf else new_llm
    out_bytes = out_text.encode("utf-8")
    atomic_write_bytes(llm_path, out_bytes)

    # Post-write size estimate & bloat warning (non-blocking so agent can archive same turn)
    m_log3 = _wl.RE_LOG_SEC.search(new_llm)
    proj_log_b = len(m_log3.group(1).encode("utf-8")) if m_log3 else 0
    entry_b = len(entry.encode("utf-8"))
    warns: list[str] = []
    if len(out_bytes) > _wl.LLM_MAX_BYTES:
        warns.append(f"LLM_MEMORY={len(out_bytes)}B(>16KB)")
    if proj_log_b > _wl.LOG_MAX_BYTES:
        warns.append(f"LOG={proj_log_b}B(>10KB)")
    if entry_b > _wl.ENTRY_WARN_BYTES:
        warns.append(f"ENTRY={entry_b}B(>1200B)")
    for extra in _wl.check_memory_health(wf_dir):
        if extra.startswith(("COMPONENT_MAP=", "ARCHIVE=")):
            warns.append(extra)
    if warns:
        print(f"[WARN:BLOAT] {', '.join(warns)} — archive/route per AGENTS.md §0")
    print(f"logged: {now_str} [{entry_stage}] {args.tool} ({entry_b}B)")
    return 0


def main() -> int:
    _wl.configure_utf8_stdio()
    parser = argparse.ArgumentParser(
        description="Handover helper for agent-workflow (start / log)."
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_start = sub.add_parser("start", help="Pre-work check & optional baseline overwrite")
    p_start.add_argument("dir", nargs="?", default=".", help="Workflow dir (default: CWD)")
    p_start.add_argument("--write", action="store_true", help="Overwrite baseline commit")
    p_start.add_argument("--now", default="", help="Override timestamp YYYY-MM-DD HH:MM")

    p_log = sub.add_parser("log", help="Generate/prepend handover log (NEVER modifies baseline)")
    p_log.add_argument("dir", nargs="?", default=".", help="Workflow dir (default: CWD)")
    p_log.add_argument("--tool", required=True, help="Tool/model label for entry header")
    p_log.add_argument("--stage", choices=("plan", "build", "maintain", "takeover"), default="")
    p_log.add_argument("--review", action="store_true", help="Pre-fill pending-review prompt")
    p_log.add_argument("--done", default="", help="Completed summary")
    p_log.add_argument("--verify", default="", help="Verification summary")
    p_log.add_argument("--next", default="", help="Next action (or review checkpoint with --review)")
    p_log.add_argument("--warn", default="", help="Pitfalls / warnings")
    p_log.add_argument("--push-down", action="store_true", help="Push down top pending review")
    p_log.add_argument("--resolved", action="store_true", help="Top pending review is being resolved")
    p_log.add_argument("--write", action="store_true", help="Write entry to LLM_MEMORY.md")
    p_log.add_argument("--now", default="", help="Override timestamp YYYY-MM-DD HH:MM")

    args = parser.parse_args()
    if args.cmd == "start":
        return cmd_start(args)
    return cmd_log(args)


if __name__ == "__main__":
    raise SystemExit(main())
