#!/usr/bin/env python3
"""Deterministic workflow scanner for agent-workflow ([套WF]).

Inspects a single project/repo OR a parent workspace directory containing
multiple git repos, reporting Playbook version, recommended action
(SETUP / UPGRADE / AUDIT), hooksPath health, and memory size thresholds.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.dont_write_bytecode = True
_SCRIPTS_DIR = str(Path(__file__).resolve().parent)
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

import _workflow_lib as _wl  # noqa: E402

SKIP_DIRS = _wl.SKIP_DIRS
RE_VER = _wl.RE_VER
RE_VAR = _wl.RE_VAR
RE_LOG_SEC = _wl.RE_LOG_SEC
RE_ARCHIVE_IDX = _wl.RE_ARCHIVE_IDX


def run_git(repo: Path, *args: str) -> str:
    return _wl.run_git(repo, *args)[1]


def read_latest_versions(skill_dir: Path) -> dict[str, int]:
    versions: dict[str, int] = {}
    # v22 起版號唯一來源＝實體模板 templates/<variant>/AGENTS.md.tmpl
    for variant in ("online", "local"):
        p = skill_dir / "templates" / variant / "AGENTS.md.tmpl"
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


check_memory_health = _wl.check_memory_health
check_hooks = _wl.check_hooks
find_git_root = _wl.find_git_root


def find_workflow_dirs(root: Path) -> list[Path]:
    return _wl.find_workflow_dirs(root, include_root=True)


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

        # §6-3：列 `#職人候選`（L2 跨倉坑候選，[套WF] 稽核收件至 crafts/）
        crafts = 0
        for cand in [d / "COMPONENT_MAP.md", *sorted((d / "docs").glob("*.md"))]:
            if cand.is_file():
                crafts += cand.read_text(encoding="utf-8", errors="replace").count("#職人候選")
        if crafts:
            issues.append(f"CRAFT_CANDIDATES={crafts}")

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
    _wl.configure_utf8_stdio()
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

    targets = _wl.discover_targets(target)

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
