# COMPONENT_MAP.md — AI_AGENT_WorkFlow 不衰減知識庫

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

層級: L1+L2（L1＝〈六十秒進入狀況〉＋〈專案根本法〉；L2＝〈專案環境〉；規則見 AGENTS.md §0）

## 0. 六十秒進入狀況

- **定位**：開發維護多 AI agent 交接 Playbook 與標準 Agent Skills，自身 dogfooding。
- **交付物**(`src/`): Playbook 程序手冊 `AI_AGENT_Playbook_{Online,LOCAL}.md`(現 **v22／v15**)＋`CHANGELOG_*.md`＋實體模板 `templates/{online,local}/*.md.tmpl`(直接複製，hooks SSOT `scripts/hooks/*`)；`skills/`(`agent-workflow`／`agent-git-sync`／`agent-council`／`agent-crafts`)；職人層 `crafts/`。
- **Build**：無（純文件＋script／test）。
- **Test**：`python3 scripts/run_tests.py`（repo 根；全 5 套；單套指令見〈專案環境〉建置與測試）
- **黃金鐵律**：
  1. 改 `src/` 任一 Playbook 或 `scripts/check_hooks.sh`，commit 前必跑全套 test 並執行 `sh scripts/sync_skills.sh`（＋`--check` 驗零漂移）記 log；未經 user 明示或 `plan` 定案禁改 `AGENTS.md`。
  2. **分層語系與回覆鐵律**：憲法(`AGENTS.md`)採精簡電報體英文；記憶(`LLM_MEMORY.md`/`COMPONENT_MAP.md`/`ARCHIVE.md`)、`README.md`、code 註解與 log 採電報體繁中＋高頻/單 token 原詞（**禁省**物理單位、否定強制字、量化門檻與契約錨點）；**對人回覆不套電報體**，採自然繁中白話、結論先行、省 output token（§5 Plain Replies，v18/v12）。

## 專案根本法（L1；僅 `[plan]` 可刪改）

<!-- LOCKED:START -->
### 最終目標

- 開發維護多 AI agent 交接 Playbook 與標準 Agent Skills，自身 dogfooding（user 2026-12-18 裁 2A）。

### 長期目標

- （無）

### 中期目標

- （無）

### 系統架構

- 交付物：Playbook 雙變體（Online／LOCAL）＋實體模板 `src/templates/`；hooks SSOT `scripts/hooks/*`（模板 6 原文）。
- 標準 Skills 4 支，`SKILL.md` 只存母倉；`sync_skills.sh` 單向逐 byte 同步 SSOT→`skills/*`，`--check` 守零漂移。
- 本倉自套 Online 工作流 dogfooding；`Model_Council/` 為巢狀子工作流，獨立交接。
- 職人層 SSOT `crafts/`（skill `agent-crafts` 收件）。

### 核心決策與否決

- **D1～D39 核心紅線總覽（詳文已封存至同 dir `ARCHIVE.md`）**：
  - **三檔與版本化(D1～D28)**：外層即標準三檔、單入口分支 A/B/C；整數版號＋`Playbook-Variant` 防跨變體誤升；`AGENTS.md` 整份覆蓋零例外、`LLM_MEMORY.md` 只追加不改寫；異動 `LLM_MEMORY.md`/`README.md`/`ARCHIVE.md` 外 file 觸發 Review Loop，禁未清空同 context 自審與 subagent 代審（D8，`/clear` 非 `/compact` 重讀三檔視同 new session）；`交接基準 commit` 採先審後覆蓋消滅自我指涉（D25）；`pre-commit` 認同 dir 成對錨點硬擋零例外（D7/D26）；LOCAL 採 `_handover/snapshots/`＋`HOWTO.md`（禁自刪舊快照、排除 `_handover/` 與敏感檔）。
  - **自檢、驗證與防膨脹(D29～D39)**：§0 接手自檢 `core.hooksPath`（先驗 `scripts/hooks/` 雙檔防空設、禁覆寫非空值）；日誌必填 `驗證方式:` 與待審下壓保護；§2.1 支援事後簽結、事前豁免、批次 review、待審 >=2 軟性提醒（不免審）；防膨脹門檻：日誌 `>10 KB`、`LLM_MEMORY.md >16 KB`、`COMPONENT_MAP.md >16 KB`（失效歷史→`ARCHIVE.md`、有效明細→`docs/`、主檔留紅線＋指路）、`ARCHIVE.md >16 KB`（禁整檔載入、檔頭維 `## 0. 索引總表` 4 欄無死行號＋唯讀小模型兜底）；§2 Git 衝突禁機械 `--ours`/`--theirs` 覆蓋雙改檔（優先 index 或 temp dir 合完即刪、業務二選一／`AGENTS.md` 衝突停手問 user）；§0 純唯讀免自檢/交接、優先系統 metadata 時間戳；§4 排程/CI Bot 純 data file 邊界、轉接頭禁覆寫紅線、monorepo 巢狀限 dir；分層語系 `1B`（僅 `AGENTS.md` 英文，記憶/`README`/log 電報體繁中＋單 token 原詞）。
- **D40(標準 Agent Skills 封裝與快捷詞)**：不改憲法於本倉新增開放標準 `skills/`，收斂為 2 支不可取代之 Skill：`agent-workflow`(`[套WF]`＋`workflow_scan.py`＋`workflow_upgrade.py` 確定性 Online Branch C 升級器)、`agent-git-sync`(`[全同步]`/`推` 含 `我看過 推` 先簽結，採 `1B` 策略：§2 語意合併＋測過直推，紅線／測敗硬停)；**否決 `agent-handover-review`(`[審]`)**（免與每輪必載 `AGENTS.md` §2.1 雙份維護及佔清單 token）；`sync_skills.sh` 守 SSOT 零漂移，`install_local_skills.sh` 安裝全域工具目錄。兩階段自足（全域僅裝安裝器，資料夾喊 `[套WF]` 才生實體檔）並靠 `AUDIT` 免載全文＋`workflow_scan.py` 單次掃描省 token。
- **D41(Online v17/LOCAL v11)**：(1)雙版 §5 明訂純缺陷直陳修法，禁列「零改動」為優點或「改 code/script」為缺點，僅真實取捨或增加每輪常駐 context/token 成本列缺點；(2)§1 `[build]` 補 PDCA Act 閉環（驗證失敗追根因並固化入專案 test/script 與 `COMPONENT_MAP.md`，禁改 `scripts/hooks/*` 或放寬 `HOWTO.md`；設計誤提議退 `[plan]`）。
- **D42(user 核准 Skills 實務例外，不改憲法全文)**：(1)`[套WF]` 帶待審可升級（僅動骨架不動 code；守原基準＋完整下壓待審＋提醒）；(2)語意 merge 解完且測過，依 user `推` 可帶待審直推換 OS 測（`push`≠審結；保 `需要審閱` 與原基準並推完停手）；(3)`workflow_upgrade` 直覆最新版（留原 Git hash 供查；手動 Branch C 仍守原規範）。
- **D43(無 symlink 權限)**：永久無權限為正式支援環境；受管副本須支援安裝／更新／移除，不要求升權；link／copy 均先暫存備妥再替換保舊；原生連結 SKIP 不阻擋副本驗收。詳見 `docs/skills-runtime.md`。
- **D44(Online v18/LOCAL v12)**：省 output token 同時讓 user 一次讀懂：(1)雙版 §0 Telegraphic Principle 明訂 file/log 電報體不適用對人回覆，指向 §5；(2)雙版 §5 新增 `Plain Replies`（自然繁中完整白話句、結論先行、必要影響／下一步、刪重複與贅詞不刪背景因果、術語／內部編號按需提供）；(3)§5 `Human Decisions` 將 `ultra-short real pros/cons` 改為 `brief, plain-language real pros/cons`（保留編號、真實取捨與純缺陷直陳修法規則）。
- **D45(Online v19/LOCAL v13 — 純憲法同步免寫記憶)**：根除閒置倉記憶檔遭歷次升版洗版與假下壓：(1)雙版 §2.1／Online §4 明訂自最新 Playbook 純同步覆蓋 `AGENTS.md`（及單行 `CLAUDE.md`/`GEMINI.md` 轉接頭）免寫 `LLM_MEMORY.md`、免下壓待審與免逐倉重審（版本歷程由 `git log -- AGENTS.md` 留存；手改 `AGENTS.md` 或混改任何其他檔仍硬擋送審）；(2)模板 6 `scripts/hooks/pre-commit` 新增同層純憲法同步狹義自動放行；(3)`workflow_upgrade.py` 自動升級舊版標準 `pre-commit`（保自訂 hook），目標具 v19 hook 且僅動憲法／轉接頭時完全不碰 `LLM_MEMORY.md`。
- **D46(第 3 支 Skill `agent-council`，user 2026-12-02「改寫母倉 SKILLS」授權)**：依 `Model_Council` D1/D7 新增 `[會審]`（Claude `claude -p`＋Gemini `agy -p` 盲抽→C 合併→交替審改，script 分發）；SSOT 留 `Model_Council/`（子工作流自有 23 test 與交接），`sync_skills.sh` 單向複製執行檔，`SKILL.md` 只存母倉；**不違 D40 否決 `[審]`**：§2.1 審閱用途只在目標倉憲法 §2.1 具 `Council Review` 條時依該條逐字辦理（Online v20 草案見 `Model_Council/LLM_MEMORY.md` B0.4，未生效），skill 不重抄判準。代價＝skill 清單常駐 token 多 1 支。
- **D47(Online v20 — 會審兼作 §2.1 審閱，user 2026-12-02 裁 1A/2A/3A/4A＋授權照推薦執行)**：§2.1 新增 `Council Review` 條＋`No Self-Review` 例外括號（條文逐字見 Playbook 模板 1）；寫 code 之 session 可經 user 觸發自啟、主 session 只轉交照抄、Fail 停手禁自修、`degraded` 不算；LOCAL 無 `git diff` 作 brief 維持 v13（否決同改 LOCAL）；判準單一真相源在憲法，`test_skills.py` `test_constitution_single_source` 守。一次性 `修憲草案.md` 未建立（草案逐字稿已在 `Model_Council/LLM_MEMORY.md` B0.4 審查軌跡，直接升版）。
- **D48(授權 MIT，user 2026-12-02 裁 1A)**：根目錄 `LICENSE`(MIT，`Copyright (c) 2026 Lee Andy (lee18-in)`)涵蓋全倉含 `Model_Council/`；`skills/*/SKILL.md` frontmatter 加 `license: MIT`；`README.md` 加 badge、結構列與〈授權〉節。否決 Apache-2.0(條文長、改檔需註記)、文件程式分授權(維護兩份)、copyleft(阻企業採用)。
- **D49(模型代號單一真相源，user 2026-12-09 裁 1A＋授權直接開工)**：`config/models.json` 定 4 側(C claude／A agy／O codex／G grok)×12 代號(CF/CO/CS、AC/AN/AH、OA/OS/OL、G7/G6/G5)、等級 S/A/B、強度 L/M/H/X(X＝xhigh；模型不支援時往下降，`efforts` 白名單設 model 或 side 層：AC 無 X、G 整側只到 H(2026-12-09 實打 `grok --effort xhigh` 報 unknown))；廠商改名只改此檔，各機 `git pull` 生效。A 側 id 存家族名、強度以後綴接。否決：放 `Model_Council/`(他工具難共用)、塞 skill dir(Windows 無 symlink 時副本過期)。消費端：`Model_Council` D10、ko-cli。**部署**：skill 複製安裝(Windows 無 symlink 權限)時往上找不到 repo，`council.py` 末段改讀安裝標記檔 `.agent-workflow-source` 反推 `<repo>/config/models.json`(Git Bash `/c/` 路徑自轉 `C:/`)，**免各機手設**；他機 `git pull` 後仍須重跑 `install_local_skills.sh` 刷新副本；`MODELS_FILE` 僅作覆寫用。ko-cli 自找 `<github>/Andy_AI_AGENT_WorkFlow/config/models.json` 免設。
- **D50(省 token harness 化，user 2026-12-09 15:10 裁)**：採「重複手工步驟→script、可機判規則→檢查 script、test 只印摘要、會審自動記錄」(計畫見 `LLM_MEMORY.md`〈C〉P1～P4)；檢查走 skill 稽核**不動** `scripts/hooks/`(模板 6 原文，改須修憲)。暫緩(非否決，見 `LLM_MEMORY.md`〈C〉待議)：縮減 `AGENTS.md`、`COMPONENT_MAP.md` 只必讀〈六十秒〉。不做：自建 agent 迴圈(屬底層 harness)、harness 層強制沙箱(test 已內建 temp 沙箱，token 只耗於讀入輸出)。
- **D51(Online v21/LOCAL v14 — 回覆篇幅上限＋快速修憲門檻，user 2026-12-09 裁)**：(1)雙版 §5 `Plain Replies` 補預設上限 `Default to <=10 short lines`（結論、影響、下一步先行；非必需或未追問略去檔名／hash／測試明細）；(2)雙版 §4 明訂小幅安全修憲若欲略過草案，須先呈現字句並獲使用者明確回覆 `同意快速修憲` 始得改檔同步。全 9 倉純憲法同步（D45 免寫各倉記憶）。
- **D52(審閱 B 類轉 hook 五檢，user 12-11 裁 2A＋3A＋R1～R4)**：可機判之 B 類移入模板 6：`pre-commit` 檢1 日誌時間(`TZ=UTC-8`，+2 min 擋／早 >3 h 警告)、檢3 md 連結(死檔擋、錨點警告、搬 `.md` 全倉搜舊連結)、檢4 韓文、檢5 已刪字串殘留(皆警告)；`commit-msg` 檢2 非 `[plan]` 刪改 `<!-- LOCKED:START/END -->` 區擋(勾選除外、merge 白名單繞過)。依賴 perl(缺則略過)；誤報解＝修內容或走 `[plan]`。否決 python3(Win 不保證)、3B 本機時區。
- **否決／待決**：第 4 份 context 估算檔已否決（`UserPersonalizedMemory/` 已於 2026-11-26 搬遷至 `AndyLee18_WorkSpace`）。

### 本專案例外條款

- 常設免審（提案籃）｜範圍: 修憲提案.md｜依據: Supremacy (3)｜user 2026-11-25 裁「免審」；2026-12-18 重申「變草案會審一次」

### 本專案相關職人主題

- `crafts/macos-shell.md`、`crafts/windows-gitbash.md`、`crafts/remote-agent.md`
<!-- LOCKED:END -->

## 專案環境（L2；隨時更新）

### 子檔指路表

| 子檔 path | 觸發情境 |
|-|-|
| `docs/structure.md` | 新增／搬移／改名 script、skill、模板或頂層檔；找檔案位置 |
| `docs/env-pitfalls.md` | 改 shell script、`install_local_skills.sh`、`workflow_upgrade.py`，或 Win Git Bash／macOS 跑 test 前 |
| `docs/skills-runtime.md` | 改 skill script；查落地契約、測試覆蓋、OS 限制 |
| `docs/skills-logic-audit-2026-11-27.md` | 改 skills 邏輯；查 9 項裁定（例外 D42） |

### 建置與測試

- Build：無（純文件＋script／test）。
- 全套：`python3 scripts/run_tests.py`（`sync`/`skills`/`council`/`hooks`/`e2e`，全過 6 行、失敗只印錯處；`--verbose` 看全文；Win 無 `sh` 標 SKIP 回 4）
  - `python3 scripts/run_tests.py`（一鍵精簡跑全 5 套：`sync`/`skills`/`council`/`hooks`/`e2e`，全過 6 行、失敗只印錯處；`--verbose` 看全文；Win 無 `sh` 標 SKIP 回 4）
  - 單套指令：`sh scripts/sync_skills.sh --check`(32 項)、`python3 tests/test_skills.py -v`(85 項)、`sh tests/run_hook_tests.sh`(87 項含 ksh 語法 2 項；無 perl 則 D52 段 SKIP)、`sh tests/run_e2e_playbook_tests.sh`(14 項)

### 結構與跨模組契約

- 檔案佈局＋各檔職責：`docs/structure.md`（見指路表）。

### 環境隱性條件與地雷

1. **五檔頭英文編碼聲明禁刪(v9)** #職人候選：`AGENTS.md`/`LLM_MEMORY.md`/`COMPONENT_MAP.md`/`README.md`/`ARCHIVE.md` 頂端 `Language and Encoding Standards` 防 Cursor 重複編碼偵測。
2. **`core.hooksPath` 屬本機 `.git/config`** #職人候選：不隨 `git clone` 同步，靠 §0 自檢根除靜默空轉。
3. **POSIX sh LF 硬要求** #職人候選：`.gitattributes` 須含 `scripts/hooks/* text eol=lf` 與 `tests/*.{sh,py} text eol=lf`，防 Debian/Ubuntu `dash` 因 CRLF `exit 2` 死鎖。
4. **Win PowerShell 跑 test**：已收 `crafts/windows-gitbash.md` CR-WIN-001。
5. **Playbook 升版同步點**：`src/templates/*/AGENTS.md.tmpl` 版號、Playbook 文首版號＋`C-Step 1` 範例版號、`CHANGELOG_*.md`、本倉 `AGENTS.md`（逐 byte＝Online 模板），並跑 `sh scripts/sync_skills.sh`（＋`--check`）與全套測試；跨需遷移版號時 `_l1_migrate.py` `MIGRATE_FROM/TO` 同步。
6. **MSYS2 路徑與 `ln -s` 陷阱**：已收 CR-WIN-002／003；本倉明細 `docs/env-pitfalls.md` §1。
7. **獨立倉整備(2026-11-18 完成)**：已補 `scripts/hooks/`、`.gitattributes`、啟用 `core.hooksPath=scripts/hooks`，`run_e2e_playbook_tests.sh` 採 `SELF_DIR` 與 `python3` 可攜版。
8. **macOS Bash 3.2.57 與 `/var` symlink 紅線(2026-11-27 實測)**：已收 `crafts/macos-shell.md` CR-MAC-001～003；本倉明細 `docs/env-pitfalls.md` §2。

### 驗證台帳

> 2026-08-11～11-27 v19 前段驗證紀錄已封存至同 dir `ARCHIVE.md`。

| 日期 | 項目 | 環境/方法 | 結果 |
|---|---|---|---|
| 2026-12-09 | Online v21／LOCAL v14（D51 回覆上限＋快速修憲門檻）＋全 9 倉同步 | macOS 27.2.1：`sync_skills --check`＋`test_skills`＋`run_hook_tests`＋`run_e2e`＋`Model_Council` unittest＋全機 `workflow_upgrade` | 11/11 SSOT、42/42(0 skip)、51/51、9/9、37/37 全 PASS；全 9 倉 39 處 `UP_TO_DATE`（Online 14,602 B/99L） |
