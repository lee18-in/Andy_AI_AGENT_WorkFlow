<!-- AI AGENTS: Read ./AGENTS.md first, then ./LLM_MEMORY.md.
     Do NOT write planning content into this file. -->

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

# AI_AGENT_WorkFlow — 多 Agent 協作工作流 開發專案

**本專案本身** 是一個正常的開發專案，用標準工作流（AGENTS.md + LLM_MEMORY.md）運行。
**交付物** 存放可供他人導入的通用指南，分為線上版與本地版兩份（見下方）。

---

## 雙層結構說明

### 外層：這個專案本身

- 是一個**正常開發專案**，工作流遵循 `AGENTS.md` + `LLM_MEMORY.md`
- 階段、進度、交接日誌都記在 `LLM_MEMORY.md` 裡
- 其他 AI agent 來協作時，讀 `LLM_MEMORY.md` 了解進度，改好後更新它

### 內層：交付給他人的 Playbook 工具

`src/` 底下的檔案為 **可複製交付的成品**，依目標專案用不用 git 分為兩份：

1. **`src/AI_AGENT_Playbook_Online.md`** — 線上版，適用**有在用 git** 的專案
   - 交接歷程靠 git commit，Review Loop 用 `git diff` / `git show`，約束層是 Git Hook（pre-commit + commit-msg）。
   - 專案有沒有接 GitHub 遠端都適用——遠端相關條文都是禁止性質，沒有遠端時不會觸發。

2. **`src/AI_AGENT_Playbook_LOCAL.md`** — 本地版，適用**完全不用 git** 的小專案
   - 交接歷程靠 `_handover/snapshots/` 快照資料夾，Review Loop 用 `diff -ru`，約束層是 `_handover/handover.sh`。
   - 整個專案目錄壓縮起來就是完整交接（含全部歷程），不需要帳號、不需要網路。
   - 適用情境：不值得為它開一個 repo 的小東西。快照是整包複製，不適合大專案或含大量二進位檔的專案。

兩份都是「複製全文貼給任何 LLM Agent + 指定目標專案目錄」的用法，Agent 會自動判定專案狀況走對應分支，包含防卡關、防膨脹、多 agent 協作的核心檔案模板全文。

---

## 快速開始

### 如果你要給別的專案導入 Playbook

1. 先看目標專案用不用 git，選對應那份：用 git → `src/AI_AGENT_Playbook_Online.md`；不用 git → `src/AI_AGENT_Playbook_LOCAL.md`。
2. 複製該檔全文。
3. 貼給 Claude Code / Gemini CLI / 其他 LLM Agent，並指定目標專案目錄。
4. Agent 會自動偵測為「全新專案」「既有專案」還是「既有 Playbook 專案要升級」，並分別執行對應的分支動作。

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
├── 憲法v11候選議題-宣告未驗證.md  ← 待裁示材料：三起「宣告已生效但從未驗證」事故與 D29~D33 提案
├── tests/
│   ├── run_hook_tests.sh            ← 兩支 hook 的單元測試
│   ├── run_e2e_playbook_tests.sh    ← 導入流程端對端測試
│   └── extract_template.py          ← 自 Playbook 抽取模板供測試使用
└── src/
    ├── AI_AGENT_Playbook_Online.md  ← 【交付物】線上版：目標專案有用 git ⭐
    └── AI_AGENT_Playbook_LOCAL.md   ← 【交付物】本地版：目標專案完全不用 git ⭐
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

- Agent 切換前必須留下交接紀錄（線上版：commit；本地版：`handover.sh` 快照）
- 接手 agent 從最新交接紀錄 + LLM_MEMORY.md 起手
- 禁止推測前一個 agent 未記錄的意圖
- 未明確指示不 push（線上版）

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
> `src/` 底下的兩份 Playbook 是交付品，不要動它們除非在本專案的計畫裡。
測試改動時，請在外層沙箱目錄複製一份測試「導入流程」是否還能正常工作。