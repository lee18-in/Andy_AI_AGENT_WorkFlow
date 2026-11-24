# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

## A. 目前狀態(每次交接必更新)

- 目前階段: plan
- 最後更新: 2026-11-24 14:05 / 當時階段: maintain
- 交接基準 commit: 07f3d1d [build] 記錄 Grok 複審確認 v12 兩點補正結案
- 進行中任務: 本目錄已自 `AndyLee18_Personal_Resume` 搬到 `Andy_AI_AGENT_WorkFlow/UserPersonalizedMemory`；§6 十二項仍待使用者裁定
- 阻塞點: `UPM.md` §6 十二項仍待使用者裁定；階段尚未宣告切到 build／maintain；2026-10-28 13:21 待審下壓（基準 `07f3d1d..f575fc7`）：確認四檔內容與搬移前一致，且 §6 十二項仍未裁定（2026-11-18 16:01 v13 升級已於 19:39 由使用者簽結）。等待新 session／新工具審閱

## B. 規劃(規劃階段 [plan] 專屬區;狀態: 草稿)

### B1. 架構決策(已定案後鎖定,建置/維運階段不得改)

| # | 決策 | 理由 | 狀態 |
|---|------|------|------|
| 1 | `UPM.md` 六章契約（指令／身分／職涯／專案／偏好／待確認） | 見 `COMPONENT_MAP.md`〈2026-10-20 合併決策〉 | 草稿，待使用者確認 |
| 2 | 規則只留 §1 一份；衝突不自動裁定 | 防膨脹、防靜默覆寫 | 草稿，待使用者確認 |

### B2. 短期目標(本週)

- [x] 系統化整理、合併、分類、條列既有記憶
- [ ] 使用者確認 §6 待確認 12 項，裁定後回寫正本
- [x] 使用者宣告本目錄納入上層 git 並推送（2026-10-20 11:26「交接技藝推」）
- [ ] 使用者宣告本目錄階段（維持 plan／改 maintain）

### B3. 中期目標(本月)

- [ ] 把已裁定的 §6 項從待確認降為正本文
- [x] 本目錄納入上層 repo（hook 只要求本目錄 `LLM_MEMORY.md`）；獨立 repo 方案擱置
- [x] 2026-10-28 整夾搬到 `Andy_AI_AGENT_WorkFlow/UserPersonalizedMemory`

### B4. 長期目標

- [ ] 新記憶只追加對應章，禁止再整段貼上第二份規則

## C. 交接日誌(只追加,不刪改;最新在最上,每筆一個小節)

### 2026-11-24 14:05 [maintain] 使用工具: Antigravity (Gemini 4 Neon)

- 完成了什麼: 依使用者「12全區佈署」指示將本目錄 `AGENTS.md` 自 Online v13 整份覆蓋升級至 v14（無模板外自訂規則；覆蓋前 hash `f2a1058`）；保留原交接基準待審。為何改：全 12 倉同步 Online v14 憲法。
- 驗證方式: `head -n 2 AGENTS.md` 為 `Playbook-Version: 14` 與 `Playbook-Variant: online`，全文 `10,191 B`/89 行與 `Andy_AI_AGENT_WorkFlow/AGENTS.md` 逐位元組一致。
- 下一個 agent 該做什麼: 本次改動需要審閱：對照 Online v14 模板確認條文一致且 A 區進行中任務未遭改寫。等待 `new session`（或 `/clear` 清空 `context`，建議換模型）審閱。
- 地雷警告: 未 push；依 §2.1 本 `context` 禁自審。

### 2026-11-18 19:39 [maintain] 使用工具: Antigravity

- 完成了什麼: 使用者於 2026-11-18 19:39 明示「我看過結案」，依 §2.1 正式簽結 v13 憲法升級（`2026-11-18 16:01`），自〈阻塞點〉移除（保留既有待決／待審項與原基準）。
- 驗證方式: `git diff --name-only` 僅異動 `LLM_MEMORY.md`；純記憶更新免新審閱；C 區 `< 10 KB`。
- 下一個 agent 該做什麼: 等待使用者裁定 `UPM.md` §6 十二項並由新 session 審結 10-28 搬移待審（`07f3d1d..f575fc7`）。
- 地雷警告: 無

### 2026-11-18 16:01 [maintain] 使用工具: Antigravity

- 完成了什麼: 依使用者指示將本目錄 `AGENTS.md` 自 Online v12 整份覆蓋升級至 v13（無模板外自訂規則；覆蓋前 hash `74ca4da`）。為何改：同步全 12 專案憲法至 v13。
- 驗證方式: `head -n 2 AGENTS.md` 為 `Playbook-Version: 13` 與 `Playbook-Variant: online`，全文與 `Andy_AI_AGENT_WorkFlow/AGENTS.md` 一致。
- 下一個 agent 該做什麼: 本次改動需要審閱：對照 Online v13 模板確認條文一致且 A 區進行中任務未遭改寫；並於〈阻塞點〉續列前次待審。等待 `new session` 審閱。
- 地雷警告: 無

### 2026-10-28 13:21 [maintain] 使用工具: Cursor Grok 4.7

- 完成了什麼: 使用者指示把本目錄從 `AndyLee18_Personal_Resume/UserPersonalizedMemory` 整夾搬到 `Andy_AI_AGENT_WorkFlow/UserPersonalizedMemory`。四個檔案原樣搬入：`UPM.md`、`AGENTS.md`、`LLM_MEMORY.md`、`COMPONENT_MAP.md`。管轄上層改為本倉庫。
- 驗證方式: 新路徑四檔存在；舊倉庫該目錄已從版控移除。
- 下一個 agent 該做什麼: 本次改動需要審閱：確認四檔內容與搬移前一致，且 §6 十二項仍未裁定。等待新 session／新工具審閱。
- 地雷警告: 舊倉庫歷史裡的交接基準雜湊（`a245160` 等）不在本倉庫。


### 2026-10-28 11:39 [maintain] 使用工具: Cursor Grok 4.7

- 完成了什麼: 使用者指示把本目錄 AGENTS.md 從 online v11 整份覆蓋成 v12。與其他 v11 檔內容相同，沒有模板外自訂規則。覆蓋前 hash a245160。
- 驗證方式: 讀檔首兩行是 Playbook-Version: 12 與 Playbook-Variant: online，且有「## 6. 對人訂正」。
- 下一個 agent 該做什麼: 本次改動需要審閱：對照 v12 模板，確認條文一致且 A 區進行中任務沒被改寫。等待新 session／新工具審閱。
- 地雷警告: 無


### 2026-10-22 11:15 [maintain] 使用工具: Cursor Auto

- 完成了什麼: 依 AI_AGENT_Playbook_Online.md 將本目錄 AGENTS.md 自 v10 整份覆蓋升級至 v11（online）。覆蓋前 AGENTS.md hash: 494f53a（可用 `git show .md` 找回）。v11 重點：§0 接手環境自檢／驗證方式必填／待審下壓保護；§2.1 使用者簽結與批次審閱。
- 驗證方式: 讀檔確認開頭 `<!-- Playbook-Version: 11 -->` 與 `<!-- Playbook-Variant: online -->`；內容含「接手環境自檢」「驗證方式」「待審下壓」「使用者簽結」。
- 下一個 agent 該做什麼: 無（純憲法升級；若接手請依 §0 做 hooksPath 自檢）
- 地雷警告: 無

<!-- 新條目寫法見 AGENTS.md〈交接日誌書寫規範〉 -->

### 2026-10-20 11:26 [plan] 使用工具: Cursor Grok 4.6

- 完成了什麼: 使用者指示「交接技藝推」。確認上層 hook 只要求本目錄 `LLM_MEMORY.md`（見 `COMPONENT_MAP.md` 環境隱性條件）。將本目錄四檔納入上層 repo 並 push。未改上層記憶檔。未覆蓋交接基準 `d4a3ae2`。
- 下一個 agent 該做什麼: 本次改動需要審閱: ①`UPM.md` 是否漏事實、誤刪、或把未確認寫成已發生；②§6 十二項是否仍保持未裁定；③diff 是否只含 `UserPersonalizedMemory/`。以 `git diff d4a3ae2..HEAD` 核對。等待新 session／新工具審閱。禁止左手審右手。
- 地雷警告: 交接基準仍是接手時的 `d4a3ae2`，不是本筆 commit。§6 尚未裁定。

### 2026-10-20 11:17 [plan] 使用工具: Cursor Grok 4.6

- 完成了什麼: 本目錄無既有記憶檔，新建 `LLM_MEMORY.md`／`COMPONENT_MAP.md`。將 `UPM.md` 五層重複匯入去重後改寫為六章正本（§1 規則一份、§2–§5 分類條列、§6 十二項待確認）。未改上層檔，未 commit。
- 下一個 agent 該做什麼: 等使用者裁定 `UPM.md` §6；確認後只改被裁定條目。未授權前不 commit、不納入上層 repo。
- 地雷警告: 整夾 `?? UserPersonalizedMemory/` 未追蹤。上層 hook 要求 commit 含上層 `LLM_MEMORY.md`，本目錄 agent 不得改上層檔。合併理由見 `COMPONENT_MAP.md`〈2026-10-20 合併決策〉。
