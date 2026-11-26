# LLM_MEMORY.md — 工作記憶（本倉用；規則見 AGENTS.md）

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態

- 目前階段: build
- 最後更新: 2026-11-26 09:29 / 當時階段: build
- 交接基準 commit: c78d3e6 [build] 精簡 09:26 交接日誌條目至 1200 bytes 以內
- 進行中任務: Online v16／LOCAL v10 `修憲草案.md` 待 user 裁定 4 項複審建議（Claude Opus 5.5 提出、Gemini 4 Neon 與 Argon 審核均贊同 `1A 2A 3A 4A`），裁定後依指示修草案或開工升版（開工前禁改 `AGENTS.md`/`src/`/`tests/`）；`UserPersonalizedMemory/` §6 待裁定。
- 阻塞點: `修憲草案.md` 複審 4 項待 user 裁定(Claude/Neon/Argon 三方均建議 1A 2A 3A 4A；採納則修草案後 new session 再審)：1A 刪/標「估算」token 數據、改以 MUST/NEVER 遵從度為英文化理由，D39/版本紀錄禁寫省 token｜1B 真 tokenizer 實測再定；2A §3 範例留中文 `[build] WIP: ADC 濾波參數化，尚缺單元測試`｜2B 留英文範例＋檔頭明訂 commit msg 繁中；3A 雙版 §0 獨立「`ARCHIVE.md` > 16 KB」條，索引補行適用所有搬入來源(含 `LLM_MEMORY`/`COMPONENT_MAP`)｜3B 維持；4A Online §4 改 `this file's dir prevails`｜4B 維持；`UserPersonalizedMemory/` §6 待 user 裁定。
- 已解除: `20aa944..82ef9a0` Online v16/LOCAL v10 `修憲草案.md`（2026-11-25 22:54 Gemini 4 Neon 審結通過）；`da8e4c6..20aa944` `修憲提案.md` 兩項提案（16:04 Argon 審結轉草案）；`10753a5..77ffeef` Online v15/LOCAL v9 升版、`scripts/check_hooks.sh`、`git rm 修憲草案.md`、`UPM/`(`8c2bc6f`) 與全 12 倉佈署（2026-11-24 15:54 使用者已審閱結案）；`5943b9a..b17b095` v15 草案與瘦身（15:06 Argon 審結）；08-11～11-24 歷史 22 條已封存 `ARCHIVE.md`。

## B. 專案架構（已定案）

- **B1 核心決策(D1～D38)**與 **B4 建置/測試指令**：不重複存放，詳見同 dir `COMPONENT_MAP.md` §0 與 §2。
- **B2 結構**：外層獨立 repo（`.gitattributes`、`scripts/hooks/{pre-commit,commit-msg}`、`scripts/check_hooks.sh`、`AGENTS.md` v15、`CLAUDE.md`/`GEMINI.md`、`LLM_MEMORY.md`、`COMPONENT_MAP.md`、`ARCHIVE.md`、`修憲提案.md`、`修憲草案.md`、`UserPersonalizedMemory/`、`LLM_Skills/PLAYBOOK.md`、`tests/`）；交付物 `src/AI_AGENT_Playbook_{Online(v15),LOCAL(v9)}.md`。
- **B3 契約摘要**：
  - **P1 Review Loop**：異動 `LLM_MEMORY.md`/`README.md`/`ARCHIVE.md` 外 file 觸發；`git diff <交接基準 commit>..HEAD -- <本 dir>` review；禁未清空同 context 自審與派 subagent 代審(D8)；`/clear`(非 `/compact`)重讀三檔獨立起手視同 new session；支援事後簽結與事前豁免(D34)；待決採 §5 編號極簡呈現。
  - **P2 Git Hooks**：`commit-msg` 驗 `[plan|build|maintain|takeover]`(白名單 `Merge/Revert/fixup!/squash!`)；`pre-commit` 強制帶管轄 `LLM_MEMORY.md` 硬擋零例外，配 §0 自檢防空設與母本 `scripts/check_hooks.sh`。
  - **P3 版本化(分支 C)**：整數版號（Online v15／LOCAL v9），`AGENTS.md` 整份覆蓋、`LLM_MEMORY.md` 只追加不改寫。

## C. 短期目標

- [x] Online v14/LOCAL v8 升版、雙套件驗證、全 12 倉(35 處)佈署與雙機合併推送（user 2026-11-24 14:31 簽結）
- [x] `修憲草案.md`(v15/v9 共 8 項)與本倉精省瘦身獨立審結（2026-11-24 15:06 Gemini 4 Argon 審閱通過）
- [x] Online v15/LOCAL v9 正式升版、新增 `scripts/check_hooks.sh`、跑雙 test 並同次 `git rm 修憲草案.md`（`48a03ae`，user 2026-11-24 15:54 簽結）
- [x] 全 12 倉(35 處 `AGENTS.md`)同步佈署 Online v15、瘦身超標記憶檔並推送 `origin/main`（user 2026-11-24 15:54 簽結）
- [ ] Online v16/LOCAL v10 `修憲草案.md` 審閱與正式升版

## D. 中期目標

- （目前無；原 Build Micro-Loop 與 `B-Step 4` 掃描對照表已於 v15/v9 落地，見 D38）

## E. 長期目標

- （目前無；原多 LLM 生態分化規則已於 v15/v9 落地，見 D38）

## F. 交接日誌

### 2026-11-26 09:29 [build] Antigravity (Gemini 4 Argon)

- 完成了什麼: 審結上兩手 `9f54434..c78d3e6`（`09:22` Claude Opus 5.5、`09:26` Gemini 4 Neon）**通過**，覆蓋基準 `c78d3e6`：(1) 程序合規：僅動 `LLM_MEMORY.md`（未觸草案/憲法/`src/`/`tests/`），壓 `11-24 15:21～15:28` 入〈G〉零失真（`09:22` `1,224 B` 略超 24 B）；(2) 實審：核對 `修憲草案.md` 4 項，**三方皆推 `1A 2A 3A 4A`**（`1A` 刪未實測 token 數守 D30、留實測 bytes/行數；`2A` §3 留繁中範例防漂移；`3A` 雙版 §0 拆 `ARCHIVE.md > 16 KB` 蓋全搬入源；`4A` §4 改 `this file's dir prevails`）；壓 `11-24 15:56` 入〈G〉。
- 驗證方式: `hooksPath=scripts/hooks`；`git diff --name-status 9f54434..c78d3e6` 僅 1 檔；核對草案 L19/27/52-58/106/111/150-156；`python3` 驗整檔 `<16 KB`、F `<10 KB`、本筆 `<=1200 B`。
- 下一個 agent 該做什麼: 無待審阻塞；待 user 拍板 `1A 2A 3A 4A` 後修 `修憲草案.md`（順補 `B-Step 4` 索引位置註記），走 §2.1 再審或 user 簽結/豁免後升版。
- 地雷警告: `24e91d5`～本筆 6 commits 未 push；開工前禁改 `AGENTS.md`/`src/`/`tests/`。

### 2026-11-26 09:26 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 覆蓋基準 `7bea1b3`；複核上一手（Claude Opus 5.5，`24e91d5`～`7bea1b3`）對 v16/v10 `修憲草案.md` 4 項建議，**贊同 `1A 2A 3A 4A`**（補第 1 項：本機無 tokenizer，v16 1,614 英詞＋289 漢字絕非 ~2,150 tok，草案「實測」踩 D30；`cl100k` 類繁中 1.5～2 tok/字仍可省數百～1k+ tok，惟未實測禁寫數字）；壓 `11-24 15:28` 入〈G〉並順時序；未改草案/憲法/`src/`/`tests/`/`COMPONENT_MAP`。
- 驗證方式: `hooksPath=scripts/hooks`；對照三檔與 `修憲草案.md` 核實 4 項；`python3` 驗無本地 tokenizer、v16 1,614 英詞/289 漢字（`o200k` 估 ~3.4k vs ~3.2k，`cl100k` ~4.8k vs ~3.4k）；整檔 `<16 KB`、F `<10 KB`、本筆 `<=1200 B`。
- 下一個 agent 該做什麼: 無待審阻塞（僅改 `LLM_MEMORY.md` 免審）；待 user 裁定 4 項（Claude/Neon 均推 `1A 2A 3A 4A`），採納則修草案走 §2.1 再審（或 user 簽結/豁免），再待明示升版與跨倉 7 處 `>16 KB` `ARCHIVE` 索引時機。
- 地雷警告: `24e91d5`～本筆未 push（須 user 明示）；開工前禁改 `AGENTS.md`/`src/`/`tests/`。

### 2026-11-26 09:22 [build] Antigravity (Claude Opus 5.5)

- 完成了什麼: 應 user「審草案」獨立複審 `修憲草案.md`(v16/v10，前審 Neon 已通過)；覆蓋基準 `9f54434`；未改草案/憲法/`src/`/`tests/`。結論：英文逐字稿對 v15/v9 條文語意零漏、繁中錨點全留、§3 行號與 test 相容皆符；另提 4 項修訂建議：(1) §二 token「實測」實為估算，CJK≈1 tok/字、ASCII≈4 字/tok 粗估 v15≈3.1k vs v16≈3.15k、LOCAL 2.48k vs 2.54k，「淨省 ~1,350/1,080」不成立，不得入 D39；(2) §3 commit 範例改英文，語系檔頭未涵蓋 commit msg，易致英文 commit 漂移；(3) `ARCHIVE` 索引規則僅掛〈已封存結論〉搬遷句，`LLM_MEMORY`/`COMPONENT_MAP` 搬入未覆蓋；(4) §4「nearest dir」宜改「this file's dir prevails」。
- 驗證方式: `hooksPath=scripts/hooks`；逐條對照 v15 根 `AGENTS.md` 與 LOCAL v9 模板 1；`grep` 確認 `src`/`tests`/hooks 不依賴已英譯繁中標題；token 僅 `python3` 粗估(無 tokenizer)。
- 下一個 agent 該做什麼: 待 user 裁定 4 項(採納則修 `修憲草案.md` 後需 new session 再審)；未裁定前禁開工升版。
- 地雷警告: 本筆未 push。

### 2026-11-25 23:34 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 §2.1 審結 `20aa944..82ef9a0`（`修憲草案.md` v16/v10、`修憲提案.md` 移出、`LLM_MEMORY.md` 更新與推遠端）**通過**，覆蓋基準 `82ef9a0`：僅動 3 檔未觸憲法/`src/`/`tests/`/`COMPONENT_MAP`；英文逐字稿語意零漏、28 繁中錨點全留、`ARCHIVE.md` 16 KB 雙版一致、§3 行號與測試全符、`11-24 14:58` 壓縮零失真；壓 `11-24 15:06` 入〈G〉並依 user 明示推 `origin/main`。
- 驗證方式: `hooksPath=scripts/hooks`；`git diff --name-status 20aa944..82ef9a0` 僅 3 檔；`python3` 驗 Online `12,301 B`/92 行、LOCAL `9,915 B`/85 行、錨點缺 0、§3 全符、本檔 `<16 KB`、F `<10 KB`、本筆 `<=1200 B`；`git push origin main` 成功。
- 下一個 agent 該做什麼: 無待審阻塞；待 user 明示開工（並拍板跨倉 7 處 `>16 KB` `ARCHIVE` 索引時機），依 `修憲草案.md` 升 v16/v10、跑雙 test/`check_hooks.sh`、同次 `git rm 修憲草案.md`（清 B2 與提案 L18）。
- 地雷警告: 已依 user 明示推 `origin/main`；`B-Step 4` 索引位置宜註「英文編碼聲明（與 NOTE，若有）後」。

### 2026-11-25 16:19 [build] Antigravity (Gemini 4 Argon)

- 完成了什麼: 審結 `da8e4c6..20aa944` `修憲提案.md` 兩項提案並覆蓋基準 `20aa944`；建 Online v16/LOCAL v10 `修憲草案.md`（§1 摘要、§2 精簡英文 `AGENTS.md` 逐字稿 Online `12,301 B`/92 行與 LOCAL `9,915 B`/85 行並鎖死繁中錨點與檔頭語系、§3 同步清單），自 `修憲提案.md` 移出；壓 `11-24 14:58` 入〈G〉並依 user 指示 `git push origin main`。為何改：審提案定稿 v16/v10 草案並推遠端。
- 驗證方式: `hooksPath=scripts/hooks`；`git diff -- AGENTS.md src/ tests/ COMPONENT_MAP.md` 空；`python3` 驗 Online `12,301 B`/92 行、LOCAL `9,915 B`/85 行、本檔 `<16 KB`、F `<10 KB`、本筆 `<1200 B`；`git push origin main` 成功。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 20aa944..HEAD -- .` 核對 `修憲草案.md` 英文逐字稿錨點零缺漏、§3 行號無誤且未誤動憲法/`src/`/`tests/`。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 已依 user 明示推 `origin/main`；本 context 禁自審；開工前禁改 `AGENTS.md`/`src/`/`tests/`。

### 2026-11-25 15:55 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 覆蓋基準 `f3a09a4`；於 `修憲提案.md` 收錄第 2 條 v16/LOCAL v10 候選（分層語系 `1B`：僅 `AGENTS.md`＋雙版模板 1 改精簡英文，記憶／日誌／`README` 維持「電報體繁中＋高頻原詞」，對人回覆繁中；含草案英繁分工、繁中錨點鎖死、檔頭分層鎖語系、`run_e2e_playbook_tests.sh` 斷言同步，記否決全英 `1C`）；壓 `11-24 14:28` 入〈G〉守 F `<10 KB`；未動憲法/`src/`/`tests/`/`COMPONENT_MAP.md`。為何改：憲法英文化兼顧省 token、遵從度與人審效率。
- 驗證方式: `hooksPath=scripts/hooks`；`git diff -- AGENTS.md src/ tests/ COMPONENT_MAP.md` 空；`python3` 驗整檔 `<16 KB`、F `<10 KB`、本筆 `<=1200 B`；git hooks 放行。
- 下一個 agent 該做什麼: 無待審阻塞（依 user `2026-11-25 15:36` 常設規則，純更新 `修憲提案.md` 免審，待進草案／升版再審）；續收 v16 提案、起草 `修憲草案.md` 或處理 `UPM/` §6。
- 地雷警告: `7645871`、`f3a09a4` 與本筆未 push（§2 須 user 明示）；進草案或動憲法/`src/`/`COMPONENT_MAP.md` 仍守 §2.1。

### 2026-11-25 15:37 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: user 於 `2026-11-25 15:36～15:37` 明示提案免審（進草案、修憲再審），結案並覆蓋基準 `7645871`、豁免本次提案審閱：(1) 將該規則寫入 `README.md` 最前與 `修憲提案.md`〈使用規則〉；(2) 更新 `修憲提案.md`：`ARCHIVE.md` 16 KB＋檔頭 `## 0. 索引總表`（4 欄、禁死行號、小模型只吐索引＋diff 零刪減）＋輕量唯讀 subagent（Online/LOCAL 同句，否決 `.py`/`ARCHIVE_INDEX.md`）；未動憲法/`src/`/`tests/`/`COMPONENT_MAP.md`。為何改：確立提案免審並定調大檔索引。
- 驗證方式: `hooksPath=scripts/hooks`；`git diff -- AGENTS.md src/ tests/ COMPONENT_MAP.md` 空；`python3` 驗整檔 `<16 KB`、F `<10 KB`、本筆 `<=1200 B`；git hooks 放行。
- 下一個 agent 該做什麼: 無待審阻塞（user 明示提案免審）；續收 v16 提案、決定是否同步 `COMPONENT_MAP.md`、起草 `修憲草案.md` 或處理 `UPM/` §6。
- 地雷警告: `7645871` 與本筆未 push；進草案或動憲法/`src/`/`COMPONENT_MAP.md` 仍守 §2.1。

### 2026-11-25 13:46 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 覆蓋基準 `da8e4c6`；依 user 拍板方向於 `修憲提案.md` 收錄 v16/LOCAL v10 候選提案（`ARCHIVE.md` 統一 16 KB 門檻、禁整檔載入、`> 16 KB` 提醒部署正本 `scripts/search_archive.py` 且禁自寫、LOCAL 僅收無腳本紅線，並記 `1A`/`1B` 與實測節奏）；順手壓 `11-24 14:00～14:07` 兩筆入〈G〉守 F `<10 KB`；未動 `AGENTS.md`/`src/`/`tests/`。為何改：收斂大檔 `ARCHIVE.md` 防爆 token 與選裝查詢腳本方案待 v16 拍板。
- 驗證方式: `hooksPath=scripts/hooks`；`git diff -- AGENTS.md src/ tests/ COMPONENT_MAP.md` 空；`python3` 驗整檔 `<16 KB`、F `<10 KB`、本筆 `<1200 B`；git hooks 驗過 commit。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff da8e4c6..HEAD -- .` 核對 `修憲提案.md` 條目、F→G 壓縮無遺漏且未誤動憲法/`src/`/`tests/`。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 未 push（§2 須 user 明示）；依 §2.1 本 context 禁自審。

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

<!-- 專案技術脈絡見同 dir COMPONENT_MAP.md（AGENTS.md §0）。 -->
