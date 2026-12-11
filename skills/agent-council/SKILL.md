---
name: agent-council
description: >-
  Cross-model council skill: 2+ models (Claude/Gemini/Codex/Grok) blind-draft
  a topic in parallel, one model merges, then 1–2 reviewers (Claude/Gemini)
  take turns reviewing/editing until all raise no objection (max 3 rounds),
  all dispatched by a deterministic script. Trigger on user shorthand "[會審]" or "[MC]" (alias) or requests for a
  cross-model council / second opinion on architecture, hard bugs, or reviews.
  NOT for small fixes.
license: MIT
---

# Agent Council (`[會審]` / `[MC]`)

Script (`council.sh` in this skill's dir) dispatches, relays, counts, and judges stop conditions; main session NEVER dispatches or merges. Source of truth: `Model_Council/` in `Andy_AI_AGENT_WorkFlow` (this dir is a byte-identical sync via `scripts/sync_skills.sh`; edit there, never here).

## Hard Rules

- Models + effort chosen by user EVERY run (D9/D10). NEVER hardcode model names in code—tier→model mapping lives ONLY in repo `config/models.json` (SSOT, D49); NEVER preselect; a valid per-machine default (`~/.config/agent-council/defaults`, keys `C_MODEL`/`C_EFFORT`/`A_MODEL`) may be listed first as `(預設)` but still needs user confirmation.
- C side = `claude` CLI only; A side = `agy` with Gemini models only—NEVER call Claude through `agy` (D4).
- Roles (D13): drafters n ≥ 2 of a/c/o/g (O = `codex`, G = `grok`, read-only); reviewers m ≥ 1 of a/c ONLY; merger exactly 1 of a/c/o/g. Any failed draft is skipped and run continues (noted in `final.md`; 1 draft left → merge skipped). m = 1 or single-vendor review is flagged in `final.md` as non-cross-model.
- Main session is the ONLY writer of repo files and commits; council models run read-only (plan mode). Target repo's `AGENTS.md` stage rules and hooks apply unchanged.
- Read ONLY the `final.md` path printed by `run`; NEVER read intermediate `turns/` JSON (context bloat).
- **§2.1 review use**: allowed ONLY if the target dir's `AGENTS.md` §2.1 contains a `Council Review` clause—then follow that clause verbatim (it is the sole rule source; this skill NEVER restates its criteria). Without it, council output is a draft review only and NEVER replaces new-session review.

## Smoke Test

When the user asks to test this skill (e.g. "測試會審" / "簡易測試"), use the fixed topic **「1=1」, pure arithmetic only**. Brief (verbatim): `題目：命題「1=1」在純算術下是否成立。限制：只論純算術（一般等號＝相等關係）；禁止補充程式語言、浮點、形式系統等任何非算術情境；結論一句＋理由一句，不需讀任何檔案。驗收：結論明確（成立／不成立）附一句理由。` Roles/models still follow the user's code or menu choice (Flow step 3).

## Flow

1. **Pre-flight**: Follow target dir `AGENTS.md` §0 (read 3 files). Confirm topic is worth the calls (n drafts + 1 merge + m–3m reviews; e.g. 2抽2審 5–9, 4抽2審 7–11, 2抽1審 4–6) (architecture, hard bug, review).
2. **Brief**: Write `brief.md` in a temp dir (topic / constraints / acceptance criteria / relevant file paths; attach existing draft or `git diff <交接基準 commit>..HEAD -- <dir>` when reviewing). Attachments > 50 KB total → attach `git diff --stat` + relevant hunk summary + path list instead (models may read-only inspect).
3. **Models (D13/D14)**—three entry modes:
   - **Quick start** `[會審 [n抽m審] <codes>抽 <codes>審 <code>合]` (e.g. `[會審 4抽2審 abl cbl obl gbl抽 abm cbm審 cbm合]`): code = side `a|c|o|g` (REQUIRED) + optional tier `s|a|b` + optional effort `l|m|h|x`, `MC` may replace `會審` anywhere below. Codes space-separated, group order free. Alt. dot form (fixed order, no 抽/審/合 words, never mixed): `[會審 abl cbl obl gbl . abm cbm . cbm]` = 抽 . 審 . 合. Omitted tier → `a`; omitted effort → 抽 `m`; 審 a `h` / c `m`; 合 a `h` / c `m` / o `m` / g `h`. `n抽m審` is optional (omitted → counted from codes; if written, MUST equal code counts). Pass the bracket text verbatim: `sh <skill>/council.sh check --spec "<text>"` (zero quota). rc=0 → go to Confirm; rc=2 → format invalid, show the error and fall back to the chat menu (NEVER guess/repair).
   - **Solo review** (D15) `[MC <code>]` with exactly ONE code (e.g. `[MC aam]`): calls that side's CLI once (read-only), no merge/review; output reuses the degraded path (`final.md` flagged single-side). NEVER counts as council or §2.1 review—pending stays until user signs off (`我看過`). Same `check`/`run` commands; 1 call.
   - **Chat menu** (bare `[會審]`, D14 simplified): use the host's menu tool (e.g. AskUserQuestion; else numbered text). Call 1 (one call, 4 questions): 抽 sides (multi, ≥ 2, default a c) / 審 sides (multi, a|c, ≥ 1) / 合 side (single) / "which roles to customize" (multi: none-all defaults / 抽 / 審 / 合). Only for customized roles ask tier (s/a/b, show real model id from `council.sh list`) + effort (l/m/h/x) per picked side, 2 sides per call. Then Confirm (step 4). Also mention the terminal picker below once.
   - **Terminal picker** (D14): user runs `sh <skill>/council.sh pick` in a separate terminal tab (needs a real TTY; NOT via the agent's shell or `!`): ↑↓ row, Space toggle (合 = single), Tab switch tier/effort column, ←→ change value, Enter next, b back, q cancel; 3 screens 抽→審→合 + confirm. Output code is saved to `~/.config/agent-council/last_spec` and copied to clipboard; user pastes `<code> <topic>` back (quick start). If user says they just picked, read that file instead.
   X auto-downgrades per model (e.g. Grok/Carbon X→H). Retired: D12 code without `n抽m審`/合, `<S|A|B> <L|M|H|X>`, `[會審 ACOG]`, `盲抽=…`.
4. **Confirm**: Show topic, resolved drafter / reviewer / merger models + effort (from `check`), estimated calls; start ONLY after user confirms.
5. **Run**: `sh <skill>/council.sh run --spec "<text>" --brief <brief.md> --id <topic-id> [--add-dir <dir>]...` (if `brief.md` references paths outside CWD, pass `--add-dir <dir>` for each external repo/dir so `agy -p --mode plan` is not blocked by out-of-workspace `read_file` permission checks; long runs may use tmux—NEVER reuse `llm-server`/`comfyui`/`pure-llm-guard` session names; each `run` appends 1 JSONL metadata line to `~/.config/agent-council/runs.jsonl`, override/disable via `COUNCIL_RUNS_FILE`). Exit codes: 0 ok / 1 no valid default / 2 arg or preflight error (no model called) / 3 all drafts failed. Failed drafts are skipped (listed in `final.md`), not degraded; merge/review failure → `degraded`.
6. **Write back**: Summarize `final.md` (status, degraded side, unresolved blocking, suggestions, all role models + effort) into target `LLM_MEMORY.md` per its stage rules; `unresolved` → list blocking items for user ruling, NEVER re-run on your own; `degraded` → mark as single-side, not consensus. Delete the workdir (default `/tmp/council/<id>/`) and brief after write-back.
