# LLM_MEMORY.md — 工作記憶（本倉用；規則見 AGENTS.md）

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態

- 目前階段: build
- 最後更新: 2026-12-02 09:23 / 當時階段: build
- 交接基準 commit: cb50f37 [plan] §2.1 跨模型審閱 7ecd8ea..d64abf1 通過（B0.2/D5 已對齊 D8）
- 進行中任務: 2026-12-02 09:23 §2.1 審結 `4586a00..7ecd8ea`（macOS Bash 3.2 與 `/var` 相容修補）通過，無待審；待 user 指示（如寫入 D2 修憲提案或推送）。
- 阻塞點: 無
- 已解除: 2026-12-02 09:23 跨模型審閱 `4586a00..7ecd8ea` 通過；2026-11-27 20:57 user 簽結 `fa3d508..4586a00`；歷次見〈G〉及 `ARCHIVE.md`。

## B. 專案架構（已定案）

- **B1 核心決策(D1～D45)**與 **B4 建置/測試指令**：不重複存放，詳見同 dir `COMPONENT_MAP.md` §0 與 §2。
- **B2 結構**：外層獨立 repo（`.gitattributes`、`scripts/hooks/{pre-commit,commit-msg}`、`scripts/{check_hooks,sync_skills,install_local_skills}.sh`、`skills/{agent-workflow,agent-git-sync}/`、`docs/`、`AGENTS.md` v19、`CLAUDE.md`/`GEMINI.md`、`LLM_MEMORY.md`、`COMPONENT_MAP.md`、`ARCHIVE.md`、`修憲提案.md`、`LLM_Skills/PLAYBOOK.md`、`tests/`）；交付物 `src/AI_AGENT_Playbook_{Online(v19),LOCAL(v13)}.md`。
- **B3 契約摘要**：
  - **P1 Review Loop**：異動 `LLM_MEMORY.md`/`README.md`/`ARCHIVE.md` 外 file 觸發（純 Branch C 憲法同步 `AGENTS.md`/`CLAUDE.md`/`GEMINI.md` 免寫記憶與免逐倉重審，D45）；`git diff <交接基準 commit>..HEAD -- <本 dir>` review；禁未清空同 context 自審與派 subagent 代審(D8)；`/clear`(非 `/compact`)重讀三檔獨立起手視同 new session；支援事後簽結與事前豁免(D34)；待決採 §5 白話優缺點編號呈現（純缺陷禁假優缺點，D41/D44）。
  - **P2 Git Hooks**：`commit-msg` 驗 `[plan|build|maintain|takeover]`(白名單 `Merge/Revert/fixup!/squash!`)；`pre-commit` 強制帶管轄 `LLM_MEMORY.md`（僅放行同層純憲法同步 `AGENTS.md`/`CLAUDE.md`/`GEMINI.md`，D45），配 §0 自檢防空設與母本 `scripts/check_hooks.sh`。
  - **P3 版本化(分支 C)**：整數版號（Online v19／LOCAL v13），`AGENTS.md` 整份覆蓋、`LLM_MEMORY.md` 只追加不改寫（純同步不碰記憶）。

## C. 短期目標

- [x] Online v18/LOCAL v12 正式升版、Skills 修補、`README.md` 重構與全 8 倉升級（2026-11-27 14:41 user 簽結）
- [x] Online v19/LOCAL v13（D45 純憲法同步免寫記憶）、新版 `pre-commit`、`workflow_upgrade.py` 與全 8 倉同步＋清理 v10～v18 洗版日誌並推送（2026-11-27，本倉 v19 審結通過）

## D. 中期目標

- （目前無）

## E. 長期目標

- （目前無）

## F. 交接日誌

### 2026-12-02 09:23 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: new session 跨模型審 `4586a00..HEAD -- . ':!Model_Council'`（`36e5a6a`/`7ecd8ea`）**通過**，覆寫基準 `cb50f37`（僅改本檔免審）：`pre-commit` 抽 `is_exempt_const_file()` 並同步模板 6、`run_hook_tests.sh` 補 `${_rc}`/`${_needle}`、`workflow_upgrade.py` 升早期 v19 hook 與 `has_symlink_in_repo_path()` 僅攔 repo 內 symlink、`install_local_skills.sh` `is_managed_link` 正規化絕對連結、`test_skills.py` 補 2 測，文件全同步。
- 驗證方式: `hooksPath=scripts/hooks`；macOS 實跑 `sync_skills --check` 3/3、`check_hooks` OK、hooks 51/51(0 SKIP)、E2E 9/9、`test_skills` 37/37(0 SKIP)、`workflow_scan` AUDIT、`workflow_upgrade --dry-run` `UP_TO_DATE`(byte-identical)、`diff --check` 過、大小合規。
- 下一個 agent 該做什麼: 無待審；待 user 指示下一步（如執行 `Model_Council` 4A 後段寫入 D2 至 `修憲提案.md` 或推送）。
- 地雷警告: 僅本地提交未 `push`。

### 2026-11-27 21:45 [build] Antigravity (Gemini 4 Hydrogen)

- 完成了什麼: ①§2.1 審結 `fa3d508..4586a00` 覆蓋基準 `4586a00`；②依 `1A` 修 macOS Bash 3.2.57 與 `/var` 相容：`pre-commit` 抽 `is_exempt_const_file()` 並同步模板 6、`run_hook_tests.sh` 改 `${_rc}`/`${_needle}`、`workflow_upgrade.py` 補升級舊 v19 hook 與 `has_symlink_in_repo_path()` 避 `/var`、修 `install_local_skills.sh` `is_managed_link`、補 2 測（37 項）；同步 `skills/`、`COMPONENT_MAP.md`、`docs/skills-runtime.md`、`README.md`。
- 驗證方式: `hooksPath=scripts/hooks`；macOS `sync_skills --check` 3/3、hooks 51/51(0 SKIP)、E2E 9/9、`test_skills` 37/37(0 SKIP)、scan AUDIT、upgrade `UP_TO_DATE`、`check_hooks` OK、模板 1/6 逐 byte、`diff --check`/無 `__pycache__`/大小過。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 4586a00..HEAD` 核 macOS `pre-commit`、`workflow_upgrade.py`、`install_local_skills.sh` 與 2 新測項。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 依 user 1A 全同步帶待審推遠端（D42，push≠審結）；禁自審。

### 2026-11-27 20:57 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user 2026-11-27 20:57 指示記錄**使用者已審閱結案** `fa3d508..4586a00`（`workflow_upgrade.py` 兩項 v19 邊界修補、2 新測與文件同步），覆蓋交接基準 `4586a00`（僅改本檔免審）。
- 驗證方式: `hooksPath=scripts/hooks`；檢視 `git diff fa3d508..4586a00` 確認範圍與邏輯一致；未重跑 test（沿用前手 15:15 Win 實測結果並依 §2.1 使用者事後簽結）。
- 下一個 agent 該做什麼: 無（待 user 指示下一任務或推送本筆結案 commit）。
- 地雷警告: 本筆僅本地提交未 `push`。

### 2026-11-27 15:15 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user 指示覆蓋基準 `fa3d508` 並修 `workflow_upgrade.py` 兩項 v19 邊界：(1)僅實際啟用 `core.hooksPath=scripts/hooks` 且具 v19 `pre-commit` 才免改記憶；(2)`main()` 追蹤同輪根層升級 v19 hook，使多層倉 `--dry-run`/`--apply` 一致。補 2 回歸 test（35 項）、修 Online v19 紀錄筆誤（6→7）並同步 `skills/`、`docs/skills-runtime.md`、`COMPONENT_MAP.md`、`README.md`。見 `docs/skills-runtime.md`。
- 驗證方式: `hooksPath=scripts/hooks`；Win `python -B tests/test_skills.py -v` 33 PASS＋2 原生 symlink SKIP（含 2 新測）、hooks 49/49（ksh SKIP）、E2E 9/9、SSOT 3/3、scan v19 clean、upgrade dry-run `UP_TO_DATE`、`diff --check`/無 `__pycache__`/大小過。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff fa3d508..HEAD` 核兩項邊界修補、2 新測與文件同步。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 僅本地提交未 `push`；禁同 context 自審。

### 2026-11-27 15:02 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: Windows 同步 `96cca3d..52d8a3e` 並複審 `386c042..52d8a3e`（Online v19／LOCAL v13、D45、`pre-commit`、`workflow_upgrade.py`）**通過**，覆蓋基準 `52d8a3e`（僅改本檔免審）：條文／模板 1 與 6 逐 byte 一致、同步點完整、`pre-commit` 放行與混改硬擋正確。另報 2 項非阻塞 `workflow_upgrade.py` 邊界（`hook_exempt` 未核實際 `core.hooksPath`；舊 hook 根＋子倉 `--dry-run`/`--apply` 預覽差）。
- 驗證方式: `hooksPath=scripts/hooks`；Win 實跑 hooks 49/49（ksh SKIP）、E2E 9/9、`test_skills` 31 PASS＋2 原生 symlink SKIP（含 2 項 v19 新測）、SSOT 3/3、`check_hooks` 1/1、scan v19 clean、upgrade dry-run `UP_TO_DATE`、模板 1/6 逐 byte、`sh -n`/`diff --check`/大小過。
- 下一個 agent 該做什麼: 待 user 決定是否修 `workflow_upgrade.py` 兩項非阻塞邊界，或進行下一任務；未明示不 push。
- 地雷警告: 僅本地提交未 `push`；Win 無 symlink 權限致 2 項原生連結 SKIP（上一手 Linux 已驗 33/33 0 SKIP）。

### 2026-11-27 14:47 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user 14:41 指示簽結 v18（`96cca3d..386c042`）覆蓋基準 `386c042` 並直升 Online v19／LOCAL v13（D45 純憲法同步免寫記憶）：更新雙版母本、本倉 `AGENTS.md` 與模板 6 `pre-commit`（僅改同層 `AGENTS.md`/`CLAUDE.md`/`GEMINI.md` 放行，混改硬擋）；改 `workflow_upgrade.py` 自動升舊 hook 並於具 v19 hook 後不碰 `LLM_MEMORY.md`；同步 `skills/`、`README.md`、`COMPONENT_MAP.md`、`docs/skills-runtime.md` 與 9 新測項。見 `COMPONENT_MAP.md` D45。
- 驗證方式: 模板 1/6 逐 byte 一致（13,590/11,047 B）；hooks 49/49（ksh SKIP 2）、E2E 9/9、`test_skills` 33/33（0 SKIP）、SSOT 3/3、`diff --check` 過。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 386c042..HEAD` 核 v19/v13、`pre-commit` 放行邊界與 `workflow_upgrade.py` 不碰記憶。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 依 user 明示做完後帶待審推送（D42，push≠審結）；禁自審。

### 2026-11-27 14:37 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 1A 複審 `802b0e5..96cca3d` 通過（Linux 29/29）覆蓋基準 `96cca3d`；升 Online v18／LOCAL v12（D44）並 `git rm 修憲草案.md`、同步 `AGENTS.md`/`skills/`；修 `workflow_upgrade.py`（下壓尾端空白＋階段註解／粗體解析）與 `test_skills.py` 動態版號；重構 `README.md`；瘦身雙記憶並建 `ARCHIVE.md` 索引；全 8 倉 35 處升 v18（含 12 處瘦身）。見 `COMPONENT_MAP.md` D44／`docs/skills-runtime.md`。
- 驗證方式: 模板與草案逐 byte 一致（13,278/10,891 B）；`test_skills` 31/31（0 SKIP）、hooks 42/42、E2E 9/9、SSOT 3/3、`check_hooks` 8/8、全 8 倉 `workflow_scan` 35/35 clean、`workflow_upgrade --dry-run` 35/35 `UP_TO_DATE`（HOLD=0）、`diff --check` 過。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 96cca3d..HEAD` 核 v18/v12、Skills 修補、`README.md` 與 `ARCHIVE.md` 索引。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 未改 `scripts/hooks/*`、全 8 倉未 push；`ARCHIVE.md` `22.9 KB` 已建索引，禁整檔載入。

### 2026-11-27 14:16 [build] Codex

- 完成了什麼: fetch／ff 同步 `825f7ba..802b0e5`，核上一手兩筆純 memory diff 通過；Linux 已審結原草案／九項修補，未自審舊 code。依 user D43 修 installer：先暫存試建 link，無權限則備妥受管副本才替換；補永久拒絕／MSYS2 深複製之安裝→更新→status→卸載與雙失敗保舊 test；README／runtime 對齊正式支援情境。
- 驗證方式: 上一手 Linux 紀錄 27/27（含原 symlink 兩項）、42/42、9/9；本輪 Windows 29 tests：27 PASS、2 原生 symlink SKIP；永久無權限全流程與雙失敗保舊均 PASS；sh 語法、SSOT 3/3、diff --check 通過。
- 下一個 agent 該做什麼: 本次改動需要審閱：核 `802b0e5..HEAD` 暫存替換與 D43；有權限 Linux 跑最新版 test 驗 link 成功分支。草案已審結，正式升版待 user 指示。
- 地雷警告: 原生 symlink SKIP 不等於 PASS，副本模式獨立驗收；COMPONENT_MAP 距 16 KB 僅餘約 178 B。等待 new session（或 /clear 清空 context）審閱；依本輪同步授權推 main 供換機測。

### 2026-11-27 14:05 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: Linux 獨立複審 `32a20e0..825f7ba` 兩項待審**通過**，覆蓋交接基準 `825f7ba`（僅改本檔免審）：`50a6bb3` 雙版修憲草案僅含預定 §0/§5 條文與版號；`c08df8a` 九項 Skills 修補、runtime 文件與 27 測項皆符裁定，禁區 0 異動。另報 2 項非阻塞小瑕疵（下壓尾端空白與 `--copy`→`--link` fallback）。
- 驗證方式: `hooksPath=scripts/hooks`；Linux 實跑 `test_skills.py` **27/27 PASS（0 SKIP，補齊 Win 2 項 symlink test）**、`run_hook_tests` 42/42（ksh SKIP）、`run_e2e` 9/9、`sync_skills --check` 3/3、`check_hooks` 1/1、`workflow_scan` v17 clean、`workflow_upgrade` dry-run `UP_TO_DATE`、`install_local_skills --status` 5 處 `[LINK]`、`sh -n`/`diff --check` 通過；記憶檔合規。
- 下一個 agent 該做什麼: 待 user 決定先修 `workflow_upgrade.py` 下壓尾端空白，或依 `修憲草案.md` 正式升版 Online v18／LOCAL v12；未經指示不 push。
- 地雷警告: 僅本地提交未 `push`；`COMPONENT_MAP.md` `15,907 B`（距 16 KB 餘 477 B），下次擴充前須先分流。

---

## G. 已封存結論（唯讀）

> 2026-07-05～11-26 舊日誌、A 區已解除歷史與 D1～D39 詳細決策皆存同 dir `ARCHIVE.md`（請先讀檔頭 `## 0. 索引總表`）。
> - 11-27 11:44～14:01：Codex 審計 2 Skills 揪 9 缺陷（11:51 Neon 審結）、完成 D42 九項修補＋27 test（`c08df8a`）與 v18/v12 `修憲草案.md`（`50a6bb3`）並推 `origin/main`（`825f7ba`），14:05 Neon 於 Linux 審結通過（27/27 PASS）。決議見 `COMPONENT_MAP.md` D42 與 `docs/skills-runtime.md`。
> - 11-27 13:19～13:36：九項 Skills 裁定與 D42 經 Codex 複審補三點（例外定位、合法 symlink unlink、既有 hooks 保護），`f2971b4` 於 13:43 文件審結。
> - 11-27 11:26～11:37：Windows 實機全套驗證並修補 3 相容缺陷（`run_e2e` `sys.argv`、`install_local_skills` Win fallback、`.gitattributes` `tests/*.{sh,py}` LF，`e70e196..36c9040`，`11:37` Argon 審結通過）。
> - 11-27 09:22～10:53：D40 巢狀修補、`workflow_upgrade.py` 與 Online v17／LOCAL v11 升版（`28ac620`）及全 8 倉 35 處升級推送全數審結完工（見 `COMPONENT_MAP.md` D40/D41）。

<!-- 專案技術脈絡見同 dir COMPONENT_MAP.md（AGENTS.md §0）。 -->
