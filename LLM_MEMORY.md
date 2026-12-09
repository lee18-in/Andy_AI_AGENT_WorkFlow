# LLM_MEMORY.md — 工作記憶（本倉用；規則見 AGENTS.md）

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態

- 目前階段: build
- 最後更新: 2026-12-09 15:30 / 當時階段: build
- 交接基準 commit: c3e4d58 [build] 跨模型審閱 1a82732..13cf835 通過並記錄 D50 實作前建議
- 進行中任務: 等待 new session 審閱 `c3e4d58..HEAD`(Online v21/LOCAL v14)；審過後依〈C〉P1～P4 開工。
- 阻塞點: `c3e4d58..HEAD` 待審閱（Online v21／LOCAL v14 升版）。
- 已解除: 2026-12-09 15:25 new session 跨模型(Gemini 4 Neon)審閱 `1a82732..13cf835` 通過(含子 dir `Model_Council` 與 `ko-cli` `57edfb7..eccf5bf`)；2026-12-09 14:16 user 實測 S/A/B 各級後簽結 `594c03d..1a82732`(D49)；2026-12-03 08:53 new session 審 `Model_Council` `871a7d2` 通過(詳該 dir 日誌)；2026-12-02 14:46 user 簽結 `3c86498..e6a2f36`(D48 MIT)；14:29 new session 審閱 `5489721..3c86498` 通過；2026-12-02 09:23 跨模型審閱 `4586a00..7ecd8ea` 通過；2026-11-27 20:57 user 簽結 `fa3d508..4586a00`；歷次見〈G〉及 `ARCHIVE.md`。

## B. 專案架構（已定案）

- **B1 核心決策(D1～D51)**與 **B4 建置/測試指令**：不重複存放，詳見同 dir `COMPONENT_MAP.md` §0 與 §2。
- **B2 結構**：外層獨立 repo（`.gitattributes`、`scripts/hooks/{pre-commit,commit-msg}`、`scripts/{check_hooks,sync_skills,install_local_skills}.sh`、`skills/{agent-workflow,agent-git-sync,agent-council}/`、`docs/`、`AGENTS.md` v21、`CLAUDE.md`/`GEMINI.md`、`LLM_MEMORY.md`、`COMPONENT_MAP.md`、`ARCHIVE.md`、`修憲提案.md`、`LLM_Skills/PLAYBOOK.md`、`tests/`）；交付物 `src/AI_AGENT_Playbook_{Online(v21),LOCAL(v14)}.md`。
- **B3 契約摘要**：
  - **P1 Review Loop**：異動 `LLM_MEMORY.md`/`README.md`/`ARCHIVE.md` 外 file 觸發（純 Branch C 憲法同步 `AGENTS.md`/`CLAUDE.md`/`GEMINI.md` 免寫記憶與免逐倉重審，D45）；`git diff <交接基準 commit>..HEAD -- <本 dir>` review；禁未清空同 context 自審與派 subagent 代審(D8)；`/clear`(非 `/compact`)重讀三檔獨立起手視同 new session；支援事後簽結與事前豁免(D34)；待決採 §5 白話優缺點編號呈現（純缺陷禁假優缺點，D41/D44）。
  - **P2 Git Hooks**：`commit-msg` 驗 `[plan|build|maintain|takeover]`(白名單 `Merge/Revert/fixup!/squash!`)；`pre-commit` 強制帶管轄 `LLM_MEMORY.md`（僅放行同層純憲法同步 `AGENTS.md`/`CLAUDE.md`/`GEMINI.md`，D45），配 §0 自檢防空設與母本 `scripts/check_hooks.sh`。
  - **P3 版本化(分支 C)**：整數版號（Online v20／LOCAL v13），`AGENTS.md` 整份覆蓋、`LLM_MEMORY.md` 只追加不改寫（純同步不碰記憶）。

## C. 短期目標

- [x] Online v18/LOCAL v12 正式升版、Skills 修補、`README.md` 重構與全 8 倉升級（2026-11-27 14:41 user 簽結）
- [x] Online v19/LOCAL v13（D45 純憲法同步免寫記憶）、新版 `pre-commit`、`workflow_upgrade.py` 與全 8 倉同步＋清理 v10～v18 洗版日誌並推送（2026-11-27，本倉 v19 審結通過）
- [ ] **省 token harness 化(已定案 D50，user 2026-12-09 15:10 裁 3/4/5 同意；1/2 暫緩)**，依序小步做、每步跑 test：
  - P1 交接 script `skills/agent-workflow/scripts/handover.py`：自動取本機時間、`git log -1` 填基準、產日誌骨架(4 欄＋標題格式)、檢大小門檻並提示封存；輸出精簡。
  - P2 檢查 script(同 dir)：驗日誌標題 regex、4 欄必填、單筆 ≤~1200 B、〈交接日誌〉>10 KB、三檔/`ARCHIVE.md` >16 KB、`ARCHIVE.md` 索引存在；由 `agent-workflow` 稽核呼叫；**禁**改 `scripts/hooks/`。
  - P3 統一 test runner(如 `scripts/run_tests.py`)：跑 `test_skills.py`＋`Model_Council` unittest(＋hooks/E2E)，成功每套 1 行、失敗只印失敗項，`--verbose` 看全文。
  - P4 會審紀錄：`Model_Council/lib/council.py` 每次 `run` 結束附 1 行 JSONL 至本機(如 `~/.config/agent-council/runs.jsonl`：日期/id/兩側模型＋強度/呼叫數/status)，`sync_skills.sh` 同步；ko-cli 同款紀錄另於該倉做。
  - 完成後：`SKILL.md`/`README.md`/`COMPONENT_MAP.md` 同步指令用法。
- [ ] 暫緩(user 15:14 更正：非否決，大綱看來暫覺不安全)：①`AGENTS.md` 細節移 skill——agent 建議 P2 上線後只縮「已有 script 機檢」之條文，語意紅線(禁自審等)留原文；②`COMPONENT_MAP.md` 只必讀〈六十秒〉——風險較高，須先把全部紅線濃縮入〈六十秒〉並試用；皆於 P1～P4 跑數週後再評估，屬修憲。
- [ ] 待議(未裁)：test 後 `git status` 髒檢查；會審試 Zen/PAL MCP consensus；ko-cli 對比 Claude Squad 等；減輕交接日誌負擔；規則遵守統計 script(3B)。

## D. 中期目標

- （目前無）

## E. 長期目標

- （目前無）

## F. 交接日誌

### 2026-12-09 15:30 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user 裁 1B 併加快速修憲條文升 Online v21／LOCAL v14（D51）：(1)雙版 §5 `Plain Replies` 補預設上限（`<=10 short lines`，非必需或未追問略檔名／hash／測試明細）；(2)雙版 §4 明訂小幅安全修憲略過草案前須先呈現字句並獲使用者明確回覆 `同意快速修憲`；同步 `skills/`、`README.md`、`COMPONENT_MAP.md`（封存 v18/v19 台帳入 `ARCHIVE.md`）；全 9 倉 39 處 `AGENTS.md` 同步為最終 v21 並分階段 commit（他倉純憲法同步免寫記憶，D45）。
- 驗證方式: `sync_skills.sh --check` 11/11 OK；`test_skills.py` 42/42 OK；`run_hook_tests.sh` 51/51 PASS；`run_e2e_playbook_tests.sh` 9/9 PASS；`Model_Council` 37/37 OK；`COMPONENT_MAP.md` 15,558 B <16 KB；全 9 倉 39 處 `UP_TO_DATE`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff c3e4d58..HEAD -- . ':!Model_Council'`，核 v21/v14 §5 條文、雙版同步點與 `ARCHIVE.md` 封存索引。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 全 9 倉皆僅本地提交未 `push`；v21 依 user 1B 裁示已同步全倉，審不過須回退各倉 `AGENTS.md`。

### 2026-12-09 15:25 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: new session 跨模型審閱 `1a82732..13cf835`（`skills/agent-council/lib/council.py` 標記檔查找副本＋`COMPONENT_MAP.md` D49/D50＋〈C〉D50 計畫）→**通過**：副本與 `Model_Council` 逐 byte 一致、D50 措辭符 user 裁示；清〈阻塞點〉、覆寫基準 `13cf835`。另附 D50 P1～P4 實作前避雷建議（P1 拆 `--start`/`--log` 防違 §2 覆寫基準、P2 共用 `workflow_scan` 且 1200 B 採 WARN、P3 納 `sync_skills --check`＋Win 無 `sh` 標 SKIP、P4 加 env 覆寫隔離 test＋記 `degraded`）。
- 驗證方式: macOS 27.2.1：`hooksPath=scripts/hooks`；`sync_skills.sh --check` 11/11 OK；`test_skills.py` 42/42 OK(0 skip)；`run_hook_tests.sh` 51/51 PASS；`run_e2e_playbook_tests.sh` 9/9 PASS；`Model_Council` 37/37 OK；實跑 `council.sh list`/`check --tier S/A/B` 過。
- 下一個 agent 該做什麼: 依〈C〉P1→P4 實作 D50（採上列避雷建議）；另 `COMPONENT_MAP.md` 已 15.8 KB（距 16 KB 僅剩 549 B），寫入新紀錄前須先搬移舊台帳/明細。
- 地雷警告: 僅本地提交未 `push`；本檔 B1 仍寫 `D1～D48`（實為 D50），下次改檔順修。

### 2026-12-09 15:10 [build] Claude Code (Opus 5.5)

- 完成了什麼: user 討論 harness 化後裁 3/4/5 同意、1/2 暫緩(15:14 user 更正非否決) → `COMPONENT_MAP.md` 記 D50；〈C〉寫定案計畫 P1～P4 與未裁待議。無 code 改動。
- 驗證方式: 純文件；`COMPONENT_MAP.md` 15.9 KB <16 KB。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 1a82732..HEAD -- . ':!Model_Council'`(併 14:20 標記檔查找)，核 D50 措辭與 user 裁示一致。審過後依〈C〉P1→P4 逐項實作，每步跑 test、P4 改 `Model_Council` SSOT 後 `sync_skills.sh`。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 未 `push`；P1/P2 輸出務必精簡(省 token 為本計畫目的)。

### 2026-12-09 14:20 [build] Claude Code (Opus 5.5)

- 完成了什麼: 依 user「做完直接推、換電腦審」：`Model_Council/lib/council.py` 查找序末段加讀複製安裝標記檔 `.agent-workflow-source` 反推 `config/models.json`(他機免手設 `MODELS_FILE`)＋1 test，`sync_skills.sh` 同步副本、本機重裝；`COMPONENT_MAP.md` D49 部署段改寫。為何：見 D49。
- 驗證方式: 子 dir marker test OK；本機複製安裝副本於 `COUNCIL_DEFAULTS_FILE=/nonexistent` 下 `list` 正確列三級；`test_skills.py` 42 OK(3 skipped)；`Model_Council` unittest 37 OK；`sync_skills.sh --check` 全 OK。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 1a82732..HEAD -- Model_Council/lib Model_Council/tests skills/agent-council COMPONENT_MAP.md Model_Council/COMPONENT_MAP.md`，核 Windows `/c/` 轉換與標記缺失降級；他機 `git pull`＋`install_local_skills.sh` 後拿掉 `MODELS_FILE` 實測 `--tier`。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 依 user 授權帶待審直推(push≠審結)；同時推 ko-cli(該倉待審)。

### 2026-12-09 14:16 [build] Claude Code (Opus 5.5)

- 完成了什麼: user 於 14:16 明示「每一個等級都按過了當我測完」→ 記 `使用者已審閱結案`，涵蓋 `594c03d..1a82732`(D49 `config/models.json`＋`agent-council` 同步＋子 dir D10)；new session 另已讀 diff 無異議(tier 解析、強度降級、`.py` 假 CLI)；清〈阻塞點〉，覆寫基準 `1a82732`；壓縮 12-02 舊日誌入〈G〉。
- 驗證方式: `sync_skills.sh --check` rc=0(11/11)；Windows `test_skills.py` 42 OK(3 skipped)；`Model_Council` unittest 36 OK；user 實機逐級(S/A/B)測會審代號。
- 下一個 agent 該做什麼: 無；macOS 未跑 `test_skills.py`。(更正：ko-cli 消費 D49 已於該倉 14:00 完成)
- 地雷警告: 未 `push`；他機 `git pull` 後須重跑 `install_local_skills.sh`，複製模式機另設 `MODELS_FILE`。

### 2026-12-09 13:52 [build] Claude Code (Opus 5.5)

- 完成了什麼: user 2026-12-09 裁 1A/2B＋授權直接開工：新增 `config/models.json`(D49，4 側×12 代號、S/A/B、L/M/H/X)；`skills/agent-council/` 經 `sync_skills.sh` 同步 Model_Council D10 並改 `SKILL.md` 等級用法；`tests/test_skills.py` 於 Windows 改用 `.py` 假 CLI；`config/models.json` G 側白名單 L/M/H；`COMPONENT_MAP.md` 記 D49。ko-cli 消費端尚未做。
- 驗證方式: `sync_skills.sh --check` rc=0；Windows `test_skills.py` 42 案 OK(3 skipped；基準 `594c03d` 1 FAIL WinError 193，改 `.py` 假 CLI 後消失)；`config/models.json` 經 Model_Council `test_repo_models_file_found_and_valid` 三級×四強度解析通過。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 594c03d..HEAD -- config skills/agent-council tests/test_skills.py .gitattributes COMPONENT_MAP.md`，核 D49 格式與 SKILL.md 措辭；macOS 跑 `test_skills.py`。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 未 `push`；本機 14:05 已重跑 `install_local_skills.sh`(複製模式)並於 `~/.config/agent-council/defaults` 設 `MODELS_FILE`，已裝副本 `check --tier S --effort X` 通過；他機 `git pull` 後須重跑 install，複製模式機另設 `MODELS_FILE`。user 將自行實測 ko 代號與會審。

### 2026-12-03 09:02 [build] Claude Code (Opus 5.5)

- 完成了什麼: user 於 09:02 明示「當我看過，改了測，有問題遇到再說」→ 記 `使用者已審閱結案`，涵蓋 `808367c..0efafa1`(子 dir agy deny 黑名單 10 項＋`skills/agent-council` 副本同步)；已併 `main`(`b08daba`)；覆寫基準 `b08daba`。
- 驗證方式: 純 `LLM_MEMORY.md` 更新；結案範圍最後一次 test 見前筆(28 OK／42 OK／`--check` rc=0)。
- 下一個 agent 該做什麼: 無；新 deny 項未經實機 `agy` 驗證，日後會審出現誤擋依 `[maintain]` 調整。
- 地雷警告: 未經獨立審閱即結案(user 明示)。

### 2026-12-03 08:58 [build] Claude Code (Opus 5.5)

- 完成了什麼: 依 user 令補 `Model_Council` agy deny 黑名單 10 項(詳該 dir 日誌)，`sync_skills.sh` 同步 `skills/agent-council/lib/council.py` 副本。
- 驗證方式: `sync_skills.sh --check` rc=0；`test_skills` 42 OK；`Model_Council` unittest 28 OK。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 808367c..HEAD -- skills/agent-council`，核副本與 `Model_Council/lib/council.py` 逐 byte 一致；併審 `Model_Council` 同筆。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 依 user 1A 推送 `claude/tender-cannon-iapoju`(push≠審結)。

### 2026-12-03 08:53 [build] Claude Code (Opus 5.5)

- 完成了什麼: user 令「整理無效記憶後審最後修改」：①子 dir `Model_Council` 待審 `871a7d2` 經 new session 審閱通過＋該 dir 過時記憶整理(詳其日誌)；②本檔 B1 決策範圍 `D1～D45`→`D1～D48`；覆寫基準 `808367c`。
- 驗證方式: `hooksPath=scripts/hooks`(雲端容器自檢補設)；`sync_skills.sh --check` rc=0；`test_skills` 42 OK；`Model_Council` unittest 28 OK。
- 下一個 agent 該做什麼: 無。
- 地雷警告: 未 `push`。

## G. 已封存結論（唯讀）

> 2026-07-05～11-26 舊日誌、A 區已解除歷史與 D1～D39 詳細決策皆存同 dir `ARCHIVE.md`（請先讀檔頭 `## 0. 索引總表`）。
> - 12-02 11:16～14:46：D46 新增 `agent-council` skill、D47 升 Online v20 全倉同步(11:21 user 免審結案)；`--add-dir` 指示與副本同步(14:29 new session 審過)；D48 MIT 授權(14:46 user 簽結)。詳 `COMPONENT_MAP.md` D46～D48。
> - 11-27 20:57～12-02 09:35：user 簽結 `fa3d508..4586a00`；Hydrogen 修 macOS Bash 3.2／`/var` 相容(37 測)，09:23 跨模型審結 `4586a00..7ecd8ea`；09:35 D2 會審兼 §2.1 寫入 `修憲提案.md`(免審，後成 D47 v20)。詳 `COMPONENT_MAP.md` D45～D47、`docs/skills-runtime.md`。
> - 11-27 14:37～15:15：D43 複審過、升 Online v18／LOCAL v12（D44）並 `git rm 修憲草案.md`、`workflow_upgrade.py` 修補與 v19／v13（D45）實作，後於 20:57 user 簽結、21:45～09:23 macOS 修補審結（詳 `COMPONENT_MAP.md` D44/D45、`docs/skills-runtime.md`）。
> - 11-27 14:16：Codex 依 D43 修 `install_local_skills.sh` 暫存替換與無 symlink 權限受管副本保舊並補 test（29 項），後於 14:37 複審通過（詳 `COMPONENT_MAP.md` D43／`docs/skills-runtime.md`）。
> - 11-27 11:44～14:05：Codex 審計 2 Skills 揪 9 缺陷（11:51 Neon 審結）、完成 D42 九項修補＋27 test（`c08df8a`）與 v18/v12 `修憲草案.md`（`50a6bb3`）並推 `origin/main`（`825f7ba`），14:05 Neon 於 Linux 審結通過（27/27 PASS）。決議見 `COMPONENT_MAP.md` D42 與 `docs/skills-runtime.md`。
> - 11-27 13:19～13:36：九項 Skills 裁定與 D42 經 Codex 複審補三點（例外定位、合法 symlink unlink、既有 hooks 保護），`f2971b4` 於 13:43 文件審結。
> - 11-27 11:26～11:37：Windows 實機全套驗證並修補 3 相容缺陷（`run_e2e` `sys.argv`、`install_local_skills` Win fallback、`.gitattributes` `tests/*.{sh,py}` LF，`e70e196..36c9040`，`11:37` Argon 審結通過）。
> - 11-27 09:22～10:53：D40 巢狀修補、`workflow_upgrade.py` 與 Online v17／LOCAL v11 升版（`28ac620`）及全 8 倉 35 處升級推送全數審結完工（見 `COMPONENT_MAP.md` D40/D41）。

<!-- 專案技術脈絡見同 dir COMPONENT_MAP.md（AGENTS.md §0）。 -->
