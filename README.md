<!-- AI AGENTS: Read ./AGENTS.md first, then ./LLM_MEMORY.md and ./COMPONENT_MAP.md.
     Do NOT write planning content into this file. -->

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

# AI_AGENT_WorkFlow — 多 Agent 協作工作流與標準 Skills

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> [!NOTE]
> **本倉修憲審閱階梯（使用者明示常設規則）**：純更新 `修憲提案.md` **免審**；提案進入 `修憲草案.md` 時審閱，正式修憲升版時再審一次。

本倉以自身 dogfooding 標準三層工作流（`AGENTS.md` + `LLM_MEMORY.md` + `COMPONENT_MAP.md`），並產出兩類交付物：

1. **Playbook 程序手冊＋實體模板（`src/`）**：手冊交給 LLM Agent 執行，模板（`src/templates/*/*.md.tmpl`）以指令直接複製（v22 起解綁單檔自足），分有 Git 與無 Git 雙變體：
   - **`src/AI_AGENT_Playbook_Online.md`**（**v22**，Git 專案）：以 commit、`git diff <交接基準 commit>..HEAD -- <dir>`、Git Hook（`pre-commit` + `commit-msg`）與 §0 環境自檢約束交接。
   - **`src/AI_AGENT_Playbook_LOCAL.md`**（**v15**，無 Git 小專案）：以 `_handover/snapshots/<時間戳>-<階段>/` 快照資料夾與 `_handover/HOWTO.md` 交接，無腳本與環境依賴。
2. **標準 Agent Skills（`skills/`）**：封裝 `[套WF]`（導入／升級／健檢）、`[全同步]`／`推`（雙向同步與語意合併）、`[會審]` 與職人層 `agent-crafts`（跨倉通用訣竅），搭配確定性 Python／POSIX sh 工具取代多輪人工貼文。

---

## 快速開始

### 方式 1：使用標準 Agent Skills（推薦，免手動貼上 Playbook）

採**兩階段自足架構**：一台電腦全域安裝一次工具，到任意專案資料夾下指令才寫入實體工作流檔；寫入後專案 100% 獨立運作，不依賴本倉。

#### 1. 安裝本機全域 Skills（每台電腦執行一次）

- **本機 clone 安裝（推薦）**：
  ```sh
  git clone https://github.com/lee18-in/Andy_AI_AGENT_WorkFlow.git
  cd Andy_AI_AGENT_WorkFlow
  sh scripts/install_local_skills.sh
  ```
  - 自動偵測本機 Antigravity（`~/.gemini/config/skills`）、Claude Code（`~/.claude/skills`）、Codex（`~/.codex/skills`）、Cursor（`~/.cursor/skills`）與 `~/.agents/skills`，先於暫存試建 symlink 再原子替換；日後本倉 `git pull` 即全機自動同步。
  - **永久無 symlink 權限為正式支援環境**（免升權、免改公司政策）：預設安裝於無法建 symlink 或 MSYS2 靜默深複製時自動切換受管副本，亦可明示 `--copy`；來源更新後重跑安裝即可更新，支援 `--status`（顯示 `[LINK]`/`[COPY]`）、`--uninstall`（僅清受管項＋孤兒，禁刪外來檔與來源重疊路徑）、`--force`、`--target <dir>`。任何安裝失敗保留舊安裝。
- **透過開放 Agent Skills CLI 安裝**：
  ```sh
  npx skills add lee18-in/Andy_AI_AGENT_WorkFlow -g
  ```

#### 2. 於任意專案／多倉目錄呼叫快捷指令

| 快捷指令 | 對應 Skill | 行為摘要 |
|---|---|---|
| `[套WF]` / `[套用WF]` / `[WF]` | `agent-workflow` | 先跑 `workflow_scan.py` 盤點單倉、巢狀子工作流或多倉父目錄；依結果自動分派 `SETUP`（分支 A/B）、`UPGRADE`（Online 優先走確定性 `workflow_upgrade.py` `--dry-run`→`--apply`）、`AUDIT`（`check_hooks.sh`＋記憶檔門檻健檢）或 `MISMATCH`（跨變體硬停）。 |
| `[全同步]` / `推` / `我看過 推` | `agent-git-sync` | Pre-Flight 檢三檔、hooks 與管轄內 dirty tree；有簽結語意先寫純 `LLM_MEMORY.md` 簽結；`fetch` 比對後依 §2 語意合併（`AGENTS.md`／`目前階段`／業務二選一硬停問人），過共用驗證閘門後才 `push`（不代審、不自審；語意合併測過可依 D42 帶待審推送並停手）。 |
| `[會審] <題目>` | `agent-council` | 由 `council.sh` 讓 2 家以上模型（Claude／Gemini／Codex／Grok）各自作答、由選定的 1 家合併，再由 Claude、Gemini 其中一家或兩家輪流審改至無異議（滿 3 輪交 user）；打 `[會審]` 跳出 4 步選單逐項挑模型等級與強度，熟手可打 `[會審 n抽m審 …抽 …審 …合]` 快速啟動，確認後才開跑，主 session 只讀 `final.md`。目標倉憲法 §2.1 具 `Council Review` 條前，結果僅作草稿互審、不取代 §2.1 審閱。 |

> 註：不另設 `[審]` Skill——審閱規則常駐於各倉 `AGENTS.md` §2.1，避免雙份維護與每輪額外清單 token 消耗。

#### 3. Skills 省 Token 機制

1. **已是最新版（`AUDIT`）不載入整份 Playbook**：僅讀精簡 `SKILL.md`＋跑 `workflow_scan.py`／`check_hooks.sh` 收工。
2. **單次掃描取代多輪試探**：`workflow_scan.py` 1 次呼叫算完版號、hooks 狀態、記憶檔大小與 `ARCHIVE.md` 索引。
3. **確定性升級與零洗版同步（v19）**：`workflow_upgrade.py` 逐 byte 覆蓋憲法、自動升級舊版標準 `pre-commit`；目標倉具 v19 `pre-commit` 後，純同步 `AGENTS.md`／轉接頭完全不碰 `LLM_MEMORY.md`、不灌升版日誌、不疊假待審，遇未提交憲法／上古 §5／LOCAL 改以 `[HOLD:*]` 攔截交人處理；`SETUP` 亦僅讀取對應變體段落。

### 方式 2：手動貼上 Playbook（無安裝 Skill 環境）

1. 依目標專案有無 Git 選 `src/AI_AGENT_Playbook_Online.md` 或 `src/AI_AGENT_Playbook_LOCAL.md`。
2. 複製全文貼給任何 LLM Agent（Claude Code / Codex / Gemini CLI / Antigravity / Cursor）並指定目標目錄。
3. Agent 自動判定分支 A（全新初始化）／B（現有專案防禦導入）／C（版本升級）執行。

---

## 專案結構

```
Andy_AI_AGENT_WorkFlow/
├── .gitattributes                       ← 鎖定 shell／Python script text eol=lf（防 Linux dash CRLF 死鎖）
├── AGENTS.md                            ← 本倉憲法（Online，精簡英文）
├── CLAUDE.md / GEMINI.md                ← 工具入口轉接頭（@./AGENTS.md）
├── LLM_MEMORY.md                        ← 會衰減層：目前狀態、交接基準、交接日誌
├── COMPONENT_MAP.md                     ← 不衰減層：六十秒進入狀況、結構契約、決策、地雷、驗證台帳
├── ARCHIVE.md                           ← 歷史封存庫（>16 KB 維檔頭 ## 0. 索引總表；非必讀）
├── README.md                            ← 本檔（人類向專案說明）
├── LICENSE                              ← MIT 授權全文
├── 修憲提案.md                          ← 常駐未拍板修憲點子收集籃（定稿走一次性修憲草案.md，升版同次 git rm）
├── 憲法候選議題-宣告未驗證.md           ← 2026-09-12 全機稽核事證（D29～D33）
├── LLM_Skills/PLAYBOOK.md               ← 外部 LLM tool／skill／memory 參考目錄
├── docs/
│   ├── skills-logic-audit-2026-11-27.md ← Skills 9 項邏輯審計事證與裁定
│   └── skills-runtime.md                ← Skills 落地契約、測試覆蓋與跨 OS 限制
├── src/                                 ← 【交付物】獨立 Playbook 母本（SSOT）
│   ├── AI_AGENT_Playbook_Online.md      ← Online 程序手冊（v22，Git）
│   ├── AI_AGENT_Playbook_LOCAL.md       ← LOCAL 程序手冊（v15，無 Git 快照）
│   ├── CHANGELOG_{Online,LOCAL}.md      ← 版本紀錄（分支 C 版差比對用）
│   └── templates/{online,local}/*.md.tmpl ← 實體模板（直接複製覆蓋；hooks SSOT 為 scripts/hooks/）
├── crafts/*.md                          ← 職人層 SSOT（跨倉通用訣竅，同步入 skills/agent-crafts/）
├── skills/                              ← 【交付物】標準 Agent Skills
│   ├── agent-workflow/                  ← [套WF]（SKILL.md + scripts/{_workflow_lib,workflow_scan,workflow_upgrade,handover,workflow_check}.py + check_hooks.sh + references/ + templates/）
│   ├── agent-git-sync/                  ← [全同步] / 推（SKILL.md）
│   ├── agent-crafts/                    ← 職人層（SKILL.md + crafts/ 自母倉同步）
│   └── agent-council/                   ← [會審]（SKILL.md；council.sh／lib／schemas／prompts 自 Model_Council/ 同步）
├── scripts/
│   ├── hooks/{pre-commit, commit-msg}   ← 本倉啟用之模板 6 Git Hook（core.hooksPath=scripts/hooks）
│   ├── check_hooks.sh                   ← 單倉／多倉 core.hooksPath 健檢（預設唯讀，--fix 僅修空值倉）
│   ├── sync_skills.sh                   ← 逐 byte 同步 Playbook／CHANGELOG／templates／hooks／crafts／check_hooks.sh／Model_Council/ 至 skills/（--check 驗零漂移＋孤兒）
│   ├── run_tests.py                     ← 統一精簡測試入口（5 套全過 6 行、失敗只印錯處；--verbose 看全文）
│   └── install_local_skills.sh          ← 本機全域 Skills 安裝／更新／狀態／卸載腳本
└── tests/
    ├── run_hook_tests.sh                ← 雙 Hook、巢狀管轄、非 ASCII、前提缺失與 v19 豁免回歸（51 測項）
    ├── run_e2e_playbook_tests.sh        ← Online／LOCAL 分支 A/B/C 與跨變體守衛 E2E（9 測項）
    └── test_skills.py                   ← Installer／Scanner／Upgrader（含 v21→v22 記憶遷移）／稽核沙盒測試
```

---

## 核心設計理念

- **三階段權限邊界**：`[plan]`（純文字規劃不動 code）、`[build]`（小步實作即驗、PDCA 失敗追根因固化入專案 test／`COMPONENT_MAP.md`）、`[maintain]`（除錯與維運不改架構）；僅人類可切換階段。
- **依衰減速度切分三檔＋防膨脹門檻**：
  - `AGENTS.md`（不變憲法，跨倉一致零例外）、`LLM_MEMORY.md`（會衰減狀態與流水帳）、`COMPONENT_MAP.md`（不衰減契約、決策與地雷）。
  - 門檻：交接日誌 `>10 KB` 壓入〈已封存結論〉或 `ARCHIVE.md`；`LLM_MEMORY.md >16 KB` 清舊紀錄與去重；`COMPONENT_MAP.md >16 KB` 三向分流（失效歷史→`ARCHIVE.md`、有效明細→`docs/`、主檔留紅線＋指路）；`ARCHIVE.md >16 KB` 禁整檔載入，於檔頭維護 `## 0. 索引總表` 先查後局部讀。
- **分層語系與自然白話回覆（v16／v18）**：僅 `AGENTS.md` 用精簡電報體英文；記憶檔、`README.md`、code 註解與日誌用電報體繁中＋高頻英文原詞；對人回覆採自然繁中完整白話句、結論先行、省 output token（不套用電報體）。
- **嚴格交接與獨立審閱（Review Loop）**：Online 採 `交接基準 commit` 先審後覆蓋＋雙 Hook 硬擋（禁 `--no-verify`）；改動 `LLM_MEMORY.md`/`README.md`/`ARCHIVE.md` 外任一檔須標 `本次改動需要審閱`（v19 起純 Branch C 憲法同步 `AGENTS.md`/`CLAUDE.md`/`GEMINI.md` 由 `pre-commit` 自動放行，免寫記憶與免逐倉重審），禁未清空同 context 自審或派 subagent 代審（`/clear` 重讀三檔視同新 session），並支援使用者事後簽結與事前豁免；v20 起 user 觸發之跨模型會審（`[會審]`，≥2 家廠商、每棒新起唯讀程序）可依 §2.1 `Council Review` 條取代 new session 審閱；未獲明示禁 `push`。

---

## 本倉開發與驗證指令

於 repo 根目錄執行（改動 `src/` 或 `scripts/check_hooks.sh` 時必先跑 `sh scripts/sync_skills.sh`）：

```sh
python3 scripts/run_tests.py        # 一鍵精簡跑全 5 套（sync/skills/council/hooks/e2e；--verbose 看全文）
sh scripts/sync_skills.sh --check   # 驗 skills/ 與 src/（Playbook 拆檔結果）、check_hooks.sh、Model_Council/ 會審執行檔逐 byte 一致
sh tests/run_hook_tests.sh          # Git Hook 與 §0 自檢回歸測試（Windows 用 Git Bash）
sh tests/run_e2e_playbook_tests.sh  # Online / LOCAL Playbook 端對端導入測試
python3 tests/test_skills.py -v     # Skills / handover / check / runner 沙盒回歸測試
sh scripts/check_hooks.sh           # 唯讀健檢 core.hooksPath
```

---

## 對協作 AI Agent 的指引

1. 先讀本目錄 [AGENTS.md](AGENTS.md)、[LLM_MEMORY.md](LLM_MEMORY.md) 與 [COMPONENT_MAP.md](COMPONENT_MAP.md)，依 §0 順序完成環境自檢與待審核對。
2. `src/` 下兩份 Playbook 為交付母本，僅於計畫定案或使用者明示升版時修改；修改後必同步 `skills/`（`sh scripts/sync_skills.sh`）並跑完上述全部驗證。
3. 異動非免審檔案後於 `LLM_MEMORY.md` 記明驗證方式與 `本次改動需要審閱`，未獲明確指示禁止 `push`。

---

## 授權

本專案採 [MIT License](LICENSE)，涵蓋 `src/` Playbook、`skills/`、`scripts/` 與 `Model_Council/` 全部內容。可自由使用、修改、再散布與商用；唯須於副本或實質部分保留原版權聲明與授權全文。軟體依「現狀」提供，不附任何擔保。
