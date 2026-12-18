---
name: agent-workflow
description: >-
  Smart single-entry workflow manager for multi-agent handover projects
  (AGENTS.md + LLM_MEMORY.md + COMPONENT_MAP.md). Auto-detects whether target
  dir(s) need setup (Online/LOCAL Branch A/B), upgrade (Branch C), or audit
  (hooksPath, memory size thresholds, ARCHIVE index). Trigger on user shorthands
  like "[套WF]", "[套用WF]", "[WF]", "[工作流]", or requests to onboard,
  upgrade, or audit the AI agent workflow on a single repo or workspace folder.
license: MIT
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
Templates are real files (v22+): `<SKILL_DIR>/templates/{online,local}/*.md.tmpl` + `<SKILL_DIR>/templates/online/hooks/*`. **Copy them with commands (`cp`／`shutil.copyfile`)—NEVER retype or regex-extract template text** (Script-First, zero drift).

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
   - The script automatically enforces byte-identical `AGENTS.md` overwrite and upgrades outdated standard Playbook `pre-commit` hooks (preserving custom hooks). Under **v19 / D45**, when a target already has the v19 `pre-commit` hook and only `AGENTS.md` / missing `@./AGENTS.md` adapters change, **`LLM_MEMORY.md` is left completely untouched** (no upgrade log bloat, no fake push-down, no per-repo review; `git log -- AGENTS.md` tracks history). When hooks/`.gitattributes` are installed or updated, strict `LLM_MEMORY.md` preservation, Pending-Review Push-Down, baseline preservation, and memory threshold gates still apply.
   - **User-approved D42 exception**: automated Online upgrades may overwrite committed old templates without custom-rule summaries, and may proceed with pending review for workflow scaffolding only. Preserve the original baseline and complete pending entry (including multiline blockers), prominently warn, and leave review open. This is a narrow exception to ordinary §0/§2.1 work order and Branch C summaries; manual Branch B/C still follows the playbook. Abnormal size and unmigrated legacy §5 require manual handling; the legacy force flag cannot bypass these guards.
   - The script retains the target's declared stage, resolves each workflow's nearest Git repo, and fills missing adapters and repo-root hooks/attributes. Existing adapters/hooks and non-empty hooksPath are preserved. Default `.git/hooks` with non-sample files prevents automatic hooksPath activation. Missing `COMPONENT_MAP.md` is reported, not fabricated. Child-only runs never write parent assets: handle reported root omissions separately within authorized scope. `UPGRADED` is not a claim of full health; inspect warnings and audit afterward.
   - **Any `[HOLD:*]` output** requires attention before retrying. Preflight holds leave files untouched; `HOLD:WRITE_ERR` may mean partial filesystem writes and must be inspected. Handle memory routing, legacy context migration, or LOCAL snapshots as appropriate.
   - Stage **only** the exact file paths printed by the script (NEVER `git add -A`) before committing.
   - **v21→v22 layered-memory migration (NOT pure constitution sync)**: requires target stage `plan` (else `HOLD:NEED_PLAN`—ask user to switch). Flow:
     1. `--apply` → `MIGRATING`: script saves a migration record in the Git dir, builds L1 (`〈專案根本法〉` inside LOCKED) / L2 (`〈專案環境〉`) skeleton, moves ① mid/long-term goals from `LLM_MEMORY.md` to L1, marks ③ `層級:` (L4 only if `ARCHIVE.md` exists). Re-run is idempotent.
     2. Agent semantically does ② (route each `COMPONENT_MAP.md` item to L1/L2) and ④ (tag cross-repo pitfalls `#職人候選`), then records each: `--apply --confirm-item 2|4 --confirm-result 完成|不適用 --confirm-basis "<range→anchors>" [--l2-files docs/x.md]` (omit `--apply` to preview only). `<TARGET_DIR>` MUST be a single workflow dir (containing `AGENTS.md` + `LLM_MEMORY.md`); a multi-repo workspace target exits rc=2, and nested child workflows are NOT recursed—confirm each separately. Also log results + evidence anchors in the handover entry `驗證方式`. Editing files after confirming makes it stale—re-confirm.
     3. `--apply --finalize`: verifies ②④ confirmed & unchanged, ① destination exactly once & source removed, ③ layers/skeleton; only then atomically overwrites `AGENTS.md` and removes the record. Any HOLD keeps the old version.
     4. Commit as `[plan]` (LOCKED edits need `[plan]`); `COMPONENT_MAP.md` change → §2.1 review.
2. **For LOCAL targets or manual Branch C fallback**: Read `<SKILL_DIR>/references/playbook-local.md` (or `playbook-online.md`) Branch C strictly; for C-Step 1/2 version diffs, also read the matching `playbook-*-changelog.md` (version history is split out of the bundled playbook):
   - **NEVER overwrite `LLM_MEMORY.md` status/logs**—preserve all existing status, pending reviews, and history.
   - Check if target `AGENTS.md` had custom rules outside the standard template; record pre-overwrite reference (Online: `git log -1 --format='%h' -- AGENTS.md`; LOCAL: create pre-upgrade snapshot under `_handover/snapshots/` first), then copy `templates/<variant>/AGENTS.md.tmpl` over `AGENTS.md` (byte-identical). LOCAL v14→v15 follows playbook C-Step 3 migration ①～④ (stage `plan`, snapshot-based) before overwriting.
   - Apply Pending-Review Push-Down (`〈待審下壓保護〉`), keeping original `交接基準 commit` if unresolved reviews exist, and verify memory size thresholds.
3. For multi-repo batch upgrades: report per-repo status table (repo, old→new version, hooks, memory sizes, commit hash, and any `[HOLD:*]` items).

### Case C: `AUDIT` (Already Latest Version)
1. For Online/Git targets (skip for pure LOCAL directories), run `sh <SKILL_DIR>/scripts/check_hooks.sh "<TARGET_OR_BASE_DIR>"` (works on a single Git repo, nested subdir, or multi-repo parent dir; read-only first; use `--fix` ONLY if empty `core.hooksPath` with valid `scripts/hooks/` exists—NEVER overwrite custom non-empty values).
2. Run `python3 <SKILL_DIR>/scripts/workflow_check.py "<TARGET_DIR>"` (add `--strict` to fail on warnings; NEVER touches `scripts/hooks/*`) to verify log format/4 fields, ~1200 B soft limit, memory/log/COMPONENT_MAP/ARCHIVE thresholds, and top index.
3. For missing Online scaffolding, preview then run the upgrader even at the latest version; it repairs missing assets without changing the version. Fix breaches only if user asks or within current stage authority; otherwise report actionable findings clearly. Before any empty-hooksPath fix, inspect effective default hooks with `git rev-parse --git-path hooks`; preserve existing non-sample hooks and report the conflict.

### Handover Helper (`handover.py`)
- Pre-work baseline overwrite (only when 0 pending reviews, §2 D25): `python3 <SKILL_DIR>/scripts/handover.py start "<DIR>" [--write]` (dry-run by default; hard-holds on dirty scope or pending review).
- Post-work log skeleton/prepend (NEVER modifies baseline): `python3 <SKILL_DIR>/scripts/handover.py log "<DIR>" --tool "<TOOL>" [--review] [--push-down|--resolved] [--write]`.

## Hard Safety Rails

- **NEVER `git push`** unless the user explicitly asks in the same instruction (e.g., `[套WF] 推`).
- **NEVER overwrite non-empty custom `core.hooksPath`** (e.g., `agent-hooks`).
- **Respect nested boundaries**: each `AGENTS.md` + `LLM_MEMORY.md` pair hands over independently; never write a subdir's log into its parent's `LLM_MEMORY.md`.
- **No self-review**: after committing non-exempt changes (`AGENTS.md`, hooks, `COMPONENT_MAP.md`), mark `本次改動需要審閱` per `AGENTS.md` §2.1 and halt for new-session review or user sign-off.
