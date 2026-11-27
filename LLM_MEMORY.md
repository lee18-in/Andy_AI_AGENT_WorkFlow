# LLM_MEMORY.md — 工作記憶（本倉用；規則見 AGENTS.md）

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態

- 目前階段: build
- 最後更新: 2026-11-27 13:28 / 當時階段: build
- 交接基準 commit: b64b39f [build] 審結上一手 477fc09 Skills 邏輯審計事證通過並覆蓋交接基準
- 進行中任務: 已將 user 對 9 項 Skills 審計缺陷之逐條裁定與意見標註於 `docs/skills-logic-audit-2026-11-27.md`（並對應 `COMPONENT_MAP.md` D42）；尚未修 code，交接 Codex 再審一次；僅本地提交未 push。
- 阻塞點: 2026-11-27 13:19 `COMPONENT_MAP.md` D42 待審下壓（基準 `b64b39f..HEAD`）；併同本筆審計報告 user 裁定標註，交由 Codex（new session）一次批次複審後再開修。
- 已解除: `714894c..477fc09` 全 Skills 邏輯審計事證（2026-11-27 11:51 Gemini 4 Neon 審閱通過）；`e70e196..36c9040` Windows 實機 3 項相容修補（2026-11-27 11:37 Gemini 4 Argon 審閱通過）；`04ebd40..882676f` `workflow_upgrade.py` 實作與 Windows 跨平台修補（2026-11-27 11:09 Gemini 4 Argon 審閱通過）；其餘見〈G〉與 `ARCHIVE.md`。

## B. 專案架構（已定案）

- **B1 核心決策(D1～D42)**與 **B4 建置/測試指令**：不重複存放，詳見同 dir `COMPONENT_MAP.md` §0 與 §2。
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

### 2026-11-27 13:28 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user 指示於 `docs/skills-logic-audit-2026-11-27.md` 補註 9 項缺陷＋測試補洞之 user 逐條裁定與實務意見（`#1/#4/#7`/Skills 測試全修、`#2` 直蓋＋實話文案、`#3/#5` 依 D42、`#6` 2A、`#8` 3A、`#9` 4B），並依 §0 下壓 `13:19` 待審入〈阻塞點〉且保留基準 `b64b39f`。為何改：完整交接 user 裁定供 Codex 複審。
- 驗證方式: `hooksPath=scripts/hooks`；`workflow_scan.py .` 驗 v17 clean；確認 `LLM_MEMORY.md` `<16 KB`、日誌 `<10 KB`、本筆 `<=1200 B`；未動 code／`AGENTS.md`／`src/`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff b64b39f..HEAD` 批次複審 `COMPONENT_MAP.md` D42（`f1aee1c`）與 `docs/skills-logic-audit-2026-11-27.md` user 裁定標註，確認各項定案於實作上無遺漏或矛盾；審結後再依定案開修。等待 new session（Codex，或 `/clear` 清空 context）審閱。
- 地雷警告: 保留原基準 `b64b39f` 含兩筆待審（`f1aee1c`＋本筆）；`COMPONENT_MAP.md` `16,308 B` 下次增寫前必先分流；未 `push`；禁自審。

### 2026-11-27 13:19 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user 拍板於 `COMPONENT_MAP.md` 新增不衰減決策 **D42**（釐清 `[套WF]` 帶待審升級與語意 merge 後帶待審推送之跨 OS 邊界，對應審計 #3/#5），並同步更新 B1 索引與交接基準 `b64b39f`。為何改：定案記錄跨機實務規則，防日後重複爭論（見 `COMPONENT_MAP.md` D42）。
- 驗證方式: `hooksPath=scripts/hooks`；`workflow_scan.py .` 驗 v17 clean 且 `COMPONENT_MAP.md`/`LLM_MEMORY.md` 均低於 16 KB、日誌 `<10 KB`、本筆 `<=1200 B`；未動 code／`AGENTS.md`／`src/`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff b64b39f..HEAD` 核對 `COMPONENT_MAP.md` D42 措辭精準、無違憲法紅線且大小 `<16 KB`。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: `COMPONENT_MAP.md` 貼近 16 KB 上限，下次增寫必先分流；僅本地提交未 `push`；禁自審。

### 2026-11-27 11:51 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 審結上一手(`11:44` `714894c..477fc09`)**通過**並覆蓋交接基準 `477fc09`(僅改本檔免審)：逐檔核對 7 支實作與 `AI_AGENT_Playbook_Online.md`，確認 `docs/skills-logic-audit-2026-11-27.md` 9 項缺陷(5 P1／4 P2)行號、成因與分級皆屬實；禁區 0 異動、`COMPONENT_MAP.md` 僅補 1 行指路且未寫入未定案修法、記憶檔合規。
- 驗證方式: `hooksPath=scripts/hooks`；禁區 `714894c..477fc09` 0 檔；`sync_skills --check` 3/3、`check_hooks` 1/1 OK、`workflow_scan` v17 clean；`run_hook_tests` 42/42(ksh SKIP)、`run_e2e_playbook_tests` 9/9 PASS；記憶檔大小合規。
- 下一個 agent 該做什麼: 待 user 裁定 `docs/skills-logic-audit-2026-11-27.md` 9 項缺陷修補範圍（含 #3 待審門檻與 #5 Policy 1B／§2.1 衝突）及是否 `git push`。
- 地雷警告: 僅本地提交未 `push`；`COMPONENT_MAP.md` 已達 `15,963 B`（距 16 KB 僅餘 421 B），下次擴充前須先分流；`%TEMP%` 尚留上一手沙盒殘檔。

### 2026-11-27 11:44 [build] Codex

- 完成了什麼: 全審 2 Skills 與配套 scripts／references；確認 9 缺陷，新增審計事證與 COMPONENT_MAP 指路；未修既有實作。
- 驗證方式: hooksPath=scripts/hooks；sync 3/3、hooks 42/42、E2E 9/9 PASS；temp 沙盒重現來源誤刪、自訂漏判、待審／基準、巢狀、階段與缺件；Git Sync 靜態逐分支核對。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 714894c..HEAD` 核審計事證／分級與記憶更新；修補待 user 裁定。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 本輪僅審計文件與記憶；無 push；42/42、9/9 未覆蓋 Skills scripts。自動核准檢查拒刪 temp 沙盒（blocked by policy），殘留清單見報告。

### 2026-11-27 11:37 [build] Antigravity (Gemini 4 Argon)

- 完成了什麼: 審結上一手(`11:26` `e70e196..36c9040`)**通過**並覆蓋交接基準 `36c9040`(僅改本檔免審)：(1)`run_e2e_playbook_tests.sh` 改 `sys.argv[1]` 傳路徑，根除 MSYS2 漏轉 `python -c` 字串內 `/c/...`；(2)`install_local_skills.sh` 驗 `[ -L "$dest" ]` 失敗退回受管副本寫 `.agent-workflow-source`，防 Win `ln -s` 深複製誤判 `[FOREIGN]`；(3)`.gitattributes` 鎖 `tests/*.{sh,py}` LF，記憶檔台帳歸檔合規；壓 `10:17～10:53` 入〈G〉。
- 驗證方式: `hooksPath=scripts/hooks`；禁區 `e70e196..36c9040` 0 B；`sync_skills --check` 3/3、`check_hooks` 3/3 OK；`run_hook_tests` 42/42、`run_e2e_playbook_tests` 9/9 PASS；記憶檔大小合規。
- 下一個 agent 該做什麼: 無（等待 user 指示是否 `git push` 或下一項任務）。
- 地雷警告: 僅本地提交未 `push`（`origin/main..HEAD` 領先 2 commits）。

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

---

## G. 已封存結論（唯讀）

> 2026-07-05～08-10 長日誌與 2026-08-11～11-24 A 區歷史已解除紀錄皆存同 dir `ARCHIVE.md`。
> - 11-27 10:17～10:53：全 8 倉 35 處以 `[套WF]` 升至 Online v17 並推送；實作確定性升級腳本 `workflow_upgrade.py` 與 Windows 跨平台修補（`04ebd40..882676f`，於 `11:09` Argon 審結通過並推送；長期事實存 `COMPONENT_MAP.md` D40）。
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
