# AGENTS.md — AI_AGENT_WorkFlow Playbook 工作規則

> 本 Playbook 是「多 agent 工作流導入工具包」，供其他專案複製模板使用。

## 0. 強制第一步

任何動作前，先讀 `./PLAYBOOK_MEMORY.md` 取得目前狀態與交接日誌。
完成任何工作段落後，必須更新 `./PLAYBOOK_MEMORY.md` 的〈交接日誌〉與〈目前狀態〉。

## 1. 專案定位

- **目標**：維護多 agent 工作流的標準化 Playbook 與導入工具
- **客戶**：其他 monorepo / 學習庫內的子專案
- **交付物**：`NewProject/` 五份範本檔 + `AI_AGENT_WorkFlow_Playbook_EXISTING_PROJECT.md` 導入指南

## 2. 階段分工

- **[plan]**: 修訂 Playbook 設計、評估導入反饋、規劃新功能
- **[build]**: 實裝新模板、修正 bug、整理文件
- **[maintain]**: 回應客戶反饋、小幅修補、監控使用狀況

## 3. 邊界與禁區

- **禁止**：修改本檔 (AGENTS.md) 除非使用者明確指示
- **禁止**：未經測試直接改 `NewProject/` 五份範本（改動前先在沙箱複製一份測）
- **禁止**：把客戶專案的回饋直接寫進 Playbook，應先整理成通用模式再并入
- **禁止**：push 除非使用者明確指示或已在 PLAYBOOK_MEMORY.md 標記〈待 push〉

## 4. 技術脈絡

- **範本語言**：Markdown + 一行 import 語句
- **版本管制**：git，Playbook 與 NewProject 必須同步更新
- **驗證**：改範本時需實測「導入 → 新專案可用」的完整流程
- **文件**：Playbook 邏輯寫在 AGENTS.md，導入指南單獨文件，客戶反饋記在 PLAYBOOK_MEMORY.md

## 5. Commit 格式

`[plan / build / maintain] 動作簡述`

例：
- `[plan] 評估多工作流支援的可行性`
- `[build] 補充 AGENTS.md §5 建置指令範例`
- `[maintain] 修正 LLM_MEMORY.md 模板格式缺陷`
