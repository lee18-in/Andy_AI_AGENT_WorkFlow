# COMPONENT_MAP.md — AI_AGENT_WorkFlow 不衰減知識庫

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## 0. 六十秒進入狀況

- **定位**：開發維護多 AI agent 交接 Playbook，自身 dogfooding。
- **交付物**(`src/`): `AI_AGENT_Playbook_Online.md`(Git，現 **v17**)／`AI_AGENT_Playbook_LOCAL.md`(無 Git，現 **v11**)。
- **Build**：無（純文件＋test script）。
- **Skills 審計事證**：`docs/skills-logic-audit-2026-11-27.md`（基準 `714894c`；9 項缺陷；#3/#5 邊界見 D42，其餘待修）。
- **Test**(repo 根執行)：
  - `sh tests/run_hook_tests.sh`（模板 6 雙 hook、前提缺失自檢與防空設 44 測項）
  - `sh tests/run_e2e_playbook_tests.sh`（雙版分支 A/B/C 端對端導入 9 測項）
  - `sh scripts/sync_skills.sh --check`（驗 `skills/` 與 `src/`/`check_hooks.sh` 零漂移）
- **黃金鐵律**：
  1. 改 `src/` 任一 Playbook 或 `scripts/check_hooks.sh`，commit 前必跑雙 test 並執行 `sh scripts/sync_skills.sh`（＋`--check` 驗零漂移）記 log；未經 user 明示或 `plan` 定案禁改 `AGENTS.md`。
  2. **分層語系與精省鐵律**：憲法(`AGENTS.md`)採精簡電報體英文；記憶(`LLM_MEMORY.md`/`COMPONENT_MAP.md`/`ARCHIVE.md`)、`README.md`、code 註解與 log 採電報體繁中＋高頻/單 token 原詞（去贅字、助詞、空泛動詞與純語法量詞），對人回覆繁中；**禁省**物理單位、否定強制字、量化門檻與契約錨點。

## 1. 結構與跨模組契約

```
Andy_AI_AGENT_WorkFlow/          ← 獨立 repo（自 Development_Learning_Notes 拆出）
├── .gitattributes               ← 鎖定全部 shell/Python script text eol=lf（防 Linux dash CRLF 死鎖）
├── scripts/hooks/pre-commit     ← 模板 6 原文：往上找成對 AGENTS.md+LLM_MEMORY.md 判管轄
├── scripts/hooks/commit-msg     ← 模板 6 原文：驗 [plan|build|maintain|takeover] 與白名單
├── scripts/check_hooks.sh       ← 跨倉／單倉 core.hooksPath 健檢工具（預設唯讀，--fix 僅修空值倉；不進模板 6）
├── scripts/sync_skills.sh       ← 單向同步 src/ 與 check_hooks.sh 至 skills/（--check 驗零漂移）
├── scripts/install_local_skills.sh ← 安裝 skills/* 至本機 Agent 全域目錄（預設 symlink，防誤刪外來項＋孤兒清理，支援 --copy/--status/--uninstall/--force）
├── skills/{agent-workflow, agent-git-sync}/ ← 標準 Agent Skills（[套WF]/[全同步]）
├── AGENTS.md                    ← 規則層（Online v17，精簡英文）
├── CLAUDE.md / GEMINI.md        ← @./AGENTS.md
├── LLM_MEMORY.md / COMPONENT_MAP.md / ARCHIVE.md
├── 修憲提案.md                  ← 常駐未拍板提案收集籃（定稿草案改用一次性修憲草案.md，升版同次 git rm）
├── LLM_Skills/PLAYBOOK.md       ← 外部 LLM tool/skill/memory 參考
├── 憲法候選議題-宣告未驗證.md   ← 2026-09-12 全機稽核事證（D29～D33）
├── src/{AI_AGENT_Playbook_Online.md, AI_AGENT_Playbook_LOCAL.md}
└── tests/{extract_template.py, run_hook_tests.sh, run_e2e_playbook_tests.sh}
```

## 2. 核心決策與否決理由（D1～D42 已定案）

- **D1～D4(結構)**：外層即標準 `AGENTS.md`+`LLM_MEMORY.md`；移除 `NewProject/`，單入口涵蓋分支 A(全新)/B(防禦導入)/C(升級)。
- **D5～D10(Review Loop & Hook)**：異動免審白名單外 file 觸發 review，日誌文字標「本次改動需要審閱」，不設額外 commit 標籤；禁同 context 左手審右手(D8)；`pre-commit` 缺管轄 `LLM_MEMORY.md` 硬擋零例外(D7)。
- **D11～D13(版本化/憲法純化)**：整數版號嵌 `AGENTS.md` 首行；`AGENTS.md` 整份覆蓋零例外、`LLM_MEMORY.md` 只追加不改寫；專案技術脈絡移出 §5 入 `COMPONENT_MAP.md`(v10)。
- **D14～D24(Online/LOCAL 雙變體)**：拆 `online`(Git)與 `local`(純 dir，`_handover/snapshots/YYYY-MM-DD-HHMM-<階段>/` + `_handover/HOWTO.md`，Agent 即跨平台 runtime)；版本序列獨立，以 `Playbook-Variant` 防誤升；快照不設保留上限不自刪、硬規則排除 `_handover/` 與敏感檔(`.env`/`*.key`/`*.pem`/`credentials*`)；LOCAL review 須先列新增/刪除/修改清單(D20)。
- **D25(消滅自我指涉)**：Online A 區定名「交接基準 commit」(記接手 HEAD，工作期不動)，消滅填本次 hash 自我指涉死結並涵蓋前手多 commits；明訂**先審後覆蓋**。
- **D26(巢狀管轄)**：作用限本 dir；`pre-commit` 以同 dir 成對 `AGENTS.md`+`LLM_MEMORY.md` 為錨點，防範例記憶檔死鎖。
- **D27～D28(覆蓋保留/架構裁決)**：Online 覆蓋舊 `AGENTS.md` 前記 `git log -1 --format='%h' -- AGENTS.md`；平行設計衝突一律以「架構上消滅缺陷類別(自動優於人工)」裁決。
- **D29～D34(v11/LOCAL v5)**：§0 接手自檢 `core.hooksPath`(D29，取代否決之 D31 狀態欄)；日誌必填 `驗證方式:` 與長期地雷入 `COMPONENT_MAP.md`(D30)；`run_hook_tests.sh` 補前提缺失對照 test(D32)；否決通用陷阱清單(D33)；§2.1 增 user 事後簽結、事前豁免、批次 review、待審 >=2 軟性提醒、待審下壓保護與 `ARCHIVE.md` 免審(D34)。
- **D35(v12/LOCAL v6)**：§0 `ARCHIVE.md` 認本 dir、缺 `COMPONENT_MAP.md` 先查本 dir 再建含〈六十秒進入狀況〉空殼、統一「同一輪接手」；非空 `hooksPath` 勿覆寫、`chmod` 失敗不中斷且免每輪問、自檢/保存地雷獨立成新條目須先下壓；「為何決定」入 `COMPONENT_MAP.md`、log「為何改」限一行；寫死 >=2 提醒不免除審閱；增 §6〈對人訂正〉(限本 turn 剛答)；全文去贅字。
- **D36(Online v13/LOCAL v7)**：§0 定死單一接手順序、`COMPONENT_MAP.md` 僅存已驗證事實與已定案決策並設 **16 KB** 三向分流(失效歷史→`ARCHIVE.md`、有效明細→`docs/`、主檔留紅線+指路；背景 `buswatch` 74.3 KB)；自檢先驗 `scripts/hooks/` 雙 script 存在防空設(補第 12 節測項)；§2 增 Git 同步衝突防呆(禁雙向異動 `--ours`/`--theirs`、讀 index 或 temp dir 合完即刪、記憶檔合併序、業務二選一/`AGENTS.md` 衝突停手問 user)；§2.1 移出 `COMPONENT_MAP.md` 縮為 3 檔免審並規範人類決議詳述；補 `Step 1`/`B-Step 1`/模板漏項與純英文術語(12906→10487 B)。
- **D37(Online v14/LOCAL v8)**：原 §2.1 人類決議升為全域新 **§5〈對人決議與訂正〉**(併原 §6)，強制逐條(`1.`)與選項(`1A`)編號、先簡後詳；§0 純唯讀不改 file 免自檢/覆蓋基準/寫 log(LOCAL 免快照/log)，改檔/§2.1 review/開工走完整序；時間戳優先本輪系統 metadata(須含本機時分，否則用指令；禁推算)；併發/拉遠端/`edit` 失敗才重讀 `LLM_MEMORY.md`；清〈三檔分工〉表併原 §5(修 LOCAL `三份`→`三檔`)；§2 衝突原地濃縮留 3 列點守 D12；§2.1 合併重複 3 檔免審、明訂 `/clear` 完全清空 context(非 `/compact`)重讀三檔獨立起手視同 `new session` 且禁派 subagent 代審(守 D8)；否決刪五檔英文編碼聲明。
- **D38(Online v15/LOCAL v9)**：(1) Monorepo 巢狀限 dir：§2 `[takeover]` 限本 dir 未提交變更（跨 dir 髒檔/untracked 禁越界，逐檔 `git add`），§2.1 review 改 `git diff <基準>..HEAD -- <本 dir>`；(2) §4 明訂排程/CI Bot 純更新已宣告產出 data file 免改 `LLM_MEMORY.md`（禁混改 code/config、agent 禁自豁免），`pre-commit` 不動守 D7 零後門；(3) §0 增 `LLM_MEMORY.md` 整檔 `> 16 KB` 防膨脹，母本增 `scripts/check_hooks.sh`（不進模板 6，唯讀/`--fix` 僅修空值倉）；(4) §1 `[build]` 增 Micro-Loop 小步實作即驗；(5) Playbook `B-Step 4` 補 6 列專案掃描對照表；(6) 多 LLM 分化：§4 補轉接頭禁覆寫/放寬紅線、`A-Step 2`/`B-Step 3` 補各工具入口與本地小視窗外掛指引，守 D12/D13 各倉 `AGENTS.md` 一致；(7) §0〈三檔分工〉明訂電報體精省＋單 token 原詞原則，全文去多餘反引號與過密粗體（Online `10,219 B`/92 行、LOCAL `8,039 B`/85 行）；(8) 模板 2 刪重複教學註解改留 1 行索引、日誌標題省 `使用工具:` 改 `### YYYY-MM-DD HH:MM [階段] <工具>`；維持不改五檔英文編碼聲明、全 12 倉版本齊一、§2.1 全檔一視同仁。
- **D39(Online v16/LOCAL v10)**：(1) `ARCHIVE.md > 16 KB` 防膨脹（雙版 §0 獨立同句）：禁主 context 整檔載入，檔頭維 `## 0. 索引總表`（`日期｜#標籤｜錨點｜摘要` 禁死行號，凡自 `LLM_MEMORY.md`/`COMPONENT_MAP.md` 等任一來源搬入皆於表頂補 1 行），先讀索引再局部讀，缺漏派輕量唯讀 subagent 兜底（無則搜尋）；雙版 `B-Step 4`/`C-Step 3` 補 4 欄規範、位置（英文編碼聲明與 `[!NOTE]` 後）及既有大檔唯讀小模型補建防呆（驗刪 0 行）；零新腳本/新檔、不動 §2.1 三檔免審，否決 `search_archive.py` 與獨立檔 `ARCHIVE_INDEX.md`；(2) 分層語系 `1B`（否決三檔全英 `1C`）：僅 `AGENTS.md`＋雙版模板 1 改精簡電報體英文以強化 `MUST`/`NEVER` 遵從度與英文規則精度（Online `12,405 B`/93 行、LOCAL `10,015 B`/86 行；本機無實測 tokenizer，依 D30 禁列未實測省 token 數），檔頭保留 `Language and Encoding Standards` 前綴並分層鎖定 UTF-8、對人回覆繁中、記憶/`README`/code 註解/log 維持電報體繁中＋高頻原詞，鎖死全數繁中欄位/觸發錨點與 Online §3 繁中範例，Online §4 採 `this file's dir prevails`，模板 2～6 不動。
- **D40(標準 Agent Skills 封裝與快捷詞)**：不改動憲法與 `src/`，於本倉新增開放標準 `skills/`（英文精簡 `SKILL.md`），收斂為 2 個不可取代之 Skill：`agent-workflow`(`[套WF]` 單入口＋`workflow_scan.py` 掃描＋`workflow_upgrade.py` 確定性 Online Branch C 升級器：預設 `--dry-run`、`--apply` 逐 byte 覆蓋/下壓待審/防超標 `[HOLD:BLOAT/CUSTOM/DIRTY_AGENTS/LOCAL/MISMATCH]` 並輸出逐檔 `git add`，供低階便宜模型安全執行)、`agent-git-sync`(`[全同步]`/`推` 含 `我看過 推` 先簽結，採 `1B` 策略：依 §2 語意合併＋測試過關即直推，遇業務二選一/`AGENTS.md` 衝突/測試失敗硬停)；**否決並移除 `agent-handover-review`(`[審]`)**（依 user `2A` 裁定：避免與每輪必載之 `AGENTS.md` §2.1 雙份維護及多佔每輪清單 token）；以 `scripts/sync_skills.sh` 守 SSOT 零漂移（棄跨 OS Git symlink），`scripts/install_local_skills.sh` 安裝至本機全域工具目錄（Antigravity/Claude/Codex/Cursor/`~/.agents/skills`，支援 symlink 隨 `git pull` 自動更新、`--copy` 受管副本、`--target` 單夾與公開倉 `npx skills add <owner>/Andy_AI_AGENT_WorkFlow -g`）。**兩階段自足與省 token 機制**：(1)全域僅裝安裝器，於目標資料夾喊 `[套WF]` 才寫入實體 `AGENTS.md`/記憶檔/Hooks，寫入後專案 100% 獨立自足；(2)`AUDIT` 僅讀精簡 `SKILL.md` 免載整份 Playbook、`workflow_scan.py` 單次呼叫省多輪摸索重送、`SETUP`/`UPGRADE` 按需局部讀取免首輪釘死整包模板於 User Prompt。
- **D41(Online v17/LOCAL v11)**：(1)雙版 §5〈Human Decisions〉同句明訂：純缺陷直陳修法，禁將「零改動／不改檔（zero change）」列為優點、禁將「寫／改 code 或 script」算作缺點，僅真實取捨或增加每輪常駐必讀 context/token 成本列缺點（留 `ultra-short`）；(2)§1 `[build]` 補 PDCA Act 閉環（維持三階段不動 `commit-msg`）：驗證失敗追根因並固化重複踩坑入專案 test/script 與 `COMPONENT_MAP.md`（Online 禁改 `scripts/hooks/*`、LOCAL 禁放寬 `_handover/HOWTO.md`），受阻停手該項、設計/前提誤於 log 提議退 `[plan]` 交 user 裁定（Online `12,791 B`/93L、LOCAL `10,404 B`/86L）。
- **D42(Skills 跨 OS 邊界，守 §2.1)**：(1)`[套WF]` 帶待審可升級（僅動骨架不動 code；必守原基準＋完整下壓待審＋提醒，供批次審）；(2)語意 merge 解完且測過，依 user `推` 可帶待審直推換 OS 測（`push`≠審結；必保 `需要審閱` 與原基準並推完停手；未解紅線／測敗仍問 user）。
- **否決／待決**：第 4 份 context 估算檔已否決（原 `UserPersonalizedMemory/` 已於 2026-11-26 搬遷至 `AndyLee18_WorkSpace`）。

## 3. 環境隱性條件與跨專案地雷

1. **五檔頭英文編碼聲明禁刪(v9)**：`AGENTS.md`/`LLM_MEMORY.md`/`COMPONENT_MAP.md`/`README.md`/`ARCHIVE.md` 頂端 `Language and Encoding Standards` 防 Cursor 重複編碼偵測。
2. **`core.hooksPath` 屬本機 `.git/config`**：不隨 `git clone` 同步，靠 §0 自檢根除靜默空轉。
3. **POSIX sh LF 硬要求**：`.gitattributes` 須含 `scripts/hooks/* text eol=lf`，否則 Debian/Ubuntu `dash` 因 `#!/bin/sh\r` `exit 2` 死鎖。
4. **Win PowerShell 跑 test**：預設無 `sh`，須用 Git Bash `sh.exe`。
5. **Playbook 升版同步點**：文首 `Playbook 版本`、模板 1 `Playbook-Version`、文末〈版本紀錄〉、**`C-Step 1` 範例版號**、LOCAL 模板 2 同步對齊，並跑 `sh scripts/sync_skills.sh`（＋`--check` 驗零漂移）。
6. **MSYS2 路徑轉換陷阱**：Win Git Bash 傳 `/tmp/...` 給 `git config` 會轉 `C:/...`，`run_hook_tests.sh` 第 12 節測 `agent-hooks` 不覆寫須用 `*agent-hooks*` 萬用字元；MSYS2 不會轉換嵌在 `python -c` 字串內的 `/c/...` 路徑，須改由 `sys.argv` 傳入。
7. **Win Git Bash `ln -s` 與 LF**：預設 MSYS2 `ln -s` 會靜默深複製而非建 symlink，`install_local_skills.sh` 須驗 `[ -L ]` 並於失敗時退回受管副本寫入 `.agent-workflow-source`；`.gitattributes` 須同步鎖 `tests/*.{sh,py}` 為 LF 防 `dash` CRLF 語法錯。
8. **獨立倉整備(2026-11-18 完成)**：已補 `scripts/hooks/`、`.gitattributes`、啟用 `core.hooksPath=scripts/hooks`，`run_e2e_playbook_tests.sh` 改 `SELF_DIR` 與 `python3` 可攜版。

## 4. 驗證台帳

> 2026-08-11～11-24 舊版(v11～v15)驗證紀錄已封存至同 dir `ARCHIVE.md`。

| 日期 | 項目 | 環境/方法 | 結果 |
|---|---|---|---|
| 2026-11-26 | Online v16/LOCAL v10 驗收 | Linux aarch64 雙套件+`check_hooks.sh`+`python3` 逐 byte 核對 | 42/42(ksh SKIP 2)、9/9 PASS，8 倉 hooks OK (Online 12,405 B/93 行、LOCAL 10,015 B/86 行) |
| 2026-11-26 | D40 Skills 封裝與本機安裝 | `sync_skills.sh --check`+`workflow_scan.py`+`install_local_skills.sh`+雙套件 | 3/3 逐 byte 一致、掃 35 目錄抓出 `EnergyDissipation` v12、5 工具目錄 symlink OK、42/42 & 9/9 PASS |
| 2026-11-26 | D40 複審修補（`1A 2A 3A 4A`） | 3 腳本沙盒實測+`sync_skills --check`+`sh/bash/dash -n`+雙套件 | `check_hooks` 單倉/無參 OK、`workflow_scan` 4 盲點與 `install_local_skills` 防誤刪/孤兒清理全過、42/42 & 9/9 PASS |
| 2026-11-27 | D40 巢狀子目錄修補（`1A 2A`） | 子工作流與空目錄沙盒實測+`sync_skills --check`+雙套件 | `workflow_scan` 向上尋 `git_root` 消假 `MISMATCH`、`check_hooks` 子目錄回退倉根且 `0 倉 exit 2`、42/42 & 9/9 PASS |
| 2026-11-27 | Online v17/LOCAL v11 驗收 | Linux aarch64 雙套件+`sync_skills --check`+`check_hooks`+`workflow_scan`+逐 byte 核對 | 42/42(ksh SKIP 2)、9/9 PASS，3/3 SSOT、8 倉 hooks OK、本倉 v17 clean (Online 12,791 B/93L、LOCAL 10,404 B/86L) |
| 2026-11-27 | `workflow_upgrade.py` 與跨平台修補驗收 | `/tmp` 11+4 情境沙盒(Hook/無根 monorepo/CRLF/中文空白路徑/Win 引號)+全機 dry-run+雙套件 | 全數 PASS、全機 35/35 `UP_TO_DATE`、3/3 SSOT、42/42 & 9/9 PASS |
| 2026-11-27 | Windows 實機全套驗證＋3 項相容修補 | Win PowerShell + Python 3.13 + Git Bash (`core.autocrlf=true`) 雙套件＋21 項沙盒＋Skills 安裝沙盒 | 42/42、9/9、21/21、3/3 SSOT、3/3 `check_hooks` 全 PASS；修 `run_e2e` MSYS2 路徑傳參、`install_local_skills` Win fallback 與 `.gitattributes` `tests/*.{sh,py}` LF |
