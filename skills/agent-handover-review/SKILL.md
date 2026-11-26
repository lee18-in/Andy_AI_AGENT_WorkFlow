---
name: agent-handover-review
description: >-
  Independent §2.1 Review Loop auditor for multi-agent handover repositories.
  Trigger on user shorthands "[審]", "[審]上幾手", or requests to review
  prior agent commits against AGENTS.md rules, git diff, and verification
  evidence in a fresh session.
---

# Agent Handover Review (`[審]`)

Performs an independent, strict `AGENTS.md` §2.1 audit of prior agent commits (single or batched) before new work resumes.

## Quick Triggers

- `[審]` / `[審]上幾手` / `[審] 推` (if user adds `推` and verdict is PASS, invoke `agent-git-sync` after committing the PASS record)

## Step 0: Enforce No Self-Review (§2.1 Hard Rule)

- If **this exact uncleared session** created the pending `需要審閱` commit(s): **HALT immediately**. Tell the user to open a new session or run `/clear` (not `/compact`) for independent review.
- **NEVER** delegate self-review to a subagent.

## Step 1: Mandatory Context & Environment Check (§0)

1. Read target dir's `AGENTS.md`, `LLM_MEMORY.md`, and `COMPONENT_MAP.md` (resolved by target dir path, never `./`).
2. Run `git config --get core.hooksPath` and `git status --short`.
   - If uncommitted dirty files exist in target dir, handle per §2 (`[takeover] WIP`) before reviewing.
3. Gather all unresolved `需要審閱` items from BOTH the top handover log entry AND Section A `阻塞點`.
   - If unresolved items `>= 2`, list the backlog upfront per §2.1 and batch-review them in this pass.
   - If zero unresolved items exist, report "無待審阻塞" and stop.

## Step 2: Inspect Changes BEFORE Overwriting Baseline

- **Online (Git)**: Run `git diff <交接基準 commit>..HEAD -- <this dir>` and `git log --stat <交接基準 commit>..HEAD -- <this dir>`.
  - If the baseline hash was invalidated by rebase/amend, inspect `git log --oneline -10` to determine the review range and note it in `地雷警告`.
- **LOCAL (No Git)**: Compare current files against the latest snapshot under `_handover/snapshots/` per `_handover/HOWTO.md` (list added/deleted/modified files first).

## Step 3: Verification Checklist

Audit every changed file against:
1. **Architecture & Authority (§1 / §4)**: Changes match stage permissions (`[plan]`/`[build]`/`[maintain]`), respect finalized decisions in `COMPONENT_MAP.md`, do not touch forbidden files (e.g., `AGENTS.md` without explicit instruction, parent dir memories), and do not break existing logic.
2. **Evidence & Verification (§0 / §2.1)**: Prior log contains concrete, truthful `驗證方式:` records (no fabricated numbers or unverified claims). Re-run quick deterministic checks (e.g., byte checks, test suite, size limits) when needed to confirm claims.
3. **Memory Hygiene (§0)**:
   - `LLM_MEMORY.md` log `<10 KB`, full file `<16 KB`, entries `<=1200 B`.
   - Any log compression (`F→G` / `ARCHIVE.md`) preserved non-decaying facts in `COMPONENT_MAP.md` with zero loss.
   - `ARCHIVE.md >16 KB` has `## 0. 索引總表` without hardcoded line numbers.

## Step 4: Record Verdict

### If PASS
1. Prepend a new handover log entry in `LLM_MEMORY.md` summarizing reviewed commit range, key checks verified, and **通過** conclusion.
2. Remove resolved items from Section A `阻塞點` and update `已解除` (if used).
3. Overwrite `交接基準 commit` with current `git log -1 --format='%h %s'` (HEAD **before** committing this review entry).
4. Commit **only** `LLM_MEMORY.md` (exempt from new review per §2.1) using the current stage tag.
5. Do **NOT** `git push` unless explicitly instructed by the user.

### If FAIL
1. **NEVER self-fix prior edits!**
2. List exact defects with file paths, commit hashes, and rule citations.
3. Keep `交接基準 commit` untouched; log findings in `LLM_MEMORY.md` (applying `〈待審下壓保護〉`), halt, and present numbered ruling options per §5.
