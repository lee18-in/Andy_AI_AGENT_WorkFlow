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
3. **Models**: Drafters: plain `[會審]` = AC (default, no `--drafters`); `[會審 ACOG]` / `[會審 ACO]` / `[會審 ACG]` → `--drafters <letters>` (A and C mandatory). Split tiers: `盲抽=<T><E> 審=<T><E>` (e.g. `盲抽=BL 審=AL`) → `--draft-tier <T> --draft-effort <E>` (all drafters) + `--tier <T> --effort <E>` (merge + A/C review); without `盲抽=`, drafters reuse `--tier/--effort`. Calls: AC 5–9, ACOG 7–11. Tier: user shorthand `[會審] <題目> <S|A|B> <L|M|H|X>` → `--tier <T> --effort <E>` (S=CF+AC(+OA+G7), A=CO+AN(+OS+G6), B=CS+AH(+OL+G5); X=xhigh, auto-downgrades per side to nearest available, e.g. Carbon X→H; script prints the resolved pair—show it for confirmation). Otherwise run `sh <skill>/council.sh list` (zero quota; also lists tiers) and `sh <skill>/council.sh defaults`. Present numbered options (`1A`/`1B`…; use the host's menu tool if available). Note selection principles: both sides same tier, scale together with difficulty, C not weaker than A, never Claude via `agy`. Skip steps the user already gave (`[會審] <題目> C=<model>/<effort> A=<agy id>`).
4. **Effort**: With `--tier`, one `--effort L|M|H|X` sets both sides. Manual mode: C side `low|medium|high|xhigh|max`; A side effort is the agy id suffix (pick family, then an existing suffix). NEVER pass `--effort` to A.
5. **Confirm**: Show topic, both models + effort, estimated 5–9 calls; start ONLY after user confirms.
6. **Run**: `sh <skill>/council.sh check --model-c <id> --effort-c <lv> --model-a <agy id>`, then `sh <skill>/council.sh run <same args> --brief <brief.md> --id <topic-id> [--add-dir <dir>]...` (if `brief.md` references paths outside CWD, pass `--add-dir <dir>` for each external repo/dir so `agy -p --mode plan` is not blocked by out-of-workspace `read_file` permission checks; long runs may use tmux—NEVER reuse `llm-server`/`comfyui`/`pure-llm-guard` session names; each `run` appends 1 JSONL metadata line to `~/.config/agent-council/runs.jsonl`, override/disable via `COUNCIL_RUNS_FILE`). Exit codes: 0 ok / 1 no valid default / 2 arg or preflight error (no model called) / 3 both drafts failed.
7. **Write back**: Summarize `final.md` (status, degraded side, unresolved blocking, suggestions, both models + effort) into target `LLM_MEMORY.md` per its stage rules; `unresolved` → list blocking items for user ruling, NEVER re-run on your own; `degraded` → mark as single-side, not consensus. Delete the workdir (default `/tmp/council/<id>/`) and brief after write-back.
