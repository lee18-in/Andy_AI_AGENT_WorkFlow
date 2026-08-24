# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態(每次交接必更新)

- 目前階段: [plan / build / maintain 擇一;僅使用者可改]
- 最後更新: YYYY-MM-DD HH:MM / 當時階段: [plan / build / maintain]
- 交接基準 commit: <接手當下 HEAD 的 hash 前 7 碼> <訊息>
  (接手時填,工作期間不再更動;HEAD 領先本欄屬正常。禁止改填本次 commit 的雜湊,見 AGENTS.md §2)
- 進行中任務: <一句話>
- 阻塞點: <無 / 描述>

<!-- 「交接基準 commit」填寫說明:
     接手時填入當下 HEAD,語意為「我接手時專案停在哪」,工作期間不再更動。
     不要試圖改填本次即將產生的 commit hash——本欄位寫進 LLM_MEMORY.md 的時間點
     必然早於本次 commit 產生(hash 由完整內容算出,含這個欄位本身),
     要求填本次 hash 在數學上不可能正確。
     固定不動還有一個好處:下一手用 `git diff <交接基準 commit>..HEAD` 就能一次看完
     前一手做的所有 commit,不是只看得到最後一筆。 -->

## B. 規劃(規劃階段 [plan] 專屬區;狀態: 草稿 | 已定案)

### B1. 架構決策(已定案後鎖定,建置/維運階段不得改)

| # | 決策 | 理由 | 狀態 |
|---|------|------|------|

### B2. 短期目標(本週)

- [ ]

### B3. 中期目標(本月)

- [ ]

### B4. 長期目標

- [ ]

## C. 交接日誌(只追加,不刪改;最新在最上,每筆一個小節)

<!-- 新條目寫法(規則見 AGENTS.md〈交接日誌書寫規範〉):
1. 先重新讀取本檔最新內容,確認插入位置在目前最上方那筆之上,時間戳需晚於它。
2. 時間戳用系統指令實際取得,不要憑印象填。
3. 同一工作階段的連續小修改,更新最上方那筆即可,不必新增。
4. 複製下方結構,插入在本註解下方:

### YYYY-MM-DD HH:MM [plan / build / maintain 擇一] 使用工具: <agent 名稱>

- 完成了什麼:
- 下一個 agent 該做什麼: (具體可執行,禁止套話;無則寫「無」;若本次改動符合 AGENTS.md §2.1 Review Loop 觸發條件,開頭先寫「本次改動需要審閱:<檢查點>」)
- 地雷警告: 無
-->

## D. 已封存結論(自〈總結封存〉搬入,唯讀)

## E. 專案技術脈絡(依專案填寫,agent 得隨專案實況更新,保持精簡)

- 建置指令:
- 測試指令:
- 程式碼慣例: