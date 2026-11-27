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

1. **`src/AI_AGENT_Playbook_Online.md`** — 線上版（目前 **v17**），適用**有在用 git** 的專案
   - 交接歷程靠 git commit，Review Loop 用 `git diff <交接基準 commit>..HEAD -- <本 dir>`，約束層是 Git Hook（`pre-commit` + `commit-msg`）與 §0 接手環境自檢。
   - 專案有沒有接 GitHub 遠端都適用——遠端相關條文都是禁止性質，沒有遠端時不會觸發。

2. **`src/AI_AGENT_Playbook_LOCAL.md`** — 本地版（目前 **v11**），適用**完全不用 git** 的小專案
   - 交接歷程靠 `_handover/snapshots/<時間戳>-<階段>/` 快照資料夾，操作程序與審閱比對規範於 `_handover/HOWTO.md`，無腳本與執行環境依賴。
   - 整個專案目錄壓縮起來就是完整交接（含全部歷程），不需要帳號、不需要網路。
   - 適用情境：不值得為它開一個 repo 的小東西。快照是整包複製，不適合大專案或含大量二進位檔的專案。

兩份都是「複製全文貼給任何 LLM Agent + 指定目標專案目錄」的用法，Agent 會自動判定專案狀況走對應分支（A 全新初始化／B 既有專案防禦導入／C 既有 Playbook 升級），包含防卡關、防膨脹、多 agent 協作的核心檔案模板全文。

---

## 快速開始

### 如果你要用 Skills 快速呼叫（免複製貼上 Playbook）

Skills 採**「一台電腦全域裝一次安裝器，所有工作資料夾直接通用」**設計。

#### 1. 部署／安裝 Skills（一台電腦只做一次）

- **方式 A（推薦：自己常用的電腦 — `git clone`＋Symlink，日後 `git pull` 自動更新全機）**：
  ```sh
  git clone https://github.com/<你的帳號>/Andy_AI_AGENT_WorkFlow.git
  cd Andy_AI_AGENT_WorkFlow
  sh scripts/install_local_skills.sh
  ```
  - 自動偵測本機 Antigravity（`~/.gemini/config/skills`）、Claude Code（`~/.claude/skills`）、Codex（`~/.codex/skills`）、Cursor（`~/.cursor/skills`）與 `~/.agents/skills` 建立 symlink；日後本倉升版只要 `git pull`（或喊 `[全同步]`），全機所有工作資料夾呼叫的 Skill 即自動同步最新版。
  - 永久無 symlink 權限也是正式支援環境，無須升權或改公司政策。預設安裝失敗時自動改用受管副本，也可直接用 `sh scripts/install_local_skills.sh --copy`；來源更新後重跑安裝即可更新，`--status` 顯示 `[COPY]`，`--uninstall` 正常移除。副本／連結都先備妥再替換，安裝失敗保留舊內容。
- **方式 B（GitHub 公開倉一行指令安裝／單一工作資料夾安裝）**：
  ```sh
  # 透過開放 Agent Skills CLI 全域安裝（加 -g）或僅裝入當前工作資料夾
  npx skills add <你的帳號>/Andy_AI_AGENT_WorkFlow -g
  # 或用本倉腳本指定單一目標目錄
  sh scripts/install_local_skills.sh --target /path/to/工作資料夾/.agents/skills
  ```

#### 2. 到工作資料夾怎麼用？（兩階段關係：全域裝工具 → 資料夾喊指令生實體檔）

全域安裝只是把「自動安裝／升級器」放進 AI 工具技能庫，**不會自動往你的新資料夾塞檔案**。當你打開任何新工作資料夾或既有專案，直接在 AI 對話框輸入：

- **`[套WF]`**（`agent-workflow`）：先掃描單倉、巢狀工作流或多倉。新專案依 Playbook 建立完整配套；Online 舊專案由 `workflow_upgrade.py` 覆蓋憲法、保留任務／階段／待審基準，補缺漏入口檔與 repo 根 hooks／LF 設定。既有自訂檔與 hooksPath 保留；預設 `.git/hooks` 有腳本則警告、不切換路徑。缺 `COMPONENT_MAP.md` 僅回報，交 AI 依專案實況補建；子目錄操作不越界補 parent。超標、未提交憲法、上古脈絡或 LOCAL 快照需求以 `[HOLD:*]` 回報。配套確認完整後，專案可在未安裝 Skill 的電腦獨立運作。
- **`[全同步]`** / **`推`**（`agent-git-sync`）：先保存管轄內未提交變更，再處理明示簽結與同步。每條 push 路徑都要有目前版本的驗證證據；依 D42，語意合併測過後可帶待審推送，推完停手。推送不代表審閱結案。
- *(註：`[審]` 直接由各倉常駐 `AGENTS.md` §2.1 處理，不另包 Skill 以免重複佔用每輪清單 token。)*

#### 3. 為什麼用 `[套WF]` 比手動貼上 Playbook 更省 Token？

1. **已是最新版時（`AUDIT` 健檢）免載入整份 Playbook**：AI 先讀精簡 `SKILL.md` 並跑 `workflow_scan.py`；若已是最新版，直接跑 `check_hooks.sh`（Git 倉）回報收工，完全不載入整份 `AI_AGENT_Playbook_Online.md`（或 LOCAL 版）。
2. **`workflow_scan.py` 單次呼叫取代 AI 多輪摸索**：用 Python 1 次 tool call 算完單倉或全機多倉的版號、hooks 狀態與記憶檔大小門檻，大幅減少 AI 來回試探的 Turn 數（每少一輪 tool call，就少重送一次累積對話歷史）。
3. **`SETUP`／`UPGRADE` 按需局部讀取**：手動貼上會把分支 A/B/C 與 6 份模板從第 1 輪永久釘在 User Prompt 每輪重送；走 `[套WF]` 時 AI 已先由掃描器得知確切動作，僅按需讀取對應變體與所需步驟／模板。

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
├── .gitattributes                ← 鎖定全部 shell／Python 腳本 text eol=lf
├── scripts/
│   ├── hooks/                    ← 本倉啟用的 Git Hook（pre-commit + commit-msg）
│   ├── check_hooks.sh            ← 跨倉／單倉 core.hooksPath 健檢工具（預設唯讀，--fix 僅修空值倉）
│   ├── sync_skills.sh            ← 單向同步 src/ 與 check_hooks.sh 至 skills/（--check 驗漂移）
│   └── install_local_skills.sh   ← 一鍵安裝 skills/* 至本機各 Agent 全域目錄（預設 symlink，防誤刪外來項＋孤兒清理）
├── skills/                       ← 標準 Agent Skills（零私密內容，可跨工具載入）
│   ├── agent-workflow/           ← [套WF] 智慧單入口（自動判導入／升級／健檢）
│   └── agent-git-sync/           ← [全同步] / 推（雙向比對、§2 語意合併、驗證後推送）
├── README.md                   ← 你在這（說明雙層結構）
├── AGENTS.md                   ← 本專案工作規則（Online v17）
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
    ├── AI_AGENT_Playbook_Online.md  ← 【交付物】線上版：目標專案有用 git（v17）⭐
    └── AI_AGENT_Playbook_LOCAL.md   ← 【交付物】本地版：目標專案完全不用 git（v11）⭐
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
