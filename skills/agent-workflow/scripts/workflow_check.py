#!/usr/bin/env python3
"""Compliance checker for agent-workflow (P2).

Checks workflow memory/archive size thresholds, handover log header regex,
4 required fields, entry byte soft limit (~1200B WARN), timestamp ordering,
COMPONENT_MAP 60s section, and ARCHIVE index. NEVER touches scripts/hooks/*.

Exit codes:
  0  Clean (0 FAIL; with --strict also 0 WARN)
  1  One or more FAIL (or WARN under --strict)
  2  Argument / target error or no workflow dirs found
"""

from __future__ import annotations

import argparse
import sys
import re
from pathlib import Path

sys.dont_write_bytecode = True
_SCRIPTS_DIR = str(Path(__file__).resolve().parent)
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

import _workflow_lib as _wl  # noqa: E402


# --- v22／v15 分層記憶稽核（修憲草案 §6-3；僅 WARN，不擋）---
V22_MIN = {"online": 22, "local": 15}
RE_EXC = re.compile(
    r"^-[ \t]*(?P<kind>[^｜\n]+?)[ \t]*｜[ \t]*範圍:[ \t]*(?P<scope>[^｜\n]*?)[ \t]*"
    r"｜[ \t]*依據:[ \t]*Supremacy[ \t]*\((?P<n>[123])\)[ \t]*｜[ \t]*(?P<ruling>user[ \t]+\d{4}-\d{2}-\d{2}[ \t]*裁「[^」]+」.*)$"
)
NEVER_EXEMPT_DIRS = ("scripts/", "config/", "config.", "plans/", "drafts/", "src/", "skills/", "crafts/", "docs/")
NEVER_EXEMPT_FILES = ("AGENTS.md", "CLAUDE.md", "GEMINI.md", "COMPONENT_MAP.md", "修憲草案.md")
CODE_EXT = (".py", ".sh", ".js", ".ts", ".tsx", ".jsx", ".c", ".h", ".cpp", ".hpp", ".ino", ".go", ".rs",
            ".java", ".kt", ".cs", ".rb", ".php", ".ps1", ".bat", ".json", ".yml", ".yaml", ".toml",
            ".ini", ".cfg", ".tmpl")
BASKET_BAD_DIRS = ("docs/", "plans/", "drafts/", "proposals/")
BASKET_BAD_WORDS = ("plan", "draft", "rfc", "spec", "adr")
BASKET_BAD_ZH = ("草案", "計畫", "計劃", "規格", "設計")
BASKET_HINTS = ("提案", "提案籃", "構想籃")


def _variant_ver(wf_dir: Path) -> tuple[str, int]:
    agents = wf_dir / "AGENTS.md"
    if not agents.is_file():
        return "", 0
    head = agents.read_text(encoding="utf-8", errors="replace")[:512]
    m_ver, m_var = _wl.RE_VER.search(head), _wl.RE_VAR.search(head)
    return (m_var.group(1).lower() if m_var else ""), (int(m_ver.group(1)) if m_ver else 0)


# 敏感樣本路徑（小寫）：glob 實際展開比對，命中＝範圍可蓋到永不免審項
_SENSITIVE_SAMPLES: tuple[tuple[str, str], ...] = tuple(
    [(n.lower(), n) for n in NEVER_EXEMPT_FILES]
    + [(f"sub/{n.lower()}", f"nested {n}") for n in NEVER_EXEMPT_FILES[:4]]
    + [(f"{d}{leaf}", d) for d in NEVER_EXEMPT_DIRS if d.endswith("/") for leaf in ("x.md", "x/y.md", "x.py")]
    + [("config.json", "config."), ("scripts/hooks/pre-commit", "hooks"), ("hooks/pre-commit", "hooks")]
    + [(f"x{e}", "code/config ext") for e in CODE_EXT]
    + [(f"sub/x{e}", "code/config ext") for e in CODE_EXT]
)
_LOCAL_SAMPLES = (("_handover/x.md", "_handover/"), ("_handover/snapshots/x/agents.md", "_handover/"))


def _glob_re(pat: str) -> re.Pattern[str]:
    """git 式 glob→regex：`*`/`?` 不跨 `/`，`**` 跨層；大小寫不分（macOS／Win 檔案系統）。"""
    out, i, n = [], 0, len(pat)
    while i < n:
        c = pat[i]
        if pat.startswith("**/", i):
            out.append("(?:.*/)?"); i += 3
        elif pat.startswith("**", i):
            out.append(".*"); i += 2
        elif c == "*":
            out.append("[^/]*"); i += 1
        elif c == "?":
            out.append("[^/]"); i += 1
        elif c == "[":
            j = pat.find("]", i + 1)
            if j == -1:
                out.append(re.escape(c)); i += 1
            else:
                body = pat[i + 1:j]
                if body.startswith("!"):
                    body = "^" + body[1:]
                out.append("[" + body.replace("\\", "\\\\") + "]"); i = j + 1
        else:
            out.append(re.escape(c)); i += 1
    return re.compile("".join(out) + r"/?", re.I)


def _glob_hits(sc: str, variant: str) -> str:
    try:
        rx = _glob_re(sc.lower())
    except re.error:
        return "unparsable glob"
    samples = _SENSITIVE_SAMPLES + (_LOCAL_SAMPLES if variant == "local" else ())
    for path, why in samples:
        if rx.fullmatch(path) or (sc.endswith("/") and rx.fullmatch(path.rsplit("/", 1)[0] + "/")):
            return f"glob covers {why}"
    return ""


def _scope_parts(scope: str) -> list[str]:
    return [x for x in re.split(r"[、,，;；\s]+", scope.strip()) if x]


def _scope_hits_never(scope: str, variant: str) -> str:
    for part in _scope_parts(scope) or [scope]:
        hit = _scope_hits_never_one(part, variant)
        if hit:
            return hit
    return ""


def _scope_hits_never_one(scope: str, variant: str) -> str:
    sc = scope.strip()
    while sc.startswith("./"):
        sc = sc[2:]
    low = sc.lower()
    dirs = NEVER_EXEMPT_DIRS + (("_handover/",) if variant == "local" else ())
    for d in dirs:
        if low.startswith(d) or f"/{d}" in low:
            return d
    base = sc.rsplit("/", 1)[-1]
    if base in NEVER_EXEMPT_FILES:
        return base
    if low.endswith(CODE_EXT):
        return "code/config ext"
    if "hooks" in low:
        return "hooks"
    if base.lower() in {f.lower() for f in NEVER_EXEMPT_FILES}:
        return base
    # glob（含 AGENTS*.md、*MAP.md、**/*.MD、*/*）實際展開比對敏感樣本
    if any(ch in sc for ch in "*?["):
        return _glob_hits(sc, variant)
    return ""


def _basket_violation(scope: str) -> str:
    sc = scope.strip()
    if (any(ch in sc for ch in "*?[") or sc.endswith("/") or ".." in sc or not sc
            or len(_scope_parts(sc)) != 1):
        return "must be single explicit file path"
    low = sc.lower()
    for d in BASKET_BAD_DIRS:
        if low.startswith(d) or f"/{d}" in low:
            return f"under forbidden dir {d}"
    name = sc.rsplit("/", 1)[-1]
    tokens = [t for t in re.split(r"[-_.\s]+", name.lower()) if t]
    for w in BASKET_BAD_WORDS:
        if w in tokens:
            return f"name contains '{w}'"
    for w in BASKET_BAD_ZH:
        if w in name:
            return f"name contains '{w}'"
    return ""


def check_layers(wf_dir: Path) -> list[tuple[str, str]]:
    findings: list[tuple[str, str]] = []
    variant, ver = _variant_ver(wf_dir)
    if not variant or ver < V22_MIN.get(variant, 10**6):
        return findings
    marks = (("COMPONENT_MAP.md", r"^層級: L1\+L2"), ("LLM_MEMORY.md", r"^層級: L3"), ("ARCHIVE.md", r"^層級: L4"))
    for name, pat in marks:
        p = wf_dir / name
        if p.is_file() and not re.search(pat, p.read_text(encoding="utf-8", errors="replace")[:4096], re.M):
            findings.append(("WARN", f"NO_LAYER_MARK in {name}"))
    cmap = wf_dir / "COMPONENT_MAP.md"
    if not cmap.is_file():
        return findings
    text = cmap.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
    m = re.search(r"^#{2,4}[ \t]+[^\n]*本專案例外條款[^\n]*\n(.*?)(?=^#{1,4}[ \t]|<!-- LOCKED:END -->|\Z)", text, re.M | re.S)
    if not m:
        findings.append(("WARN", "NO_EXCEPTION_SECTION in COMPONENT_MAP.md"))
        return findings
    for ln in m.group(1).splitlines():
        s = ln.strip()
        if not s.startswith("- ") or s in ("- （無）", "- (無)", "- 無"):
            continue
        mm = RE_EXC.match(s)
        if not mm:
            findings.append(("WARN", f"EXCEPTION_FORMAT: {s[:60]}"))
            continue
        kind, scope, n = mm.group("kind").strip(), mm.group("scope"), mm.group("n")
        if not scope.strip():
            findings.append(("WARN", f"EXCEPTION_EMPTY_SCOPE: {s[:60]}"))
            continue
        if n in ("1", "2"):
            for num in re.findall(r"(\d+(?:\.\d+)?)[ \t]*(?:x|×|倍)", s):
                if float(num) > 2:
                    findings.append(("WARN", f"EXCEPTION_OVER_2X: {s[:60]}"))
            continue
        is_basket = re.fullmatch(r"常設免審[（(]提案籃[）)]", kind) is not None
        if is_basket:
            why = _basket_violation(scope)
            if why:
                findings.append(("WARN", f"BASKET_SCOPE({why}): {scope[:40]}"))
            # 提案籃同受「永不免審」清單約束（如 COMPONENT_MAP.md、src/x.md）
            hit = _scope_hits_never(scope, variant)
            if hit:
                findings.append(("WARN", f"BASKET_NEVER_SCOPE({hit}): {scope[:40]}"))
            continue
        hit = _scope_hits_never(scope, variant)
        if hit:
            findings.append(("WARN", f"EXEMPT_NEVER_SCOPE({hit}): {scope[:40]}"))
        low_all = s.lower()
        if "proposals/" in scope.lower() or "proposal" in low_all or any(h in s for h in BASKET_HINTS):
            findings.append(("WARN", f"BASKET_UNTYPED (mark 常設免審（提案籃）): {scope[:40]}"))
    return findings



def check_workflow_dir(wf_dir: Path) -> tuple[list[tuple[str, str]], dict[str, int]]:
    findings: list[tuple[str, str]] = []
    sizes: dict[str, int] = {}

    agents = wf_dir / "AGENTS.md"
    if agents.is_file():
        ab = agents.stat().st_size
        sizes["AGENTS"] = ab
        if ab > _wl.AGENTS_MAX_BYTES:
            findings.append(("WARN", f"AGENTS.md={ab}B(>16KB)"))

    cmap = wf_dir / "COMPONENT_MAP.md"
    if not cmap.is_file():
        findings.append(("FAIL", "NO_COMPONENT_MAP"))
    else:
        cb = cmap.stat().st_size
        sizes["CMAP"] = cb
        if cb > _wl.CMAP_MAX_BYTES:
            findings.append(("FAIL", f"COMPONENT_MAP.md={cb}B(>16KB)"))
        head2k = cmap.read_text(encoding="utf-8", errors="replace")[:2048]
        if "六十秒進入狀況" not in head2k:
            findings.append(("WARN", "NO_60S_SECTION in COMPONENT_MAP.md"))

    arch = wf_dir / "ARCHIVE.md"
    if arch.is_file():
        arb = arch.stat().st_size
        sizes["ARCHIVE"] = arb
        if arb > _wl.ARCHIVE_MAX_BYTES:
            head4k = arch.read_text(encoding="utf-8", errors="replace")[:4096]
            if not _wl.RE_ARCHIVE_IDX.search(head4k):
                findings.append(("FAIL", f"ARCHIVE.md={arb}B(>16KB, NO_INDEX)"))

    findings.extend(check_layers(wf_dir))

    llm = wf_dir / "LLM_MEMORY.md"
    raw = llm.read_bytes()
    sizes["LLM"] = len(raw)
    if len(raw) > _wl.LLM_MAX_BYTES:
        findings.append(("FAIL", f"LLM_MEMORY.md={len(raw)}B(>16KB)"))

    text = raw.decode("utf-8", errors="replace").replace("\r\n", "\n")
    m_log = _wl.RE_LOG_SEC.search(text)
    if not m_log:
        findings.append(("FAIL", "MISSING_LOG_SECTION"))
        return findings, sizes

    log_sec = m_log.group(1)
    log_b = len(log_sec.encode("utf-8"))
    sizes["LOG"] = log_b
    if log_b > _wl.LOG_MAX_BYTES:
        findings.append(("FAIL", f"LOG={log_b}B(>10KB)"))

    entries = _wl.split_log_entries(log_sec)
    if not entries:
        findings.append(("WARN", "NO_LOG_ENTRIES"))
        return findings, sizes

    dts: list[str] = []
    for idx, entry in enumerate(entries, start=1):
        sev = "FAIL" if idx == 1 else "WARN"
        hdr = entry.splitlines()[0].strip() if entry else ""
        if not _wl.RE_ENTRY_HDR.match(hdr):
            findings.append((sev, f"entry#{idx} BAD_HEADER: {hdr[:60]}"))
        m_dt = _wl.RE_ENTRY_DT.match(hdr)
        dts.append(m_dt.group(1) if m_dt else "")

        for label, label_re in _wl.ENTRY_FIELDS:
            val = _wl.extract_entry_field(entry, label_re)
            if val is None or not val or "<待填" in val:
                findings.append((sev, f"entry#{idx} BAD_FIELD({label})"))

        eb = len((entry + "\n").encode("utf-8"))
        if eb > _wl.ENTRY_WARN_BYTES:
            findings.append(("WARN", f"entry#{idx} ENTRY_SIZE={eb}B(>1200B)"))

    # Timestamp descending order checks
    for i in range(len(dts) - 1):
        d1, d2 = dts[i], dts[i + 1]
        if not d1 or not d2:
            continue
        if i == 0:
            if d1 < d2:
                findings.append(("FAIL", f"TIME_ORDER: #1({d1}) < #2({d2})"))
            elif d1 == d2:
                findings.append(("WARN", f"TIME_DUP: #1({d1}) == #2({d2})"))
        else:
            if d1 <= d2:
                findings.append(("WARN", f"TIME_ORDER_OLD: #{i+1}({d1}) <= #{i+2}({d2})"))

    return findings, sizes


def _label_for(wf_dir: Path, root: Path) -> str:
    git_root = _wl.find_git_root(wf_dir)
    if git_root is not None:
        rel = "." if wf_dir == git_root else wf_dir.relative_to(git_root).as_posix()
        return git_root.name if rel == "." else f"{git_root.name}/{rel}"
    rel = "." if wf_dir == root else wf_dir.relative_to(root).as_posix()
    return root.name if rel == "." else f"{root.name}/{rel}"


def main() -> int:
    _wl.configure_utf8_stdio()
    parser = argparse.ArgumentParser(
        description="Compliance checker for agent-workflow directories."
    )
    parser.add_argument("target", nargs="?", default=".", help="Target dir (default: CWD)")
    parser.add_argument("--strict", action="store_true", help="Treat WARN as FAIL (exit 1)")
    parser.add_argument("--verbose", "-v", action="store_true", help="Show clean dirs & sizes")
    args = parser.parse_args()

    target = Path(args.target).resolve()
    if not target.is_dir():
        print(f"ERROR: directory not found: {target}", file=sys.stderr)
        return 2

    wf_dirs: list[Path] = []
    seen: set[Path] = set()
    for t in _wl.discover_targets(target):
        for d in _wl.find_workflow_dirs(t, include_root=False):
            if d not in seen:
                seen.add(d)
                wf_dirs.append(d)

    if not wf_dirs:
        print(f"ERROR: no workflow directories found under {target}", file=sys.stderr)
        return 2

    total_fail = 0
    total_warn = 0
    blocks: list[str] = []

    for d in wf_dirs:
        findings, sizes = check_workflow_dir(d)
        fails = [f for f in findings if f[0] == "FAIL"]
        warns = [f for f in findings if f[0] == "WARN"]
        total_fail += len(fails)
        total_warn += len(warns)
        label = _label_for(d, target)
        size_str = " ".join(f"{k}={v}B" for k, v in sizes.items())
        if findings or args.verbose:
            hdr_tag = "FAIL" if fails else ("WARN" if warns else "OK")
            lines = [f"[{hdr_tag}] {label}" + (f" ({size_str})" if args.verbose else "")]
            for sev, msg in findings:
                lines.append(f"  [{sev}] {msg}")
            blocks.append("\n".join(lines))

    if total_fail == 0 and total_warn == 0 and not args.verbose:
        print(f"OK: {len(wf_dirs)} workflow dir(s) clean")
        return 0

    for blk in blocks:
        print(blk)
    print(
        f"--- Summary: {len(wf_dirs)} workflow dir(s) | FAIL={total_fail} | WARN={total_warn} ---"
    )
    if total_fail > 0 or (args.strict and total_warn > 0):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
