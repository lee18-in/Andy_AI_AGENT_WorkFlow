# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態(每次交接必更新)

- 目前階段: build
- 最後更新: 2026-12-11 11:49 / 當時階段: build
- 交接基準 commit: e46be56 [build] 記錄主倉 MC cah 單審結果（0 blocking，待簽結）並封存 12-10 舊日誌
  (接手時填,工作期間不再更動;HEAD 領先本欄屬正常。禁止改填本次 commit hash,見 AGENTS.md §2)
- 進行中任務: D15 單審模式已簽結結案，目前無進行中項目。
- 阻塞點: 無

## B. 規劃(規劃階段 [plan] 專屬區;狀態: 草稿 | 已定案)

### B0. 目標與角色(已定案)

- 目標: 一題由 Claude、Gemini 兩中型模型先各自盲抽、C 合併成一稿，再接力審改至雙方無異議；結論寫回現有工作流。Online v20 起同機制可兼作 §2.1 commit 審閱(D2/D47)。
- 角色:
  - **主 session**: 任一互動工具；寫 brief、列選項、啟動 script、把 final 寫回目標倉記憶、commit。**唯一可寫 repo 者**；**不**分發、**不**合併。
  - **C(Claude 側)**: `claude -p`(Claude 訂閱，D4)。
  - **A(Gemini 側)**: `agy -p` 僅 Gemini 4 系模型(D4)。
  - **合併者**: 固定 C(D5)；D13 起改合組任選 1 方(B0.12)。
  - **本地 Qwen**: 暫不納入(D6)。
  - **模型＋強度**: 每次 user 手挑(D9，流程見 B0.7)；script/skill **禁**寫死模型名、強度或預設值。
- 分發/接力/停止判定/計數一律 script(零 token、確定性)，**禁**用模型分發。

### B0.1～B0.3 原型流程／契約／執行環境(D8；已定案落地，原文移 `ARCHIVE.md` §24，現行細節見 `COMPONENT_MAP.md` §1～§3 與 B0.12)

### B0.7 啟動流程(D9；細節移 `ARCHIVE.md` §23，選單已由 D13/B0.12 取代)

- 仍有效：每機預設檔 `~/.config/agent-council/defaults`(鍵 `C_MODEL`/`C_EFFORT`/`A_MODEL`，不進 git、skill dir **禁**放)，失效即視同無預設；開跑前 script 只比對清單(零額度)、**不**試打；user 確認才啟動。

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
| D13 | 會審改 `[會審]` 選單(D14：對話框簡化＋終端機 `pick`)＋`[會審 n抽m審 …抽 …審 …合]` 快速啟動；代號只方必打、等級/強度選填走預設；審 m≥1(a/c)、合任一側 1 方；盲抽敗略過照跑(B0.12) | 選單免記格式、代號熟手快啟；取代 D12 格式與 D5/D8 固定 C 合併＋A/C 交替 | 已定案(user 2026-12-10 16:2x 裁 1B 2 3 4A 5，令「先改後面再一起審」；D14 user 16:4x 裁「兩種都做」) |
| D15 | 單審：`[MC <code>]` 恰 1 代號＝叫該方 CLI 1 次(唯讀)，不合併不互審，沿用降級輸出(`degraded`＝該方，`final.md` 標單側)；**非**會審、**不**算 §2.1 審閱，待 user 簽結 | 快速取另家意見；重用降級路徑免新狀態/格式 | 已定案(user 2026-12-11 11:1x「定案 實作」＋「引用降級輸出」) |
| D12 | 會審組合統一為三碼代號串＋`--spec`，取代 D11 參數(規格原文見 `ARCHIVE.md` §23) | 單一格式零歧義 | 已定案，格式由 D13 取代(user 2026-12-10 16:0x) |

(D1～D9 user 2026-12-02 裁定；D10 user 2026-12-09；D11～D13 user 2026-12-10)

### B0.9 會審等級(D10；已定案)

- 等級: S＝C `CF`(fable)＋A `AC`；A＝`CO`(opus)＋`AN`；B＝`CS`(sonnet)＋`AH`(實際 id 見母倉 `config/models.json`)。
- 對照檔查找序: `--models-file` > env `COUNCIL_MODELS_FILE` > 預設檔鍵 `MODELS_FILE` > 自 `lib/` 實體路徑往上 ≤4 層找 `config/models.json` > 複製安裝標記檔 `.agent-workflow-source` 反推母倉(user 2026-12-09 14:30 令「他機免手設」追加)；找不到且用 `--tier` → rc=2。
- 強度(user 2026-12-09 追加)：`--effort L|M|H|X`(X＝xhigh)兩側共用；A 側 id 存家族名＋後綴；模型不支援即逐側往下降(無 X 降 H)。
- `fable` 納入 C 側允許別名(S 級需要；需另購額度屬 user 已知)。

### B0.12 會審代號＋選單(D13/D14；已定案，取代 B0.11)

- 選單(D14)：只打 `[會審]` → 對話框簡化版(1 次問抽/審/合＋要改哪組，只問要改的組逐方等級強度)；另 `council.sh pick` 終端機游標選單(↑↓ 列、空白勾、Tab 切欄、←→ 調值、Enter 下步)，代號存 `~/.config/agent-council/last_spec`＋剪貼簿。
- 快速：`[會審 n抽m審 <抽組>抽 <審組>審 <合>合]`；代號＝方(a/c/o/g，**必打**)＋選填等級(s/a/b)＋選填強度(l/m/h/x)，空白分隔、組序不拘。
- 規則：`n抽m審` 選填(user 16:5x 改：省略依代號數，有寫須相符)；亦可句點分組 `抽 . 審 . 合`(固定序、禁混組名，user 17:0x)；觸發詞別名 `MC`；n≥2、m≥1；審組只收 a/c；合組恰 1 方(任一側)；同組同方不重複。
- 預設：等級 a；強度 抽 m、審 a h／c m、合 a h／c m／o m／g h；x 不支援自動降。
- 流程：盲抽任一方敗略過照跑(4A)，剩 1 稿免合併、全敗 rc=3；審組非合併方先、輪流，每方各 1 棒無異議收斂，滿 3 輪(3m 棒)停；合/審敗＝`degraded`；m=1 或單一廠商審，`final.md` 標「非跨模型互審」(user 同意：不得當 §2.1 會審通過)。
- B0.10(D11)/B0.11(D12)原文移 `ARCHIVE.md` §23；O/G CLI 細節見 `COMPONENT_MAP.md` §3-7。

### B0.4～B0.5、B2/B3(全完成)：已移 `ARCHIVE.md` §17(D2 修憲軌跡、風險 3 項：額度限流未量測、C 合併偏袒→`sources`＋A 首棒查漏、plan 擋寫已解)

### B4. 長期目標

- [ ] `agent-council` skill 化並經 `install_local_skills.sh` 部署各機(本機已部署；他機 `git pull` 後重跑 install)
- [x] D2 審閱模式隨 Online v20 生效(B0.1 第 7 步；`SKILL.md` 依目標倉 §2.1 判定)

## C. 交接日誌(只追加,不刪改;最新在最上,每筆一個小節)

<!-- 規則見 AGENTS.md §0/§2；標題：### YYYY-MM-DD HH:MM [階段] <工具>；欄：完成了什麼/驗證方式/下一個 agent 該做什麼/地雷警告 -->

### 2026-12-11 11:49 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 使用者於 2026-12-11 11:49 明示「簽結」— **使用者已審閱結案** `f9f744e..e46be56`（D15 單審模式實作，經 `MC cah` 實打跑通且單審 0 blocking；user 裁示降級文案不動「能跑就好」），清〈阻塞點〉並覆寫交接基準為 `e46be56`。
- 驗證方式: `git diff --name-only` 僅異動本檔（純簽結免再審）；`workflow_check.py` 驗門檻通過；`git diff --check`。
- 下一個 agent 該做什麼: 無（本 dir 與主倉均無待審；有需要再依 user 指令推送）。
- 地雷警告: 僅本地提交未 `push`。

### 2026-12-11 11:44 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 執行 D15 單審 `solo-review-20261211-pending`（`MC cah`，單審 `C=opus/high`；`status=unresolved`、`degraded=claude`、0 輪 1 呼，非跨模型共識；原改動為 Opus 撰寫屬同模型複查）審 `f9f744e..HEAD`：**0 blocking，建議 user 可簽結**（`parse_spec` 邊界、`Council.run`/`apply_roles` 零回歸、`lib/council.py` 副本逐 byte 一致、記憶門檻與 58 test 函式皆核過）。未套用 suggest：單審 `final.md` 降級文案易誤解、補測 O/G 單審／全敗／`runs.jsonl`／`[會審 <code>]`、D15 表序 nit、未實跑 unittest。已下壓 `11:24` 待審入〈阻塞點〉，基準守 `f9f744e`。
- 驗證方式: `council.sh run --spec cah`（exit 0，`final.md` 原樣摘錄）；`workflow_check.py` 驗門檻；`git diff --check`。
- 下一個 agent 該做什麼: 單審不算 §2.1 審結；待 user 簽結（「我看過，結案」）或改跑跨模型會審後再覆寫基準。
- 地雷警告: 僅改本檔並刪 `/tmp` 暫存；未 `push`；單審禁當 §2.1 通過。

### 2026-12-11 11:24 [build] Claude Code (Opus 5.5)

- 完成了什麼: 依 user 定案 D15 實作單審：`parse_spec` 單一代號回 {抽:[1 方], 審:[], 合:[]}；`apply_roles` 無合組時 merger 沿用抽方；`Council.run` 無審組即抽完照降級收尾；`roles_note`/`final.md` 單審列「單審」不列審/合；補 1 測試(57→58)。為何：user 要 C 內一鍵叫 A 單審當參考，見 B1 D15。
- 驗證方式: 本 dir unittest 58 OK；`council.sh check --spec "[MC aam]"` rc=0「單審 A=gemini-4-neon-medium」；`abl . aal . cal` 等原拒例仍 rc=2。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff f9f744e..HEAD -- Model_Council`（單一代號判定不誤吞多代號/句點寫法、降級路徑 final.md 標示、runs.jsonl merger 欄填抽方）。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 單審結果**禁**當 §2.1 通過；未實打真模型。

### 2026-12-10 20:03 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 §2.1 `Council Review`（抽 A=`gemini-4-neon-low`/C=`opus/low`/O=`gpt-6.2-sol/low`/G=`grok-4.7/low` 四方全成、審 A=`gemini-4-neon-medium`/C=`opus/medium`、合 C=`opus/medium`，`converged` 1 輪 8 呼、`degraded=None`）併審 `97917d9..12264bd` → **會審通過（PASS，0 blocking）**。Grok CLI 參數、尾端 JSON 擷取、57 項測試、SSOT 11/11 與記憶檔合規全過。清〈阻塞點〉、覆寫基準 `12264bd`。suggest（`parse_json_text` fence/尾端優先序與 dict 過濾、`GROK_DENY_ARGS` 全長測）未套用。順封存 15:57～19:33 已結案日誌入 `ARCHIVE.md` §25 減重。
- 驗證方式: `agent-council` `grok-fix-review-20261210-1957`（`final.md`）；純記憶／封存更新未改 code；已刪 `/tmp/council/` 與暫存 brief。
- 下一個 agent 該做什麼: 無（本 dir 與主倉均無待審；有需要再依 user 指令推送）。
- 地雷警告: 僅本地提交未 `push`。

### 2026-12-10 19:46 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user 授權修復 Grok headless 盲抽連敗 3 根因：①`lib/council.py` `_cmd` Grok 補 `--disallowed-tools CreatePlan --sandbox enabled --allow "Bash(*)"`＋`GROK_DENY_ARGS`（沿用 `AGY_DENY_COMMANDS` 轉 `--deny`，解非白名單 shell `is_error` 與 `CreatePlan` 中斷）；②`parse_json_text()` 支援自多輪旁白擷取尾端最後一個 JSON 物件（含 code fence）；③`tests/test_council.py` 補測（56→57），`COMPONENT_MAP.md` §3-7 記實測事實；覆寫基準 `97917d9`（無待審）。
- 驗證方式: `python3 scripts/run_tests.py` 5/5 PASS（sync 11/11、skills 56、council 57、hooks 51/51、e2e 9/9）；實打 `Council.call("grok", ...)` 跑 `python3` 1 呼通過 `draft` schema（`REAL_GROK_OK: True`）；`workflow_check.py .` 0 FAIL；0 `__pycache__`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 97917d9..HEAD -- Model_Council`，核 `GROK_DENY_ARGS`、`--disallowed-tools CreatePlan` 與 `parse_json_text()` 邊界。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 僅本地提交未 `push`。

## D. 已封存結論(自〈交接日誌〉壓縮搬入,唯讀)

<!-- 專案技術脈絡（建置指令、測試指令、程式碼慣例）自 v10 起一律記載於同目錄的 COMPONENT_MAP.md（見 AGENTS.md §0）。 -->

- 2026-12-10 15:57～19:33：D11～D14 實作、首輪會審 FAIL B1～B4、修正與複審會審通過結案已封存至同 dir `ARCHIVE.md` §25。

- 2026-12-02～12-09 歷史交接（含 12-09 16:50～20:45 D50 P4 會審通過，§21；D1～D10 定案、V1～V13、原型實作、`--add-dir`、agy 寬權限與 deny 黑名單、D10 `--tier/--effort` 與 marker 反推）全數已封存至同 dir `ARCHIVE.md` §1～§20（請先讀頂部 `## 0. 索引總表`）。
