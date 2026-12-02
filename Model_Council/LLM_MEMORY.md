# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態(每次交接必更新)

- 目前階段: plan
- 最後更新: 2026-12-02 08:39 / 當時階段: plan
- 交接基準 commit: 7ecd8ea Merge remote-tracking branch 'origin/main'
  (接手時填,工作期間不再更動;HEAD 領先本欄屬正常。禁止改填本次 commit hash,見 AGENTS.md §2)
- 進行中任務: 初始化專案與 AI Agent 工作流；規劃「模型會審」(堪用模型分發→Claude/Gemini 中型模型多次抽卡互審→合併) 工作流
- 阻塞點: 待審 `7ecd8ea..3e29b53`(本 dir 子工作流骨架：`AGENTS.md`/`COMPONENT_MAP.md` 等是否符 Branch A)，等待 new session 審閱或 user 簽結。

## B. 規劃(規劃階段 [plan] 專屬區;狀態: 草稿 | 已定案)

### B0. 目標與約束(草稿)

- 目標: 一道題目用 2 個中型模型(Claude 系 + Gemini 系)多次抽卡＋交叉審，收斂出單一結論，再由堪用模型寫回現有工作流。
- 資源: user 持 Claude、Gemini 長期訂閱；呼叫走 `claude -p`／`agy -p` headless(本機無 `gemini` CLI，見 B0.3；預期吃訂閱額度，未驗)。
- 硬約束: 相容母倉憲法(`AGENTS.md` v19)，**不修憲**；hook、§1 階段權限、§2.1 審閱流程原樣適用。

### B0.1 流程草案(草稿)

```
user 出題
 0. 主 session(堪用模型): 讀三檔 → 寫 brief.md(題目/限制/驗收標準/相關 file 清單)
 1. 盲抽: script 平行分發，Claude 中型、Gemini 中型各自獨立出初稿(互不看)
 2. 交叉審: A 審 B、B 審 A，只列問題(編號＋阻斷/建議＋理由)
 3. 修稿: 各自僅回應被指問題
 4. 收斂: 無新阻斷問題即停；上限 2 輪
 5. 合併: 主 session 產 final.md(共識/分歧表/推薦) → 摘要寫入目標倉 LLM_MEMORY〈B〉
 6. user 拍板〈已定案〉→ 切 [build] → 照常 commit＋§2.1 new session 審閱
```

- 分發: 由 script 執行(零 token、確定性)，**禁**用模型分發。
- 中型模型一律唯讀(唯讀/plan 權限模式)，禁改 repo、禁 commit。
- 中間產物放 repo 外 temp dir(如 `/tmp/council/<題目>/`)，合併後刪，守 §2 temp 規則；僅 `LLM_MEMORY.md` 摘要進 commit。
- 固定輸出格式: 稿＝「結論/理由/風險/待驗證點」；審＝「問題編號＋嚴重度」，使合併近乎機械整理。
- 成本: 每題約 6～8 次呼叫；僅用於架構設計、難解 bug，小修禁開。

### B0.2 憲法相容判讀(草稿)

- 本流程交叉審＝「草稿互審」，**不等於** §2.1 commit 審閱；build 後仍需 new session 審。
- 不違 D40(否決 `[審]` skill 理由＝與 §2.1 雙份維護)：本流程不觸 §2.1。

### B0.3 CLI 實況修正(2026-12-02 `--help` 實查，見 `COMPONENT_MAP.md` §3)

- 本機**無 `gemini` CLI**；Gemini 系經 `agy`(Antigravity `1.5.21`) 呼叫，`agy models` 同時列 Gemini 4 與 Claude 系 → 流程第 1～3 步改 `agy -p --model <id>` 為 Gemini 側、`claude -p --model <id>` 為 Claude 側。
- 唯讀: `agy --mode plan`、`claude --permission-mode plan`(旗標存在，實效未驗)。
- 結構化輸出: 兩者皆有 `--output-format json` 與 `--json-schema` → 固定格式可用 schema 強制，不靠 prompt。
- 候選第 3 抽卡源(草稿，未定): mini 本地 Qwen 經 router `:8080`／`claude-local`／區網 `ko [m]`，零額度但 KV 受登入級限制，見 `COMPONENT_MAP.md` §1 跨目錄連動。

### B0.4 待辦(依 B1 定案)

1. D2 修憲: 須於母倉 `../修憲提案.md` 登記提案 → **改母倉檔需 user 授權**，未授權前 D2 僅限規劃，不得當 §2.1 審閱使用。
2. 對側登記: `Development_Learning_Notes/{CLI_IDE_Setting,MAC}` 為他 repo，反向登記本 dir 需 user 授權。

### B1. 架構決策(已定案後鎖定,建置/維運階段不得改)

| # | 決策 | 理由 | 狀態 |
|---|------|------|------|
| D1 | 封裝為第 3 支 skill `agent-council`(`[會審]` 觸發＋`council.sh`)，置母倉 `skills/`(落地位置待 build 前確認) | 各倉共用、可寫 test；代價＝skill 清單常駐 token | 已定案(user 2026-12-02 選 1A) |
| D2 | 會審(user 觸發＋跨模型＋全新 context)可兼作 §2.1 審閱 | 省另開 session；**須先修憲**(B0.4-1)，修憲生效前不得使用 | 已定案(user 2026-12-02 選 2B)，待修憲 |
| D3 | 最終合併由中型模型之一負責，非堪用模型 | 品質優先，接受每題多 1 次額度 | 已定案(user 2026-12-02 選 3B) |
| D4 | 雙 CLI 分流串接: Claude 側一律 `claude -p`(Claude 訂閱)；Gemini 側 `agy -p` **僅選 Gemini 模型**，禁經 `agy` 呼 Claude 模型；稿件由 script 落檔互傳 | user 2026-12-02 告知 `agy` 內 Claude 額度很少 | 已定案(user 2026-12-02) |

### B2. 短期目標(本週)

- [ ] user 裁定 B0.3 三題
- [ ] 實測 `claude -p`／`gemini -p` 唯讀模式旗標與訂閱額度行為，結果記 `COMPONENT_MAP.md`

### B3. 中期目標(本月)

- [ ] 依裁定定案 B1 後切 [build] 實作 `council.sh` 與格式 prompt

### B4. 長期目標

- [ ]

## C. 交接日誌(只追加,不刪改;最新在最上,每筆一個小節)

<!-- 規則見 AGENTS.md §0/§2；標題：### YYYY-MM-DD HH:MM [階段] <工具>；欄：完成了什麼/驗證方式/下一個 agent 該做什麼/地雷警告 -->

### 2026-12-02 08:36 [plan] Claude Code (Opus 5.5)

- 完成了什麼: user 裁定 1A/2B/3B 寫入 B1(D1～D3)，08:39 補 D4(雙 CLI 分流，`agy` 禁呼 Claude)；串接 `Development_Learning_Notes/{CLI_IDE_Setting,MAC}` 相關契約入 `COMPONENT_MAP.md` §1/§3；`--help` 實查發現本機無 `gemini` CLI、改走 `agy`，修正流程於 B0.3。
- 驗證方式: `agy --help`／`agy models`／`claude --help`／`claude --version`(2.1.311)／`which gemini`(not found) 實查；他 repo 內容僅讀本機 clone(落後 `origin/main` 1 commit，該 commit 只增 `ko-cli-deploy-guide.md` 等，已 `git show` 讀)。
- 下一個 agent 該做什麼: 本次改動需要審閱：`COMPONENT_MAP.md` §1/§3 新增跨 repo 事實是否皆有實查依據。另待 user 授權 B0.4 兩項(母倉修憲提案、對側反向登記)。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 前筆待審已下壓〈阻塞點〉；未改他 repo、未改母倉。

### 2026-12-02 08:30 [plan] Claude Code (Opus 5.5)

- 完成了什麼: 依 user 指示於母倉下建子工作流 `Model_Council/`(Branch A Online)：`AGENTS.md`(v19，與母倉逐 byte 一致)、`CLAUDE.md`/`GEMINI.md`、本檔、`COMPONENT_MAP.md`、`README.md`；B 區寫入會審流程草稿與 3 項待決。
- 驗證方式: `cmp Model_Council/AGENTS.md AGENTS.md` IDENTICAL；hook 沿用母倉 `core.hooksPath=scripts/hooks`(未另裝)；流程本身未驗證。
- 下一個 agent 該做什麼: 本次改動需要審閱：新建子工作流骨架(`AGENTS.md`/`COMPONENT_MAP.md` 等)是否符 Branch A。另待 user 裁定 B0.3 三題後定案 B1。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 子 dir 為獨立管轄，交接不寫入母倉 `LLM_MEMORY.md`；母倉頂筆 `4586a00..HEAD` 待審仍未結，與本 dir 無關。

## D. 已封存結論(自〈交接日誌〉壓縮搬入,唯讀)

<!-- 專案技術脈絡（建置指令、測試指令、程式碼慣例）自 v10 起一律記載於同目錄的 COMPONENT_MAP.md（見 AGENTS.md §0）。 -->
