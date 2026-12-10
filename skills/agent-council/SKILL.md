---
name: agent-council
description: >-
  Cross-model council skill: Claude (claude -p) and Gemini (agy -p) mid-tier
  models blind-draft a topic in parallel, Claude merges, then they alternate
  review/edit until both raise no objection (max 3 rounds), all dispatched by a
  deterministic script. Trigger on user shorthand "[會審]" or requests for a
  cross-model council / second opinion on architecture, hard bugs, or reviews.
  NOT for small fixes.
license: MIT
---

# Agent Council (`[會審]`)

Script (`council.sh` in this skill's dir) dispatches, relays, counts, and judges stop conditions; main session NEVER dispatches or merges. Source of truth: `Model_Council/` in `Andy_AI_AGENT_WorkFlow` (this dir is a byte-identical sync via `scripts/sync_skills.sh`; edit there, never here).

## Hard Rules

- Models + effort chosen by user EVERY run (D9/D10). NEVER hardcode model names in code—tier→model mapping lives ONLY in repo `config/models.json` (SSOT, D49); NEVER preselect; a valid per-machine default (`~/.config/agent-council/defaults`, keys `C_MODEL`/`C_EFFORT`/`A_MODEL`) may be listed first as `(預設)` but still needs user confirmation.
- C side = `claude` CLI only; A side = `agy` with Gemini models only—NEVER call Claude through `agy` (D4).
- Optional extra blind drafters (D11): O = `codex`, G = `grok`—draft ONLY (read-only), never merge/review; failed O/G draft is skipped and noted in `final.md`. Merge stays C; review stays A/C.
- Main session is the ONLY writer of repo files and commits; council models run read-only (plan mode). Target repo's `AGENTS.md` stage rules and hooks apply unchanged.
- Read ONLY the `final.md` path printed by `run`; NEVER read intermediate `turns/` JSON (context bloat).
- **§2.1 review use**: allowed ONLY if the target dir's `AGENTS.md` §2.1 contains a `Council Review` clause—then follow that clause verbatim (it is the sole rule source; this skill NEVER restates its criteria). Without it, council output is a draft review only and NEVER replaces new-session review.

## Flow

1. **Pre-flight**: Follow target dir `AGENTS.md` §0 (read 3 files). Confirm topic is worth 5–9 model calls (ACOG 7–11) (architecture, hard bug, review).
2. **Brief**: Write `brief.md` in a temp dir (topic / constraints / acceptance criteria / relevant file paths; attach existing draft or `git diff <交接基準 commit>..HEAD -- <dir>` when reviewing). Attachments > 50 KB total → attach `git diff --stat` + relevant hunk summary + path list instead (models may read-only inspect).
3. **Models (D12 unified code, the ONLY shorthand)**: `[會審 <抽組>抽 <審組>審]`, each code = side `a|c|o|g` + tier `s|a|b` + effort `l|m|h|x` (e.g. `[會審 abl cbl obl gbl抽 aam cam審]`). 抽 group MUST contain a and c (o/g optional); 審 group exactly a and c (c also merges). Pass the bracket text verbatim: `sh <skill>/council.sh check --spec "<text>"` (zero quota). rc=0 → show resolved models for confirmation, then `run --spec "<text>"`; rc=2 → format invalid, ask user (NEVER guess/repair). Bare `[會審]` without code → ask user for a code via numbered options (D9; `sh <skill>/council.sh list` shows tiers S/A/B per side, zero quota). Old shorthands (`<S|A|B> <L|M|H|X>`, `[會審 ACOG]`, `盲抽=…`) are retired. Calls: AC 5–9, ACOG 7–11. X auto-downgrades per side (e.g. Grok/Carbon X→H).
4. **Confirm**: Show topic, resolved review + drafter models/effort (from `check`), estimated calls; start ONLY after user confirms.
5. **Run**: `sh <skill>/council.sh run --spec "<text>" --brief <brief.md> --id <topic-id> [--add-dir <dir>]...` (if `brief.md` references paths outside CWD, pass `--add-dir <dir>` for each external repo/dir so `agy -p --mode plan` is not blocked by out-of-workspace `read_file` permission checks; long runs may use tmux—NEVER reuse `llm-server`/`comfyui`/`pure-llm-guard` session names; each `run` appends 1 JSONL metadata line to `~/.config/agent-council/runs.jsonl`, override/disable via `COUNCIL_RUNS_FILE`). Exit codes: 0 ok / 1 no valid default / 2 arg or preflight error (no model called) / 3 both A and C drafts failed. Failed O/G drafts are skipped (listed in `final.md`), not degraded.
6. **Write back**: Summarize `final.md` (status, degraded side, unresolved blocking, suggestions, both models + effort) into target `LLM_MEMORY.md` per its stage rules; `unresolved` → list blocking items for user ruling, NEVER re-run on your own; `degraded` → mark as single-side, not consensus. Delete the workdir (default `/tmp/council/<id>/`) and brief after write-back.
