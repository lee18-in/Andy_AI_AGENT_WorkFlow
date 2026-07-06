# AGENTS.md — AI_AGENT_WorkFlow 工作規則

> 本專案本身是正常的開發專案，內部資料夾才是供他人導入的 playbook 工具包。
> 讀 LLM_MEMORY.md 取得目前階段與進度。

## 0. 強制第一步

任何動作前，先讀 `./LLM_MEMORY.md` 取得目前狀態與交接日誌。
完成任何工作段落後，必須更新 `./LLM_MEMORY.md` 的〈交接日誌〉與〈目前狀態〉。

## 1. 專案定位

**AI_AGENT_WorkFlow** — 多 agent 協作工作流的標準化工具開發專案

- 開發內容：Playbook 規則設計、導入指南、範本檔案、文件與工具
- 服務對象：Development_Learning_Notes 內其他子專案，以及外部需要多 agent 工作流的專案
- 交付物位置：
  - `AI_AGENT_Playbook.md` — 通用 Playbook 導入指南（全新/現有專案通用）

## 2. 階段分工（依 LLM_MEMORY.md 之階段）

- **[plan]**: 評估 playbook 設計、蒐集導入反饋、規劃新機制
- **[build]**: 實裝新範本、修正 bug、更新導入文件、驗證完整流程
- **[maintain]**: 回應使用者問題、小幅改進、監控內部工具狀態

## 3. 邊界與禁區

- **禁止**：修改本檔 (AGENTS.md) 除非使用者明確指示
- **禁止**：未經測試直接改 `AI_AGENT_Playbook.md` 內的文件與範本
  - 改動前先在外層沙箱目錄複製一份測試「導入流程」完整可用
- **禁止**：把導入專案的客戶反饋直接寫進範本，應先評估是否為通用模式再併入
- **禁止**：push 除非使用者明確指示

## 4. 技術脈絡

- **工具語言**：Markdown，簡單的文本配置（`@./AGENTS.md` import 語句）
- **版本管制**：git，開發檔與交付 Playbook 必須同步
- **測試/驗證**：改範本時需端對端測試「自通用 Playbook 導入 → 目標專案可以正常工作」
- **文件**：
  - 本專案規則 → AGENTS.md
  - 本專案進度 → LLM_MEMORY.md
  - 對外文件 → README.md + AI_AGENT_Playbook.md
 
## 5. Commit 格式

`[階段] 動作簡述`，例：
- `[plan] 評估多 LLM 支援的可行性`
- `[build] 更新 AI_AGENT_Playbook.md 以支援全新專案自動判定 + 驗證導入流程`
- `[maintain] 修正通用專案導入指南的表述歧義`
