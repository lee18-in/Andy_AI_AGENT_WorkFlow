#!/usr/bin/env python3
"""Deterministic workflow scanner for agent-workflow ([套WF]).

Inspects a single project/repo OR a parent workspace directory containing
multiple git repos, reporting Playbook version, recommended action
(SETUP / UPGRADE / AUDIT), hooksPath health, and memory size thresholds.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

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

RE_VER = re.compile(r"<!--\s*Playbook-Version:\s*(\d+)\s*-->")
RE_VAR = re.compile(r"<!--\s*Playbook-Variant:\s*(\w+)\s*-->")
RE_LOG_SEC = re.compile(
    r"(^## [A-Z]\. 交接日誌.*?)(\n---|\n## [A-Z]\. |\Z)", re.M | re.S
)
RE_ARCHIVE_IDX = re.compile(r"^##\s*0\.\s*索引總表", re.M)


def run_git(repo: Path, *args: str) -> str:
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
        return res.stdout.strip()
    except OSError:
        return ""


def read_latest_versions(skill_dir: Path) -> dict[str, int]:
    versions: dict[str, int] = {}
    for variant, fname in (
        ("online", "playbook-online.md"),
        ("local", "playbook-local.md"),
    ):
        p = skill_dir / "references" / fname
        if p.is_file():
            text = p.read_text(encoding="utf-8", errors="replace")
            m = RE_VER.search(text)
            if m:
                versions[variant] = int(m.group(1))
    return versions


def inspect_agents_file(agents_path: Path) -> tuple[str, int | None]:
    if not agents_path.is_file():
        return ("none", None)
    head = agents_path.read_text(encoding="utf-8", errors="replace")[:512]
    m_ver = RE_VER.search(head)
    m_var = RE_VAR.search(head)
    ver = int(m_ver.group(1)) if m_ver else None
    var = m_var.group(1).lower() if m_var else "unknown"
    return (var, ver)


def check_memory_health(wf_dir: Path) -> list[str]:
    issues: list[str] = []
    llm = wf_dir / "LLM_MEMORY.md"
    if llm.is_file():
        raw = llm.read_bytes()
        if len(raw) >= 16384:
            issues.append(f"LLM_MEMORY={len(raw)}B(>=16KB)")
        text = raw.decode("utf-8", errors="replace")
        m = RE_LOG_SEC.search(text)
        if m:
            log_b = len(m.group(1).encode("utf-8"))
            if log_b >= 10240:
                issues.append(f"LOG={log_b}B(>=10KB)")
    else:
        issues.append("NO_LLM_MEMORY")

    cmap = wf_dir / "COMPONENT_MAP.md"
    if cmap.is_file():
        cb = cmap.stat().st_size
        if cb >= 16384:
            issues.append(f"COMPONENT_MAP={cb}B(>=16KB)")
    else:
        issues.append("NO_COMPONENT_MAP")

    arch = wf_dir / "ARCHIVE.md"
    if arch.is_file():
        ab = arch.stat().st_size
        if ab >= 16384:
            head = arch.read_text(encoding="utf-8", errors="replace")[:4096]
            if not RE_ARCHIVE_IDX.search(head):
                issues.append(f"ARCHIVE={ab}B(NO_INDEX)")
    return issues


def check_hooks(repo_root: Path) -> str:
    if not (repo_root / ".git").exists():
        return "LOCAL"
    pre = repo_root / "scripts" / "hooks" / "pre-commit"
    msg = repo_root / "scripts" / "hooks" / "commit-msg"
    hp = run_git(repo_root, "config", "--get", "core.hooksPath")
    if not pre.is_file() or not msg.is_file():
        return f"NO_HOOKS(hp={hp or '<empty>'})"
    if not hp:
        return "EMPTY_HOOKSPATH"
    if hp != "scripts/hooks":
        return f"CUSTOM({hp})"
    if not (os.access(pre, os.X_OK) and os.access(msg, os.X_OK)):
        return "NO_EXEC"
    return "OK"


def find_git_root(path: Path) -> Path | None:
    for p in (path, *path.parents):
        if (p / ".git").exists():
            return p
    return None


def find_workflow_dirs(root: Path) -> list[Path]:
    found: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        cur = Path(dirpath)
        if cur == root or ("AGENTS.md" in filenames and "LLM_MEMORY.md" in filenames):
            found.append(cur)
    return found


def scan_repo_or_dir(target: Path, latest: dict[str, int]) -> list[str]:
    wf_dirs = find_workflow_dirs(target)
    lines: list[str] = []

    for d in wf_dirs:
        git_root = find_git_root(d)
        expected_var = "online" if git_root is not None else "local"
        latest_ver = latest.get(expected_var)
        hooks_status = check_hooks(git_root) if git_root is not None else "LOCAL"
        root_has_workflow = (
            git_root is not None
            and (git_root / "AGENTS.md").is_file()
            and (git_root / "LLM_MEMORY.md").is_file()
        )
        hooks_bad = git_root is not None and (
            hooks_status in ("EMPTY_HOOKSPATH", "NO_EXEC")
            or hooks_status.startswith("NO_HOOKS")
        )
        if git_root is not None:
            rel_git = "." if d == git_root else d.relative_to(git_root).as_posix()
            label = git_root.name if rel_git == "." else f"{git_root.name}/{rel_git}"
        else:
            rel = "." if d == target else d.relative_to(target).as_posix()
            label = target.name if rel == "." else f"{target.name}/{rel}"
        agents = d / "AGENTS.md"
        llm = d / "LLM_MEMORY.md"
        var, ver = inspect_agents_file(agents)

        if not agents.is_file() or not llm.is_file():
            action = "SETUP"
        elif var in ("online", "local") and var != expected_var:
            action = "MISMATCH"
        elif latest_ver is not None and (ver is None or ver < latest_ver):
            action = "UPGRADE"
        else:
            action = "AUDIT"

        issues = check_memory_health(d) if action != "SETUP" else []
        if action == "MISMATCH":
            issues.insert(0, f"VARIANT_MISMATCH({var}!={expected_var})")
        report_hooks = git_root is not None and (
            d == git_root or d == target or not root_has_workflow
        )
        if report_hooks and action != "SETUP" and hooks_bad:
            issues.insert(0, f"HOOKS={hooks_status}")

        ver_str = f"{var} v{ver}" if ver is not None else "none"
        target_str = f"{expected_var} v{latest_ver}" if latest_ver else expected_var
        issue_str = ", ".join(issues) if issues else "clean"
        if git_root is None:
            hook_col = "LOCAL"
        elif d == git_root or (report_hooks and action != "SETUP" and hooks_bad):
            hook_col = hooks_status
        else:
            hook_col = "inherit"
        lines.append(
            f"  [{action:8s}] {label:42s} | cur={ver_str:11s} -> {target_str:10s} | hooks={hook_col:15s} | {issue_str}"
        )
    return lines


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except OSError:
                pass
    skill_dir = Path(__file__).resolve().parent.parent
    latest = read_latest_versions(skill_dir)
    target = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd().resolve()

    if not target.is_dir():
        print(f"ERROR: directory not found: {target}", file=sys.stderr)
        return 2

    print(
        f"=== Agent Workflow Scan ({target}) | Bundled latest: "
        f"online=v{latest.get('online', '?')}, local=v{latest.get('local', '?')} ==="
    )

    if (target / ".git").exists() or (target / "AGENTS.md").is_file():
        targets = [target]
    else:
        children = sorted(
            p
            for p in target.iterdir()
            if p.is_dir()
            and p.name not in SKIP_DIRS
            and ((p / ".git").exists() or (p / "AGENTS.md").is_file())
        )
        targets = children if children else [target]

    total = 0
    counts = {"SETUP": 0, "UPGRADE": 0, "AUDIT": 0, "MISMATCH": 0}
    for t in targets:
        rows = scan_repo_or_dir(t, latest)
        for row in rows:
            print(row)
            total += 1
            for k in counts:
                if f"[{k:8s}]" in row:
                    counts[k] += 1
                    break

    print(
        f"--- Summary: {total} workflow dir(s) | "
        f"SETUP={counts['SETUP']} | UPGRADE={counts['UPGRADE']} | "
        f"AUDIT={counts['AUDIT']} | MISMATCH={counts['MISMATCH']} ---"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
