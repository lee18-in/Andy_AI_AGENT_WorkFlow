# LLM_MEMORY.md — 工作記憶（本倉用；規則見 AGENTS.md）

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態

- 目前階段: build
- 最後更新: 2026-11-24 15:56 / 當時階段: build
- 交接基準 commit: 77ffeef [build] 精簡 15:21 與 15:28 交接日誌條目至 1200 bytes 以內
- 進行中任務: Online v15/LOCAL v9 升版與全 12 倉(35 處)佈署已於 2026-11-24 15:54 由 user 簽結，其餘 11 倉已推 `origin/main`、本倉隨本次 commit 推送；目前僅餘 `UserPersonalizedMemory/` §6 待 user 裁定。
- 阻塞點: `UserPersonalizedMemory/` §6 待 user 裁定。
- 已解除: `10753a5..77ffeef` Online v15/LOCAL v9 升版、`scripts/check_hooks.sh`、`git rm 修憲草案.md`、`UPM/`(`8c2bc6f`) 與全 12 倉佈署（2026-11-24 15:54 使用者已審閱結案）；`5943b9a..b17b095` 草案與瘦身（15:06 Argon 審結）；08-11～11-24 歷史 22 條已封存 `ARCHIVE.md`。

## B. 專案架構（已定案）

- **B1 核心決策(D1～D38)**與 **B4 建置/測試指令**：不重複存放，詳見同 dir `COMPONENT_MAP.md` §0 與 §2。
- **B2 結構**：外層獨立 repo（`.gitattributes`、`scripts/hooks/{pre-commit,commit-msg}`、`scripts/check_hooks.sh`、`AGENTS.md` v15、`CLAUDE.md`/`GEMINI.md`、`LLM_MEMORY.md`、`COMPONENT_MAP.md`、`ARCHIVE.md`、`修憲提案.md`、`UserPersonalizedMemory/`、`LLM_Skills/PLAYBOOK.md`、`tests/`）；交付物 `src/AI_AGENT_Playbook_{Online(v15),LOCAL(v9)}.md`。
- **B3 契約摘要**：
  - **P1 Review Loop**：異動 `LLM_MEMORY.md`/`README.md`/`ARCHIVE.md` 外 file 觸發；`git diff <交接基準 commit>..HEAD -- <本 dir>` review；禁未清空同 context 自審與派 subagent 代審(D8)；`/clear`(非 `/compact`)重讀三檔獨立起手視同 new session；支援事後簽結與事前豁免(D34)；待決採 §5 編號極簡呈現。
  - **P2 Git Hooks**：`commit-msg` 驗 `[plan|build|maintain|takeover]`(白名單 `Merge/Revert/fixup!/squash!`)；`pre-commit` 強制帶管轄 `LLM_MEMORY.md` 硬擋零例外，配 §0 自檢防空設與母本 `scripts/check_hooks.sh`。
  - **P3 版本化(分支 C)**：整數版號（Online v15／LOCAL v9），`AGENTS.md` 整份覆蓋、`LLM_MEMORY.md` 只追加不改寫。

## C. 短期目標

- [x] Online v14/LOCAL v8 升版、雙套件驗證、全 12 倉(35 處)佈署與雙機合併推送（user 2026-11-24 14:31 簽結）
- [x] `修憲草案.md`(v15/v9 共 8 項)與本倉精省瘦身獨立審結（2026-11-24 15:06 Gemini 4 Argon 審閱通過）
- [x] Online v15/LOCAL v9 正式升版、新增 `scripts/check_hooks.sh`、跑雙 test 並同次 `git rm 修憲草案.md`（`48a03ae`，user 2026-11-24 15:54 簽結）
- [x] 全 12 倉(35 處 `AGENTS.md`)同步佈署 Online v15、瘦身超標記憶檔並推送 `origin/main`（user 2026-11-24 15:54 簽結）

## D. 中期目標

- （目前無；原 Build Micro-Loop 與 `B-Step 4` 掃描對照表已於 v15/v9 落地，見 D38）

## E. 長期目標

- （目前無；原多 LLM 生態分化規則已於 v15/v9 落地，見 D38）

## F. 交接日誌

### 2026-11-24 15:56 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: user 於 `2026-11-24 15:54` 明示「我審完 你直接推12倉」，依 §2.1 正式簽結 `10753a5..77ffeef`（Online v15/LOCAL v9 升版 `48a03ae`、`scripts/check_hooks.sh`、`git rm 修憲草案.md`、`UPM/` `8c2bc6f` 及全 12 倉佈署；使用者已審閱結案），移出〈阻塞點〉並覆蓋基準 `77ffeef`；完成其餘 11 倉 `git push origin main`，本倉隨本筆純記憶 commit 推送（未另改其餘 11 倉與 `UPM/` 記憶檔）。
- 驗證方式: `hooksPath=scripts/hooks`；12 倉先 `git fetch` 均 clean 無遠端分歧；其餘 11 倉 `git push origin main` 全過且 `status -sb` 均為 `main...origin/main`；本筆僅動 `LLM_MEMORY.md`（純記憶免審），整檔 `<16 KB`、F `<10 KB`、本筆 `<1200 B`。
- 下一個 agent 該做什麼: 無待審阻塞；若 user 指示則處理 `UserPersonalizedMemory/` §6 十二項裁定或新修憲提案。
- 地雷警告: 其餘 11 倉與 `UPM/` 記憶檔內仍留 v15「待審」字樣（已於母倉 15:54 統一簽結，後續接手可逕參本條目銷案）；無其他待處理。

### 2026-11-24 15:28 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 完成全 12 倉餘 34 處（共 35 處）升 Online v15 並本地 commit（未 push）：`UPM` `8c2bc6f`、`WorkSpace` `999993e`、`DLN` `0a59aa6`、`Fibonacci` `d59c0d7`、`PythonCPK` `90fcca7`、`Qrcode` `f20c7e3`、`VoltMatch` `6525e04`、`buswatch` `db93ab1`、`launcher` `c6d2e2a`、`my-uav` `45f59ed`、`rs232` `f3ed7be`、`webcam` `d8b53ff`；均待審下壓守原基準；依 v15 §0 瘦身 5 處超標記憶（`buswatch` 外移 B6＋封 5 筆，`RobotJoint`/`CLI_IDE`/`ESP-IR-TR` 封舊入 `ARCHIVE`，`客戶HMI` 壓 4 筆入〈D〉）；`48a03ae` 入阻塞點。
- 驗證方式: `python3` 驗 35/35 `AGENTS.md` 一致(`10,219 B`/92 行)、35/35 記憶 `<16 KB`(最大 `15,275 B`) 與日誌 `<10 KB`(最大 `9,311 B`)、12/12 clean；`check_hooks.sh` 12/12 OK；F `<10 KB`、本筆與 `15:21` `<1200 B`。
- 下一個 agent 該做什麼: 等待 new session（或 `/clear`，建議換模型）審 `git diff 10753a5..HEAD -- .`（`48a03ae`、`8c2bc6f`）；其餘 11 倉待審或簽結。
- 地雷警告: 全 12 倉未 push；依 §2.1 本 context 禁自審。

### 2026-11-24 15:21 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 覆蓋基準 `10753a5` 依審結草案升 Online v15/LOCAL v9：(1) 覆蓋 `AGENTS.md`(v15，`10,219 B`/92 行)；(2) 升雙版 Playbook(v15/v9，`8,039 B`/85 行)含多 LLM 分化、6 列掃描表、模板 1/2 與版本紀錄（模板 6 不動）；(3) 增 `scripts/check_hooks.sh`（LF）；(4) 同步 `README`/`COMPONENT_MAP`(D38)/`修憲提案`/`run_e2e_playbook_tests.sh` 與本檔（壓 3 筆入〈G〉），同次 `git rm 修憲草案.md`。為何改：落實 D38（見 `COMPONENT_MAP.md` §2）。
- 驗證方式: `hooksPath=scripts/hooks`；`python3` 驗雙版模板 1 與 `AGENTS.md` 吻合草案；雙套件 44/44、9/9 PASS；`sh/dash/bash -n check_hooks.sh`、實掃 12 倉 OK=12 與 4 情境沙盒過；`COMPONENT_MAP` `10,235 B`、F `<10 KB`、本筆 `<1200 B`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 10753a5..HEAD -- .` 核對 v15/v9、`check_hooks.sh`、D38 與 `git rm 修憲草案.md`。等待 new session（或 `/clear`）審閱。
- 地雷警告: 未 push；同輪接續 12 倉佈署，本 context 禁自審。

### 2026-11-24 15:06 [build] Antigravity (Gemini 4 Argon)

- 完成了什麼: 依 §2.1 審結 `5943b9a..b17b095`（Online v15/LOCAL v9 `修憲草案.md`、`COMPONENT_MAP.md`、`修憲提案.md`、`ARCHIVE.md` 與本檔瘦身）**通過**，移出〈阻塞點〉並覆蓋基準 `b17b095`：核對 8 項拍板雙版一致、契約錨點零缺漏、§3 行號全符；瘦身與 22 條封存零事實/紅線遺失，未動 `AGENTS.md`/`src/`/`tests/`；壓 `11-21 16:28` 入〈G〉。
- 驗證方式: `hooksPath=scripts/hooks`；`git diff 5943b9a..b17b095 -- AGENTS.md src/ tests/` 空；`python3` 驗 Online `10,219 B`/92 行、LOCAL `8,039 B`/85 行、§3 行號全符、`COMPONENT_MAP` `8,715 B`、本檔 `<14 KB`、F 區 `<10 KB`、本筆 `<1200 B`。
- 下一個 agent 該做什麼: 待 user 明示開工，依 `修憲草案.md` §2/§3 執行 Online v15/LOCAL v9 升版、增 `scripts/check_hooks.sh`、跑雙 test 並同次 `git rm 修憲草案.md`（純更新本檔免審；未明示禁動憲法/`src/`/`tests/`）。
- 地雷警告: 未 push；升版同次 commit 須 `git rm 修憲草案.md`。

### 2026-11-24 14:58 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: (1) user `14:31` 簽結 `13de58e..5943b9a`(使用者已審閱結案，基準 `5943b9a`)；(2) 依 `1B`/`1A`～`4A` 與 `14:45`/`14:48` 精省指令定稿 v15/v9 `修憲草案.md`(8 項，電報體＋單 token 原詞＋去裝飾標記＋模板 2 刪重複註解＋短標題)；(3) 同邏輯瘦身 `COMPONENT_MAP.md`、`修憲提案.md` 與本檔(22 條已解除封存 `ARCHIVE.md`、清重複 B1/B4、壓 `11-21 09:37` 入〈G〉)；未動 `AGENTS.md`/`src/`/`tests/`。為何改：定稿 v15 並瘦身本倉。
- 驗證方式: `hooksPath=scripts/hooks`；`git diff -- AGENTS.md src/ tests/` 空；`python3` 驗 Online `10,219 B`/92 行、LOCAL `8,039 B`/85 行、§3 行號全符、`COMPONENT_MAP` `8,715 B`、本檔 `<14 KB`、F 區 `<10 KB`、本筆 `<1200 B`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 5943b9a..HEAD` 核對 `修憲草案.md`、`COMPONENT_MAP.md`、`修憲提案.md`、`ARCHIVE.md` 與本檔瘦身無漏事實/紅線。等待 new session（或 `/clear`，建議換模型）審閱。
- 地雷警告: 未 push；本 context 禁自審；未明示禁動憲法/`src/`/`tests/`。

### 2026-11-24 14:28 [build] 使用工具: Antigravity (Gemini 4 Neon)

- 完成了什麼: 依「全推」與「未結的待 15 版」完成雙機語意合併與全 12 倉推送（禁 `force-push`）：(1) 本倉併入 `4467760`，刪 `修憲草案.md`、將未結 `2A`/`4A`/`5A` 轉入 `修憲提案.md` 待 v15，合併 `UPM/` 轉接頭與本檔（留 `11-23 16:46`、壓 `11-20` 入〈G〉、基準留 `13de58e`，並修復 `a420960` 衝突標記）；(2) 合併其餘 7 倉（`DLN` `d20a55f`、`WorkSpace` `8e0027f`、`Qrcode` `80e4fb0`、`Fibonacci` `473df77`、`launcher` `8a347bc`、`rs232` `f01c238`、`webcam` `f2cc8ab`）並全推。
- 驗證方式: 雙測試套件過（44/44、9/9）；35/35 處 `AGENTS.md` 一致（`10,191 B`）；全 12 倉零衝突標記且同步 `origin/main`；F 區 `<10 KB`、本筆 `<1200 B`。
- 下一個 agent 該做什麼: 本次改動需要審閱：以 `git diff 13de58e..HEAD` 審閱 v14／v8 升版、`UPM/` 合併與 `修憲提案.md` 轉存。等待 `new session`（或 `/clear`）審閱。
- 地雷警告: 本 `context` 禁自審；`2A`/`4A`/`5A` 留 `修憲提案.md` 待 v15。

### 2026-11-24 14:07 [build] 使用工具: Antigravity (Gemini 4 Neon)

- 完成了什麼: 完成全 12 倉剩餘 34 處（共 35 處）`AGENTS.md` 升 Online v14 並逐倉 commit（未 push）：`UPM` `f016a5b`、`WorkSpace` `3e2766c`、`DLN` `c0f809d`、`Fibonacci` `da4eda8`、`PythonCPK` `f23cddd`、`Qrcode` `b3ba39f`、`VoltMatch` `dfaabc8`、`buswatch` `2800bc0`、`launcher` `a4f0fad`、`my-uav` `6e5f08d`、`rs232` `b6f7ef8`、`webcam` `dbee16e`；`DLN` 根與 `buswatch` 走待審下壓並守原基準；`DLN/Linux` 與 `Qrcode` 補 `COMPONENT_MAP.md` 並同 `webcam` 壓縮日誌 `<10 KB`；`26746b8` 入阻塞點並精簡 14:00 `<1200 B`。
- 驗證方式: `python3` 驗 35/35 處 `AGENTS.md` 一致（`10,191 B`）、33/33 份記憶日誌 `<10 KB`（最大 `9,673 B`）、12/12 倉 clean；F 區 `<10 KB`、本筆與 14:00 `<1200 B`。
- 下一個 agent 該做什麼: 等待 `new session`（或 `/clear`，建議換模型）依 `git diff 13de58e..HEAD` 審閱 `26746b8` 與 `f016a5b`；其餘 11 倉亦待審或使用者簽結。
- 地雷警告: 全 12 倉均未 push；依 §2.1 本 `context` 禁自審。

### 2026-11-24 14:00 [build] 使用工具: Antigravity (Gemini 4 Neon)

- 完成了什麼: 依「開工 14版修憲」覆蓋基準 `13de58e` 並依審結版 `修憲草案.md` 升版：(1) 覆蓋 `AGENTS.md`（Online v14，`10,191 B`/89 行）；(2) 升級 `Playbook_Online.md`（v14）與 `Playbook_LOCAL.md`（v8，`8,057 B`/82 行）含 C-Step 1、模板 1/2/6、任務 #3 與版本紀錄；(3) 同步 `README.md`、`COMPONENT_MAP.md`（D37＋台帳）、`run_e2e_playbook_tests.sh` 與本檔，同次 `git rm 修憲草案.md` 清三檔目錄樹。為何改：落實 D37（見 `COMPONENT_MAP.md` §2）。
- 驗證方式: `hooksPath=scripts/hooks`；`python3` 驗雙版模板 1 與 `AGENTS.md` 吻合草案；`run_hook_tests.sh` 44/44、`run_e2e_playbook_tests.sh` 9/9 PASS；`COMPONENT_MAP` `14,416 B`、F 區 `<10 KB`、本筆 `<1200 B`。
- 下一個 agent 該做什麼: 本次改動需要審閱：以 `git diff 13de58e..HEAD` 核對 Online v14／LOCAL v8 全文、§3 同步項、D37 台帳與 `git rm 修憲草案.md`。等待 `new session`（或 `/clear`）審閱。
- 地雷警告: 本倉未 push；同輪接續 12 倉佈署，本 `context` 禁自審。

---

## G. 已封存結論（唯讀）

> 2026-07-05～08-10 長日誌與 2026-08-11～11-24 A 區歷史已解除紀錄皆存同 dir `ARCHIVE.md`。
> - 08-11～08-27：補五檔英文編碼聲明(v9/v4)；36/36、9/9 PASS；`src/Online/` 演練殘留已刪。
> - 09-12～10-22：全機稽核 `hooksPath` 空值與 `.gitignore` 引號失效(D29～D33)；v10 三層架構回移；升 v11/v5(D29～D34，40/40、9/9 PASS，11:05 簽結)；增 `LLM_Skills/PLAYBOOK.md`。
> - 10-28～11-18：升 v12/v6(D35，Grok 初/複審結)；搬入 `UserPersonalizedMemory/`(§6 待裁)；五項邊界審計後升 v13/v7(D36)、補獨立倉 hook/`.gitattributes`、全 12 倉(35 處)同步(44/44、9/9 PASS，19:39 簽結)。
> - 11-20～11-24 13:51：拆常駐 `修憲提案.md` 與一次性 `修憲草案.md`；另機 11-21 09:37 與本機 16:28 全 12 倉推同步；11-23 16:46 另機 `2A`/`4A`/`5A` 轉入 `修憲提案.md` 並於 D38 落地；11-24 13:47～13:51 v14/v8 草案複審修訂(`1A`～`6A`)經 Gemini 4 Argon 審結(`53c14fd..c29c36b`)。

<!-- 專案技術脈絡見同 dir COMPONENT_MAP.md（AGENTS.md §0）。 -->
