# LLM_MEMORY.md — 工作記憶（本倉用；規則見 AGENTS.md）

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態

- 目前階段: build
- 最後更新: 2026-11-27 14:26 / 當時階段: build
- 交接基準 commit: 96cca3d [build] 支援永久無 symlink 權限並驗證完整副本流程
- 進行中任務: 已完成 `802b0e5..96cca3d`（1A）獨立複審通過、Online v18／LOCAL v12 正式升版（D44）、Skills 同步與修補（`workflow_upgrade.py` 下壓尾端空白、`test_skills.py` 動態版號）、`README.md` 重構及雙記憶檔瘦身，並同步刪 `修憲草案.md`；待 new session 審閱本倉後再由 user 決定是否 push。
- 阻塞點: 無
- 已解除: Linux 複審 `802b0e5..96cca3d`（D43 永久無 symlink 權限與暫存替換，29/29 PASS 含 link 成功分支與雙 fallback）通過；歷次見〈G〉及 `ARCHIVE.md`。

## B. 專案架構（已定案）

- **B1 核心決策(D1～D44)**與 **B4 建置/測試指令**：不重複存放，詳見同 dir `COMPONENT_MAP.md` §0 與 §2。
- **B2 結構**：外層獨立 repo（`.gitattributes`、`scripts/hooks/{pre-commit,commit-msg}`、`scripts/{check_hooks,sync_skills,install_local_skills}.sh`、`skills/{agent-workflow,agent-git-sync}/`、`docs/`、`AGENTS.md` v18、`CLAUDE.md`/`GEMINI.md`、`LLM_MEMORY.md`、`COMPONENT_MAP.md`、`ARCHIVE.md`、`修憲提案.md`、`LLM_Skills/PLAYBOOK.md`、`tests/`）；交付物 `src/AI_AGENT_Playbook_{Online(v18),LOCAL(v12)}.md`。
- **B3 契約摘要**：
  - **P1 Review Loop**：異動 `LLM_MEMORY.md`/`README.md`/`ARCHIVE.md` 外 file 觸發；`git diff <交接基準 commit>..HEAD -- <本 dir>` review；禁未清空同 context 自審與派 subagent 代審(D8)；`/clear`(非 `/compact`)重讀三檔獨立起手視同 new session；支援事後簽結與事前豁免(D34)；待決採 §5 白話優缺點編號呈現（純缺陷禁假優缺點，D41/D44）。
  - **P2 Git Hooks**：`commit-msg` 驗 `[plan|build|maintain|takeover]`(白名單 `Merge/Revert/fixup!/squash!`)；`pre-commit` 強制帶管轄 `LLM_MEMORY.md` 硬擋零例外，配 §0 自檢防空設與母本 `scripts/check_hooks.sh`。
  - **P3 版本化(分支 C)**：整數版號（Online v18／LOCAL v12），`AGENTS.md` 整份覆蓋、`LLM_MEMORY.md` 只追加不改寫。

## C. 短期目標

- [x] Online v17/LOCAL v11 正式升版與全 8 倉 35 處升級推送（2026-11-27 完工）
- [x] Skills 九項修補、D42/D43 落地與 Linux 29/29 複審通過（2026-11-27 完工）
- [x] Online v18/LOCAL v12 正式升版（D44）、Skills 同步與修補、`README.md` 重構及記憶檔瘦身（2026-11-27，待審）
- [ ] 全 8 倉套用 `[套WF]` 升級至 Online v18（執行中，跨倉待審與推送依 user 指示）

## D. 中期目標

- （目前無）

## E. 長期目標

- （目前無）

## F. 交接日誌

### 2026-11-27 14:26 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: (1)獨立複審 `802b0e5..96cca3d` 通過（Linux 29/29 PASS 含 link 成功分支），覆蓋交接基準 `96cca3d`；(2)依已審 `修憲草案.md` 升 Online v18／LOCAL v12（D44）並 `git rm 修憲草案.md`、同步 `AGENTS.md` 與 `skills/` SSOT；(3)修 `workflow_upgrade.py` 下壓尾端空白與空行、`test_skills.py` 動態版號＋新測項；(4)重構 `README.md`；(5)瘦身 `LLM_MEMORY.md`/`COMPONENT_MAP.md` 並於 `ARCHIVE.md` 建 `## 0. 索引總表`。為何改見 `COMPONENT_MAP.md` D44 與 `docs/skills-runtime.md`。
- 驗證方式: `hooksPath=scripts/hooks`；逐 byte 核對雙版模板 1 與草案及 `AGENTS.md` 一致（Online 13,278 B/95L、LOCAL 10,891 B/88L）；`test_skills` **30/30 PASS（0 SKIP）**、`run_hook_tests` 42/42（ksh SKIP 2）、`run_e2e` 9/9、`sync_skills --check` 3/3、`check_hooks` 8/8、`workflow_scan` v18 clean、`workflow_upgrade --dry-run` `UP_TO_DATE`、`diff --check` 通過；記憶檔全合規。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 96cca3d..HEAD` 核對 Online v18／LOCAL v12 條文一致、`workflow_upgrade.py` 下壓空白修補、`README.md` 重構與 `ARCHIVE.md` 索引封存。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 未改 `scripts/hooks/*`；未經 user 明示不 push；`ARCHIVE.md` 已過 16 KB（`22.9 KB`）並已補檔頭 `## 0. 索引總表`，依 §0 禁整檔載入主 context。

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
