# LLM_MEMORY.md — 工作記憶（本倉用；規則見 AGENTS.md）

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態

- 目前階段: build
- 最後更新: 2026-11-26 22:35 / 當時階段: build
- 交接基準 commit: 9e98077 [build] 記錄使用者簽結移除 UserPersonalizedMemory/ 並覆蓋交接基準
- 進行中任務: 已依 user `1A 2A 3B 4C` 裁定將 Skills 精簡為 2 包（`[套WF]`/`[全同步]`，移除重複之 `agent-handover-review` 並清本機 5 工具目錄 symlink）、修訂 `修憲提案.md`（僅留 `1A`），並將 `4C` 各 CLI `yolo` 入口遷入 `Development_Learning_Notes/CLI_IDE_Setting`；待新 session 審閱或 user 簽結。
- 阻塞點: 無
- 已解除: `29cf203..36d0ca7` 移除已搬遷之 `UserPersonalizedMemory/`（2026-11-26 16:32 使用者已審閱結案）；`7327add..b965a03` Online v16/LOCAL v10 升版與移除 `修憲草案.md`（2026-11-26 10:35 使用者已審閱結案）；其餘歷史審結詳見〈G〉與 `ARCHIVE.md`。

## B. 專案架構（已定案）

- **B1 核心決策(D1～D40)**與 **B4 建置/測試指令**：不重複存放，詳見同 dir `COMPONENT_MAP.md` §0 與 §2。
- **B2 結構**：外層獨立 repo（`.gitattributes`、`scripts/hooks/{pre-commit,commit-msg}`、`scripts/{check_hooks,sync_skills,install_local_skills}.sh`、`skills/{agent-workflow,agent-git-sync}/`、`AGENTS.md` v16、`CLAUDE.md`/`GEMINI.md`、`LLM_MEMORY.md`、`COMPONENT_MAP.md`、`ARCHIVE.md`、`修憲提案.md`、`LLM_Skills/PLAYBOOK.md`、`tests/`）；交付物 `src/AI_AGENT_Playbook_{Online(v16),LOCAL(v10)}.md`。
- **B3 契約摘要**：
  - **P1 Review Loop**：異動 `LLM_MEMORY.md`/`README.md`/`ARCHIVE.md` 外 file 觸發；`git diff <交接基準 commit>..HEAD -- <本 dir>` review；禁未清空同 context 自審與派 subagent 代審(D8)；`/clear`(非 `/compact`)重讀三檔獨立起手視同 new session；支援事後簽結與事前豁免(D34)；待決採 §5 編號極簡呈現。
  - **P2 Git Hooks**：`commit-msg` 驗 `[plan|build|maintain|takeover]`(白名單 `Merge/Revert/fixup!/squash!`)；`pre-commit` 強制帶管轄 `LLM_MEMORY.md` 硬擋零例外，配 §0 自檢防空設與母本 `scripts/check_hooks.sh`。
  - **P3 版本化(分支 C)**：整數版號（Online v16／LOCAL v10），`AGENTS.md` 整份覆蓋、`LLM_MEMORY.md` 只追加不改寫。

## C. 短期目標

- [x] Online v14/LOCAL v8 升版、雙套件驗證、全 12 倉(35 處)佈署與雙機合併推送（user 2026-11-24 14:31 簽結）
- [x] `修憲草案.md`(v15/v9 共 8 項)與本倉精省瘦身獨立審結（2026-11-24 15:06 Gemini 4 Argon 審閱通過）
- [x] Online v15/LOCAL v9 正式升版、新增 `scripts/check_hooks.sh`、跑雙 test 並同次 `git rm 修憲草案.md`（`48a03ae`，user 2026-11-24 15:54 簽結）
- [x] 全 12 倉(35 處 `AGENTS.md`)同步佈署 Online v15、瘦身超標記憶檔並推送 `origin/main`（user 2026-11-24 15:54 簽結）
- [x] Online v16/LOCAL v10 正式升版、雙 test/`check_hooks.sh` 驗證並同次 `git rm 修憲草案.md`（2026-11-26 10:35 user 簽結）
- [x] 全 8 倉（36 處 `AGENTS.md`，含 `AndyToolBox` 整併後所有子目錄）同步佈署 Online v16 並推送 `origin/main`，且跨倉 9 處 `>16 KB` `ARCHIVE.md` 皆已補建檔頭索引並推送（2026-11-26 完工）

## D. 中期目標

- （目前無；原 Build Micro-Loop 與 `B-Step 4` 掃描對照表已於 v15/v9 落地，見 D38）

## E. 長期目標

- （目前無；原多 LLM 生態分化規則已於 v15/v9 落地，見 D38）

## F. 交接日誌

### 2026-11-26 22:35 [build] Antigravity (Gemini 4 Argon)

- 完成了什麼: 覆蓋基準 `9e98077`；①建 `skills/`（`1B`＋`[套WF]`/`[全同步]`）、`workflow_scan.py`、`scripts/{sync_skills,install_local_skills}.sh`，補 `.gitattributes` LF、同步 `README`/`COMPONENT_MAP`(D40)，symlink 裝 5 目錄（不動 `AGENTS`/`src/`）；②依 user `1A 2A 3B 4C`：`git rm -r skills/agent-handover-review` 並清 5 目錄 symlink(`2A`)，`修憲提案` 留 `1A`(禁改模板 6 hooks)/刪 `3B`，`4C` 遷 `DLN/CLI_IDE_Setting`。為何改：落地 D40 與四提案裁定。
- 驗證方式: `hooksPath=scripts/hooks`；`sync_skills --check` 3/3；`install_local_skills --status` 5 目錄 2 LINK；`run_hook_tests` 42/42、`run_e2e` 9/9 PASS；記憶過門檻。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 9e98077..HEAD -- .` 核 2 Skill 符 §2/§2.1、兩腳本安全、`agent-handover-review` 淨除、`AGENTS`/`src/` 0 異動與 D40。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 未 `push`；禁自審；掃出 `AndyLee18_WorkSpace/EnergyDissipation_S01P01B01` 仍 v12 且 `COMPONENT_MAP` >16 KB（未代改）。

### 2026-11-26 16:32 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: user 16:32 明示「我看過 推」：`29cf203..36d0ca7`（移除已搬遷之 `UserPersonalizedMemory/`）使用者已審閱結案，覆蓋基準 `36d0ca7`，並將本倉推送至 `origin/main`。
- 驗證方式: `hooksPath=scripts/hooks`；`git diff --name-only` 僅異動 `LLM_MEMORY.md`（免新審閱）；F `<10 KB`、本檔 `<16 KB`、本筆 `<=1200 B`；`git push origin main` 驗證通過。
- 下一個 agent 該做什麼: 無待審阻塞；本倉工作樹與遠端同步，等待 user 下一項指令。
- 地雷警告: 無（本筆已依 user 明示推送 `origin/main`）。

### 2026-11-26 16:27 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 覆蓋基準 `29cf203`；依 user 指示將 `UserPersonalizedMemory/` 搬至 `AndyLee18_WorkSpace/UserPersonalizedMemory`（搬前於子目錄批次審結 `5d90e96..HEAD`），本倉 `git rm -r` 並清理 `README.md`/`COMPONENT_MAP.md`/`LLM_MEMORY.md`；壓 `11-26 09:22～09:29` 入〈G〉並清 A 區舊紀錄控 `<16 KB`。為何改：依 user 指示移出個人記憶。
- 驗證方式: `hooksPath=scripts/hooks`；`cmp` 驗目標倉四檔(`UPM`/`AGENTS`/`CLAUDE`/`GEMINI`)與 `29cf203` 逐 byte 一致；`grep` 驗結構檔無殘留待辦；F `<10 KB`、本檔 `<16 KB`、本筆 `<=1200 B`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 29cf203..HEAD -- .` 核 `UserPersonalizedMemory/` 淨除、`README`/`COMPONENT_MAP` 同步、`src/`/`tests/`/`AGENTS` 零誤觸、F→G 無失真。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: `29cf203`～本筆未 `push`（須 user 明示）；本 context 禁自審。

### 2026-11-26 11:09 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 覆蓋基準 `a5f5b1b`；應 user 指示核實並回填跨倉 9 處 `>16 KB` `ARCHIVE.md` 檔頭 `## 0. 索引總表` 補建已全數完工推送（更新 A/C 區狀態）。
- 驗證方式: `hooksPath=scripts/hooks`；`python3` 掃描全機 `/home/winbug3/GitHub` 9 處 `>16 KB` `ARCHIVE.md` 全具 `## 0. 索引總表`、無寫死行號、純新增零刪行，所屬 5 倉皆 `main...origin/main` 同步；本檔 `<16 KB`/F `<10 KB`/本筆 `<=1200 B`。
- 下一個 agent 該做什麼: 無待審阻塞（僅改 `LLM_MEMORY.md` 免審）；本波已完全收工，後續僅剩 `UserPersonalizedMemory/` §6 待 user 裁定。
- 地雷警告: 本筆未 push（須 user 明示）。

### 2026-11-26 10:35 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: user 10:35 明示「我看過 同步8倉後推」：`7327add..b965a03`（v16/v10 升版與移除 `修憲草案.md`）使用者已審閱結案；全 8 倉含子目錄 35 處（含 `UPM/` `7b91499`，全 36 處齊一）升 Online v16（壓 3 處舊日誌、不動 9 處大 `ARCHIVE` 索引），覆蓋基準 `7b91499` 並全 8 倉推 `origin/main`（`996042d`/`611c967`/`63205d2`/`38ac50c`/`8d8635a`/`fdb97d2`/`8a3a517`＋本倉）。
- 驗證方式: `hooksPath=scripts/hooks`；`python3` 驗全 36 處 `AGENTS.md` 逐 byte 一致(`12,405 B`/93 行)、全 35 處記憶 `<16 KB`/日誌 `<10 KB`/單筆 `<=1200 B`；全 8 倉 hooks 放行、`check_hooks.sh` 8/8 OK、`git push origin main` 全過；本檔 `<16 KB`/F `<10 KB`/本筆 `<=1200 B`。
- 下一個 agent 該做什麼: 無待審阻塞（僅改 `LLM_MEMORY.md` 免審）；後續可續辦 `UserPersonalizedMemory/` §6 或檢視便宜模型補建 9 處大 `ARCHIVE` 索引。
- 地雷警告: 全 8 倉已依 user 明示推送 `origin/main`；`buswatch` untracked `data/*.log` 與 `DLN/ESP-IR-TR/web/__pycache__/` 均未納入版控。

### 2026-11-26 10:26 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 覆蓋基準 `7327add`；依草案 §三升 Online v16/LOCAL v10（雙版文首/`B-Step 4`/`C-Step 1,3` 補 `ARCHIVE` 索引/英模板 1 留警告/版本紀錄）、覆蓋根 `AGENTS.md`、同步 `COMPONENT_MAP`(D39/台帳)/`README`/`修憲提案`/e2e 註解、同次 `git rm 修憲草案.md`；壓 `11-25 15:55～23:34` 入〈G〉。為何改：落地 D39。
- 驗證方式: `hooksPath=scripts/hooks`；`run_hook_tests.sh` 42/42 PASS（`ksh` SKIP 2）；`run_e2e_playbook_tests.sh` 9/9 PASS；`check_hooks.sh` 8/8 OK；`python3` 驗 Online(12,405 B/93 行)/LOCAL(10,015 B/86 行)逐 byte 符草案、`ARCHIVE` 同句、整檔 `<16 KB`/F `<10 KB`/本筆 `<=1200 B`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 7327add..HEAD -- .` 核雙版 Playbook、根 `AGENTS.md`、D39、`README`/`修憲提案`/`git rm 修憲草案.md`、F→G 無失真且無未實測 token 數。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: `24e91d5`～本筆未 push；禁自審；user 明示跨倉先升級、7 處 `>16 KB` `ARCHIVE` 索引交便宜模型做。

### 2026-11-26 10:20 [build] Antigravity (Claude Opus 5.5)

- 完成了什麼: 依 §2.1 審結 `b51602c..9993f52`（09:44 Neon 修草案）**通過**，覆蓋基準 `9993f52`：`1A` 刪未實測 token 數、主因改 `MUST`/`NEVER` 遵從度、D39/版本紀錄禁寫省 token；`2A` Online §3 繁中範例並入錨點清單（LOCAL §3 無 commit 範例不適用）；`3A` 雙版 §0 獨立 `ARCHIVE.md > 16 KB` 條同句、蓋全搬入源；`4A` Online §4 改 `this file's dir prevails`（LOCAL v9 原無該條，不適用）；`B-Step 4` 位置註記雙版同步；F→G 壓 `11-25 13:46～15:37` 無失真。
- 驗證方式: `hooksPath=scripts/hooks`；`git diff --name-status` 僅 2 檔、禁區 diff `0` bytes；`python3` 實測逐字稿 Online `12,405 B`/93 行、LOCAL `10,015 B`/86 行與草案宣稱相符；`grep` 無殘留 `nearest`/token 數；F `<10 KB`、整檔 `<16 KB`。
- 下一個 agent 該做什麼: 無待審阻塞；待 user 明示開工，依 `修憲草案.md` §三升 v16/v10、跑雙 test＋`check_hooks.sh`、同次 `git rm 修憲草案.md`，並拍板跨倉 7 處 `>16 KB` `ARCHIVE` 索引時機。
- 地雷警告: `24e91d5`～本筆未 push（須 user 明示）。

### 2026-11-26 09:44 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 覆蓋基準 `b51602c`；依 user 指示按上三手共識（`1A 2A 3A 4A`＋`B-Step 4` 位置）修 `修憲草案.md`：`1A` 刪未實測 token 數，改以 `MUST`/`NEVER` 遵從度為主因並註 D39/版本紀錄禁寫省 token，L27 改實測體積（Online `12,405 B`/93 行、LOCAL `10,015 B`/86 行）；`2A` §3 留繁中範例；`3A` 雙版 §0 獨立 `ARCHIVE.md > 16 KB` 條（同句、蓋全源）；`4A` §4 改 `this file's dir prevails`；補 `B-Step 4` 置編碼聲明與 `[!NOTE]` 後；壓 `11-25 13:46～15:37` 入〈G〉。為何改：守 D30 與語系/索引紅線。
- 驗證方式: `hooksPath=scripts/hooks`；禁區 diff 空；`python3` 驗體積/錨點缺 0/無未實測 token 數/雙版同句/整檔 `<16 KB`/F `<10 KB`/本筆 `<=1200 B`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff b51602c..HEAD -- .` 核 `1A 2A 3A 4A`、`B-Step 4` 註記、錨點、F→G 無失真且未觸禁區。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: `24e91d5`～本筆未 push；禁自審；禁改 `AGENTS.md`/`src/`/`tests/`。

---

## G. 已封存結論（唯讀）

> 2026-07-05～08-10 長日誌與 2026-08-11～11-24 A 區歷史已解除紀錄皆存同 dir `ARCHIVE.md`。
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

<!-- 專案技術脈絡見同 dir COMPONENT_MAP.md（AGENTS.md §0）。 -->
