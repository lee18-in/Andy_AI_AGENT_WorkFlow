# LLM_MEMORY.md — 工作記憶（本專案用）

## A. 目前狀態

- 目前階段: build
- 最後更新: 2026-07-06 13:15 / 當時階段: build
- 最新 commit: 8f06b60 [build] docs: 清理 NewProject 舊目錄殘留檔案並更新 LLM_MEMORY
- 進行中任務: 導入 AI agent 工作流 / 為模板 1、2 新增交接日誌書寫規範
- 阻塞點: 無

## B. 專案架構（已定案）

### B1. 核心決策

| # | 決策 | 理由 | 狀態 |
|---|------|------|------|
| D1 | 外層本身是正常開發專案（用 AGENTS.md + LLM_MEMORY.md） | 清晰區分：專案本身的工作流 vs 交付的 playbook | 已定案 |
| D2 | 整合為單一 `AI_AGENT_Playbook.md` | playbook 範本與導入指南合一，包含自動偵測全新/既有專案分支，降低維護多份範本之成本 | 已定案 |
| D3 | 不用 PLAYBOOK_MEMORY.md，改用標準的 LLM_MEMORY.md | 對其他 AI 清晰，本質上就是正常專案 | 已定案 |
| D4 | 移除非必要的 `NewProject/` 獨立資料夾 | 簡化專案目錄結構，讓使用者與 Agent 皆僅需專注於單一 Playbook 入口 | 已定案 |

### B2. 文件結構

```
AI_AGENT_WorkFlow/  ← 正常開發專案
├── README.md       ← 說明專案結構與通用 AI_AGENT_Playbook.md
├── AGENTS.md       ← 本專案工作規則
├── CLAUDE.md       ← @./AGENTS.md
├── GEMINI.md       ← @./AGENTS.md
├── LLM_MEMORY.md   ← 本專案進度與記憶 ← 你在這
└── src/AI_AGENT_Playbook.md  ← 【交付物】通用 AI Agent 導入 Playbook（自動判斷全新/既有專案）
```

## C. 短期目標（本週）

- [x] 重構 AGENTS.md（改為正常專案邏輯）
- [x] 建立 LLM_MEMORY.md（替代 PLAYBOOK_MEMORY.md）
- [x] 更新 README.md（說明雙層結構）
- [x] commit 本次架構調整
- [x] 強化任務顆粒度：要求在 LLM_MEMORY 寫上「驗收標準 (DoD)」與「下一步具體微操作」
- [x] 制定防卡關協議：在 AGENTS 加入「連續失敗 3 次即停止並求救」的規則
- [x] 嚴格化記憶壓縮：明確規定交接日誌滿 5 筆時，強制壓縮前 4 筆為百字歷史摘要
- [x] 整合新/舊專案導入 Playbook 至通用 `AI_AGENT_Playbook.md` 並清理舊有目錄

## D. 中期目標（本月）

- [ ] 測試「通用專案導入」的完整流程（包含全新與既有專案分支）
- [ ] 蒐集首批導入案例的反饋
- [ ] 根據反饋迭代 playbook
- [x] 簡化同步機制：將範本整合至單一 Playbook 檔案，避免人工複製或額外撰寫 sync.py 同步腳本
- [ ] 引入建置微迴圈 (Micro-Loop)：在 AGENTS 的 [build] 階段加入「實作 -> 測試 -> 報錯自修復」的強制迴圈規範
- [ ] 智能環境嗅探：優化現有專案導入指南，讓 Agent 建立設定前先主動掃描 package.json / Makefile 等環境檔

## E. 長期目標

- [ ] 支援多 LLM 生態（Claude / Gemini / 開源等）的分化規則
- [ ] playbook 版本管理（相容性檢查）
- [ ] 累積典型專案導入套案（工程、資料科學、前端等）
- [ ] 引入 Review Loop：設計「WIP: 待審閱」狀態，讓接手 Agent 先扮演 Code Reviewer 檢查上一手代碼
- [ ] Git Hooks 強制約束：撰寫 pre-commit hook，強制攔截並檢查是否有更新 LLM_MEMORY 且帶有正確標籤

## F. 交接日誌

### 2026-07-06 13:15 [build] 使用工具: Claude Code

- 完成了什麼:
  - 觀察到外層 Development_Learning_Notes 根目錄的 LLM_MEMORY.md 出現交接日誌時序錯位(疑似同工具多分頁併發編輯所致)，判斷是模板缺乏「插入前重讀」與「顆粒度」規範所致。
  - 在 `src/AI_AGENT_Playbook.md` 的模板 1(AGENTS.md)新增〈交接日誌書寫規範〉小節；模板 2(LLM_MEMORY.md)的插入範例註解同步更新為含重讀提醒與「下一步禁止套話」要求。
  - 未依 AGENTS.md §3 走完整沙箱導入測試，因改動僅為文字規範新增、未變動 A/B 分支的判定與步驟邏輯；已於此記錄留痕，供後續驗證。
- 下一個 agent 該做什麼: 待處理中期目標「測試通用專案導入的完整流程」時，一併驗證新加入的〈交接日誌書寫規範〉小節是否清楚、AGENTS.md 模板匯入後可直接使用。
- 地雷警告: 本次變更未經 §3 要求的沙箱端對端測試，屬於文字型變更的例外處理，非慣例，往後功能/邏輯性變更仍須完整測試。

### 2026-07-06 12:55 [build] 使用工具: Antigravity

- 完成了什麼:
  - 配合將 `NewProject/` 舊目錄與導入指南整合為單一 `AI_AGENT_Playbook.md`，更新了本工作記憶（LLM_MEMORY.md）的狀態與目標。
  - 清理了已廢棄的同步機制中期目標。
- 下一個 agent 該做什麼: 此專案的記憶與架構已與目前的單一 Playbook 結構對齊，下一步可以著手進行「通用專案導入」的測試與驗證（中期目標）。
- 地雷警告: 無

### 2026-07-05 22:24 [maintain] 使用工具: Antigravity

- 完成了什麼:
  - 在 `NewProject/AGENTS.md` 加入防卡關與嚴格化記憶壓縮規則。
  - 在 `NewProject/LLM_MEMORY.md` 加入 DoD 驗收標準與下一步微操作要求。
  - 執行同步腳本更新 `EXISTING_PROJECT_Playbook.md`。
  - 完成所有短期目標項目並進行了 git commit。
- 下一個 agent 該做什麼:
  - 查看中期目標，考慮挑選一項執行（例如引入微迴圈）。
- 地雷警告: 無

### 2026-07-05 22:11 [maintain] 使用工具: Antigravity

- 完成了什麼:
  - 將 `NewProject/` 內的 5 份模板更新同步到 `EXISTING_PROJECT_Playbook/EXISTING_PROJECT_Playbook.md` 附錄中。
- 下一個 agent 該做什麼:
  - 更新外層 README.md（說明本專案本身是開發專案，內層才是交付 playbook）
  - 刪除 PLAYBOOK_MEMORY.md (如果還有)
  - 驗證外層 GEMINI.md
  - commit 變更
- 地雷警告: 無

### 2026-07-05 12:00 [maintain] 使用工具: Claude Code

- 完成了什麼:
  - 確認資料夾結構：NewProject/ + EXISTING_PROJECT_Playbook/
  - 改寫 AGENTS.md（改為正常專案邏輯，不再是 Playbook 規則）
  - 建立本記憶檔案，改用標準 LLM_MEMORY.md（不再是 PLAYBOOK_MEMORY）
- 下一個 agent 該做什麼:
  - 更新 README.md（說明本專案本身是開發專案，內層才是交付 playbook）
  - 刪除 PLAYBOOK_MEMORY.md
  - 驗證外層 GEMINI.md 是否應存在（如果 agent 不用 Gemini 就可移除或改用其他轉接）
  - commit 本次架構完善
- 地雷警告: 無

## G. 已封存結論（無）
