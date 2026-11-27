# LLM_MEMORY.md — 工作記憶（本倉用；規則見 AGENTS.md）

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態

- 目前階段: build
- 最後更新: 2026-11-27 11:26 / 當時階段: build
- 交接基準 commit: e70e196 [build] 記錄推送 04ebd40..HEAD 至 origin/main
- 進行中任務: Windows 實機全套測試與 3 項跨平台修補已完成並本地提交（未 push）；等待新 session 審閱。
- 阻塞點: 無
- 已解除: `04ebd40..882676f` `workflow_upgrade.py` 實作與 Windows 跨平台修補（2026-11-27 10:56 Gemini 4 Argon 審閱通過）；`31a516d..28ac620` Online v17／LOCAL v11 升版（2026-11-27 10:10 使用者簽結）；其餘見〈G〉與 `ARCHIVE.md`。

## B. 專案架構（已定案）

- **B1 核心決策(D1～D41)**與 **B4 建置/測試指令**：不重複存放，詳見同 dir `COMPONENT_MAP.md` §0 與 §2。
- **B2 結構**：外層獨立 repo（`.gitattributes`、`scripts/hooks/{pre-commit,commit-msg}`、`scripts/{check_hooks,sync_skills,install_local_skills}.sh`、`skills/{agent-workflow,agent-git-sync}/`、`AGENTS.md` v17、`CLAUDE.md`/`GEMINI.md`、`LLM_MEMORY.md`、`COMPONENT_MAP.md`、`ARCHIVE.md`、`修憲提案.md`、`LLM_Skills/PLAYBOOK.md`、`tests/`）；交付物 `src/AI_AGENT_Playbook_{Online(v17),LOCAL(v11)}.md`。
- **B3 契約摘要**：
  - **P1 Review Loop**：異動 `LLM_MEMORY.md`/`README.md`/`ARCHIVE.md` 外 file 觸發；`git diff <交接基準 commit>..HEAD -- <本 dir>` review；禁未清空同 context 自審與派 subagent 代審(D8)；`/clear`(非 `/compact`)重讀三檔獨立起手視同 new session；支援事後簽結與事前豁免(D34)；待決採 §5 編號極簡呈現（純缺陷禁假優缺點，D41）。
  - **P2 Git Hooks**：`commit-msg` 驗 `[plan|build|maintain|takeover]`(白名單 `Merge/Revert/fixup!/squash!`)；`pre-commit` 強制帶管轄 `LLM_MEMORY.md` 硬擋零例外，配 §0 自檢防空設與母本 `scripts/check_hooks.sh`。
  - **P3 版本化(分支 C)**：整數版號（Online v17／LOCAL v11），`AGENTS.md` 整份覆蓋、`LLM_MEMORY.md` 只追加不改寫。

## C. 短期目標

- [x] Online v14/LOCAL v8 升版、雙套件驗證、全 12 倉(35 處)佈署與雙機合併推送（user 2026-11-24 14:31 簽結）
- [x] `修憲草案.md`(v15/v9 共 8 項)與本倉精省瘦身獨立審結（2026-11-24 15:06 Gemini 4 Argon 審閱通過）
- [x] Online v15/LOCAL v9 正式升版、新增 `scripts/check_hooks.sh`、跑雙 test 並同次 `git rm 修憲草案.md`（`48a03ae`，user 2026-11-24 15:54 簽結）
- [x] 全 12 倉(35 處 `AGENTS.md`)同步佈署 Online v15、瘦身超標記憶檔並推送 `origin/main`（user 2026-11-24 15:54 簽結）
- [x] Online v16/LOCAL v10 正式升版、雙 test/`check_hooks.sh` 驗證並同次 `git rm 修憲草案.md`（2026-11-26 10:35 user 簽結）
- [x] 全 8 倉（36 處 `AGENTS.md`，含 `AndyToolBox` 整併後所有子目錄）同步佈署 Online v16 並推送 `origin/main`，且跨倉 9 處 `>16 KB` `ARCHIVE.md` 皆已補建檔頭索引並推送（2026-11-26 完工）
- [x] Online v17/LOCAL v11 正式升版、同步 Skills SSOT、雙 test/`check_hooks`/`workflow_scan` 驗證並同次 `git rm 修憲草案.md`（`28ac620`，2026-11-27 10:10 user 簽結）
- [x] 本倉推送 `origin/main`，並以 `[套WF]` 批次升級全 8 倉 35 處至 Online v17（含 `EnergyDissipation_S01P01B01` v12→v17 與 `COMPONENT_MAP` 瘦身）後同步推送（2026-11-27 完工）

## D. 中期目標

- （目前無；原 Build Micro-Loop 與 `B-Step 4` 掃描對照表已於 v15/v9 落地，見 D38）

## E. 長期目標

- （目前無；原多 LLM 生態分化規則已於 v15/v9 落地，見 D38）

## F. 交接日誌

### 2026-11-27 11:26 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: Win 實機測試並修補 3 缺陷（不動憲法/`src/`/`scripts/hooks/`）：(1)`run_e2e_playbook_tests.sh` 改 `sys.argv[1]` 傳路徑修 MSYS2 `python -c` 漏轉 `/c/...`；(2)`install_local_skills.sh` `--link` 驗 `[ -L ]` 失敗退回受管副本寫 `.agent-workflow-source`，修誤報 `[FOREIGN]`；(3)`.gitattributes` 鎖 `tests/*.{sh,py}` LF，搬 `COMPONENT_MAP` 舊台帳入 `ARCHIVE.md`。為何改：確保 Win 全過（見 `COMPONENT_MAP` §3/§4）。
- 驗證方式: `hooksPath=scripts/hooks`；禁區 0 B；8 支 sh `sh/bash/dash -n`、11 支 script 全 LF/`py_compile`；`sync_skills` 3/3、`check_hooks` 3/3；`run_hook_tests` 42/42、`run_e2e` 9/9；Win 21 項＋Skills 沙盒全 PASS；記憶合規。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff e70e196..HEAD -- .` 核 3 項 Win 修補、記憶更新及禁區 0 B。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 本 Win 機 `core.hooksPath` 原空已設 `scripts/hooks`；僅本地提交未 `push`；禁自審。

### 2026-11-27 11:09 [build] Antigravity (Gemini 4 Argon)

- 完成了什麼: 審結上三手(`10:17` `04ebd40`、`10:21` `0b74cdd`、`10:53` `882676f`)**通過**並依 user 指示推送 `04ebd40..HEAD` 至 `origin/main`，清〈阻塞點〉並覆蓋基準 `882676f`(僅改本檔免審)：(1)`04ebd40` 僅改本檔，8 倉 35 處皆 `online v17 | clean`；(2)`0b74cdd` `workflow_upgrade.py` 守 Branch C(模板 1 逐 byte 一致、保階段/任務、待審下壓與基準保留、全類 `HOLD:*`)並同步 5 檔；(3)`882676f` Win 跨平台修補(`.as_posix()`、`quotePath=false`/UTF-8、CRLF 等效/保留、`list2cmdline`)無誤；壓 `09:45～10:10` 入〈G〉。
- 驗證方式: `hooksPath=scripts/hooks`；禁區 0 B；`sync_skills --check` 3/3、`check_hooks` 8/8 OK；35 處 scan/dry-run `UP_TO_DATE`；`py_compile`、`sh/bash/dash -n`、LF；雙套件 42/42 & 9/9 PASS；`/tmp` 驗中文空白子目錄、CRLF、待審下壓、Hook 提交與 Win/POSIX 引號全過；`git push` 後 `main...origin/main` 同步；記憶合規。
- 下一個 agent 該做什麼: 無（本倉已與 `origin/main` 完全同步）。
- 地雷警告: 無。

### 2026-11-27 10:53 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user 指示累積修補 `workflow_upgrade.py`/`workflow_scan.py`/`SKILL.md` Windows 跨平台缺陷（守原基準 `04ebd40` 並下壓 `10:21` 入〈阻塞點〉）：(1) 路徑改 `.as_posix()`；(2) `run_git` 加 `-c core.quotePath=false`/UTF-8＋stdio UTF-8；(3) `UP_TO_DATE` 容忍 CRLF 並保留 `LLM_MEMORY` 原換行；(4) Win 指令改 `list2cmdline` 雙引號；(5) `SKILL.md` 補 Win `python`/Git Bash 註記。為何改：確保 Win/Linux/macOS 通用。
- 驗證方式: `hooksPath=scripts/hooks`；禁區 `04ebd40..HEAD` 0 B；AST 過、`sync_skills --check` 3/3；`/tmp` 驗 CRLF 等效/保留、中文空白子目錄、Win/POSIX 引號全過；全機 35 處 scan/dry-run clean；記憶合規。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 04ebd40..HEAD -- .` 一次批次審閱 `0b74cdd` 與本筆 Windows 跨平台修補及禁區 0 B。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 僅本地提交未 `push`（領先 2 commits）；禁自審。

### 2026-11-27 10:21 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 實作確定性升級腳本 `skills/agent-workflow/scripts/workflow_upgrade.py`（不動憲法與 `src/`）：預設 `--dry-run`、`--apply` 逐 byte 寫入模板 1、保 `目前階段`/`進行中任務`、自動待審下壓與基準判斷、寫前攔截 `HOLD:BLOAT/CUSTOM/DIRTY_AGENTS/LOCAL/MISMATCH/TIME_ORDER` 並印逐檔 `git add`；同步 `SKILL.md`/`sync_skills.sh`/`.gitattributes`/`README`/`COMPONENT_MAP`(D40)。為何改：讓便宜模型穩跑 `[套WF]`。
- 驗證方式: `hooksPath=scripts/hooks`；禁區 0 B；`py_compile`、`sh/bash/dash -n`、`sync_skills --check` 3/3；`/tmp` 11 情境沙盒(含 Hook 提交/無根 monorepo/全類 `HOLD`)全過；全機 35 處 dry-run `UP_TO_DATE`；雙套件 42/42 & 9/9 PASS；記憶合規。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 04ebd40..HEAD -- .` 核 `workflow_upgrade.py` 邊界邏輯、`SKILL.md`/`sync_skills.sh`/`.gitattributes`/`README`/`COMPONENT_MAP` 及禁區 0 B。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 僅本地提交未 `push`；禁自審。

### 2026-11-27 10:17 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user「推 全倉 套WF」：(1) 推送本倉 `dd0f918..09b1dff` 至 `origin/main`；(2) 以 `[套WF]` 將其餘 7 倉 34 處（33 處 v16→v17＋`EnergyDissipation_S01P01B01` v12→v17 並精簡 `COMPONENT_MAP` 降至 `<16 KB`）同步升至 Online v17，同步瘦身 6 處緊繃記憶檔、守各倉既有任務與〈待審下壓保護〉，逐倉經 Hook 提交並推送 `origin/main`；(3) 壓本檔 `09:22～09:38` 入〈G〉（僅改本檔免審）。
- 驗證方式: `workflow_scan.py /home/winbug3/GitHub` 35/35 `online v17 | clean`；`check_hooks.sh` 8/8 OK；8 倉全數 `main...origin/main`；本檔 `<16 KB`、F 區 `<10 KB`。
- 下一個 agent 該做什麼: 無（全 8 倉 35 處已對齊 Online v17 並推送遠端；其他電腦 `git pull` 本倉後跑一次 `sh scripts/install_local_skills.sh` 即可啟用全域 Skills）。
- 地雷警告: 其餘 7 倉本次升級均含 `AGENTS.md` 異動，已於各倉日誌標註待審（不影響遠端已同步）；`buswatch` 未納入工作區 untracked `data/*.log`。

---

## G. 已封存結論（唯讀）

> 2026-07-05～08-10 長日誌與 2026-08-11～11-24 A 區歷史已解除紀錄皆存同 dir `ARCHIVE.md`。
> - 11-27 09:22～10:10：完成 D40 巢狀子目錄修補（`1A 2A`）、Skills 3 機制入檔、`修憲草案.md`(v17/v11)定稿與 4 缺陷修補（`dd0f918..da67594`，於 09:45 Argon／09:57 Opus 5.5 雙審通過）；於 `10:04` 正式升版 Online v17／LOCAL v11 並同步 Skills SSOT（`28ac620`，`10:10` user 簽結；長期事實存 `COMPONENT_MAP.md` D40/D41）。
> - 08-11～08-27：補五檔英文編碼聲明(v9/v4)；36/36、9/9 PASS；`src/Online/` 演練殘留已刪。
> - 09-12～10-22：全機稽核 `hooksPath` 空值與 `.gitignore` 引號失效(D29～D33)；v10 三層架構回移；升 v11/v5(D29～D34，40/40、9/9 PASS，11:05 簽結)；增 `LLM_Skills/PLAYBOOK.md`。
> - 10-28～11-18：升 v12/v6(D35，Grok 初/複審結)；搬入 `UserPersonalizedMemory/`(§6 待裁)；五項邊界審計後升 v13/v7(D36)、補獨立倉 hook/`.gitattributes`、全 12 倉(35 處)同步(44/44、9/9 PASS，19:39 簽結)。
> - 11-20～11-24 13:51：拆常駐 `修憲提案.md` 與一次性 `修憲草案.md`；另機 11-21 09:37 與本機 16:28 全 12 倉推同步；11-23 16:46 另機 `2A`/`4A`/`5A` 轉入 `修憲提案.md` 並於 D38 落地；11-24 13:47～13:51 v14/v8 草案複審修訂(`1A`～`6A`)經 Gemini 4 Argon 審結(`53c14fd..c29c36b`)。
> - 11-24 14:00～14:07：升 Online v14/LOCAL v8(D37，`10,191 B`/`8,057 B`，44/44、9/9 PASS，同次 `git rm 修憲草案.md`)並佈署全 12 倉 35 處(`DLN/Linux`、`Qrcode` 補 `COMPONENT_MAP.md`)，14:31 簽結。
> - 11-24 14:28～15:06：完成雙機語意合併與全 12 倉推送；定稿 v15/v9 `修憲草案.md`(8 項，電報體＋單 token 原詞＋去裝飾標記＋模板 2 去重複註解)並瘦身本倉(`5943b9a..b17b095`)，經 Gemini 4 Argon 審結通過。
> - 11-24 15:21～15:56：升 Online v15/LOCAL v9(`48a03ae`，D38)、增 `check_hooks.sh`、同次 `git rm 修憲草案.md`(44/44、9/9 PASS)，佈署全 12 倉 35 處與瘦身 5 處超標記憶，15:54 user 簽結並推全 12 倉 `origin/main`。
> - 11-25 13:46～15:37：user 明示純更新 `修憲提案.md` 免審（寫入 `README.md` 與 `修憲提案.md`，進草案/升版再審）；`ARCHIVE.md` 方案由初版 `search_archive.py` 收斂為 16 KB＋檔頭 `## 0. 索引總表`＋輕量唯讀 subagent 兜底（否決腳本與獨立索引檔）。
> - 11-25 15:55～23:34：收錄分層語系 `1B` 至 `修憲提案.md`（否決全英 `1C`）；Argon 審結提案轉定稿 v16/v10 `修憲草案.md` 並推 `origin/main`；Neon 審結 `20aa944..82ef9a0` 通過並推遠端（建議 `B-Step 4` 補索引位置註記，已入 D39）。
> - 11-26 09:22～09:29：Claude Opus 5.5、Gemini 4 Neon、Gemini 4 Argon 三方複審 `修憲草案.md` 均推 `1A 2A 3A 4A`（刪未實測 token 數守 D30、§3 留繁中範例、雙版 §0 拆 `ARCHIVE.md > 16 KB` 蓋全搬入源、§4 改 `this file's dir prevails`；見 D39）。
> - 11-26 09:44～10:35：Neon 依 `1A 2A 3A 4A` 修草案，Opus 5.5 審結通過(`b51602c..9993f52`)；升 Online v16/LOCAL v10(D39，42/42、9/9 PASS，同次 `git rm 修憲草案.md`)，10:35 user 簽結並全 8 倉 36 處同步推 `origin/main`。
> - 11-26 11:09～16:32：核實跨 5 倉 9 處 `>16 KB` `ARCHIVE.md` 皆已補建 `## 0. 索引總表` 並同步遠端；將 `UserPersonalizedMemory/` 搬遷至 `AndyLee18_WorkSpace` 並自本倉 `git rm -r`（`29cf203..36d0ca7`，16:32 user 簽結推送）。
> - 11-26 22:35～23:35：落地 D40 標準 Skills（`agent-workflow`/`agent-git-sync` `1B`、`sync_skills`/`install_local_skills`、依 `1A 2A 3B 4C` 刪 `agent-handover-review` 並遷 `4C` 入 DLN `645c31f`）；Opus 5.5 審結初版(`9e98077..5708c3d`)，Neon 複審與 `1A～4A` 修補(`fd96653..dd0f918`)於 11-27 08:58 審結。

<!-- 專案技術脈絡見同 dir COMPONENT_MAP.md（AGENTS.md §0）。 -->
