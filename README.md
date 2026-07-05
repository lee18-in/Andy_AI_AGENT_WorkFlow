# AI_AGENT_WorkFlow — 多 Agent 工作流 Playbook

標準化多 LLM agent 協作流程的工具包。適用於任何規模的專案，幫助 human + multi-agent 團隊有序交接與追蹤。

## 用途

- 🎯 **統一規則**：無論用 Claude / Gemini / 其他 LLM，都遵循同一套工作流
- 🔄 **清晰交接**：agent 之間透過 git commit + 記憶檔案無縫接棒
- 📋 **狀態透明**：專案階段（plan / build / maintain）與進度一目瞭然
- 🚫 **防混亂**：明確禁區（不修改什麼、不 push 什麼），避免無意踩雷

## 快速開始

### 新專案

直接複製五份範本檔案到你的專案根目錄：

```bash
cp -r AI_AGENT_WorkFlow/NewProject/* your-project-root/
```

五個檔案會自動到位：
- `AGENTS.md` — 工作規則（根據你的專案填寫 §5）
- `CLAUDE.md` / `GEMINI.md` — 簡短的轉接頭
- `LLM_MEMORY.md` — 工作記憶與進度追蹤
- `README.md` — 你原本的專案文件（只在頂端插入註解）

### 現有專案

拿著整份 playbook 檔案給任何 LLM agent：

1. 複製 `AI_AGENT_WorkFlow_Playbook_EXISTING_PROJECT.md` 全文
2. 貼給 Claude Code / Gemini CLI / 其他工具
3. 在專案根目錄執行

agent 會先盤點、後動手，確保不覆蓋你已有的東西。

## 文件結構

```
AI_AGENT_WorkFlow/
├── README.md                                    ← 你在這
├── AGENTS.md                                    ← Playbook 自身規則
├── PLAYBOOK_MEMORY.md                           ← Playbook 工作記憶
├── CLAUDE.md                                    ← @./AGENTS.md
├── NewProject/                                  ← 五份模板（導入用）
│   ├── AGENTS.md                                ← 目標專案用
│   ├── CLAUDE.md
│   ├── GEMINI.md
│   ├── LLM_MEMORY.md
│   └── README.md
└── AI_AGENT_WorkFlow_Playbook_EXISTING_PROJECT.md ← 導入指南（可粘貼給 LLM）
```

## 核心概念

### 三個階段

- **[plan]** — 設計、規劃、架構討論（純文字，無程式碼改動）
- **[build]** — 實作、編碼、根據計畫寫功能
- **[maintain]** — 除錯、小幅修補、長期運維

Agent 權限跟著階段走，不越權。階段由你宣告，agent 不自行切換。

### 防膨脹設計

記憶檔案（`LLM_MEMORY.md`）超過一定大小時自動壓縮，避免上下文爆炸。

## 下一步

- 新專案：複製 `NewProject/` 的五個檔案，根據你的技術棧填寫 `AGENTS.md` §5
- 現有專案：copy `AI_AGENT_WorkFlow_Playbook_EXISTING_PROJECT.md`，貼給 LLM agent
- 想了解詳情：讀 `AGENTS.md` 與各導入專案的 `LLM_MEMORY.md`

---

本 Playbook 仍在演進中。使用反饋、bug 報告、改進建議歡迎記在 `PLAYBOOK_MEMORY.md` 的交接日誌。
