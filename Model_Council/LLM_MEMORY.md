# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態(每次交接必更新)

- 目前階段: plan
- 最後更新: 2026-12-02 08:30 / 當時階段: plan
- 交接基準 commit: 7ecd8ea Merge remote-tracking branch 'origin/main'
  (接手時填,工作期間不再更動;HEAD 領先本欄屬正常。禁止改填本次 commit hash,見 AGENTS.md §2)
- 進行中任務: 初始化專案與 AI Agent 工作流；規劃「模型會審」(堪用模型分發→Claude/Gemini 中型模型多次抽卡互審→合併) 工作流
- 阻塞點: 無

## B. 規劃(規劃階段 [plan] 專屬區;狀態: 草稿 | 已定案)

### B0. 目標與約束(草稿)

- 目標: 一道題目用 2 個中型模型(Claude 系 + Gemini 系)多次抽卡＋交叉審，收斂出單一結論，再由堪用模型寫回現有工作流。
- 資源: user 持 Claude、Gemini 長期訂閱；呼叫走 `claude -p`／`gemini -p` headless(吃訂閱額度，不用 API key)。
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

### B0.3 待 user 決定

1. 封裝形式: 1A(推薦) 新增第 3 支 skill `agent-council`(`[會審]`＋`council.sh`)，各倉共用可寫 test，缺點佔 skill 清單常駐 token；1B 僅本 dir script，較輕但他倉不可用。
2. 會審可否兼作 §2.1 審閱: 2A(推薦) 否，§2.1 禁寫碼 agent 委派審閱，屬灰色地帶需修憲；2B 是，另送 `修憲提案.md` 明訂「user 觸發＋跨模型＋全新 context」視同 new session。
3. 合併者: 3A(推薦) 堪用模型(前提固定格式)；3B 中型模型之一，品質較高但多耗 1 次額度。

### B1. 架構決策(已定案後鎖定,建置/維運階段不得改)

| # | 決策 | 理由 | 狀態 |
|---|------|------|------|

### B2. 短期目標(本週)

- [ ] user 裁定 B0.3 三題
- [ ] 實測 `claude -p`／`gemini -p` 唯讀模式旗標與訂閱額度行為，結果記 `COMPONENT_MAP.md`

### B3. 中期目標(本月)

- [ ] 依裁定定案 B1 後切 [build] 實作 `council.sh` 與格式 prompt

### B4. 長期目標

- [ ]

## C. 交接日誌(只追加,不刪改;最新在最上,每筆一個小節)

<!-- 規則見 AGENTS.md §0/§2；標題：### YYYY-MM-DD HH:MM [階段] <工具>；欄：完成了什麼/驗證方式/下一個 agent 該做什麼/地雷警告 -->

### 2026-12-02 08:30 [plan] Claude Code (Opus 5.5)

- 完成了什麼: 依 user 指示於母倉下建子工作流 `Model_Council/`(Branch A Online)：`AGENTS.md`(v19，與母倉逐 byte 一致)、`CLAUDE.md`/`GEMINI.md`、本檔、`COMPONENT_MAP.md`、`README.md`；B 區寫入會審流程草稿與 3 項待決。
- 驗證方式: `cmp Model_Council/AGENTS.md AGENTS.md` IDENTICAL；hook 沿用母倉 `core.hooksPath=scripts/hooks`(未另裝)；流程本身未驗證。
- 下一個 agent 該做什麼: 本次改動需要審閱：新建子工作流骨架(`AGENTS.md`/`COMPONENT_MAP.md` 等)是否符 Branch A。另待 user 裁定 B0.3 三題後定案 B1。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 子 dir 為獨立管轄，交接不寫入母倉 `LLM_MEMORY.md`；母倉頂筆 `4586a00..HEAD` 待審仍未結，與本 dir 無關。

## D. 已封存結論(自〈交接日誌〉壓縮搬入,唯讀)

<!-- 專案技術脈絡（建置指令、測試指令、程式碼慣例）自 v10 起一律記載於同目錄的 COMPONENT_MAP.md（見 AGENTS.md §0）。 -->
