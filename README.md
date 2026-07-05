# AI_AGENT_WorkFlow — 多 Agent 協作工作流 開發專案

**本專案本身** 是一個正常的開發專案，用標準工作流（AGENTS.md + LLM_MEMORY.md）運行。
**內部資料夾** 存放可供他人導入的 playbook 工具（NewProject/ + EXISTING_PROJECT_Playbook/）。

---

## 雙層結構說明

### 外層：這個專案本身

- 是一個**正常開發專案**，工作流遵循 `AGENTS.md` + `LLM_MEMORY.md`
- 階段、進度、交接日誌都記在 `LLM_MEMORY.md` 裡
- 其他 AI agent 來協作時，讀 `LLM_MEMORY.md` 了解進度，改好後更新它

### 內層：交付給他人的 Playbook 工具

兩個資料夾是 **可複製交付的成品**：

1. **`NewProject/`** — 新專案導入用
   - 五個檔案：AGENTS.md + CLAUDE.md + GEMINI.md + LLM_MEMORY.md + README.md
   - 複製到新專案根目錄即可用

2. **`EXISTING_PROJECT_Playbook/`** — 現有專案導入用
   - 導入指南 + Playbook 說明
   - 複製指南內容，貼給任何 LLM agent，讓它幫你导入

---

## 快速開始

### 如果你要給別的專案導入 Playbook

**新專案：**
```bash
cp -r NewProject/* target-project/
# 然後根據 target-project/AGENTS.md §5 填寫建置指令、測試指令等
```

**現有專案：**
```bash
# 複製 EXISTING_PROJECT_Playbook/ 裡的導入指南
# 貼給 Claude Code / Gemini CLI / 其他 LLM agent
# agent 會自動盤點、再導入
```

### 如果你要在本專案內協作

1. 讀 `./LLM_MEMORY.md` → 知道目前階段 + 進行中任務
2. 根據 `./AGENTS.md` 工作
3. 改好後更新 `./LLM_MEMORY.md` 的交接日誌

---

## 文件結構

```
AI_AGENT_WorkFlow/              ← 開發專案本身
├── README.md                   ← 你在這（說明雙層結構）
├── AGENTS.md                   ← 本專案工作規則
├── CLAUDE.md                   ← @./AGENTS.md
├── GEMINI.md                   ← @./AGENTS.md
├── LLM_MEMORY.md               ← 本專案進度與交接日誌 ⭐ 重要
│
├── NewProject/                 ← 【交付物1】新專案五檔範本
│   ├── AGENTS.md               ← 給導入專案用
│   ├── CLAUDE.md
│   ├── GEMINI.md
│   ├── LLM_MEMORY.md
│   └── README.md
│
└── EXISTING_PROJECT_Playbook/  ← 【交付物2】現有專案導入指南
    └── AI_AGENT_WorkFlow_Playbook_EXISTING_PROJECT.md
```

---

## Playbook 的核心理念

### 三個階段（跟著進度走）

- **[plan]** — 設計、規劃、架構評估（寫文件，不動程式碼）
- **[build]** — 編碼、實裝、根據計畫搭建功能
- **[maintain]** — 除錯、小修補、長期運維優化

Agent 權限跟著階段走。階段由**人類使用者**宣告，agent 不自行切換。

### 防膨脹設計

記憶檔案 (`LLM_MEMORY.md`) 超過一定大小時，自動壓縮舊條目，避免上下文爆炸。

### 交接協定

- Agent 切換前必須 commit
- 接手 agent 從最新 commit + LLM_MEMORY.md 起手
- 禁止推測前一個 agent 未記錄的意圖
- 未明確指示不 push

---

## 對其他 AI 的說明

> 如果你是被邀請來協作的 AI agent（例如 Claude Code、Gemini CLI）：
>
> 1. 讀 `./AGENTS.md` — 了解本專案的工作流規則
> 2. 讀 `./LLM_MEMORY.md` — 知道目前階段、進行中的任務、已知坑點
> 3. 工作時遵循 AGENTS.md，改好後更新 LLM_MEMORY.md 的交接日誌
> 4. Commit 前務必檢查是否有其他改動需要一起 commit
> 5. **禁止 push** 除非人類明確指示
>
> 內層的 `NewProject/` 和 `EXISTING_PROJECT_Playbook/` 是交付品，不要動它們除非在本專案的計畫裡。
> 測試改動時，請在外層沙箱目錄複製一份測試「導入流程」是否還能正常工作。


## ⚠️ 模板同步規範 (Template Sync Requirement)

> **[重要]** `NewProject/` 目錄下的模板為權威版本。當你在 `NewProject/` 內修改任何檔案內容後，**必須**一併將最新的完整內容同步覆寫至 `EXISTING_PROJECT_Playbook/EXISTING_PROJECT_Playbook.md` 下方的〈附錄：五份模板全文〉對應區塊中，以確保新舊專案導入指南的版本始終保持一致。