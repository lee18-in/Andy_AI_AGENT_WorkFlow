# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態(每次交接必更新)

- 目前階段: plan
- 最後更新: 2026-12-02 09:07 / 當時階段: plan
- 交接基準 commit: 7ecd8ea Merge remote-tracking branch 'origin/main'
  (接手時填,工作期間不再更動;HEAD 領先本欄屬正常。禁止改填本次 commit hash,見 AGENTS.md §2)
- 進行中任務: §2.1 審 `7ecd8ea..e817909` 不通過（未代修），待 user 裁決修補 B0.2 與 D5 後送審；未執行 4A 或切 `[build]`
- 阻塞點: 待審未過 `7ecd8ea..e817909 -- Model_Council`（09:07 審不過：①B0.2 `final` schema 殘留模型語意欄位，矛盾「script 組、不呼模型」；②D5 仍寫「合併引用 issue id／分歧表」，矛盾 D8 第 2 步合併無 issue id），待 user 裁決。

## B. 規劃(規劃階段 [plan] 專屬區;狀態: 草稿 | 已定案)

### B0. 目標與角色(草稿，2026-12-02 08:40 依 D1～D4＋CLI 實查重構；08:58 依 D5～D8 修訂；09:01 依 user 改裁 D8 重寫流程)

- 目標: 一題由 Claude、Gemini 兩中型模型先各自盲抽、C 合併成一稿，再接力審改至雙方無異議；結論寫回現有工作流。D2 修憲生效後，同機制兼作 §2.1 commit 審閱。
- 角色:
  - **主 session**: 任一互動工具；寫 brief、啟動 script、把 final 寫回目標倉記憶、commit。**唯一可寫 repo 者**；**不**分發、**不**合併。
  - **C(Claude 側)**: `claude -p`(Claude 訂閱，D4)。
  - **A(Gemini 側)**: `agy -p` 僅 Gemini 4 系模型(D4；禁經 `agy` 呼 Claude)。
  - **合併者**: 固定 C(D3＋D5)。
  - **本地 Qwen**: 暫不納入(D6)；雙雲跑通後再議。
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

### B0.2 輸出契約(JSON schema，經 `--json-schema` 強制)

- draft: `{conclusion, rationale[], risks[], unverified[]}`
- 審改(每棒): `{issues:[{id, severity: blocking|suggest, target, reason}], changes:[{issue_id, change}], draft:{同 draft}}`；每筆 change **須**對應 blocking issue_id；suggest **禁**套用；無 blocking **禁**改稿。
- final: `{consensus[], disagreements:[{topic, claude, gemini, recommend}], recommendation, open_questions[]}`
- merge(C 合併 v1): 同 draft 加 `sources:[{point, from: claude|gemini|both}]`。
- final 由 script 組，非模型輸出。停止判定看連續 2 棒「blocking==0 且 changes 空」；schema 驗證失敗＝該呼叫失敗。

### B0.3 執行環境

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

（原 1、2 已裁 → D5、D6）
（原 3 已裁 → D7）
（原 4 已裁: user 2026-12-02 08:43 選 4A → 見 B2 第 1 項）
（接力流程已裁: user 2026-12-02 08:58 選 2A → D8；09:01 user 改裁為盲抽→C 合併→接力，D8 已改寫）

### B1. 架構決策(已定案後鎖定,建置/維運階段不得改)

| # | 決策 | 理由 | 狀態 |
|---|------|------|------|
| D1 | 封裝為第 3 支 skill `agent-council`(`[會審]` 觸發＋`council.sh`)，置母倉 `skills/`(落地位置待 build 前確認) | 各倉共用、可寫 test；代價＝skill 清單常駐 token | 已定案(user 2026-12-02 選 1A) |
| D2 | 會審(user 觸發＋跨模型＋全新 context)可兼作 §2.1 審閱 | 省另開 session；**須先修憲**(見 B0.4)，修憲生效前不得使用 | 已定案(user 2026-12-02 選 2B)，待修憲 |
| D3 | 最終合併由中型模型之一負責，非堪用模型 | 品質優先，接受每題多 1 次額度 | 已定案(user 2026-12-02 選 3B) |
| D4 | 雙 CLI 分流串接: Claude 側一律 `claude -p`(Claude 訂閱)；Gemini 側 `agy -p` **僅選 Gemini 模型**，禁經 `agy` 呼 Claude 模型；稿件由 script 落檔互傳 | user 2026-12-02 告知 `agy` 內 Claude 額度很少 | 已定案(user 2026-12-02) |
| D5 | 合併者固定 Claude 側(`claude -p`)；合併 prompt 須逐條引用 issue id、分歧表不得省略 | Claude 訂閱額度穩、判準一致；偏袒風險以引用規則抑制 | 已定案(user 2026-12-02 選 1A) |
| D6 | 本地 Qwen 暫不納入會審 | 先跑通雙雲，降低複雜度與 mini KV 限制干擾 | 已定案(user 2026-12-02 選 2A) |
| D7 | 原型先做於本 dir(`Model_Council/`)，穩定後依 D1 搬母倉 `skills/agent-council/`(搬遷需 user 授權＋母倉待審先處理) | 不碰母倉未結待審；代價＝最後搬一次 | 已定案(user 2026-12-02 選 3A) |
| D8 | 會審單一流程: A、C 盲抽 → C 合併 v1 → A/C 交替審改；連續 2 棒(雙方各 1)無 blocking 即收斂；無異議＝無 blocking 且未改稿(suggest 只列不套用)；改回對方修改須新 blocking；每棒只給當前稿＋上棒 issues；滿 3 輪(6 棒)未過則停並交 user 裁決(B0.1) | 雙稿保留多樣性、C 合併後單稿好追；上限防無限互審、卡關交真人 | 已定案(user 2026-12-02 09:01 改裁＋09:03 選 1A 補 3 規則；原 08:58 2A 雙模式作廢) |

### B2. 短期目標(本週)

- [ ] 4A 執行: 依序審 ①母倉 `4586a00..HEAD`(macOS Bash 3.2 修補，跑全套 test) ②`Development_Learning_Notes/CLI_IDE_Setting` 頂筆 23:57 ③同 repo `MAC` 頂筆 23:00～23:01；各依該 dir 憲法 §2.1 記結論，通過後才寫 D2 修憲提案(母倉 `修憲提案.md`)與對側反向登記(user 已授權 1A/2A)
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

### 2026-12-02 09:07 [plan] Antigravity (Gemini 4 Neon)

- 完成了什麼: 審 `7ecd8ea..e817909 -- Model_Council` **不通過**（未代修，留基準 `7ecd8ea`）。過：08:47 指正項(`COMPONENT_MAP.md` §0/§3、`README.md`、D2/D4/B0 標題)全修妥；Branch A 骨架 clean；D8 呼叫數與收斂邏輯自洽。**不過**（D8 改寫遺留 2 矛盾）：①B0.2 `final` 仍列舊版模型欄位 `{consensus, disagreements[{..,recommend}], recommendation, open_questions}`，但 B0.1/B0.2 規定 script 組 `final`、不呼模型，上游無此欄位；②B1 D5 仍寫「合併 prompt 引 issue id／分歧表」，但 D8 合併在盲抽後第 2 步尚無 issue id（防偏袒已改 `sources`＋A 首棒查漏）。另本檔已 ~15.4 KB，下次易破 16 KB。
- 驗證方式: `hooksPath=scripts/hooks`；`cmp AGENTS.md ../AGENTS.md` IDENTICAL；`workflow_scan.py` clean；`diff --stat/--check` 過；逐行核 `32a9ea5..HEAD` 與 B0/B1/COMPONENT_MAP/README；量測 bytes。
- 下一個 agent 該做什麼: 待 user 裁決後修補 B0.2 `final` schema 與 B1 D5，順手減重 `LLM_MEMORY.md`，再送新 session 審 `7ecd8ea..HEAD -- Model_Council`；審過前勿跑 4A 或切 `[build]`。
- 地雷警告: 仍 `[plan]`；基準維持 `7ecd8ea`；未 `push`。

### 2026-12-02 08:58 [plan] Claude Code (Opus 5.5)

- 完成了什麼: 新 session 複審 `7ecd8ea..292c787` 同判不通過(實跑 `agy models` 確認 Carbon 無 xhigh)；user 選 1A 修補：`COMPONENT_MAP.md` §0、`README.md` 改為 C 合併、主 session 不分發不合併；§3 Carbon 改 low～high；D2 去 `(B0.4-1)`、D4 歸位、B0 標題補 D5～D8。D8 經 user 09:01 改裁：A、C 盲抽→C 合併→A/C 交替審改，雙方各 1 棒無 blocking 即收斂，滿 3 輪未過停下交 user；09:03 user 選 1A 補: 無異議須未改稿、改回須新 blocking、每棒輸入瘦身；09:05 選 2A 補: 禁接續旗標、主 session 只讀 final.md、附件 >50 KB(暫定)改摘要；B0/B0.1/B0.2/B0.5 改寫。
- 驗證方式: 未驗證(純計畫文字)；`agy models` 實查 Carbon 僅 low/medium/high。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 7ecd8ea..HEAD -- Model_Council`，核 08:47 指出兩矛盾＋小瑕疵已修、D8 與 B0.1/B0.2/COMPONENT_MAP §0/§2 一致。審過後執行 B2 第 1 項(4A)。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 仍 `[plan]`；基準維持 `7ecd8ea`(未通過審閱不覆寫)；未 `push`。

### 2026-12-02 08:47 [plan] Antigravity (Gemini 4 Neon)

- 完成了什麼: 審 `7ecd8ea..292c787 -- Model_Council` **不通過**（未代修，留原基準 `7ecd8ea`）。過：Branch A 骨架（`AGENTS.md`＝母倉 v19、僅 6 檔、`workflow_scan` clean）、§1.1 跨 repo／§3 CLI 實查相符、B 區符 D1～D7 與 4A。**不過**：①`COMPONENT_MAP.md` §0 仍寫「堪用模型分發…合併」，矛盾 B0/D3/D5；②`README.md` 仍寫「主 session 合併」。小瑕疵：§3 `Carbon` 無 `xhigh`；D2 殘留 `(B0.4-1)`、B0 標題缺 D5～D7、D4 排末。
- 驗證方式: `hooksPath=scripts/hooks`；`cmp AGENTS.md ../AGENTS.md` IDENTICAL；`workflow_scan` clean；`diff --stat/--check` 過；核母倉與 `CLI_IDE_Setting`/`MAC` 記憶檔＋`remote -v`；實跑 `which gemini`/`agy`/`claude` help 與 `agy models`。
- 下一個 agent 該做什麼: 待 user 裁決後修 `COMPONENT_MAP.md` §0、`README.md`（順修小瑕疵），送新 session 審 `7ecd8ea..HEAD -- Model_Council`；審過前勿跑 4A 或切 `[build]`。
- 地雷警告: 仍 `[plan]`；未 `push`；原基準 `7ecd8ea` 未覆寫。

### 2026-12-02 08:43 [plan] Claude Code (Opus 5.5)

- 完成了什麼: 建 `Model_Council/` 子工作流；user 裁定 D1～D7(skill 化/修憲後兼審閱/Claude 側合併/雙 CLI 分流/暫不用本地 Qwen/原型先做本 dir)；B 區依 CLI 實查重構(角色/流程/JSON 契約/執行環境/風險)；`COMPONENT_MAP.md` 串 `CLI_IDE_Setting`/`MAC` 契約與 CLI 實況。user 選 4A(先審三處待審再寫母倉修憲提案＋對側登記)。
- 驗證方式: `agy --help`/`agy models`/`claude --help`(2.1.311)/`which gemini`(not found) 實查；`cmp` 本 dir `AGENTS.md`＝母倉；他 repo 已 `pull --ff-only` 至 `1c2c5ad` 後讀；計畫本身未驗證。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 7ecd8ea..HEAD -- Model_Council`，核 Branch A 骨架、`COMPONENT_MAP.md` §1.1/§3 跨 repo 事實有實查依據、B 區與 D1～D7 一致。審過後執行 B2 第 1 項(4A)。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 本 dir 仍 `[plan]`，禁寫 code；未改母倉與他 repo；全部僅本地 commit 未 push。

### 2026-12-02 08:30 [plan] Claude Code (Opus 5.5)

- 完成了什麼: 依 user 指示於母倉下建子工作流 `Model_Council/`(Branch A Online)：`AGENTS.md`(v19，與母倉逐 byte 一致)、`CLAUDE.md`/`GEMINI.md`、本檔、`COMPONENT_MAP.md`、`README.md`；B 區寫入會審流程草稿與 3 項待決。
- 驗證方式: `cmp Model_Council/AGENTS.md AGENTS.md` IDENTICAL；hook 沿用母倉 `core.hooksPath=scripts/hooks`(未另裝)；流程本身未驗證。
- 下一個 agent 該做什麼: 本次改動需要審閱：新建子工作流骨架(`AGENTS.md`/`COMPONENT_MAP.md` 等)是否符 Branch A。另待 user 裁定 B0.3 三題後定案 B1。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 子 dir 為獨立管轄，交接不寫入母倉 `LLM_MEMORY.md`；母倉頂筆 `4586a00..HEAD` 待審仍未結，與本 dir 無關。

## D. 已封存結論(自〈交接日誌〉壓縮搬入,唯讀)

<!-- 專案技術脈絡（建置指令、測試指令、程式碼慣例）自 v10 起一律記載於同目錄的 COMPONENT_MAP.md（見 AGENTS.md §0）。 -->
