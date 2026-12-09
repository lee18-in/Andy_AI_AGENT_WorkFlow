# LLM_MEMORY.md — 工作記憶（本倉用；規則見 AGENTS.md）

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態

- 目前階段: build
- 最後更新: 2026-12-09 14:05 / 當時階段: build
- 交接基準 commit: 594c03d [build] 記錄 agy deny 黑名單使用者已審閱結案
- 進行中任務: 等待 new session 審閱 `594c03d..HEAD`(D49 `config/models.json`＋`agent-council` 同步；`347e6fc`、`ad3bedb`)；user 自行實測中。
- 阻塞點: `594c03d..HEAD` D49 待審閱。
- 已解除: 2026-12-03 08:53 new session 審 `Model_Council` `871a7d2` 通過(詳該 dir 日誌)；2026-12-02 14:46 user 簽結 `3c86498..e6a2f36`(D48 MIT)；14:29 new session 審閱 `5489721..3c86498` 通過；2026-12-02 09:23 跨模型審閱 `4586a00..7ecd8ea` 通過；2026-11-27 20:57 user 簽結 `fa3d508..4586a00`；歷次見〈G〉及 `ARCHIVE.md`。

## B. 專案架構（已定案）

- **B1 核心決策(D1～D48)**與 **B4 建置/測試指令**：不重複存放，詳見同 dir `COMPONENT_MAP.md` §0 與 §2。
- **B2 結構**：外層獨立 repo（`.gitattributes`、`scripts/hooks/{pre-commit,commit-msg}`、`scripts/{check_hooks,sync_skills,install_local_skills}.sh`、`skills/{agent-workflow,agent-git-sync,agent-council}/`、`docs/`、`AGENTS.md` v20、`CLAUDE.md`/`GEMINI.md`、`LLM_MEMORY.md`、`COMPONENT_MAP.md`、`ARCHIVE.md`、`修憲提案.md`、`LLM_Skills/PLAYBOOK.md`、`tests/`）；交付物 `src/AI_AGENT_Playbook_{Online(v20),LOCAL(v13)}.md`。
- **B3 契約摘要**：
  - **P1 Review Loop**：異動 `LLM_MEMORY.md`/`README.md`/`ARCHIVE.md` 外 file 觸發（純 Branch C 憲法同步 `AGENTS.md`/`CLAUDE.md`/`GEMINI.md` 免寫記憶與免逐倉重審，D45）；`git diff <交接基準 commit>..HEAD -- <本 dir>` review；禁未清空同 context 自審與派 subagent 代審(D8)；`/clear`(非 `/compact`)重讀三檔獨立起手視同 new session；支援事後簽結與事前豁免(D34)；待決採 §5 白話優缺點編號呈現（純缺陷禁假優缺點，D41/D44）。
  - **P2 Git Hooks**：`commit-msg` 驗 `[plan|build|maintain|takeover]`(白名單 `Merge/Revert/fixup!/squash!`)；`pre-commit` 強制帶管轄 `LLM_MEMORY.md`（僅放行同層純憲法同步 `AGENTS.md`/`CLAUDE.md`/`GEMINI.md`，D45），配 §0 自檢防空設與母本 `scripts/check_hooks.sh`。
  - **P3 版本化(分支 C)**：整數版號（Online v20／LOCAL v13），`AGENTS.md` 整份覆蓋、`LLM_MEMORY.md` 只追加不改寫（純同步不碰記憶）。

## C. 短期目標

- [x] Online v18/LOCAL v12 正式升版、Skills 修補、`README.md` 重構與全 8 倉升級（2026-11-27 14:41 user 簽結）
- [x] Online v19/LOCAL v13（D45 純憲法同步免寫記憶）、新版 `pre-commit`、`workflow_upgrade.py` 與全 8 倉同步＋清理 v10～v18 洗版日誌並推送（2026-11-27，本倉 v19 審結通過）

## D. 中期目標

- （目前無）

## E. 長期目標

- （目前無）

## F. 交接日誌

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

### 2026-12-02 14:46 [build] Claude Code (Opus 5.5)

- 完成了什麼: user 於 14:46 明示「不用審了 我看過」→ 記 `使用者已審閱結案`，涵蓋 `3c86498..e6a2f36`(D48 MIT 授權)；覆寫基準 `e6a2f36`。另 user 詢問 plugin/marketplace 跨 CLI 打包後裁定暫不做，僅自用(本機 symlink 已涵蓋 5 目錄)。
- 驗證方式: 純 `LLM_MEMORY.md` 更新；`hooksPath=scripts/hooks`；`git status` 乾淨。
- 下一個 agent 該做什麼: 無。
- 地雷警告: 本筆未 `push`。

### 2026-12-02 14:29 [build] Claude Code (Opus 5.5)

- 完成了什麼: ①new session 審閱 `5489721..3c86498`(〈阻塞點〉① `--add-dir` 指示＋14:20 skill 副本同步)→**通過**：Step 6 `--add-dir` 與 `council.py` argparse/透傳一致、未重抄 §2.1(不違 D40)；副本與 `Model_Council/` 逐 byte 一致；清〈阻塞點〉，覆寫基準 `3c86498`。②依 user 裁 1A 加 MIT 授權(D48)：根 `LICENSE`、3 支 `SKILL.md` frontmatter `license: MIT`、`README` badge/結構列/〈授權〉節、`COMPONENT_MAP` D48＋結構列。
- 驗證方式: `hooksPath=scripts/hooks`；`sync_skills --check` 11/11 OK；`test_skills` 42 OK；hooks 51/51；E2E 9/9；`git diff --check` 過。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 3c86498..HEAD -- .`，核 `LICENSE` 為 MIT 標準原文、版權人 `Lee Andy (lee18-in)` 正確、frontmatter `license` 欄不破 skill 載入。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 未 `push`；GitHub 授權偵測需 push 後生效。

### 2026-12-02 14:20 [build] Claude Code (Opus 5.5)

- 完成了什麼: 依 user 授權跑 `sh scripts/sync_skills.sh` 單向同步 `Model_Council` `871a7d2`（`agy` A 側 `command(*)`＋deny 黑名單、拒權重試附糾正提示、prompt 改允許唯讀終端查詢）至 `skills/agent-council/{lib/council.py,prompts/*.md}`；本機 symlink 即時生效。11:43 待審下壓〈阻塞點〉。
- 驗證方式: `hooksPath=scripts/hooks`；`sh scripts/sync_skills.sh --check` 全 OK；`python3 tests/test_skills.py` OK；子 dir 28/28 test 與 V13 實機見 `Model_Council/COMPONENT_MAP.md`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff ea9072e..HEAD -- skills/agent-council`，核與 `Model_Council/` 逐 byte 一致；併審〈阻塞點〉①。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 依 user 授權帶待審直推（push≠審結）；A 側放行 command 後非唯讀沙箱（user 裁 1A）。

### 2026-12-02 11:43 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: ①user 於 11:42 明示「結案」→ 記 `使用者已審閱結案`，涵蓋 `8ed2996..3fff7ba`（skill 副本同步）；覆寫基準 `5489721`。②依 user「改讓我下次不要遇到相同問題」於 `skills/agent-council/SKILL.md` Step 6 補 `--add-dir <dir>` 參數與跨工作區必傳指示（防 `agy -p --mode plan` 讀 cwd 外檔案遭權限檢查擋掉；本機 5 目錄皆為 symlink 即時生效）。
- 驗證方式: `hooksPath=scripts/hooks`；`sh scripts/sync_skills.sh --check` 11/11 OK；`python3 tests/test_skills.py -v` 42/42 OK；`git diff --check` 過。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 5489721..HEAD -- . ':!Model_Council'`，核 `skills/agent-council/SKILL.md` Step 6 `--add-dir` 指示清晰且不違 D40。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 僅本地提交未 `push`。

### 2026-12-02 11:41 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user 授權於母倉跑 `sh scripts/sync_skills.sh` 單向同步 `Model_Council` `8ed2996`(`--add-dir` 透傳)至 `skills/agent-council/{council.sh,lib/council.py}`，並跑 `install_local_skills.sh` 刷新本機 5 目錄 symlink；覆寫基準 `8ed2996`（前無待審）。
- 驗證方式: `hooksPath=scripts/hooks`；`sh scripts/sync_skills.sh --check` 11/11 OK；`python3 tests/test_skills.py -v` 42/42 OK；`install_local_skills.sh --status` 5 目錄 `[LINK] agent-council`；`git diff --check` 過。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 8ed2996..HEAD -- . ':!Model_Council'`，核 `skills/agent-council/` 與 `Model_Council/` 逐 byte 一致。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 依 user 授權帶待審直推（D42，push≠審結）；`Model_Council` `8ed2996` 本身亦仍待審。

### 2026-12-02 11:21 [build] Claude Code (Opus 5.5)

- 完成了什麼: user 於 11:21 明示「不審了…我就相信你了」→ 記 `使用者已審閱結案`(user 明示免審結案，**未經實際審閱**)，涵蓋 母倉 `02dcbe9..91f61c0`(D46 skill＋D47 v20＋全倉同步)；清〈阻塞點〉，覆寫基準 `91f61c0`。
- 驗證方式: 純 `LLM_MEMORY.md` 更新；結案範圍內最後一次全套 test 見前筆紀錄。
- 下一個 agent 該做什麼: 無；如需他機使用，user 授權 `push` 後於他機 `git pull`＋`sh scripts/install_local_skills.sh`。
- 地雷警告: 上列改動未經獨立審閱即結案；日後若發現 v20/`agent-council` 缺陷依一般 `[maintain]` 流程修；未 `push`。

### 2026-12-02 11:20 [build] Claude Code (Opus 5.5)

- 完成了什麼: 依 user「授權照推薦執行、全倉部屬、加測試」升 Online v20（D47）：模板 1 §2.1 加 `Council Review`＋`No Self-Review` 例外、版號/版本紀錄、LOCAL 內 online 版號參照；`修憲提案.md` 移出已落地 D2；`workflow_upgrade --apply` 本倉＋`Model_Council` 升 v20；補 `test_constitution_single_source`；同步 `skills/`、`README`、`COMPONENT_MAP` D47。他倉 36 dir 純憲法同步已於各倉 commit（免寫記憶，D45）。
- 驗證方式: `test_skills` 42 OK、hooks 51/51、E2E 9/9、SSOT 11/11、`Model_Council` 23 OK、`check_hooks` 9 倉 OK；`~/Github` apply 36 UPGRADED／0 HOLD，8 倉按管轄階段分 14 commit(僅 `AGENTS.md`，`git commit -- <path>`)；複查 38 dir `UP_TO_DATE`、各倉 `AGENTS.md` 無未提交。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff e404044..HEAD -- . ':!Model_Council'`，核 v20 條文與 `Model_Council` B0.4 草案一致、版本紀錄、單一真相源 test；另審〈阻塞點〉`02dcbe9..e404044`。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: v20 未經獨立審閱即生效並同步全倉（user 授權照推薦執行）；審不過須回退各倉 `AGENTS.md`；未 `push`。

### 2026-12-02 11:16 [build] Claude Code (Opus 5.5)

- 完成了什麼: 依 user「改寫母倉 SKILLS」新增 `skills/agent-council/`（D46）：`SKILL.md`＋`sync_skills.sh` 單向同步 `Model_Council/` 之 `council.sh`/`lib`/`schemas`/`prompts`（SSOT 留子工作流）；同步 `COMPONENT_MAP` §0/§1/D46、`README`（結構＋`[會審]` 觸發列）、`docs/skills-runtime.md`；依 user 授權補 `test_skills` `AgentCouncilSkillTests` 4 項並 `install_local_skills.sh` 部署本機 5 目錄（symlink）。覆寫基準 `02dcbe9`（無待審）。
- 驗證方式: `sync_skills --check` 11/11；`test_skills` 41 OK(故意改副本→漂移 test FAIL，證有效)；hooks 51/51、E2E 9/9；`Model_Council` 23 OK；真 `agy` 零額度 `list`/`check` rc=0；`install --status` 5 目錄 `[LINK] agent-council`；未跑實模型 `run`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 02dcbe9..HEAD -- . ':!Model_Council'`，核 `SKILL.md` 流程合 `Model_Council` B0.1/B0.7/D4/D9、未重抄 §2.1 判準（D40）、`sync_skills.sh` 新條目與 D46 文件一致。等待 new session（或 /clear 清空 context，建議換模型）審閱；已部署(user 授權)，審不過則 `install_local_skills.sh --uninstall` 或移除該 skill 後重跑 install。
- 地雷警告: `skills/agent-council/` 為同步副本，**禁**直改；未 `push`。

## G. 已封存結論（唯讀）

> 2026-07-05～11-26 舊日誌、A 區已解除歷史與 D1～D39 詳細決策皆存同 dir `ARCHIVE.md`（請先讀檔頭 `## 0. 索引總表`）。
> - 11-27 20:57～12-02 09:35：user 簽結 `fa3d508..4586a00`；Hydrogen 修 macOS Bash 3.2／`/var` 相容(37 測)，09:23 跨模型審結 `4586a00..7ecd8ea`；09:35 D2 會審兼 §2.1 寫入 `修憲提案.md`(免審，後成 D47 v20)。詳 `COMPONENT_MAP.md` D45～D47、`docs/skills-runtime.md`。
> - 11-27 14:37～15:15：D43 複審過、升 Online v18／LOCAL v12（D44）並 `git rm 修憲草案.md`、`workflow_upgrade.py` 修補與 v19／v13（D45）實作，後於 20:57 user 簽結、21:45～09:23 macOS 修補審結（詳 `COMPONENT_MAP.md` D44/D45、`docs/skills-runtime.md`）。
> - 11-27 14:16：Codex 依 D43 修 `install_local_skills.sh` 暫存替換與無 symlink 權限受管副本保舊並補 test（29 項），後於 14:37 複審通過（詳 `COMPONENT_MAP.md` D43／`docs/skills-runtime.md`）。
> - 11-27 11:44～14:05：Codex 審計 2 Skills 揪 9 缺陷（11:51 Neon 審結）、完成 D42 九項修補＋27 test（`c08df8a`）與 v18/v12 `修憲草案.md`（`50a6bb3`）並推 `origin/main`（`825f7ba`），14:05 Neon 於 Linux 審結通過（27/27 PASS）。決議見 `COMPONENT_MAP.md` D42 與 `docs/skills-runtime.md`。
> - 11-27 13:19～13:36：九項 Skills 裁定與 D42 經 Codex 複審補三點（例外定位、合法 symlink unlink、既有 hooks 保護），`f2971b4` 於 13:43 文件審結。
> - 11-27 11:26～11:37：Windows 實機全套驗證並修補 3 相容缺陷（`run_e2e` `sys.argv`、`install_local_skills` Win fallback、`.gitattributes` `tests/*.{sh,py}` LF，`e70e196..36c9040`，`11:37` Argon 審結通過）。
> - 11-27 09:22～10:53：D40 巢狀修補、`workflow_upgrade.py` 與 Online v17／LOCAL v11 升版（`28ac620`）及全 8 倉 35 處升級推送全數審結完工（見 `COMPONENT_MAP.md` D40/D41）。

<!-- 專案技術脈絡見同 dir COMPONENT_MAP.md（AGENTS.md §0）。 -->
