# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態(每次交接必更新)

- 目前階段: build
- 最後更新: 2026-12-10 19:46 / 當時階段: build
- 交接基準 commit: 97917d9 [build] 記錄主倉 D11～D14 複審會審通過結案
  (接手時填,工作期間不再更動;HEAD 領先本欄屬正常。禁止改填本次 commit hash,見 AGENTS.md §2)
- 進行中任務: Grok headless 修復完成（CLI 權限＋禁 CreatePlan＋尾端 JSON 擷取），待審閱。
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

### 2026-12-10 19:46 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user 授權修復 Grok headless 盲抽連敗 3 根因：①`lib/council.py` `_cmd` Grok 補 `--disallowed-tools CreatePlan --sandbox enabled --allow "Bash(*)"`＋`GROK_DENY_ARGS`（沿用 `AGY_DENY_COMMANDS` 轉 `--deny`，解非白名單 shell `is_error` 與 `CreatePlan` 中斷）；②`parse_json_text()` 支援自多輪旁白擷取尾端最後一個 JSON 物件（含 code fence）；③`tests/test_council.py` 補測（56→57），`COMPONENT_MAP.md` §3-7 記實測事實；覆寫基準 `97917d9`（無待審）。
- 驗證方式: `python3 scripts/run_tests.py` 5/5 PASS（sync 11/11、skills 56、council 57、hooks 51/51、e2e 9/9）；實打 `Council.call("grok", ...)` 跑 `python3` 1 呼通過 `draft` schema（`REAL_GROK_OK: True`）；`workflow_check.py .` 0 FAIL；0 `__pycache__`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 97917d9..HEAD -- Model_Council`，核 `GROK_DENY_ARGS`、`--disallowed-tools CreatePlan` 與 `parse_json_text()` 邊界。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 僅本地提交未 `push`。

### 2026-12-10 19:33 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 §2.1 `Council Review`（抽 A=`gemini-4-neon-high`/C=`opus/medium`/O=`gpt-6.2-sol/medium`/G=`grok-4.7/medium`(略過)、審 A/C、合 C，`converged` 1 輪 8 呼、`degraded=None`）複審 `77d8056..57764e0` → **會審通過（PASS，0 blocking）**。B1～B4 修正與 4 項回歸測、D11～D14 契約、SSOT 11/11、記憶檔與 `ARCHIVE.md` 索引全過。清〈阻塞點〉、覆寫基準 `57764e0`。suggest（L1064 空字串低階參數互斥、L1077/L1141/L673 風格統一、CMAP 53→56／V1～V16、`council.py` L11 B0.13 docstring）未套用。
- 驗證方式: `agent-council` `d11-14-rereview-20261210-1927`（`final.md`）；純記憶更新未改 code；已刪 `/tmp/council/` 與暫存 brief。
- 下一個 agent 該做什麼: 無（本 dir 與主倉均無待審；有需要再依 user 指令推送）。
- 地雷警告: 僅本地提交未 `push`。

### 2026-12-10 19:22 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user 裁決「開工」修正會審 blocking B1～B4：①`lib/council.py` `apply_roles`/`main` 改 `a.spec is None`/`is not None` 防 `--spec ""` 繞過驗證與互斥；②`run()` `first` 加 `len(got) > 1` 防單稿非合併方附首棒查漏；③`_once`/`parse_json_text` 驗 `modelUsage` dict 與 `grok result` str 防 `AttributeError` 跳過重試／`degraded`；④新增 `check_merge(got)` 驗 `sources[].from` 限實際交稿方或 `both`；⑤`tests/test_council.py` 補 4 項回歸測（53→56）。
- 驗證方式: `python3 scripts/run_tests.py` 5/5 PASS（sync 11/11、skills 56、council 56、hooks 51/51、e2e 9/9）；`workflow_check.py .` 0 FAIL；0 `__pycache__`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 77d8056..HEAD -- Model_Council`，重點複核 B1～B4 修法與回歸測試。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 基準維持 `77d8056` 不覆寫；僅本地提交未 `push`。

### 2026-12-10 19:01 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 §2.1 `Council Review`（抽 A=`gemini-4-neon-high`/C=`opus/medium`/O=`gpt-6.2-sol/medium`/G=`grok-4.7/medium`(略過)、審 A/C、合 C，`converged` 1 輪 8 呼、`degraded=None`）併審 `77d8056..af63fcc` → **FAIL**。4 項 blocking 全於 `lib/council.py`：(B1)L789/L1042 `--spec ""` 真假值繞過 `parse_spec()` 與互斥；(B2)L560/L586–591 單稿非合併方仍附首棒查漏與空 `v1 sources: []`；(B3)L475/L480 Claude/Grok 異常型別致 `AttributeError` 跳過重試/`degraded`；(B4)L576 `sources` 未核對交稿者。其餘過；suggest 未套用。順封存 B0.1～B0.3 入 `ARCHIVE.md` §24。
- 驗證方式: `agent-council` `d11-14-review-20261210-1851`（`final.md`）；純記憶／封存更新；已刪 `/tmp/council/` 與 brief。
- 下一個 agent 該做什麼: 等 user 裁決後修 B1～B4＋補測，同步母倉 `sync_skills.sh` 再重審 `77d8056..HEAD`；基準維持 `77d8056`。
- 地雷警告: 依 §2.1 審敗禁自修已停手；僅本地提交未 `push`。

### 2026-12-10 16:29 [build] Claude Code (Opus 5.5)

- 完成了什麼: user 裁定 D13(B0.12)並令直接實作：`parse_spec()` 改 `n抽m審`＋合組＋選填等級/強度預設；`apply_roles()` 定抽/審/合三組；`run()` 任一盲抽敗略過、剩 1 稿免合併、合併任一側、審組 m 方輪流(非合併方先)；`final.md` 列三組＋單廠商警示；JSONL v3 18 欄；test 47→50。後續：`n抽m審` 選填、句點分組、別名 `MC`；D14 `Picker`＋curses `pick`、`save_last_spec()`；test→53。
- 驗證方式: unittest 53/53 OK；母倉 `run_tests.py` 5 套 PASS；真 config `check --spec` 零額度通過；`pick` 以 pty 模擬按鍵(CSI 與 SS3 方向鍵、q 取消)產合法代號；實模型 V16 converged 7 呼。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 77d8056..HEAD -- Model_Council`(D11～D14 併審)；查 `parse_spec` 預設/句點/MC 邊界、單稿免合併、審組順序與 3m 棒上限、`degraded` 語意、`pick` 按鍵。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 待審中依 user「全同步」推送；runs.jsonl 由 v2(19 欄)改 v3(18 欄)，舊行並存。

### 2026-12-10 16:07 [build] Claude Code (Opus 5.5)

- 完成了什麼: 實作 D12(B0.11)：`lib/council.py` `--spec`＋`parse_spec()`/`apply_spec()`，刪 D11 `--drafters/--draft-tier/--draft-effort/--model-o|g/--effort-o|g`；`final.md` 列代號、JSONL 加 `spec`(19 欄)；test 改寫＋解析變體/錯格式案。
- 驗證方式: unittest 47/47 OK；母倉 `run_tests.py` 5 套 PASS；實模型 V15(`abl cbl obl gbl抽 aam cam審`) converged 7 呼；錯格式 rc=2 未呼模型。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 77d8056..HEAD -- Model_Council`(D11＋D12 併審)；查 `parse_spec` 邊界、`--spec` 互斥、O/G 敗略過。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 未 `push`。

### 2026-12-10 15:57 [build] Claude Code (Opus 5.5)

- 完成了什麼: 實作 D11(B0.10)：`lib/council.py` `--drafters`/`--draft-tier`/`--draft-effort`/`--model-o|g`/`--effort-o|g`、codex/grok 呼叫與解析、O/G 敗略過、C 合併 N 稿、A 首棒附全部非 C 原稿、JSONL v2 18 欄；`prompts/{draft,merge}.md`、`schemas/merge.json` 加 codex/grok；假 CLI＋5 新 test；驗證台帳分流 `docs/verification.md`(COMPONENT_MAP 防超 16 KB)。
- 驗證方式: unittest 46/46 OK；母倉 `run_tests.py` 5 套全 PASS；實模型 V14 ACOG(盲抽 B/L、審 A/L) converged 2 輪 8 呼。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 77d8056..HEAD -- Model_Council`；查 codex `-o` 解析、grok 無 schema 自驗、`apply_drafters` 覆寫優先序、O/G 敗不降級。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: grok `--json-schema` 本機 rc=1；codex `--add-dir`＝可寫目錄禁傳；未 `push`。

## D. 已封存結論(自〈交接日誌〉壓縮搬入,唯讀)

<!-- 專案技術脈絡（建置指令、測試指令、程式碼慣例）自 v10 起一律記載於同目錄的 COMPONENT_MAP.md（見 AGENTS.md §0）。 -->

- 2026-12-02～12-09 歷史交接（含 12-09 16:50～20:45 D50 P4 會審通過，§21；D1～D10 定案、V1～V13、原型實作、`--add-dir`、agy 寬權限與 deny 黑名單、D10 `--tier/--effort` 與 marker 反推）全數已封存至同 dir `ARCHIVE.md` §1～§20（請先讀頂部 `## 0. 索引總表`）。
