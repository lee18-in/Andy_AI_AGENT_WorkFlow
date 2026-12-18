"""v21→v22 分層記憶遷移（修憲草案 r11 §3；非 CLI，由 workflow_upgrade.py 呼叫）。

流程：預檢（須 [plan]、①來源標題各唯一）→ 遷移紀錄存 Git 管理目錄 → 建 L1／L2 骨架、搬 ①、標 ③
→ agent 語意處理 ②④ 並以 --confirm 寫入紀錄（含檔案雜湊）→ --finalize 全驗通過才覆蓋 AGENTS.md。
任何 HOLD／失敗皆不改 AGENTS.md 版號；重跑讀同一紀錄冪等續做。
"""

from __future__ import annotations

import hashlib
import json
import os
import re
from pathlib import Path

import _workflow_lib as _wl

MIGRATE_FROM = 21
MIGRATE_TO = 22
CONFIRM_RESULTS = ("完成", "不適用")
SOURCES = (("long", "長期目標"), ("mid", "中期目標"))

L1_SKELETON = """## 專案根本法（L1；僅 `[plan]` 可刪改）

<!-- LOCKED:START -->
### 最終目標

- （待 user 定案）

### 長期目標

### 中期目標

### 系統架構

- （待歸類：見〈專案環境〉／原條目）

### 核心決策與否決

- （待歸類）

### 本專案例外條款

- （無）

### 本專案相關職人主題

- （無）
<!-- LOCKED:END -->
"""

L2_SKELETON = """## 專案環境（L2；隨時更新）

### 子檔指路表

| 子檔 path | 觸發情境 |
|-|-|
| （無） | |
"""


class MigrateHold(Exception):
    """遷移須停手；訊息即 HOLD 細節。"""


def sha(data: bytes) -> str:
    return hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest()


def needs_migration(old_ver: int, latest_ver: int) -> bool:
    return old_ver <= MIGRATE_FROM < latest_ver and latest_ver >= MIGRATE_TO


def record_path(git_root: Path, wf_dir: Path) -> Path:
    rc, gp = _wl.run_git(git_root, "rev-parse", "--git-path", "agent-workflow")
    if rc or not gp:
        raise MigrateHold("cannot locate git dir for migration record")
    base = Path(gp)
    if not base.is_absolute():
        base = git_root / base
    rel = "." if wf_dir == git_root else wf_dir.relative_to(git_root).as_posix()
    key = hashlib.sha1(rel.encode("utf-8")).hexdigest()[:12]
    return base / f"l1-migrate-{key}.json"


def _valid_record(rec: object) -> bool:
    """結構檢查：dict＋sources(long/mid 各含 str body)＋confirm(2/4)。"""
    if not isinstance(rec, dict):
        return False
    srcs, conf = rec.get("sources"), rec.get("confirm")
    if not isinstance(srcs, dict) or not isinstance(conf, dict):
        return False
    for key, _ in SOURCES:
        s = srcs.get(key)
        if not isinstance(s, dict) or not isinstance(s.get("body"), str):
            return False
    for item in ("2", "4"):
        c = conf.get(item)
        if c is not None and not (isinstance(c, dict) and isinstance(c.get("files"), dict)):
            return False
    return True


def load_record(path: Path) -> dict | None:
    """無檔→None；他版遷移紀錄→None；壞檔／結構不符→MigrateHold（禁當新紀錄覆寫，亦禁崩潰）。"""
    if not path.is_file():
        return None
    try:
        rec = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise MigrateHold(f"migration record unreadable ({path.name}: {exc.__class__.__name__}); inspect or delete it") from None
    if isinstance(rec, dict) and (rec.get("from") != MIGRATE_FROM or rec.get("to") != MIGRATE_TO):
        return None
    if not _valid_record(rec):
        raise MigrateHold(f"migration record invalid ({path.name}: not a v{MIGRATE_FROM}->v{MIGRATE_TO} record dict); inspect or delete it")
    return rec


def save_record(path: Path, rec: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
    os.replace(tmp, path)


def _read(p: Path) -> tuple[str, bool]:
    raw = p.read_bytes()
    return raw.decode("utf-8").replace("\r\n", "\n"), b"\r\n" in raw


def _write(p: Path, text: str, crlf: bool) -> None:
    p.write_bytes((text.replace("\n", "\r\n") if crlf else text).encode("utf-8"))


def find_source(text: str, title: str) -> list[re.Match[str]]:
    """LLM_MEMORY.md 中以 title 命名之 ###／## 小節（標題含 title，不依 B3/B4 編號）。"""
    return list(
        re.finditer(
            rf"^(#{{2,3}})[ \t]+[^\n]*{re.escape(title)}[^\n]*\n(.*?)(?=^#{{1,3}}[ \t]|\Z)",
            text,
            re.M | re.S,
        )
    )


# 標題提到幾種目標期別（短／中／長）；「短／中／長期目標」「中長期目標」皆 >1＝合併標題。
_RE_TERM = {k: re.compile(rf"{k}(?=\s*(?:期|[／/、,，&＆及與和]|[短中長]期))") for k in "短中長"}


def merged_heading(heading: str) -> bool:
    return sum(1 for r in _RE_TERM.values() if r.search(heading)) > 1


# 佔位行（整段只剩這些＝空內容，不搬也不算 L1 命中）
_PLACEHOLDER = {"無", "目前無", "暫無", "尚無", "none", "n/a", "na", "tbd", "待補", "待定"}


def _is_placeholder_line(ln: str) -> bool:
    s = re.sub(r"^(?:[-*+][ \t]*)?(?:\[[ xX]?\][ \t]*)?", "", ln.strip())
    s = s.strip().strip("（）()[]【】「」 \t。.").strip()
    return s.lower() in _PLACEHOLDER


def _norm_body(body: str) -> str:
    lines = [ln.rstrip() for ln in body.strip("\n").splitlines()]
    kept = [ln for ln in lines if ln.strip() not in ("", "- [ ]", "- [ ] ", "<!-- -->")]
    if kept and all(_is_placeholder_line(ln) for ln in kept):
        return ""
    return "\n".join(kept).strip()


def _l1_target(cmap: str, title: str) -> re.Match[str] | None:
    lock = re.search(r"<!-- LOCKED:START -->(.*?)<!-- LOCKED:END -->", _l1_section(cmap) or "", re.S)
    if not lock:
        return None
    hs = [m for m in re.finditer(rf"^###[ \t]+[^\n]*{re.escape(title)}[^\n]*\n", cmap, re.M)]
    sec = _l1_section(cmap)
    if sec is None:
        return None
    start = cmap.index(sec)
    hs = [m for m in hs if start <= m.start() < start + len(sec)]
    return hs[0] if len(hs) == 1 else None


def _l1_section(cmap: str) -> str | None:
    m = list(re.finditer(r"^##[ \t]+[^\n]*專案根本法[^\n]*\n(.*?)(?=^##[ \t]|\Z)", cmap, re.M | re.S))
    return m[0].group(0) if len(m) == 1 else None


def _has_l2(cmap: str) -> bool:
    return len(re.findall(r"^##[ \t]+[^\n]*專案環境", cmap, re.M)) == 1


def _set_layer(text: str, layer: str) -> str:
    """編碼聲明下加／改 `層級:` 行（無編碼聲明則置首個標題後）。"""
    if re.search(r"^層級:", text, re.M):
        return re.sub(r"^層級:[^\n]*", f"層級: {layer}", text, count=1, flags=re.M)
    m = re.search(r"^> - \*\*Language and Encoding Standards\*\*[^\n]*\n", text, re.M)
    if not m:
        m = re.search(r"^# [^\n]*\n", text, re.M)
    pos = m.end() if m else 0
    return text[:pos] + f"\n層級: {layer}\n" + text[pos:]


LAYER_CMAP = "L1+L2（L1＝〈六十秒進入狀況〉＋〈專案根本法〉；L2＝〈專案環境〉；規則見 AGENTS.md §0）"
LAYER_LLM = "L3 工作記憶（規則見 AGENTS.md）"
LAYER_ARCH = "L4 冷封存"


def _target_body(cmap: str, title: str) -> str:
    """L1 目標標題底下那一段（至下一個標題或 LOCKED:END）。"""
    tgt = _l1_target(cmap, title)
    if tgt is None:
        return ""
    rest = cmap[tgt.end():]
    m = re.search(r"^#{1,4}[ \t]|^<!-- LOCKED:END -->", rest, re.M)
    return rest[: m.start()] if m else rest


def _dst_count(cmap: str, body: str, title: str) -> int:
    """只數該目標標題底下那段（中／長期等值內容不互相誤判已搬）。"""
    return _target_body(cmap, title).count(body) if body else 0


def migrate(wf_dir: Path, git_root: Path, rec_path: Path, apply: bool) -> tuple[str, list[str]]:
    """建骨架、搬 ①、標 ③；冪等。回傳 (detail, 異動相對路徑)。"""
    llm_p, cmap_p, arch_p = wf_dir / "LLM_MEMORY.md", wf_dir / "COMPONENT_MAP.md", wf_dir / "ARCHIVE.md"
    if not cmap_p.is_file():
        raise MigrateHold("COMPONENT_MAP.md missing (create skeleton first)")
    llm, llm_crlf = _read(llm_p)
    cmap, cmap_crlf = _read(cmap_p)
    rec = load_record(rec_path)
    fresh = rec is None
    if fresh:
        srcs = {}
        for key, title in SOURCES:
            found = find_source(llm, title)
            if len(found) != 1:
                raise MigrateHold(f"① source '{title}' matched {len(found)}x in LLM_MEMORY.md (need exactly 1)")
            head = found[0].group(0).splitlines()[0]
            if merged_heading(head):
                raise MigrateHold(f"① source heading merges goal terms ({head.strip()[:40]}); split 短／中／長期 into separate headings first")
            srcs[key] = {"title": title, "heading": found[0].group(0).splitlines()[0],
                         "body": _norm_body(found[0].group(2))}
        rec = {
            "from": MIGRATE_FROM, "to": MIGRATE_TO,
            "wf": "." if wf_dir == git_root else wf_dir.relative_to(git_root).as_posix(),
            "sources": srcs,
            "cmap_sections_before": re.findall(r"^#{2,3}[ \t]+([^\n]+)", cmap, re.M),
            "cmap_sha_before": sha(cmap.encode("utf-8")),
            "confirm": {"2": None, "4": None},
        }
    new_llm, new_cmap = llm, cmap
    if not _l1_section(new_cmap):
        new_cmap = new_cmap.rstrip("\n") + "\n\n" + L1_SKELETON
    if not _has_l2(new_cmap):
        new_cmap = new_cmap.rstrip("\n") + "\n\n" + L2_SKELETON
    notes = []
    for key, title in SOURCES:
        src = rec["sources"][key]
        found = find_source(new_llm, title)
        if len(found) > 1:
            raise MigrateHold(f"① source '{title}' ambiguous ({len(found)}x)")
        tgt = _l1_target(new_cmap, title)
        if tgt is None:
            raise MigrateHold(f"① L1 target heading '{title}' missing/ambiguous inside LOCKED〈專案根本法〉")
        body = _norm_body(src["body"])  # 舊紀錄之佔位 body 亦視為空
        if found and merged_heading(found[0].group(0).splitlines()[0]):
            raise MigrateHold(f"① source heading for '{title}' merges goal terms; split first")
        n = _dst_count(new_cmap, body, title)
        if body and n > 1:
            raise MigrateHold(f"① '{title}' duplicated in L1 ({n}x)")
        if found and body and _norm_body(found[0].group(2)) != body:
            raise MigrateHold(f"① source '{title}' changed since migration record (content mismatch)")
        if not found and body and n == 0:
            raise MigrateHold(f"① '{title}' missing at both source and L1 destination")
        if body and n == 0:
            ins = tgt.end()
            new_cmap = new_cmap[:ins] + "\n" + body + "\n" + new_cmap[ins:]
            notes.append(f"{key}:moved")
        elif found:
            notes.append(f"{key}:src_removed" if body else f"{key}:empty_removed")
        else:
            notes.append(f"{key}:done")
        if found:
            m = find_source(new_llm, title)[0]
            new_llm = new_llm[: m.start()] + new_llm[m.end():]
    if "中／長期目標屬 L1" not in new_llm:
        m = re.search(r"^##[ \t]+[^\n]*交接日誌", new_llm, re.M)
        if m:
            new_llm = (new_llm[: m.start()]
                       + "<!-- 中／長期目標屬 L1，見同 dir COMPONENT_MAP.md〈專案根本法〉 -->\n\n"
                       + new_llm[m.start():])
    new_llm = _set_layer(new_llm, LAYER_LLM)
    new_cmap = _set_layer(new_cmap, LAYER_CMAP)
    changed = []
    rel = lambda p: p.relative_to(git_root).as_posix()  # noqa: E731
    if apply:
        save_record(rec_path, rec)  # 先存紀錄再改記憶
        if new_cmap != cmap:
            _write(cmap_p, new_cmap, cmap_crlf)
            changed.append(rel(cmap_p))
        if new_llm != llm:
            _write(llm_p, new_llm, llm_crlf)
            changed.append(rel(llm_p))
        if arch_p.is_file():
            arch, arch_crlf = _read(arch_p)
            new_arch = _set_layer(arch, LAYER_ARCH)
            if new_arch != arch:
                _write(arch_p, new_arch, arch_crlf)
                changed.append(rel(arch_p))
    else:
        changed = [rel(p) for p, a, b in ((cmap_p, cmap, new_cmap), (llm_p, llm, new_llm)) if a != b]
    detail = f"L1_MIGRATE {'resume' if not fresh else 'start'} ①[{','.join(notes)}] ③layers; NEXT: agent ②④ → --confirm, then --finalize"
    return detail, changed


def confirm(wf_dir: Path, git_root: Path, rec_path: Path, item: str, result: str, basis: str,
            l2_files: list[str], apply: bool = True) -> str:
    """記 ②④ 確認；apply=False 只驗參數並預覽，不寫紀錄。"""
    rec = load_record(rec_path)
    if rec is None:
        raise MigrateHold("no migration record (run --apply first)")
    if item not in ("2", "4"):
        raise MigrateHold("confirm item must be 2 or 4")
    if result not in CONFIRM_RESULTS or not basis.strip():
        raise MigrateHold(f"confirm needs result in {CONFIRM_RESULTS} and non-empty basis")
    files = {"COMPONENT_MAP.md": sha((wf_dir / "COMPONENT_MAP.md").read_bytes())}
    for f in l2_files:
        p = wf_dir / f
        if not p.is_file():
            raise MigrateHold(f"L2 file not found: {f}")
        files[f] = sha(p.read_bytes())
    if not apply:
        return f"[dry-run] confirm ②④ item {item}={result} NOT recorded ({len(files)} file hash); add --apply to record"
    rec["confirm"][item] = {"result": result, "basis": basis.strip(), "files": files}
    save_record(rec_path, rec)
    return f"confirm ②④ item {item}={result} recorded ({len(files)} file hash)"


def verify_finalize(wf_dir: Path, rec_path: Path) -> dict:
    """--finalize 全驗；不符 raise MigrateHold；通過回傳紀錄（供列 ②④ 證據與異動檔）。"""
    rec = load_record(rec_path)
    if rec is None:
        raise MigrateHold("no valid migration record (run --apply then --confirm)")
    for item in ("2", "4"):
        c = rec["confirm"].get(item)
        if not c or c.get("result") not in CONFIRM_RESULTS or not c.get("basis"):
            raise MigrateHold(f"②④ item {item} not confirmed")
        for f, h in c["files"].items():
            p = wf_dir / f
            if not p.is_file() or sha(p.read_bytes()) != h:
                raise MigrateHold(f"item {item} stale: {f} changed after confirm (re-confirm)")
    llm, _ = _read(wf_dir / "LLM_MEMORY.md")
    cmap, _ = _read(wf_dir / "COMPONENT_MAP.md")
    for key, title in SOURCES:
        if find_source(llm, title):
            raise MigrateHold(f"① source '{title}' still in LLM_MEMORY.md")
        if _l1_target(cmap, title) is None:
            raise MigrateHold(f"① L1 heading '{title}' missing")
        body = _norm_body(rec["sources"][key]["body"])
        if body and _dst_count(cmap, body, title) != 1:
            raise MigrateHold(f"① '{title}' not exactly once in L1")
    if not re.search(r"^層級: L1\+L2", cmap, re.M) or not re.search(r"^層級: L3", llm, re.M):
        raise MigrateHold("③ layer marks missing")
    arch = wf_dir / "ARCHIVE.md"
    if arch.is_file() and not re.search(r"^層級: L4", _read(arch)[0], re.M):
        raise MigrateHold("③ ARCHIVE.md layer mark missing")
    if not _has_l2(cmap) or _l1_section(cmap) is None:
        raise MigrateHold("③ L1/L2 skeleton missing")
    return rec


def finalize_evidence(rec: dict, wf_rel: str, max_basis: int = 60) -> tuple[str, list[str]]:
    """回傳 (②④ 結果＋依據摘要, 遷移涉及檔相對路徑 COMPONENT_MAP/L2 子檔)。"""
    parts, files = [], []
    pre = "" if wf_rel == "." else wf_rel + "/"
    for item in ("2", "4"):
        c = rec["confirm"][item]
        b = " ".join(c["basis"].split())
        b = b if len(b) <= max_basis else b[: max_basis - 1] + "…"
        parts.append(f"{'②' if item == '2' else '④'}{c['result']}（{b}）")
        files.extend(pre + f for f in c["files"])
    return "；".join(parts), sorted(set(files))


def clear_record(rec_path: Path) -> str:
    try:
        rec_path.unlink()
        return ""
    except OSError as exc:
        return f"WARN:record_cleanup_failed({exc})"
