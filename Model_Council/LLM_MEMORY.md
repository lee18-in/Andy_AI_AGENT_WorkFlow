# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態(每次交接必更新)

- 目前階段: plan
- 最後更新: 2026-12-02 09:58 / 當時階段: plan
- 交接基準 commit: f73a8af [plan] Model_Council 記錄 ko-cli §4 補件審閱通過（user 1A 2B）並減重日誌
  (接手時填,工作期間不再更動;HEAD 領先本欄屬正常。禁止改填本次 commit hash,見 AGENTS.md §2)
- 進行中任務: B0.7 啟動流程草稿待 user 裁 B0.6 三項＋V1～V6 實測；通過前禁切 `[build]`
- 阻塞點: 無

## B. 規劃(規劃階段 [plan] 專屬區;狀態: 草稿 | 已定案)

### B0. 目標與角色(草稿，2026-12-02 08:40 依 D1～D4＋CLI 實查重構；08:58 依 D5～D8 修訂；09:01 依 user 改裁 D8 重寫流程)

- 目標: 一題由 Claude、Gemini 兩中型模型先各自盲抽、C 合併成一稿，再接力審改至雙方無異議；結論寫回現有工作流。D2 修憲生效後，同機制兼作 §2.1 commit 審閱。
- 角色:
  - **主 session**: 任一互動工具；寫 brief、啟動 script、把 final 寫回目標倉記憶、commit。**唯一可寫 repo 者**；**不**分發、**不**合併。
  - **C(Claude 側)**: `claude -p`(Claude 訂閱，D4)。
  - **A(Gemini 側)**: `agy -p` 僅 Gemini 4 系模型(D4；禁經 `agy` 呼 Claude)。
  - **合併者**: 固定 C(D3＋D5)。
  - **本地 Qwen**: 暫不納入(D6)；雙雲跑通後再議。
  - **模型選擇**(D9): 每次由 user 手挑 C、A 模型與強度；script/skill **禁**寫死模型名、強度或預設值。
- 分發/接力/停止判定/計數一律 script(零 token、確定性)，**禁**用模型分發。

### B0.1 流程(D8)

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
7. 審閱模式(D2，修憲後才啟用): brief 附 `git diff <基準>..HEAD`，終稿判 pass/fail，主 session 記錄
```

- 防來回改: 改回對方前棒因某 issue 所做修改，**須**提新 blocking issue 並引該 issue id 說明，否則禁改回。
- 輸入瘦身: 每棒只給 brief＋當前稿＋上一棒 issues；全歷史由 script 存 `/tmp/council/<題目id>/`，僅組 final 時用。
- 每棒獨立 context: script 每棒新起 `claude -p`/`agy -p` 程序，**禁**用 `--continue`/`--resume` 等接續旗標。
- 主 session 只讀 `final.md`，**禁**讀中間各棒 JSON(防主 context 膨脹)。
- 附件門檻(暫定，build 實測後調): brief 附 diff/file 合計 > 50 KB → 改附 `git diff --stat`＋相關 hunk 摘要＋file path 清單，模型需全文自行唯讀查閱。
- 呼叫量: 最少 5 次(2 抽＋1 合＋2 棒)；上限 9 次(2＋1＋6)。僅架構設計、難解 bug、審閱用，小修禁開。

### B0.2 輸出契約

- **模型輸出（3 份 JSON schema，經 `--json-schema` 強制；驗證失敗＝該呼叫失敗）**：
  - `draft`: `{conclusion, rationale[], risks[], unverified[]}`
  - `merge`(C 合併 v1): 同 `draft` 加 `sources:[{point, from: claude|gemini|both}]`
  - `review`(每棒審改): `{issues:[{id, severity: blocking|suggest, target, reason}], changes:[{issue_id, change}], draft:{同 draft}}`；每筆 change **須**對應 blocking `issue_id`；`suggest` **禁**套用；無 blocking **禁**改稿。
- **script 組裝（不呼模型）**：
  - `final.json`: `{status: converged|unresolved|degraded, rounds, final_draft:{同 draft}, sources[], issues_log[], unresolved_blocking[], suggestions[]}`，並同步渲染可讀 `final.md` 供主 session 讀。
  - 停止判定看連續 2 棒 `blocking==0` 且 `changes` 空。

### B0.3 執行環境

- 模型參數: `council.sh` 必填 `--model-c <id>`、`--model-a <id>`、`--effort-c <lv>`、`--effort-a <lv>`，缺則報錯退出，**禁**自帶預設。
- 觸發互動(D9): user 打 `[會審]` 後，主 session 依序給選項 ①挑 C、A 模型(列當下 `agy models`、Claude 側清單) ②依所選模型挑強度(只列該模型實際支援檔，如 Carbon 無 xhigh)；**禁**代選；user 觸發時已指定者略過該步。`final.md` 開頭**須**記本次兩側模型＋強度。
- 強度旗標: `agy --effort` 已見於 `--help`；Claude 側強度旗標**未查**，build 首項實測確認。
- CLI 旗標(實查，實效未驗): `claude -p --model <id> --permission-mode plan --output-format json --json-schema <s>`；`agy -p --model <id> --mode plan --output-format json --json-schema <s> --print-timeout <dur>`。
- 中間產物: repo 外 `/tmp/council/<題目id>/`(§2 temp 規則)，合併寫回後刪；僅記憶摘要進 commit。
- 失敗處理: 單側逾時/額度耗盡/schema 失敗 → 重試 1 次，仍敗則降級單側並於 final 標 `degraded`，**禁**靜默當雙方共識。
- 長時任務可用 tmux(`cli`)，session 名**禁**撞 `llm-server`/`comfyui`/`pure-llm-guard`。
- script 慣例: 入口 `council.sh`(POSIX sh，守 macOS Bash 3.2 禁忌)，JSON 處理 `python3` stdlib；參照母倉 `skills/` 既有結構。
- 本地 Qwen 日後納入時限制(引自 `MAC/`): 桌面登入 KV 保守檔(`35b` ≤81920、`27b` ≤65536)、Claude Code 直連嚴禁 `auto` 權限模式、`MAX_OUTPUT_TOKENS=8192`。

### B0.4 憲法相容

- 中型模型一律 plan/唯讀模式；只有主 session 寫檔與 commit，hook 與 §1 階段權限原樣適用。
- D2 修憲生效前: 會審＝草稿互審，**不等於** §2.1；build 後仍需 new session 審。
- 不違 D40(否決 `[審]` 理由＝與 §2.1 雙份維護)；D2 修憲時須一併處理 `agent-council` 與 §2.1 條文單一真相源。

### B0.5 風險

1. `--mode plan`/`--permission-mode plan` 是否真擋寫檔未驗 → build 首項實測，不擋則改 `--sandbox`／唯讀 dir。
2. 訂閱額度與限流未量測；`agy` 內 Claude 額度少(D4 已迴避)。
3. C 合併偏袒自家稿／定調 → 合併須注明各點出處(`sources`)，A 首棒專查被漏掉的 A 稿要點。

### B0.6 待 user 決定

1. A 側 `gemini-pro-orchestrator*` 是否列入選項：1A 排除(推薦，非單一模型行為難預期)｜1B 列入
2. 預檢: 2A 只比對清單(推薦，零額度)｜2B 每側試打 1 次極短 prompt(多 2 次額度，保證可呼叫)
3. 挑選四原則(等級對等、依難度升降、C 側不弱於 A、不經 agy 呼 Claude)當選項附註: 3A 顯示(推薦)｜3B 不顯示

### B0.7 啟動流程(D9 細化；草稿，2026-12-02 09:58；**定案＋V1～V6 實測通過前禁切 [build]**)

```
0. 觸發  `[會審] <題目>`；可選帶 `C=<model>/<effort> A=<agy id>`，已帶者略過對應步驟
1. 清單  script 零 token 取: A 側 `agy models` 即時解析(過濾 `claude-*`，D4)；C 側無列模型指令(待 V4)，列 `--help` 所示別名 fable/opus/sonnet＋允許自填全名
2. 選模型 編號選項(1A/1B…)；Claude Code 可用選單工具，其他宿主純文字編號；**禁**預選
3. 選強度 C 側 `--effort` low|medium|high|xhigh|max(各模型實支援待 V3)；A 側強度嵌於 id 後綴 → 先選家族(Neon/Carbon/Hydrogen)再選該家族實有後綴，**不**另傳 `--effort`(並用行為待 V2)
4. 確認  顯示題目、兩側模型＋強度、預估 5～9 次呼叫 → user 確認才啟動
5. 預檢  script 驗參數在清單內，不合即退(方式待 user 決定)
```

- 開工前驗證(結果記 `COMPONENT_MAP.md` §4)：V1 `agy models` tab 分隔可穩定解析(09:57 已見，待多次確認)；V2 A 側 id 後綴＋`--effort` 並用誰生效；V3 C 側各模型支援哪些 effort；V4 `claude` 有無列模型指令；V5 錯誤 model/effort 時兩 CLI 是否非零退出；V6 `agy` 當主 session 時編號選項可用。
- 待 user 決定: 見 B0.6。

### B1. 架構決策(已定案後鎖定,建置/維運階段不得改)

| # | 決策 | 理由 | 狀態 |
|---|------|------|------|
| D1 | 封裝為第 3 支 skill `agent-council`(`[會審]` 觸發＋`council.sh`)，置母倉 `skills/`(落地位置待 build 前確認) | 各倉共用、可寫 test；代價＝skill 清單常駐 token | 已定案(user 2026-12-02 選 1A) |
| D2 | 會審(user 觸發＋跨模型＋全新 context)可兼作 §2.1 審閱 | 省另開 session；**須先修憲**(見 B0.4)，修憲生效前不得使用 | 已定案(user 2026-12-02 選 2B)，待修憲 |
| D3 | 最終合併由中型模型之一負責，非堪用模型 | 品質優先，接受每題多 1 次額度 | 已定案(user 2026-12-02 選 3B) |
| D4 | 雙 CLI 分流串接: Claude 側一律 `claude -p`(Claude 訂閱)；Gemini 側 `agy -p` **僅選 Gemini 模型**，禁經 `agy` 呼 Claude 模型；稿件由 script 落檔互傳 | user 2026-12-02 告知 `agy` 內 Claude 額度很少 | 已定案(user 2026-12-02) |
| D5 | 合併者固定 Claude 側(`claude -p`)；第 2 步合併 prompt 須於 `sources` 逐點標註出處(`claude|gemini|both`)、不得省略任一方論點（issue 紀錄與未解分歧由後續接力與 script 組裝的 `final` 保留） | Claude 訂閱額度穩、判準一致；偏袒風險由 `sources` 標出處＋A 首棒查漏抑制 | 已定案(user 2026-12-02 選 1A；09:14 選 1A 對齊 D8) |
| D6 | 本地 Qwen 暫不納入會審 | 先跑通雙雲，降低複雜度與 mini KV 限制干擾 | 已定案(user 2026-12-02 選 2A) |
| D7 | 原型先做於本 dir(`Model_Council/`)，穩定後依 D1 搬母倉 `skills/agent-council/`(搬遷需 user 授權＋母倉待審先處理) | 不碰母倉未結待審；代價＝最後搬一次 | 已定案(user 2026-12-02 選 3A) |
| D9 | 會審 C、A 模型＋強度每次由 user 手挑：觸發後先選模型、再選強度；script 必填參數、無預設，主 session 只列選項不代選 | 廠商約每月改版改名，寫死需 2～3 週改一次 skill | 已定案(user 2026-12-02 09:53；09:55 補強度與兩段選項) |
| D8 | 會審單一流程: A、C 盲抽 → C 合併 v1 → A/C 交替審改；連續 2 棒(雙方各 1)無 blocking 即收斂；無異議＝無 blocking 且未改稿(suggest 只列不套用)；改回對方修改須新 blocking；每棒只給當前稿＋上棒 issues；滿 3 輪(6 棒)未過則停並交 user 裁決(B0.1) | 雙稿保留多樣性、C 合併後單稿好追；上限防無限互審、卡關交真人 | 已定案(user 2026-12-02 09:01 改裁＋09:03 選 1A 補 3 規則；原 08:58 2A 雙模式作廢) |

### B2. 短期目標(本週)

- [x] 4A 執行（2026-12-02 完成）: ①母倉／`CLI_IDE_Setting`／`MAC` 三處待審全通過 ②D2 寫入母倉 `修憲提案.md`（`e21120f`）③`ko-cli` 拆立獨立私有倉 `lee18-in/ko-cli`（`5ad0324`）並於 `ko-cli`／`CLI_IDE_Setting`／`MAC` 完成反向登記
- [ ] B0.7 啟動流程定案＋V1～V6 實測(開工閘門)
- [ ] user 切 [build] 後開工(首項 CLI 實測)
- [ ] 實測 CLI: plan 模式擋寫檔、`--json-schema` 生效、單次額度消耗，記 `COMPONENT_MAP.md` §4

### B3. 中期目標(本月)

- [ ] [build] 本 dir 原型 `council.sh`＋3 份 schema＋prompt 範本＋temp 回歸 test
- [ ] D2 修憲提案 → 修憲草案

### B4. 長期目標

- [ ] `agent-council` skill 化並經 `install_local_skills.sh` 部署各機
- [ ] D2 修憲生效後啟用審閱模式(B0.1 第 7 步)

## C. 交接日誌(只追加,不刪改;最新在最上,每筆一個小節)

<!-- 規則見 AGENTS.md §0/§2；標題：### YYYY-MM-DD HH:MM [階段] <工具>；欄：完成了什麼/驗證方式/下一個 agent 該做什麼/地雷警告 -->

### 2026-12-02 09:58 [plan] Claude Code (Opus 5.5)

- 完成了什麼: user 要求啟動流程先設計＋驗證才開工 → 新增 B0.7 草稿(觸發→清單→選模型→選強度→確認→預檢)、V1～V6 驗證清單、B2 開工閘門、B0.6 三待決項；實查 `agy models`／兩 CLI `--help` 寫入 `COMPONENT_MAP.md` §3(A 側強度嵌 id 後綴、C 側 `--effort`＋別名)；〈D〉移新建 `ARCHIVE.md` 防破 16 KB。
- 驗證方式: `agy models`、`claude --help`、`agy --help` 實際輸出；`git diff --check`；`wc -c`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff f73a8af..HEAD -- Model_Council` 核 `COMPONENT_MAP.md` §3 新增 CLI 事實與實查輸出相符、`ARCHIVE.md` 搬移無遺失。等待 new session（或 /clear 清空 context，建議換模型）審閱；之後待 user 裁 B0.6 三項並跑 V1～V6。
- 地雷警告: 仍 `[plan]`；三倉均未 `push`。

### 2026-12-02 09:53 [plan] Claude Code (Opus 5.5)

- 完成了什麼: user 問會審如何挑模型並看流程模擬；回覆指出 B0 未定模型。user 09:53 裁定 D9：每次人手挑 C、A 模型(理由: 廠商每月改版改名，寫死需頻繁改 skill)；後補強度亦手挑、觸發後兩段選項(先模型後強度)；寫入 B0 角色、B0.3 參數／觸發互動、B1 D9。覆寫基準 `f73a8af`；09:36/09:38 舊日誌壓入〈D〉防破 16 KB。僅動本檔(免審)。
- 驗證方式: `hooksPath=scripts/hooks`；`git diff --check`；`wc -c` < 16 KB。
- 下一個 agent 該做什麼: 待 user 切 `[build]` 跑首項 CLI 實測（含巢狀啟動），實作時依 D9 模型＋強度必填無預設，並查 Claude 側強度旗標。
- 地雷警告: 仍 `[plan]`；三倉均未 `push`。

### 2026-12-02 09:49 [plan] Antigravity (Gemini 4 Neon)

- 完成了什麼: new session 跨模型審 `ko-cli` `ac97231..4bb9333`（§4 M5 筆電條件 1 行）**通過**，並依 user 09:48 選 `1A 2B` 授權寫入該倉結案（`e53fa57`）；覆寫本 dir 基準 `35b407c`；壓縮 `09:17`/`09:24` 兩筆已結案舊日誌入〈D〉（防本檔破 16 KB）。本 dir 僅動本檔（免審），依 `2B` 暫維持 `[plan]`。
- 驗證方式: `hooksPath=scripts/hooks`；對照 `16b1d1a^:CLI_IDE_Setting/COMPONENT_MAP.md:68` 與 `ko_app.py`；`ko-cli` `unittest` 64/64 OK；確認母倉／`CLI_IDE_Setting`／`MAC`／`Model_Council`／`ko-cli` 五處均無待審；`git diff --check` 與 bytes 量測低於上限。
- 下一個 agent 該做什麼: 全倉待審已清空；待 user 指示切 `[build]` 跑首項 CLI 實測（含巢狀啟動），或指示推送三倉本地 commit。
- 地雷警告: 仍 `[plan]`；三倉（母倉、`Development_Learning_Notes`、`ko-cli`）均未 `push`。

### 2026-12-02 09:46 [plan] Claude Code (Opus 5.5)

- 完成了什麼: new session(/clear)審他倉補件，user 09:45 選 1A 2B 授權寫入：`ko-cli` `5ad0324..ac97231` 通過（記於 `4bb9333`，順補 M5 筆電條件 1 行待該倉審）；`CLI_IDE_Setting` `f85e73b..4a82cc9` 通過（`2cd4861`）；`Development_Learning_Notes` 根 `README.md` 刪舊 `ko-cli/` 列（`262c53f`，免審）。本 dir 僅動本檔。
- 驗證方式: `ko-cli` unittest 64 OK、紅線逐條對 `16b1d1a^` 原文與 code；`grep` 殘留路徑無死連結；各倉 `git diff --check` 過。
- 下一個 agent 該做什麼: `ko-cli` 由 new session 審 `ac97231..4bb9333`（§4 M5 1 行）；本 dir 待 user 切 `[build]` 跑 CLI 實測（含巢狀啟動）。
- 地雷警告: 仍 `[plan]`；三倉均未 `push`。

## D. 已封存結論(自〈交接日誌〉壓縮搬入,唯讀)

<!-- 專案技術脈絡（建置指令、測試指令、程式碼慣例）自 v10 起一律記載於同目錄的 COMPONENT_MAP.md（見 AGENTS.md §0）。 -->

- 2026-12-02 08:30～09:38 建倉、D1～D8 定案與多輪審閱 → 已移 `ARCHIVE.md` §1。
