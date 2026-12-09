"""Shared workflow helpers for agent-workflow scripts (SSOT, non-CLI)."""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

SKIP_DIRS = {
    ".git",
    "node_modules",
    ".venv",
    "venv",
    "__pycache__",
    "dist",
    "build",
    ".next",
    "_handover",
}

LLM_MAX_BYTES = 16384
LOG_MAX_BYTES = 10240
CMAP_MAX_BYTES = 16384
ARCHIVE_MAX_BYTES = 16384
AGENTS_MAX_BYTES = 16384
ENTRY_WARN_BYTES = 1200

RE_VER = re.compile(r"<!--\s*Playbook-Version:\s*(\d+)\s*-->")
RE_VAR = re.compile(r"<!--\s*Playbook-Variant:\s*(\w+)\s*-->")
RE_LOG_SEC = re.compile(
    r"(^##[ \t]+(?:[A-Z0-9]+\.[ \t]*)?交接日誌[^\n]*.*?)(\n---[ \t]*(?:\n|\Z)|\n##[ \t]+|\Z)",
    re.M | re.S,
)
RE_ARCHIVE_IDX = re.compile(r"^##\s*0\.\s*索引總表", re.M)
RE_TOP_ENTRY = re.compile(r"(^### .+?)(?=\n### |\n---|\Z)", re.M | re.S)
RE_ENTRY_DT = re.compile(r"^###\s+(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2})\b")
RE_ENTRY_HDR = re.compile(
    r"^### (\d{4}-\d{2}-\d{2} \d{2}:\d{2}) \[(plan|build|maintain|takeover)\] (.+)$"
)
RE_STAGE = re.compile(
    r"^- 目前階段:[ \t]*(?:\*\*)?(?:\[(plan|build|maintain)\]|(plan|build|maintain))(?:\*\*)?(?:$|[ \t]*[（(]|[ \t]+(?!/)[^\n]*)",
    re.M,
)

ENTRY_FIELDS = (
    ("完成了什麼", r"完成了什麼"),
    ("驗證方式", r"驗證方式"),
    ("下一個 agent 該做什麼", r"下一個 [Aa]gent 該做什麼"),
    ("地雷警告", r"地雷警告"),
)


def field_line_regex(label_re: str) -> re.Pattern[str]:
    return re.compile(
        rf"^[ \t]*-[ \t]*(?:\*\*)?{label_re}(?:\*\*)?[ \t]*[:：](.*)$", re.M
    )


def configure_utf8_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except OSError:
                pass


def run_git(repo: Path, *args: str, strip: bool = True) -> tuple[int, str]:
    try:
        res = subprocess.run(
            ["git", "-c", "core.quotePath=false", "-C", str(repo), *args],
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
        return res.returncode, (res.stdout.strip() if strip else res.stdout.rstrip("\r\n"))
    except OSError:
        return 1, ""


def find_git_root(path: Path) -> Path | None:
    for p in (path, *path.parents):
        if (p / ".git").exists():
            return p
    return None


def discover_targets(target: Path) -> list[Path]:
    if (target / ".git").exists() or (target / "AGENTS.md").is_file():
        return [target]
    children = sorted(
        p
        for p in target.iterdir()
        if p.is_dir()
        and p.name not in SKIP_DIRS
        and ((p / ".git").exists() or (p / "AGENTS.md").is_file())
    )
    return children if children else [target]


def find_workflow_dirs(root: Path, include_root: bool = False) -> list[Path]:
    found: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        cur = Path(dirpath)
        has_pair = "AGENTS.md" in filenames and "LLM_MEMORY.md" in filenames
        if has_pair or (include_root and cur == root):
            found.append(cur)
    return found


def find_nested_workflows(wf_dir: Path) -> list[Path]:
    return [d for d in find_workflow_dirs(wf_dir, include_root=False) if d != wf_dir]


def check_hooks(repo_root: Path) -> str:
    if not (repo_root / ".git").exists():
        return "LOCAL"
    pre = repo_root / "scripts" / "hooks" / "pre-commit"
    msg = repo_root / "scripts" / "hooks" / "commit-msg"
    _, hp = run_git(repo_root, "config", "--get", "core.hooksPath")
    if not pre.is_file() or not msg.is_file():
        return f"NO_HOOKS(hp={hp or '<empty>'})"
    if not hp:
        return "EMPTY_HOOKSPATH"
    if hp != "scripts/hooks":
        return f"CUSTOM({hp})"
    if not (os.access(pre, os.X_OK) and os.access(msg, os.X_OK)):
        return "NO_EXEC"
    return "OK"


def check_memory_health(wf_dir: Path) -> list[str]:
    issues: list[str] = []
    llm = wf_dir / "LLM_MEMORY.md"
    if llm.is_file():
        raw = llm.read_bytes()
        if len(raw) > LLM_MAX_BYTES:
            issues.append(f"LLM_MEMORY={len(raw)}B(>16KB)")
        text = raw.decode("utf-8", errors="replace").replace("\r\n", "\n")
        m = RE_LOG_SEC.search(text)
        if m:
            log_b = len(m.group(1).encode("utf-8"))
            if log_b > LOG_MAX_BYTES:
                issues.append(f"LOG={log_b}B(>10KB)")
    else:
        issues.append("NO_LLM_MEMORY")

    cmap = wf_dir / "COMPONENT_MAP.md"
    if cmap.is_file():
        cb = cmap.stat().st_size
        if cb > CMAP_MAX_BYTES:
            issues.append(f"COMPONENT_MAP={cb}B(>16KB)")
    else:
        issues.append("NO_COMPONENT_MAP")

    arch = wf_dir / "ARCHIVE.md"
    if arch.is_file():
        ab = arch.stat().st_size
        if ab > ARCHIVE_MAX_BYTES:
            head = arch.read_text(encoding="utf-8", errors="replace")[:4096]
            if not RE_ARCHIVE_IDX.search(head):
                issues.append(f"ARCHIVE={ab}B(NO_INDEX)")
    return issues


def memory_field(text: str, name: str) -> re.Match[str] | None:
    return re.search(
        rf"^(- {re.escape(name)}:[ \t]*)([^\n]*(?:\n(?!- |## |---)[^\n]*)*)",
        text,
        re.M,
    )


def parse_stage(llm_text: str) -> str | None:
    m = RE_STAGE.search(llm_text)
    if not m:
        return None
    return m.group(1) or m.group(2)


def split_log_entries(log_sec: str) -> list[str]:
    starts = [m.start() for m in re.finditer(r"^### ", log_sec, re.M)]
    if not starts:
        return []
    entries: list[str] = []
    for i, st in enumerate(starts):
        end = starts[i + 1] if i + 1 < len(starts) else len(log_sec)
        entries.append(log_sec[st:end].rstrip())
    return entries


def extract_entry_field(entry_text: str, label_re: str) -> str | None:
    """Extract a field value from a handover entry, supporting indented continuation lines."""
    pat = field_line_regex(label_re)
    m = pat.search(entry_text)
    if not m:
        return None
    first = m.group(1).strip()
    rest_lines: list[str] = []
    tail = entry_text[m.end() :]
    for ln in tail.splitlines()[1:]:
        if re.match(r"^[ \t]*-[ \t]*(?:\*\*)?(?:完成了什麼|驗證方式|下一個 [Aa]gent 該做什麼|地雷警告)(?:\*\*)?[ \t]*[:：]", ln):
            break
        if ln.startswith("### ") or ln.startswith("## ") or ln.strip() == "---":
            break
        if ln.startswith(("  ", "\t")) or ln.strip() == "":
            if ln.strip():
                rest_lines.append(ln.strip())
        else:
            break
    parts = ([first] if first else []) + rest_lines
    return "\n".join(parts).strip()


def _is_empty_blocker(val: str) -> bool:
    s = val.strip()
    return s in ("", "無", "無。", "（無）", "(無)", "（無）。", "(無)。")


def detect_pending_review(llm_text: str) -> dict[str, Any]:
    """Fail-safe pending review detection on top log entry and A-section blocker."""
    m_log = RE_LOG_SEC.search(llm_text)
    entries = split_log_entries(m_log.group(1)) if m_log else []
    top_txt = entries[0] if entries else ""
    top_hdr = top_txt.splitlines()[0] if top_txt else ""
    m_dt = RE_ENTRY_DT.match(top_hdr)
    top_dt = m_dt.group(1) if m_dt else ""

    top_rev = False
    uncertain = False
    if top_txt:
        next_val = extract_entry_field(top_txt, r"下一個 [Aa]gent 該做什麼")
        done_val = extract_entry_field(top_txt, r"完成了什麼")
        if next_val is None and done_val is None:
            top_rev = ("需要審閱" in top_txt) or ("審閱不通過" in top_txt)
        else:
            if next_val and ("需要審閱" in next_val or "審閱不通過" in next_val):
                top_rev = True
            if done_val and "審閱不通過" in done_val:
                top_rev = True

    m_blk = memory_field(llm_text, "阻塞點")
    raw_blk = m_blk.group(2) if m_blk else ""
    blk_val = raw_blk.strip()
    blk_rev = False
    blk_items = 0
    if m_blk is None:
        uncertain = True
    elif not _is_empty_blocker(blk_val):
        raw_lines = [ln for ln in raw_blk.splitlines() if ln.strip()]

        def _is_pending_line(s: str) -> bool:
            return ("需要審閱" in s or "審閱不通過" in s) or (
                "待審" in s and not s.startswith(("無", "（無", "(無"))
            )

        all_pending = [ln for ln in raw_lines if _is_pending_line(ln.strip())]
        if all_pending:
            blk_rev = True
            # Count only top-level blocker items; ignore >=4-space/tab indented pushed-down body lines
            top_pending = [
                ln.strip()
                for ln in all_pending
                if not ln.startswith(("    ", "\t"))
            ]
            # Count distinct blocker lines that do not merely repeat top_dt or top baseline
            top_base_m = re.search(r"([0-9a-f]{7,40})\.\.HEAD", top_txt)
            top_base = top_base_m.group(1) if top_base_m else ""
            distinct = 0
            for ln in top_pending:
                if top_rev and (
                    (top_dt and top_dt in ln)
                    or (top_base and f"{top_base}..HEAD" in ln)
                ):
                    continue
                distinct += 1
            blk_items = distinct

    has_unresolved = top_rev or blk_rev or uncertain
    backlog_count = (1 if top_rev else 0) + blk_items
    if has_unresolved and backlog_count == 0:
        backlog_count = 1

    return {
        "has_unresolved": has_unresolved,
        "top_rev": top_rev,
        "blk_rev": blk_rev,
        "uncertain": uncertain,
        "backlog_count": backlog_count,
        "top_txt": top_txt,
        "top_dt": top_dt,
        "top_hdr": top_hdr,
        "blk_val": blk_val,
    }


def push_down_pending_review(
    llm_text: str,
    top_txt: str,
    top_dt: str,
    ref_note: str,
) -> tuple[str, bool]:
    """Copy top pending-review entry into A-section 阻塞點 idempotently."""
    block = memory_field(llm_text, "阻塞點")
    if block is None:
        raise ValueError("LLM_MEMORY.md missing '- 阻塞點:' field")
    raw_val = block.group(2)
    blk_val = raw_val.strip()
    top_hdr = top_txt.splitlines()[0].strip() if top_txt else ""
    if (top_dt and top_dt in blk_val) or (top_hdr and top_hdr in blk_val):
        return llm_text, False

    m_trail = re.search(r"(?:[ \t]*\n)+\Z", raw_val)
    trailing_sep = m_trail.group(0) if m_trail else ""
    body = raw_val[: len(raw_val) - len(trailing_sep)].rstrip(" \t")

    label_dt = top_dt or "前筆"
    push_item = f"  - {label_dt} 需要審閱（{ref_note}）：\n"
    push_item += "\n".join(
        ("    " + line) if line else "" for line in top_txt.rstrip().splitlines()
    )
    if _is_empty_blocker(blk_val):
        updated = (
            llm_text[: block.start(1)]
            + "- 阻塞點:\n"
            + push_item
            + trailing_sep
            + llm_text[block.end(2) :]
        )
    else:
        updated = (
            llm_text[: block.start(2)]
            + body
            + "\n"
            + push_item
            + trailing_sep
            + llm_text[block.end(2) :]
        )
    return updated, True
