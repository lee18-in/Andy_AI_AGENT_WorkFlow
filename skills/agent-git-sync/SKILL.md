---
name: agent-git-sync
description: >-
  Bidirectional Git sync skill with AGENTS.md §2 semantic conflict resolution
  and verified auto-push (Policy 1B). Trigger on user shorthands "[全同步]",
  "推", "[推]", "我看過 推", or requests to sync local and remote branches,
  resolve merge conflicts semantically, and push across single or multiple repos.
---

# Agent Git Sync (`[全同步]` / `推`)

Synchronizes local and remote Git repositories safely while strictly obeying `AGENTS.md` §2 (Sync Conflicts) and §2.1 (Review Loop).

## Quick Triggers

- `[全同步]` — Full bidirectional sync (fetch, compare, semantic merge if diverged, verify, push)
- `推` / `[推]` — Treated as `[全同步]` on the active repo(s)
- `我看過 推` / `簽結 推` — Execute Step 0 (User Sign-Off) first, then run Steps 1–4

## Step 0: Handle Pending User Sign-Off (Only When User Signals Sign-Off)

If the user's message includes review sign-off intent (e.g., `我看過 推`, `我看過結案 推`):
1. Read the target dir's `AGENTS.md`, `LLM_MEMORY.md`, and `COMPONENT_MAP.md`.
2. Record `使用者已審閱結案` with local timestamp (`YYYY-MM-DD HH:MM`), remove resolved items from `阻塞點`, and overwrite `交接基準 commit` with `git log -1 --format='%h %s'`.
3. Verify memory sizes (`<10 KB` log, `<16 KB` total, `<=1200 B` entry) and commit the pure `LLM_MEMORY.md` update (exempt from new review per §2.1).

## Step 1: Scope & Pre-Flight Check

Support either the current repo (default) or every git repo under a specified parent directory:
1. Check `git config --get core.hooksPath` (self-check per `AGENTS.md` §0).
2. Check `git status --short`:
   - If the working tree has unexpected uncommitted changes, **STOP** and report them (never discard, reset, or silently stash user edits).
   - If the user explicitly asked to commit current work + sync, commit strictly per `AGENTS.md` §3 + `LLM_MEMORY.md` first.
3. Resolve the current branch's upstream remote and branch (`git rev-parse --abbrev-ref @{u}`, e.g. `<remote>/<remote-branch>`).

## Step 2: Fetch & Compare

```sh
git fetch --prune "<remote>"
git rev-list --left-right --count HEAD...@{u}
```

- `0 0` (Up to date): Report already in sync; done.
- `A 0` (Ahead only): Proceed directly to Step 4 (Push, only if push is authorized).
- `0 B` (Behind only): Run `git merge --ff-only @{u}` and report synced.
- `A B` (Diverged): Proceed to Step 3.

## Step 3: Semantic Merge (`AGENTS.md` §2 Rules)

Prefer `git merge @{u}` (preserves `交接基準 commit`; avoids rebase hash invalidation):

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
4. **Verification Gate (Mandatory before push)**:
   - Run the project's build/test commands declared in `COMPONENT_MAP.md` §0 (if any).
   - Check memory size thresholds (`<10 KB` log, `<16 KB` total).
   - If **any** test fails or a hook rejects the commit → **HALT and report**; NEVER push failing code.
   - Complete merge commit (`Merge ...` passes `commit-msg` whitelist; include governing `LLM_MEMORY.md` when required by `pre-commit`).

## Step 4: Push & Verify (Policy 1B)

- **Push Authorization Guard**: Execute Step 4 **ONLY** when the user's trigger/instruction authorizes pushing (`[全同步]`, `推`, `[推]`, `我看過 推`, etc.). If the user requested pull/fetch/merge only (e.g. "先不要推"), **STOP** after Step 3 and report.
- When authorized and Steps 1–3 complete cleanly with zero red-line stops and all checks/tests passing:
  1. Run `git push "<remote>" "HEAD:<remote-branch>"` (**NEVER** `--force` or `--force-with-lease`).
  2. Confirm `git status -sb` shows clean sync (`<branch>...<remote>/<remote-branch>`).
  3. Report concise per-repo summary: commit range pushed, any semantic merges performed, verification results, and clean status.
