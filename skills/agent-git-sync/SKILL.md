---
name: agent-git-sync
description: >-
  Bidirectional Git sync skill with AGENTS.md §2 semantic conflict resolution
  and verified auto-push (Policy 1B). Trigger on user shorthands "[全同步]",
  "推", "[推]", "我看過 推", or requests to sync local and remote branches,
  resolve merge conflicts semantically, and push across single or multiple repos.
license: MIT
---

# Agent Git Sync (`[全同步]` / `推`)

Synchronizes repositories under `AGENTS.md` §2 and §2.1, with the user-approved D42 exception below. Push is synchronization, never review sign-off.

## Quick Triggers

- `[全同步]` — Full bidirectional sync (fetch, compare, semantic merge if diverged, verify, push)
- `推` / `[推]` — Treated as `[全同步]` on the active repo(s)
- `我看過 推` / `簽結 推` — Pre-flight first, then sign off the explicitly reviewed changes and sync.

## Pre-Flight (Always Before Step 0, Any Write, Commit, or Merge)

1. Resolve target repo(s) and governing workflow dirs. Read each dir's `AGENTS.md`, `LLM_MEMORY.md`, and `COMPONENT_MAP.md`; check hooks per §0 without overwriting custom values.
2. Check `git status --short` AND the index. Save existing changes per §2 in a separate `[takeover]` commit, staging only files within the authorized dir plus its memory log; preserve pending reviews before prepending. Never include outside-scope changes. If their staged content prevents an isolated commit, STOP and report.
3. Recheck tree/index. A sign-off memory commit must contain ONLY its intended `LLM_MEMORY.md`; never sweep existing staged changes into it. Sign-off covers only changes the user actually reviewed, never newly saved WIP or later merge resolutions.
4. Resolve upstream (`git rev-parse --abbrev-ref @{u}`); missing upstream needs user direction, never guess a remote branch.

## Step 0: Handle Pending User Sign-Off (Only When User Signals Sign-Off)

If the user's message includes review sign-off intent (e.g., `我看過 推`, `我看過結案 推`):
1. Use the pre-flight inventory to identify precisely which pending items the user signed off.
2. Record `使用者已審閱結案` with local timestamp (`YYYY-MM-DD HH:MM`) and remove only those items. Keep the original baseline if ANY pending item remains; otherwise overwrite it with `git log -1 --format='%h %s'` before new work.
3. Verify memory sizes (`<10 KB` log, `<16 KB` total, `<=1200 B` entry) and commit the pure `LLM_MEMORY.md` update (exempt from new review per §2.1).

## Step 1: Pending Review Gate

For inherited pending work, follow §2.1 before editing or merging: independent review or explicit user sign-off/exemption. Never self-review in the same uncleared context. D42 allows preserving pending reviews during an authorized post-merge push; it does not silently sign off inherited work or permit unrelated code edits. Keep unresolved items and their original baseline visible.

## Step 2: Fetch & Compare

```sh
git fetch --prune "<remote>"
git rev-list --left-right --count HEAD...@{u}
```

- `0 0` (Up to date): Report already in sync; done.
- `A 0` (Ahead only): Proceed to the common Verification Gate, then Step 4 only if authorized.
- `0 B` (Behind only): Run `git merge --ff-only @{u}` and report synced.
- `A B` (Diverged): Proceed to Step 3.

## Step 3: Semantic Merge (`AGENTS.md` §2 Rules)

Use `git merge --no-commit @{u}` for the diverged path (preserves the baseline and allows memory updates/tests before the merge commit; no rebase):

1. **Hard-Stop Red Lines (NEVER auto-resolve; HALT and ask user per §5)**:
   - Conflict in **`AGENTS.md`**
   - Conflict in **`目前階段`** inside `LLM_MEMORY.md`
   - **Business logic either-or（業務二選一）** where both sides made mutually exclusive product/design choices
2. **Memory File Conflicts**:
   - `LLM_MEMORY.md`: Keep **both** handover logs sorted descending by timestamp; apply `〈待審下壓保護〉` to `阻塞點`; keep takeover `交接基準 commit`.
   - `COMPONENT_MAP.md`: Keep and deduplicate valid verified entries from both sides.
3. **Code / Doc Conflicts**:
   - **NEVER** blindly run `git checkout --ours` or `--theirs` on dual-modified files.
   - Inspect base/local/remote via Git index (`git show :1:<path>`, `:2:<path>`, `:3:<path>`). If temporary files are needed, use system temp dir (`/tmp/`, `$TEMP`) only and delete immediately after merge.
   - If `>3` files or a single file has `>3` interleaved conflict hunks, read full surrounding context on both sides before semantic merge, and log merge method + verification in `LLM_MEMORY.md`.
   - Whenever conflict resolution modifies files outside `LLM_MEMORY.md`/`README.md`/`ARCHIVE.md`, update the governing dir's `LLM_MEMORY.md` (with `〈待審下壓保護〉`, `驗證方式:`, and `本次改動需要審閱` per `AGENTS.md` §2.1).
4. Run required tests on the resolved merge tree; record results and complete the merge commit (`Merge ...` is whitelisted). Include each governing memory required by hooks. Failed tests or rejected hooks: STOP, never bypass or push.

## Common Verification Gate (Every Push, Including Ahead-Only)

- Use build/test commands from `COMPONENT_MAP.md` §0. Existing passing results in `LLM_MEMORY.md` may be reused ONLY when traceable to the current HEAD's tested content and environment; an old baseline hash or generic "tests passed" is insufficient. Test-before-commit records may be reused if no tested files changed afterward. Otherwise run the required checks.
- Check memory thresholds (`<10 KB` log, `<16 KB` total), clean tree/index, and that HEAD is still the verified revision. New changes invalidate reused evidence.
- Any failure or unresolved red-line conflict: STOP and report. When no build/test command exists, state that explicitly rather than inventing a pass.
- **D42 post-merge exception**: after an authorized semantic merge passes verification and is committed, explicit `推`/`[全同步]` authorizes pushing with pending review intact. Preserve `本次改動需要審閱`, the original baseline and pending items; never self-review or treat push as sign-off. Push, prominently report pending review, and STOP. Without push authorization, stop after commit under §2.1.

## Step 4: Push & Verify (Policy 1B)

- **Push Authorization Guard**: Execute Step 4 **ONLY** when the user's trigger/instruction authorizes pushing (`[全同步]`, `推`, `[推]`, `我看過 推`, etc.). If the user requested pull/fetch/merge only (e.g. "先不要推"), **STOP** after Step 3 and report.
- When authorized and the common Verification Gate passes with zero red-line stops:
  1. Run `git push "<remote>" "HEAD:<remote-branch>"` (**NEVER** `--force` or `--force-with-lease`).
  2. Confirm `git status -sb` shows clean sync (`<branch>...<remote>/<remote-branch>`).
  3. Report concise per-repo summary: commit range pushed, any semantic merges performed, verification results, and clean status.
  4. If review remains, state it plainly and stop; do not continue implementation after the push.
