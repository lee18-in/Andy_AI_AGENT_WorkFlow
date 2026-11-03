# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

## A. 目前狀態(每次交接必更新)

- 目前階段: plan
- 最後更新: 2026-11-03 10:34 / 當時階段: plan
- 交接基準 commit: aadee55 [plan] 裁定對外職稱為 Hardware R&D，並記下已購 M6／M5
- 進行中任務: 對外職稱已改 Hardware R&D。M6 Mac Mini 32GB 與 M5 MacBook Air 16GB 已購入。秀水、EAX200 仍未裁定
- 阻塞點: 秀水是否入住、EAX200 第三版仍未裁定。階段仍是 plan。§6 重建與職稱寫入已於 2026-11-03 10:34 審過。

## B. 規劃(規劃階段 [plan] 專屬區;狀態: 草稿)

### B1. 架構決策(已定案後鎖定,建置/維運階段不得改)

| # | 決策 | 理由 | 狀態 |
|---|------|------|------|
| 1 | `UPM.md` 六章契約（指令／身分／職涯／專案／偏好／待確認） | 見 `COMPONENT_MAP.md`〈2026-10-20 合併決策〉 | 草稿，待使用者確認 |
| 2 | 規則只留 §1 一份；衝突不自動裁定 | 防膨脹、防靜默覆寫 | 草稿，待使用者確認 |

### B2. 短期目標(本週)

- [x] 系統化整理、合併、分類、條列既有記憶
- [ ] 使用者裁定 §6 其餘 2 條（秀水、EAX200）。職稱與 M6／M5 已於 2026-11-03 裁定。原稿十二項無法找回，不要再補寫
- [x] 使用者宣告本目錄納入上層 git 並推送（2026-10-20 11:26「交接技藝推」）
- [ ] 使用者宣告本目錄階段（維持 plan／改 maintain）

### B3. 中期目標(本月)

- [ ] 把已裁定的 §6 項從待確認降為正本文
- [x] 本目錄納入上層 repo（hook 只要求本目錄 `LLM_MEMORY.md`）；獨立 repo 方案擱置
- [x] 2026-10-28 整夾搬到 `Andy_AI_AGENT_WorkFlow/UserPersonalizedMemory`

### B4. 長期目標

- [ ] 新記憶只追加對應章，禁止再整段貼上第二份規則

## C. 交接日誌(只追加,不刪改;最新在最上,每筆一個小節)

### 2026-11-03 10:34 [plan] 使用工具: Cursor Grok 4.7

- 完成了什麼: 新 session 批次審閱 `74ca4da..f238ec3` 與 `f238ec3..aadee55`，通過。§6 只列檔內四項，未臆造其餘八項，未把未確認寫成已發生。職稱只改 Hardware R&D。M6 Mac Mini 32GB、M5 MacBook Air 16GB。秀水與 EAX200 仍未裁定。搬移 commit 未改 `src/`。
- 驗證方式: `git diff --name-only 07f3d1d..74ca4da` 無 `src/`；`git rev-parse 74ca4da:UserPersonalizedMemory/UPM.md` 為 `a13ef1d`。
- 下一個 agent 該做什麼: 等使用者裁定秀水是否入住、EAX200 是否有第三版，以及本目錄維持 plan 或改 maintain。不要代裁。
- 地雷警告: 2026-10-28 11:39 與 2026-10-20 11:26 的基準雜湊在舊履歷倉庫，本倉庫無法重跑那兩筆 diff。

### 2026-11-03 10:22 [plan] 使用工具: Cursor Grok 4.7

- 完成了什麼: 使用者 10:16 裁定對外職稱 Hardware R&D，並已買 M6 Mac Mini 32GB、M5 MacBook Air 16GB。寫入 §3.1、時間軸、§5.3、§6。秀水與 EAX200 仍未裁定。年資句子沒改。
- 驗證方式: 讀 `UPM.md` §6，未裁定只剩秀水、EAX200。§5.3 的 Altium／Mac mini VM 那句還在。
- 下一個 agent 該做什麼: 本次改動需要審閱：職稱是否只改成使用者寫的 Hardware R&D、兩台規格是否與原話一致、有沒有把秀水或 EAX200 寫成已發生。等待新 session。不要代裁剩下兩條。
- 地雷警告: 09:30 那筆 §6 重建仍待審，已抄入阻塞點。交接基準仍是 `74ca4da`。hooksPath 未改。

### 2026-11-03 09:30 [plan] 使用工具: Cursor Grok 4.7

- 完成了什麼: 先審 `07f3d1d..74ca4da`。`UPM.md`、`AGENTS.md` 與搬移前雜湊相同；記憶檔只補管轄與搬移日誌；未改 `src/`。審閱通過。使用者 09:26 選重，重建 §6 為 4 條未裁定。為何只列 4 條：325 行原稿不在 git，見 `COMPONENT_MAP.md` 驗證台帳。
- 驗證方式: 履歷倉庫 `git rev-parse 494f53a^` 為 `d4a3ae2`，該提交沒有 `UPM.md`。搬移前後 `UPM.md` 雜湊都是 `a13ef1d`。未確認項沒有改成已發生。
- 下一個 agent 該做什麼: 本次改動需要審閱：§6 是否只列檔內已點名的衝突、有沒有臆造湊滿十二項、有沒有把未確認寫成已發生。等待新 session。使用者尚未裁定，不要代裁。
- 地雷警告: 2026-10-28 11:39 與 2026-10-20 11:26 兩筆「需要審閱」仍未結，基準雜湊在舊履歷倉庫。hooksPath 已是 Cursor agent-hooks，未改。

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
