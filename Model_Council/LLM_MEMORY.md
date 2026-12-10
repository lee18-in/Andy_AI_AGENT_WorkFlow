# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態(每次交接必更新)

- 目前階段: build
- 最後更新: 2026-12-10 15:57 / 當時階段: build
- 交接基準 commit: 77d8056 [build] 記錄主倉 D50 重審會審通過結案
  (接手時填,工作期間不再更動;HEAD 領先本欄屬正常。禁止改填本次 commit hash,見 AGENTS.md §2)
- 進行中任務: D11 多方盲抽實作完成，待審閱。
- 阻塞點: 無

## B. 規劃(規劃階段 [plan] 專屬區;狀態: 草稿 | 已定案)

### B0. 目標與角色(已定案)

- 目標: 一題由 Claude、Gemini 兩中型模型先各自盲抽、C 合併成一稿，再接力審改至雙方無異議；結論寫回現有工作流。Online v20 起同機制可兼作 §2.1 commit 審閱(D2/D47)。
- 角色:
  - **主 session**: 任一互動工具；寫 brief、列選項、啟動 script、把 final 寫回目標倉記憶、commit。**唯一可寫 repo 者**；**不**分發、**不**合併。
  - **C(Claude 側)**: `claude -p`(Claude 訂閱，D4)。
  - **A(Gemini 側)**: `agy -p` 僅 Gemini 4 系模型(D4)。
  - **合併者**: 固定 C(D5)。
  - **本地 Qwen**: 暫不納入(D6)。
  - **模型＋強度**: 每次 user 手挑(D9，流程見 B0.7)；script/skill **禁**寫死模型名、強度或預設值。
- 分發/接力/停止判定/計數一律 script(零 token、確定性)，**禁**用模型分發。

### B0.1 會審流程(D8)

```
0. brief   主 session: 讀目標倉三檔 → brief.md(題目/限制/驗收標準/相關 file；審閱或改稿時附既有稿)
1. 盲抽    script 平行: A、C 各出 draft(互不看)
2. 合併    C 讀雙稿 → v1(注明各點取自哪方)
3. 接力    A 審改 → C 審改 → A 審改 → C 審改 …(1 輪＝A＋C 各 1 棒)
4. 停止    script 讀 JSON:
           - 無異議＝當棒 blocking==0 **且** changes 為空(suggest 只列不套用，彙入 final 交 user)
           - 連續 2 棒(A、C 各 1)無異議 → 收斂，當棒稿＝終稿
           - 滿 3 輪(6 棒)仍未收斂 → 停，未解 blocking 列表交 user 裁決，**禁**自行再跑
5. final   script 組 final.json/final.md(終稿＋全 issue 紀錄＋未解分歧)；不呼模型
6. 寫回    主 session 摘要寫目標倉 LLM_MEMORY〈B〉；user 拍板〈已定案〉→ [build]
7. 審閱模式(D2，Online v20 已啟用；判準以目標倉 §2.1 `Council Review` 條為準): brief 附 `git diff <基準>..HEAD`，終稿判 pass/fail，主 session 記錄
```

- 防來回改: 改回對方前棒因某 issue 所做修改，**須**提新 blocking issue 並引該 issue id 說明，否則禁改回。
- 輸入瘦身: 每棒只給 brief＋當前稿＋上一棒 issues；全歷史由 script 存 `/tmp/council/<題目id>/`，僅組 final 時用。
- 每棒獨立 context: script 每棒新起 `claude -p`/`agy -p` 程序，**禁**用 `--continue`/`--resume` 等接續旗標。
- 主 session 只讀 `final.md`，**禁**讀中間各棒 JSON(防主 context 膨脹)。
- 附件門檻(暫定，build 實測後調): brief 附 diff/file 合計 > 50 KB → 改附 `git diff --stat`＋相關 hunk 摘要＋file path 清單，模型需全文自行唯讀查閱。
- 呼叫量: 最少 5 次(2 抽＋1 合＋2 棒)；上限 9 次(2＋1＋6)。僅架構設計、難解 bug、審閱用，小修禁開。

### B0.2 輸出契約

- **模型輸出(3 份 JSON schema，經 `--json-schema` 強制；驗證失敗＝該呼叫失敗)**:
  - `draft`: `{conclusion, rationale[], risks[], unverified[]}`
  - `merge`(C 合併 v1): 同 `draft` 加 `sources:[{point, from: claude|gemini|both}]`
  - `review`(每棒審改): `{issues:[{id, severity: blocking|suggest, target, reason}], changes:[{issue_id, change}], draft:{同 draft}}`；每筆 change **須**對應 blocking `issue_id`；`suggest` **禁**套用；無 blocking **禁**改稿。
- **script 組裝(不呼模型)**:
  - `final.json`: `{status: converged|unresolved, degraded: null|claude|gemini, rounds, final_draft:{同 draft}, sources[], issues_log[], unresolved_blocking[], suggestions[]}`；`degraded` 記失敗側，非 null 時 `final.md` 開頭**須**標「單側結論，非雙方共識」。
  - `final.md`: 由 `final.json` 渲染供主 session 讀；開頭**須**記本次兩側模型＋強度。

### B0.3 執行環境

- `council.sh` 必填參數: `--model-c <id>`、`--effort-c <lv>`、`--model-a <agy id>`(A 側強度嵌 id 後綴)；缺則報錯退出，**禁**自帶預設。A 側**禁**另傳 `--effort`(V2: 與後綴衝突即報錯)。
- CLI 呼叫形(實效 V7～V13 已驗；A 另帶 `--settings` 權限 JSON，見 `COMPONENT_MAP.md` §3-6):
  - C: `claude -p --model <id> --effort <lv> --permission-mode plan --output-format json --json-schema <s>`
  - A: `agy -p --model <id> --mode plan --output-format json --json-schema <s> --print-timeout <dur>`
- C 側防呆: 呼叫前比對 `--effort` 允許值(`claude` 錯值 rc=0 照跑)；呼叫後比對 `modelUsage` key 與所選模型，不符即判該呼叫失敗(走失敗處理)。
- 中間產物: repo 外 `/tmp/council/<題目id>/`(§2 temp 規則)，合併寫回後刪；僅記憶摘要進 commit。
- 失敗處理: 單側逾時/額度耗盡/schema 失敗 → 重試 1 次，仍敗則停止接力，以當前稿直接組 final 並填 `degraded`，**禁**剩一側自審、**禁**靜默當雙方共識。
- 長時任務可用 tmux(`cli`)，session 名**禁**撞 `llm-server`/`comfyui`/`pure-llm-guard`。
- script 慣例: 入口 `council.sh`(POSIX sh，守 macOS Bash 3.2 禁忌)，JSON 處理 `python3` stdlib；參照母倉 `skills/` 既有結構。
- 本地 Qwen 日後納入時限制(引自 `MAC/`): 桌面登入 KV 保守檔(`35b` ≤81920、`27b` ≤65536)、Claude Code 直連嚴禁 `auto` 權限模式、`MAX_OUTPUT_TOKENS=8192`。

### B0.7 啟動流程(D9 細化；已定案)

```
0. 觸發  `[會審] <題目>`；可選帶 `C=<model>/<effort> A=<agy id>`，已帶者略過對應步驟
1. 清單  script 零 token 取: A 側 `agy models` 即時解析(過濾 `claude-*`(D4)與 `gemini-pro-orchestrator*`(非單一模型))；C 側無列模型指令(V4)，只列 `opus`/`sonnet`＋允許自填全名(`fable` 需另購額度、`haiku` 靜默換 sonnet)
2. 選模型 編號選項(1A/1B…)；Claude Code／agy 可用選單工具(V6)，其他宿主純文字編號；user 預設檔有效時該組排首位標「(預設)」仍須 user 確認，否則**禁**預選；附註挑選四原則(兩側等級對等、依難度同升降、C 側不弱於 A、不經 agy 呼 Claude)
3. 選強度 C 側 `--effort` low|medium|high|xhigh|max(V3: opus/sonnet 皆收)；A 側強度嵌於 id 後綴 → 先選家族(Neon/Carbon/Hydrogen)再選該家族實有後綴
4. 確認  顯示題目、兩側模型＋強度、預估 5～9 次呼叫 → user 確認才啟動
5. 預檢  script 只比對清單(零額度)，不合即退；**不**試打
```

- 預設檔: 每機 `~/.config/agent-council/defaults`(不進 git，改即生效免 commit)，鍵 `C_MODEL`/`C_EFFORT`/`A_MODEL`；初值 `opus`/`medium`/`gemini-4-neon-high`(Neon 較弱但便宜，以 high 補)。檔缺或值不在當下清單 → 視同無預設、提示失效，**禁**改用他模型。skill dir **禁**放(部署會覆蓋)。
- 觀察項: 實測若 Neon 幾乎每棒零 blocking(疑跟不上) → 改 Hydrogen 或 Neon xhigh。
- 開工前驗證: V1～V6 全數通過，結果見 `COMPONENT_MAP.md` §4／§3-4。

### B1. 架構決策(已定案後鎖定,建置/維運階段不得改)

| # | 決策 | 理由 | 狀態 |
|---|------|------|------|
| D1 | 封裝為第 3 支 skill `agent-council`(`[會審]` 觸發＋`council.sh`)，置母倉 `skills/` | 各倉共用、可寫 test；代價＝skill 清單常駐 token | 已定案 |
| D2 | 會審(user 觸發＋跨模型＋全新 context)可兼作 §2.1 審閱 | 省另開 session；**須先修憲**(B0.4)，生效前不得使用 | 已定案，Online v20 生效 |
| D3 | 最終合併由中型模型之一負責，非堪用模型 | 品質優先，接受每題多 1 次額度 | 已定案 |
| D4 | Claude 側一律 `claude -p`；Gemini 側 `agy -p` **僅選 Gemini 模型**，禁經 `agy` 呼 Claude；稿件由 script 落檔互傳 | `agy` 內 Claude 額度很少 | 已定案 |
| D5 | 合併者固定 Claude 側；合併 prompt 須於 `sources` 逐點標出處(`claude|gemini|both`)、不得省略任一方論點 | 額度穩、判準一致；偏袒由 `sources`＋A 首棒查漏抑制 | 已定案 |
| D6 | 本地 Qwen 暫不納入會審 | 先跑通雙雲，降低複雜度與 mini KV 限制干擾 | 已定案 |
| D7 | 原型先做於本 dir，穩定後搬母倉 `skills/agent-council/`(搬遷需 user 授權＋母倉待審先處理) | 不碰母倉未結待審；代價＝最後搬一次 | 已定案 |
| D8 | 單一流程: 盲抽 → C 合併 v1 → A/C 交替審改；連續 2 棒無異議收斂；改回對方修改須新 blocking；滿 3 輪(6 棒)未過交 user(B0.1) | 雙稿保留多樣性、單稿好追；上限防無限互審 | 已定案 |
| D9 | C、A 模型＋強度每次 user 手挑(先模型後強度)；script 必填、程式碼無預設；預設僅存每機設定檔且仍須確認(B0.7) | 廠商約每月改版改名，寫死需頻繁改 skill | 已定案；模型部分由 D10 修訂 |
| D10 | 模型名改由母倉 `config/models.json`(單一真相源，母倉 D49)提供 S/A/B 等級；`--tier` 取 C/A 模型，明示 `--model-c`/`--model-a` 優先覆寫；強度仍每次手挑；開跑前仍列實際組合給 user 確認；程式碼仍禁寫死模型名 | 改名只改 1 檔、各機 `git pull` 生效；保留 D9「程式碼無模型名」本意 | 已定案(user 2026-12-09 授權直接開工) |
| D11 | 盲抽方可選 `--drafters`(A、C 必含，可加 O=`codex`、G=`grok`；預設 AC)；O/G 只盲抽、唯讀、敗則略過照跑並於 final 註明；合併仍固定 C、互審仍只 A/C；A 首棒對照全部非 C 原稿查漏；盲抽可另設 `--draft-tier/--draft-effort`(B0.10) | 多廠商稿補漏；O/G 不進互審免流程膨脹 | 已定案(user 2026-12-10 15:4x 裁 1A 2A 3A＋指令分級) |

(D1～D9 user 2026-12-02 裁定；D10 user 2026-12-09；D11 user 2026-12-10)

### B0.9 會審等級(D10；已定案)

- 等級: S＝C `CF`(fable)＋A `AC`；A＝`CO`(opus)＋`AN`；B＝`CS`(sonnet)＋`AH`(實際 id 見母倉 `config/models.json`)。
- 對照檔查找序: `--models-file` > env `COUNCIL_MODELS_FILE` > 預設檔鍵 `MODELS_FILE` > 自 `lib/` 實體路徑往上 ≤4 層找 `config/models.json` > 複製安裝標記檔 `.agent-workflow-source` 反推母倉(user 2026-12-09 14:30 令「他機免手設」追加)；找不到且用 `--tier` → rc=2。
- 強度(user 2026-12-09 追加)：`--effort L|M|H|X`(X＝xhigh)兩側共用；A 側 id 存家族名＋後綴；模型不支援即逐側往下降(無 X 降 H)。
- `fable` 納入 C 側允許別名(S 級需要；需另購額度屬 user 已知)。

### B0.10 多方盲抽(D11；已定案)

- 指令：`[會審]`＝AC 盲抽＋AC 互審(不變)；`[會審 ACOG]`(或 `ACO`/`ACG`)＝多方盲抽、C 合併、AC 互審；盲抽與互審可分級，如 `盲抽=BL 審=AL`。
- script：`--drafters ACOG`；`--draft-tier/--draft-effort` 只作用於盲抽(四方取該級模型)，合併＋互審用 `--tier/--effort`；O/G 可 `--model-o/--effort-o/--model-g/--effort-g` 覆寫。
- O：`codex exec -s read-only --ephemeral --output-schema <檔> -o <檔>`；G：`grok -p --permission-mode plan --output-format json`，**不支援 `--json-schema`**(Cursor 代管推論 rc=1，2026-12-10 實測)→ prompt 附 schema、script 解析 `result` 自驗。
- 失敗：O/G 敗(含重試)→略過、`final.json` `skipped_drafters`；A/C 盲抽敗沿用既有降級。呼叫量 AC 5～9、ACOG 7～11。

### B0.4～B0.5、B2/B3(全完成)：已移 `ARCHIVE.md` §17(D2 修憲軌跡、風險 3 項：額度限流未量測、C 合併偏袒→`sources`＋A 首棒查漏、plan 擋寫已解)

### B4. 長期目標

- [ ] `agent-council` skill 化並經 `install_local_skills.sh` 部署各機(本機已部署；他機 `git pull` 後重跑 install)
- [x] D2 審閱模式隨 Online v20 生效(B0.1 第 7 步；`SKILL.md` 依目標倉 §2.1 判定)

## C. 交接日誌(只追加,不刪改;最新在最上,每筆一個小節)

<!-- 規則見 AGENTS.md §0/§2；標題：### YYYY-MM-DD HH:MM [階段] <工具>；欄：完成了什麼/驗證方式/下一個 agent 該做什麼/地雷警告 -->

### 2026-12-10 15:57 [build] Claude Code (Opus 5.5)

- 完成了什麼: 實作 D11(B0.10)：`lib/council.py` `--drafters`/`--draft-tier`/`--draft-effort`/`--model-o|g`/`--effort-o|g`、codex/grok 呼叫與解析、O/G 敗略過、C 合併 N 稿、A 首棒附全部非 C 原稿、JSONL v2 18 欄；`prompts/{draft,merge}.md`、`schemas/merge.json` 加 codex/grok；假 CLI＋5 新 test；驗證台帳分流 `docs/verification.md`(COMPONENT_MAP 防超 16 KB)。
- 驗證方式: unittest 46/46 OK；母倉 `run_tests.py` 5 套全 PASS；實模型 V14 ACOG(盲抽 B/L、審 A/L) converged 2 輪 8 呼。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 77d8056..HEAD -- Model_Council`；查 codex `-o` 解析、grok 無 schema 自驗、`apply_drafters` 覆寫優先序、O/G 敗不降級。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: grok `--json-schema` 本機 rc=1；codex `--add-dir`＝可寫目錄禁傳；未 `push`。

### 2026-12-10 15:50 [plan] Claude Code (Opus 5.5)

- 完成了什麼: user 15:4x 令「切 plan & 直接實作測試」→ 定案 D11 多方盲抽(B0.10)，隨即依 user 授權轉 `[build]`；覆寫基準 `77d8056`(無待審)。
- 驗證方式: 未驗證(純規劃)；codex/grok headless 已小額實打(見 B0.10)。
- 下一個 agent 該做什麼: 依 B0.10 實作＋test＋實模型 ACOG(盲抽 B/L、互審 A/L)。
- 地雷警告: grok 本機走 Cursor 代管推論，`--json-schema` 直接 rc=1。

### 2026-12-09 20:45 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 §2.1 `Council Review`（`C=opus/medium`、`A=gemini-4-neon-xhigh`，`converged`、2 輪 6 呼、`degraded=None`）會審 `12529c7..HEAD -- Model_Council`（D50 P4 `runs.jsonl`）→ **會審通過（PASS，0 blocking）**：`append_run_log()` 僅於 run 前置通過後執行、best-effort、涵蓋正常／降級／exit 3／非預期例外、15 欄不含 brief、測試以 `COUNCIL_RUNS_FILE` 隔離、兩份 `lib/council.py` 與 `AGENTS.md` 逐 byte 一致。清〈阻塞點〉、覆寫基準 `a23ac05`；14:16～15:25 舊日誌封存 `ARCHIVE.md` §20。suggest（`CouncilError` 帶 `degraded`、`finally` 同步 `calls`、`HOME` 覆寫、`timeout=60`）未套用。
- 驗證方式: `agent-council` `d50-review-20261209-2025`（`final.md`）；純記憶／封存檔更新未改 code；已刪 `/tmp/council/` 與暫存 brief。
- 下一個 agent 該做什麼: 無（下次改 `COMPONENT_MAP.md` 前須先封存/分流，現 15,365 B >93%）。
- 地雷警告: 未 `push`；主倉同場會審未通過（B1/B2），不影響本 dir 結案。

### 2026-12-09 16:59 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依會審定案實作 D50 Step 5（P4）：`lib/council.py` 新增 `append_run_log()`（`COUNCIL_RUNS_FILE` 覆寫、空字串停用、預設 `~/.config/agent-council/runs.jsonl`、15 欄緊湊 JSONL 不含 brief、`try/except/finally` 涵蓋正常／降級／兩側皆敗 `exit_code=3`／非預期例外 `exit_code=1`、best-effort 不中斷主流程）；`tests/test_council.py` 全案隔離並補 `RunLogTest` 4 案（37→41）；同步 `COMPONENT_MAP.md`（測項 41、v21、契約）。
- 驗證方式: `python3 scripts/run_tests.py` 5/5 PASS（`council` 41 OK、`sync` 11/11 OK）；`workflow_check.py` 本 dir 0 FAIL 0 WARN。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 12529c7..HEAD -- Model_Council`，核 `append_run_log()` 隔離、15 欄 schema 與例外不吞錯。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 僅本地提交未 `push`。

### 2026-12-09 16:50 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: D50 Step 0 前置瘦身：精簡〈D〉已全數移入 `ARCHIVE.md` §1～§19 之重複條列，將 `LLM_MEMORY.md` 由 15.9 KB 降至 <14 KB 預留 Step 5 空間；覆寫基準 `12529c7`。
- 驗證方式: 純 `LLM_MEMORY.md` 更新；所有歷史細節均已在同 dir `ARCHIVE.md` §1～§19。
- 下一個 agent 該做什麼: 執行 D50 Step 5（P4 `runs.jsonl`＋`COUNCIL_RUNS_FILE` 隔離測試）。
- 地雷警告: 僅本地提交未 `push`。

## D. 已封存結論(自〈交接日誌〉壓縮搬入,唯讀)

<!-- 專案技術脈絡（建置指令、測試指令、程式碼慣例）自 v10 起一律記載於同目錄的 COMPONENT_MAP.md（見 AGENTS.md §0）。 -->

- 2026-12-02～12-09 歷史交接（D1～D10 定案、V1～V13、原型實作、`--add-dir`、agy 寬權限與 deny 黑名單、D10 `--tier/--effort` 與 marker 反推）全數已封存至同 dir `ARCHIVE.md` §1～§20（請先讀頂部 `## 0. 索引總表`）。
