---
name: agent-workflow
description: >-
  Smart single-entry workflow manager for multi-agent handover projects
  (AGENTS.md + LLM_MEMORY.md + COMPONENT_MAP.md). Auto-detects whether target
  dir(s) need setup (Online/LOCAL Branch A/B), upgrade (Branch C), or audit
  (hooksPath, memory size thresholds, ARCHIVE index). Trigger on user shorthands
  like "[套WF]", "[套用WF]", "[WF]", "[工作流]", or requests to onboard,
  upgrade, or audit the AI agent workflow on a single repo or workspace folder.
---

# Agent Workflow Manager (`[套WF]`)

Single smart entry point covering **onboarding (setup)**, **version upgrades**, and **health audits** for single projects or multi-repo parent directories.

## Quick Triggers

- `[套WF]` / `[套用WF]` / `[WF]` / `[工作流]` (optional target path; defaults to current workspace root)
- Any user request to onboard, upgrade, sync constitution versions across repos, or audit hooks / memory sizes.

## Step 1: Always Scan First (Deterministic Inventory)

Run the bundled scanner on the target directory before reading full playbooks or editing files (**all relative paths below—`./scripts/...` and `./references/...`—resolve relative to this skill's directory containing `SKILL.md`, NOT the target project's CWD**; on Windows use `python` if `python3` is unavailable, and run `.sh` scripts via Git Bash):

```sh
python3 <SKILL_DIR>/scripts/workflow_scan.py "<TARGET_DIR>"
```

The scanner reports for each target (auto-expanding a parent folder containing multiple git repos and/or LOCAL workflow dirs, plus nested sub-workflows):
- **Mode**: `ONLINE` (git repo) vs `LOCAL` (no git)
- **Action needed**: `SETUP` (missing `AGENTS.md`/`LLM_MEMORY.md`), `UPGRADE` (installed version < bundled latest), `AUDIT` (already at latest), or `MISMATCH` (`Playbook-Variant` conflicts with Git/LOCAL mode—**STOP and ask user; NEVER cross-variant upgrade**)
- **Hooks**: `core.hooksPath` & `scripts/hooks/{pre-commit,commit-msg}` executable status
- **Memory health**: `LLM_MEMORY.md` total (`<16 KB`) & log section (`<10 KB`), `COMPONENT_MAP.md` (`<16 KB`), `ARCHIVE.md` (`>16 KB` must have `## 0. 索引總表`)

## Step 2: Execute by Auto-Detected Action

Use progressive disclosure: read **only** the playbook matching the target's variant (`<SKILL_DIR>/references/playbook-online.md` for Git repos; `<SKILL_DIR>/references/playbook-local.md` for non-Git directories).

### Case A: `SETUP` (Not Yet Onboarded)
1. Determine Branch A (empty/new project) vs Branch B (existing project defensive onboarding) per the matching playbook.
2. Create `AGENTS.md`, tool entry adapters (`CLAUDE.md`, `GEMINI.md` containing `@./AGENTS.md`), `LLM_MEMORY.md`, `COMPONENT_MAP.md` (starting with `〈六十秒進入狀況〉`), and for Online repos: `.gitattributes` (LF for `scripts/hooks/*`) + `scripts/hooks/{pre-commit,commit-msg}` + `git config core.hooksPath scripts/hooks` + `chmod +x scripts/hooks/*`.
3. Never overwrite existing project code or fabricate unverified facts in `COMPONENT_MAP.md`.

### Case B: `UPGRADE` (Outdated Playbook Version)
1. **For Online/Git targets (preferred — deterministic & low-model-safe)**: Run the bundled upgrader in preview mode first, then apply:
   ```sh
   python3 <SKILL_DIR>/scripts/workflow_upgrade.py "<TARGET_DIR>" --dry-run
   python3 <SKILL_DIR>/scripts/workflow_upgrade.py "<TARGET_DIR>" --apply --tool "<YOUR_TOOL_NAME>"
   ```
   - The script automatically enforces byte-identical `AGENTS.md` overwrite, pre-overwrite hash logging, strict `LLM_MEMORY.md` preservation, Pending-Review Push-Down (`〈待審下壓保護〉`), baseline preservation, and memory threshold gates (`<10 KB` log, `<16 KB` `LLM_MEMORY.md`/`COMPONENT_MAP.md`, `ARCHIVE.md >16 KB` index, `<=1200 B` entry).
   - **Any `[HOLD:*]` output** (e.g., `HOLD:BLOAT`, `HOLD:CUSTOM`, `HOLD:DIRTY_AGENTS`, `HOLD:LOCAL`, `HOLD:MISMATCH`) is intentionally skipped untouched: handle semantic trimming/routing, custom rule migration, or LOCAL pre-upgrade snapshots per Branch C of the matching playbook before re-running `--apply`.
   - Stage **only** the exact file paths printed by the script (NEVER `git add -A`) before committing.
2. **For LOCAL targets or manual Branch C fallback**: Read `<SKILL_DIR>/references/playbook-local.md` (or `playbook-online.md`) Branch C strictly:
   - **NEVER overwrite `LLM_MEMORY.md` status/logs**—preserve all existing status, pending reviews, and history.
   - Check if target `AGENTS.md` had custom rules outside the standard template; record pre-overwrite reference (Online: `git log -1 --format='%h' -- AGENTS.md`; LOCAL: create pre-upgrade snapshot under `_handover/snapshots/` first), then overwrite `AGENTS.md` byte-identically from Template 1.
   - Apply Pending-Review Push-Down (`〈待審下壓保護〉`), keeping original `交接基準 commit` if unresolved reviews exist, and verify memory size thresholds.
3. For multi-repo batch upgrades: report per-repo status table (repo, old→new version, hooks, memory sizes, commit hash, and any `[HOLD:*]` items).

### Case C: `AUDIT` (Already Latest Version)
1. For Online/Git targets (skip for pure LOCAL directories), run `sh <SKILL_DIR>/scripts/check_hooks.sh "<TARGET_OR_BASE_DIR>"` (works on a single Git repo, nested subdir, or multi-repo parent dir; read-only first; use `--fix` ONLY if empty `core.hooksPath` with valid `scripts/hooks/` exists—NEVER overwrite custom non-empty values).
2. Report any threshold breaches:
   - `LLM_MEMORY.md` log `>10 KB` or total `>16 KB`
   - `COMPONENT_MAP.md` `>16 KB`
   - `ARCHIVE.md` `>16 KB` missing top `## 0. 索引總表`
3. Fix breaches only if user asks or within current stage authority; otherwise report actionable findings clearly.

## Hard Safety Rails

- **NEVER `git push`** unless the user explicitly asks in the same instruction (e.g., `[套WF] 推`).
- **NEVER overwrite non-empty custom `core.hooksPath`** (e.g., `agent-hooks`).
- **Respect nested boundaries**: each `AGENTS.md` + `LLM_MEMORY.md` pair hands over independently; never write a subdir's log into its parent's `LLM_MEMORY.md`.
- **No self-review**: after committing non-exempt changes (`AGENTS.md`, hooks, `COMPONENT_MAP.md`), mark `本次改動需要審閱` per `AGENTS.md` §2.1 and halt for new-session review or user sign-off.
