<!-- AI AGENTS: Read ./AGENTS.md first, then ./LLM_MEMORY.md and ./COMPONENT_MAP.md.
     Do NOT write planning content into this file. -->

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

# AI_AGENT_WorkFlow — 多 Agent 協作工作流 開發專案

> [!NOTE]
> **本倉修憲審閱階梯（使用者明示常設規則）**：純更新 `修憲提案.md` **免審**；提案進入 `修憲草案.md` 時審閱，正式修憲升版時再審一次。

**本專案本身** 是一個正常的開發專案，用標準三層工作流（`AGENTS.md` + `LLM_MEMORY.md` + `COMPONENT_MAP.md`）運行。
**交付物** 存放可供他人導入的通用指南，分為線上版與本地版兩份（見下方）。

---

## 雙層結構說明

### 外層：這個專案本身

- 是一個**正常開發專案**，工作流遵循 `AGENTS.md`（規則層）+ `LLM_MEMORY.md`（會衰減的狀態與交接流水帳）+ `COMPONENT_MAP.md`（不衰減的長期知識庫）
- 階段、進度、交接日誌記在 `LLM_MEMORY.md`；專案結構、核心決策、長期地雷與驗證台帳記在 `COMPONENT_MAP.md`
- 其他 AI agent 來協作時，先讀本目錄的 `LLM_MEMORY.md` 與 `COMPONENT_MAP.md` 了解實況，改好後依規則更新

### 內層：交付給他人的 Playbook 工具

`src/` 底下的檔案為 **可複製交付的成品**，依目標專案用不用 git 分為兩份：

1. **`src/AI_AGENT_Playbook_Online.md`** — 線上版（目前 **v16**），適用**有在用 git** 的專案
   - 交接歷程靠 git commit，Review Loop 用 `git diff <交接基準 commit>..HEAD -- <本 dir>`，約束層是 Git Hook（`pre-commit` + `commit-msg`）與 §0 接手環境自檢。
   - 專案有沒有接 GitHub 遠端都適用——遠端相關條文都是禁止性質，沒有遠端時不會觸發。

2. **`src/AI_AGENT_Playbook_LOCAL.md`** — 本地版（目前 **v10**），適用**完全不用 git** 的小專案
   - 交接歷程靠 `_handover/snapshots/<時間戳>-<階段>/` 快照資料夾，操作程序與審閱比對規範於 `_handover/HOWTO.md`，無腳本與執行環境依賴。
   - 整個專案目錄壓縮起來就是完整交接（含全部歷程），不需要帳號、不需要網路。
   - 適用情境：不值得為它開一個 repo 的小東西。快照是整包複製，不適合大專案或含大量二進位檔的專案。

兩份都是「複製全文貼給任何 LLM Agent + 指定目標專案目錄」的用法，Agent 會自動判定專案狀況走對應分支（A 全新初始化／B 既有專案防禦導入／C 既有 Playbook 升級），包含防卡關、防膨脹、多 agent 協作的核心檔案模板全文。

---

## 快速開始

### 如果你要用 Skills 快速呼叫（免複製貼上 Playbook）

在本倉根目錄執行本機安裝（自動偵測 Antigravity／Claude Code／Codex／Cursor 與 `~/.agents/skills` 建立 symlink）：

```sh
sh scripts/install_local_skills.sh
```

裝完後可在任何專案直接用快捷指令呼叫對應 Skill：
- **`[套WF]`**（`agent-workflow`）：自動偵測並執行導入／升級／健檢（單倉或父目錄多倉）。
- **`[審]`**（`agent-handover-review`）：依 §2.1 獨立批次審閱上幾手改動。
- **`[全同步]`** / **`推`**（`agent-git-sync`）：本機↔雲端比對、依 §2 語意合併，驗證無紅線後直接推送（支援 `我看過 推` 先簽結再推）。

> 升版改動 `src/` 後，執行 `sh scripts/sync_skills.sh` 即可同步更新 `skills/` 並驗證逐 byte 一致。

### 如果你要給別的專案導入 Playbook（手動貼上）

1. 先看目標專案用不用 git，選對應那份：用 git → `src/AI_AGENT_Playbook_Online.md`；不用 git → `src/AI_AGENT_Playbook_LOCAL.md`。
2. 複製該檔全文。
3. 貼給 Claude Code / Codex / Gemini CLI / Antigravity 等 LLM Agent，並指定目標專案目錄。
4. Agent 會自動偵測為「全新專案」「既有專案」還是「既有 Playbook 專案要升級」，並分別執行對應的分支動作。

### 如果你要在本專案內協作

1. 讀本目錄的 `AGENTS.md`、`LLM_MEMORY.md` 與 `COMPONENT_MAP.md` → 掌握規則、目前階段、進行中任務與長期地雷
2. 根據 `AGENTS.md` 工作
3. 改好後更新 `LLM_MEMORY.md` 的交接日誌與目前狀態（不衰減知識分流至 `COMPONENT_MAP.md`）

---

## 文件結構

```
AI_AGENT_WorkFlow/              ← 開發專案本身
├── .gitattributes                ← 鎖定 scripts/hooks/* 與 scripts/check_hooks.sh text eol=lf
├── scripts/
│   ├── hooks/                    ← 本倉啟用的 Git Hook（pre-commit + commit-msg）
│   ├── check_hooks.sh            ← 跨倉 core.hooksPath 健檢工具（預設唯讀，--fix 僅修空值倉）
│   ├── sync_skills.sh            ← 單向同步 src/ 與 check_hooks.sh 至 skills/（--check 驗漂移）
│   └── install_local_skills.sh   ← 一鍵安裝 skills/* 至本機各 Agent 全域目錄（預設 symlink）
├── skills/                       ← 標準 Agent Skills（零私密內容，可跨工具載入）
│   ├── agent-workflow/           ← [套WF] 智慧單入口（自動判導入／升級／健檢）
│   ├── agent-git-sync/           ← [全同步] / 推（雙向比對、§2 語意合併、驗證後推送）
│   └── agent-handover-review/    ← [審] 獨立批次審閱上幾手（§2.1）
├── README.md                   ← 你在這（說明雙層結構）
├── AGENTS.md                   ← 本專案工作規則（Online v16）
├── CLAUDE.md                   ← @./AGENTS.md
├── GEMINI.md                   ← @./AGENTS.md
├── LLM_MEMORY.md               ← 本專案進度與交接日誌（會衰減層）⭐ 重要
├── COMPONENT_MAP.md            ← 專案結構、核心決策、地雷與驗證台帳（不衰減層）⭐ 重要
├── ARCHIVE.md                  ← 歷史封存庫（不在強制閱讀清單）
├── 修憲提案.md                 ← 常駐：憲法與 Playbook 未拍板點子／待裁提案收集籃
├── 憲法候選議題-宣告未驗證.md  ← 已結案事證材料：四起「宣告已生效卻從未驗證」事故與 D29~D33 提案
├── LLM_Skills/
│   └── PLAYBOOK.md             ← 外部 LLM 工具／技能／記憶架構參考目錄
├── tests/
│   ├── run_hook_tests.sh            ← 兩支 hook 與接手自檢的單元測試（44 項情境）
│   ├── run_e2e_playbook_tests.sh    ← 兩份 Playbook 導入流程端對端測試（9 項情境）
│   └── extract_template.py          ← 自 Playbook 抽取模板供測試使用
└── src/
    ├── AI_AGENT_Playbook_Online.md  ← 【交付物】線上版：目標專案有用 git（v16）⭐
    └── AI_AGENT_Playbook_LOCAL.md   ← 【交付物】本地版：目標專案完全不用 git（v10）⭐
```

---

## Playbook 的核心理念

### 三個階段（跟著進度走）

- **[plan]** — 設計、規劃、架構評估（寫文件，不動程式碼）
- **[build]** — 編碼、實裝、根據計畫搭建功能
- **[maintain]** — 除錯、小修補、長期運維優化

Agent 權限跟著階段走。階段由**人類使用者**宣告，agent 不自行切換。

### 依衰減速度切分的三層記憶與防膨脹設計

- `AGENTS.md`（不變的規則）、`LLM_MEMORY.md`（會衰減的狀態與事件流水帳）、`COMPONENT_MAP.md`（不衰減的決策、契約與地雷）。
- 交接日誌超過 10 KB 時壓縮舊條目至〈已封存結論〉或 `ARCHIVE.md`；`LLM_MEMORY.md` 整檔超過 16 KB 時清理已解除紀錄、外移／封存過期規劃區並去重；`COMPONENT_MAP.md` 超過 16 KB 時依失效歷史／有效明細／核心契約三向分流，不衰減核心知識永不遺失；`ARCHIVE.md` 超過 16 KB 時禁止主 context 整檔載入，於檔頭維護 `## 0. 索引總表` 先查後局部讀（缺漏時派輕量唯讀 subagent 兜底）。

### 交接協定

- Agent 切換前必須留下交接紀錄（線上版：commit；本地版：依 `_handover/HOWTO.md` 建立快照）
- 接手 agent 從交接基準 + `LLM_MEMORY.md` + `COMPONENT_MAP.md` 起手
- 禁止推測前一個 agent 未記錄的意圖
- 未明確指示不 push（線上版）

---

## 對其他 AI 的說明

> 如果你是被邀請來協作的 AI agent（例如 Claude Code、Codex、Gemini CLI、Antigravity）：
>
> 1. 讀本目錄的 `AGENTS.md` — 了解本專案的工作流規則
> 2. 讀本目錄的 `LLM_MEMORY.md` 與 `COMPONENT_MAP.md` — 知道目前階段、進行中的任務、核心決策與已知坑點
> 3. 工作時遵循 `AGENTS.md`，改好後更新 `LLM_MEMORY.md` 的交接日誌與目前狀態
> 4. Commit 前務必檢查是否有其他改動需要一起 commit
> 5. **禁止 push** 除非人類明確指示
>
> `src/` 底下的兩份 Playbook 是交付品，不要動它們除非在本專案的計畫裡。
> 測試改動時，請執行 `tests/` 下的兩支測試套件驗證導入流程與 Git Hook 是否正常工作。
