# ARCHIVE.md — LLM 工作記憶已封存紀錄（AI_AGENT_WorkFlow 專案）

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

> [!NOTE]
> 本檔案依據 `AGENTS.md` §0 防膨脹維護規範建立。
> 本檔收錄 `AI_AGENT_WorkFlow` 專案過往已完成、已定案或已被新版本取代之歷史交接日誌與封存結論。
> **本檔案不在 AI Agent 每次任務開頭的強制閱讀清單中**。僅在需要追溯舊決策背景、歷史缺陷修復過程或舊版演進脈絡時才需查閱。

---

## 0. 索引總表

<!-- 格式：- YYYY-MM-DD[～MM-DD]｜#標籤1 #標籤2｜錨點：`標題或首句原文`｜極簡摘要(<=40字) -->
- 2026-12-17｜#封存 #分層記憶 #修憲提案｜錨點：`## 2026-12-17 封存：12-17 09:21 分層記憶提案交接原文`｜分層記憶（聯邦制＋職人層）提案寫入修憲提案 1 筆原文
- 2026-12-17｜#封存 #D52 #hook｜錨點：`## 2026-12-17 封存：12-11 15:02～15:24 D52 規劃與定案交接原文`｜D52 盤點 39 項、草稿、new session 審過 R1～R4、user 定案 4 筆原文
- 2026-12-12｜#封存 #D15 #簽結｜錨點：`## 2026-12-12 封存：12-11 11:44～11:49 D15 單審與簽結交接摘要`｜D15 單審 0 blocking 與 user 簽結 `f9f744e..e46be56` 2 筆原文
- 2026-12-11｜#封存 #changelog拆檔 #D15｜錨點：`## 2026-12-11 封存：12-11 10:11～11:24 拆檔與 D15 同步已結案交接摘要`｜skill Playbook 拆檔會審通過、D15 單審同步 user 簽結 3 筆紀錄
- 2026-12-11｜#封存 #D11 #D14 #Grok #agent-council｜錨點：`## 2026-12-11 封存：12-10 D11～D14 與 Grok 修復已結案交接摘要`｜12-10 15:57～20:03 D11～D14 實作與複審通過、Grok headless 修復與會審通過 7 筆紀錄
- 2026-12-10｜#封存 #v21 #D50 #D51｜錨點：`## 2026-12-10 封存：12-09 v21/D50 已結案交接摘要`｜12-09 15:30～21:01 Online v21/LOCAL v14 升版與 D50 P1～P4 實作、會審通過結案紀錄
- 2026-12-09｜#封存 #v17 #v20 #D49 #D50｜錨點：`## 2026-12-09 封存：11-27～12-09 已結案交接摘要`｜11-27～12-02 G 區結論與 12-03～12-09 D49/D50/標記檔審結紀錄
- 2026-12-09｜#驗證台帳 #v18 #v19 #D43｜錨點：`## 2026-12-09 封存：v18/v19 驗證台帳（2026-11-27）`｜Windows 實機相容修補與 Online v18/v19、LOCAL v12/v13 驗收紀錄
- 2026-11-27｜#v17 #D40 #Skills #驗證台帳｜錨點：`## 2026-11-27 封存：D1～D39 決策明細、G 區舊封存與 v17 台帳`｜D1～D39 歷史決策詳文、08-11～11-26 舊 G 區結論與 v17 前段驗證台帳
- 2026-11-27｜#驗證台帳 #v11 #v16 #D40｜錨點：`## 2026-11-27 封存：歷史驗證台帳（2026-08-11 ～ 2026-11-26）`｜v11～v16 與 D40 初版測試與驗收紀錄
- 2026-11-24｜#已解除 #審閱 #v9 #v14｜錨點：`## 2026-11-24 封存：A 區歷史〈已解除〉紀錄（2026-08-11 ～ 2026-11-24）`｜A 區已結案待審與歷次升版審閱歷史清單
- 2026-08-04～08-10｜#LOCAL #快照 #pre-commit #交接基準｜錨點：`### 1. 2026-08-04 ～ 2026-08-10 交接日誌與版本迭代封存摘要`｜Online v2～v7 與 LOCAL v1～v2 機制演進、致命 bug 修補與測試套件初建
- 2026-07-06｜#ReviewLoop #GitHook #版本化 #D8 #D13｜錨點：`### 2. 2026-07-06 16:20 ～ 19:15 封存結論（三大機制誕生）`｜Review Loop、Git Hook、整數版本化與憲法覆蓋制拍板紀錄
- 2026-07-05～07-06｜#雙層結構 #防卡關 #交接日誌｜錨點：`### 3. 2026-07-05 12:00 ～ 2026-07-06 15:45 封存結論（早期基礎架構）`｜外層開發／內層交付定位確立與早期導入實測

---

## 歷史封存紀錄彙整

### 1. 2026-08-04 ～ 2026-08-10 交接日誌與版本迭代封存摘要

> 此期間完成了 Online 版 (v2 → v7) 與 LOCAL 版 (v1 → v2-folder) 的重大機制演進、兩個致命 bug 的修復、Review Loop 審閱與自動化測試套件的建立。詳細交接條目已壓縮為以下摘要。

- **LOCAL 版去腳本化與資料夾快照機制定案（2026-08-04）**：
  - 使用者要求 Playbook 支援完全不用 Git 的專案（避免小專案污染 GitHub 成為垃圾山）。
  - 制定 D14~D24 決策：將 Playbook 拆分為 `Online` (Git Commit/Diff/Hook) 與 `LOCAL` (`_handover/snapshots/` 快照資料夾) 兩套獨立變體。
  - 移除原 `handover.sh` 腳本依賴，改用 `_handover/HOWTO.md` 程序手冊由 Agent 自行執行快照建立、比對與還原。
- **Online 版致命 Bug 修復與架構優化（2026-08-09 ～ 2026-08-10）**：
  - **Bug B1 (`commit-msg` 攔截問題)**：`commit-msg` hook 增加 `^(Merge|Revert|fixup!|squash!)` 正則白名單放行。
  - **Bug B2 (`pre-commit` 管轄範圍問題)**：`pre-commit` 由只認根目錄 `LLM_MEMORY.md` 改為**自動往上尋找最近的 `LLM_MEMORY.md`** (D26)，支援多層巢狀 monorepo 子專案獨立管轄。
  - **自我指涉死結修復 (D25/D27)**：將 LLM_MEMORY.md 的「最新 commit」欄位更名為「**交接基準 commit**」，語意定為「接手時專案停在哪」，接手時寫入且工作期間固定不動，完美消滅 `--amend` 自我指涉死結並涵蓋上一手多筆 commit。
  - **CJK 非 ASCII 檔名路徑問題 (R1/缺陷1)**：發現 `git diff --cached --name-only` 預設 `core.quotePath=true` 會將中文檔名轉為八進位跳脫字串 leading 到 quotes 導致比對失敗。透過 `git -c core.quotePath=false diff --cached --name-only` 修復。
  - **管轄錨點收斂 (V1)**：將工作流根目錄錨點由「任何 `LLM_MEMORY.md`」收斂為「**同時存在 `AGENTS.md` 與 `LLM_MEMORY.md`**」，消滅任何範例檔被誤判為管轄區的缺陷。
  - ** Review Loop 順序明確化 (V2)**：明訂「先審閱，後覆蓋基準 commit」，消除 §2 與 §2.1 的執行優先序矛盾。
- **自動化測試套件建立 (2026-08-11 10:20)**：
  - 建立 `tests/run_hook_tests.sh` (36 項測試矩陣)，徹底擺脫手刻沙箱難以複驗的困境，固化歷來 R1~R5 與 V1~V8 缺陷檢測。

---

### 2. 2026-07-06 16:20 ～ 19:15 封存結論（三大機制誕生）

> 這批是 Review Loop／Git Hook／版本化三大機制的誕生過程，D8～D13 六條決策都在這幾小時內拍板。

- **Review Loop 與 Git Hook 上線（16:20，[build]）**：
  - 模板 1 新增 §2.1 Review Loop、§4 加註禁用 `--no-verify`；新增模板 6 兩支 hook 腳本；分支 A/B 各補一步「安裝 Git Hook」。
  - 實作時將觸發條件就地泛化為「異動到 `LLM_MEMORY.md`／`README.md` 以外的檔案」（B1 D5）。
- **D8／D9 拍板：拒絕假審閱、拿掉形式主義欄位（16:50）**：
  - 使用者明確拒絕「同一個模型自己寫、自己當 Reviewer」的假審閱（D8）。
  - 取消 `WIP:待審閱` commit 標籤與 LLM_MEMORY 獨立「審閱狀態」欄位，改直接在交接日誌描述（D9）。
- **Dogfooding 與 D10 路徑限定（17:05）**：
  - 解決 `.git` 全 monorepo 共用問題：`pre-commit` 改為路徑限定版（只管 `AI_AGENT_WorkFlow/` 底下），`commit-msg` 則全 repo 適用 (D10)。
- **D11 版本化機制（17:30）**：
  - 引進整數版本號、`<!-- Playbook-Version: N -->` 標記、分支 C (既有專案升級) 與〈版本紀錄〉小節。
- **D12 覆蓋制（17:08）**：
  - 修復既有 `LLM_MEMORY.md` 內容被覆寫的問題；`AGENTS.md` 一律採整份覆蓋制，確保憲法一致性。
- **D13 憲法零例外（17:26）**：
  - 將 `AGENTS.md` §5 的專案專屬填寫欄位搬至 LLM_MEMORY.md 的〈E. 專案技術脈絡〉，AGENTS.md 覆蓋制自此零例外。

---

### 3. 2026-07-05 12:00 ～ 2026-07-06 15:45 封存結論（早期基礎架構）

- **專案定位確立（07-05，[maintain]）**：
  - 確認雙層結構：外層 `AI_AGENT_WorkFlow/` 為開發專案，內層為交付 Playbook。
  - 廢除 `PLAYBOOK_MEMORY.md` 改用標準 `LLM_MEMORY.md` (D3)。
  - 加入防卡關協議（連續失敗 3 次停止求救）、DoD 驗收標準與記憶壓縮規則。
- **整合為單一 Playbook（07-06 12:55，[build]）**：
  - 整合 `NewProject/` 與 `EXISTING_PROJECT_Playbook/` 為單一入口（後於 2026-08-04 由 D14 拆為 Online/LOCAL 兩變體）。
- **交接日誌書寫規範誕生（07-06 13:15，[build]）**：
  - 解決多分頁併發編輯造成的日誌時序錯位，新增「插入前重新讀取」與「時間戳必須以系統指令實際取得」規範。
- **導入實測與優先序調整（07-06 14:30～15:45）**：
  - 通過全新 (分支 A) 與既有 (分支 B) 專案導入實測。
  - 將 Review Loop 與 Git Hooks 提前列為短期目標，奠定後續自動化基礎。

---

## 2026-11-24 封存：A 區歷史〈已解除〉紀錄（2026-08-11 ～ 2026-11-24）

> 自 `LLM_MEMORY.md` A 區移出封存（精省與整檔 `< 16 KB` 瘦身，零丟棄）：

- `13de58e..5943b9a` Online v14／LOCAL v8 升版、`UserPersonalizedMemory/` 合併與 `修憲提案.md` 轉存待審 → 使用者於 2026-11-24 14:31 明示 `2B` 簽結結案，覆蓋交接基準為 `5943b9a`。
- 2026-11-24 13:47 複審修訂 `修憲草案.md`／`修憲提案.md`（`1A`～`5A`＋`6A`）與 F→G 壓縮待審（`53c14fd..c29c36b`）→ 2026-11-24 13:51 Gemini 4 Argon 審閱通過結案。
- 2026-11-20 16:59 雙檔拆改（`修憲提案.md`／`修憲草案.md`）與 Online v14／LOCAL v8 修訂定稿草案待審（`d5db417..92ece6c`）→ 2026-11-20 17:05 Gemini 4 Argon 審閱通過結案。
- `79f4d71..4be2cc1` Online v14／LOCAL v8 定稿草案審閱不通過（4 缺口）→ 2026-11-20 16:57 使用者拍板 `1A`～`7A`＋`A2`＋`C1` 完成修訂。
- 2026-11-20 14:16 待修憲清單新增、C/D/E 清理與 F→G 壓縮待審（`f173421..79f4d71`）→ 2026-11-20 16:27 新 session 審閱通過結案。
- `2823b5e..4c18594` Online v13／LOCAL v7 升版、獨立倉整備與記憶壓縮待審 → 使用者於 2026-11-18 19:39 明示簽結。
- 2026-11-18 15:32 修訂版修憲草案待審（`7ceae3a..2823b5e`）→ 2026-11-18 15:37 新 session 審閱通過結案。
- `abb6175..7ceae3a` 修憲草案審閱不通過（4 缺口）→ 2026-11-18 15:28 使用者裁示修訂存檔。
- `1900803..abb6175` 修憲草案條文待裁示 → 2026-11-18 15:19 使用者採納術語純英文化＋解析度優化並改寫草案。
- 2026-11-18 13:39 修憲邊界分析待審（`7bdf46b..1900803`）→ 2026-11-18 14:46 新 session 審閱通過結案。
- 2026-11-17 09:10 Git 衝突處理 TODO 待審（`74ca4da..7bdf46b`）→ 2026-11-18 13:26 新 session 審閱通過結案。
- 2026-10-28 13:21 `UserPersonalizedMemory/` 搬移待審（`07f3d1d..74ca4da`）→ 2026-11-17 09:10 新 session 比對四檔一致審結。
- 2026-10-28 Online v12／LOCAL v6 升版待審 → 經 Grok 初審＋11:08 複審結案。
- 2026-10-28 10:28 新增 `AGENTS下次要改的清單.md` 待審 → 2026-10-28 10:32 新 session 審結並落實為 v12／v6。
- 2026-10-22 11:01 Online v11／LOCAL v5 正式升版待審 → 使用者於 11:05 明示簽結。
- 2026-10-22 6 項阻塞點（`src/Online/` 刪除、`ARCHIVE.md`、`Xiushui` 搬入、宣告未驗證、`LLM_Skills/PLAYBOOK.md`、v11 候選）→ 10:25 新 session 實跑雙套件（36/36、9/9 PASS）審結。
- 2026-08-27 主專案防膨脹維護與 `src/Online/` 演練殘留刪除（17:48 完成歸檔，10-22 審結）。
- 2026-08-11 檔頭編碼補齊（Online v9／LOCAL v4）、防膨脹搬遷（148 KB→25 KB）、v7／v2 審結、建立 `tests/run_e2e_playbook_tests.sh`（9/9 PASS）、同步本 repo hook 與 `.gitattributes`。

---

## 2026-11-27 封存：歷史驗證台帳（2026-08-11 ～ 2026-11-26）

> 自 `COMPONENT_MAP.md` §4 移出封存（維持 `< 16 KB`，零丟棄）：

| 日期 | 項目 | 環境/方法 | 結果 |
|---|---|---|---|
| 2026-08-11 | 回歸+E2E 初建 | `run_hook_tests.sh` + `run_e2e_playbook_tests.sh` | 36/36、9/9 PASS |
| 2026-09-12 | 本機 hook 反向實測 | 故意漏 `LLM_MEMORY.md` 與標籤 | 兩支皆正確攔截 |
| 2026-10-22 | 批次 review(6 阻塞)+雙套件 | Win10 Git Bash + `git diff` | 36/36、9/9 PASS 結案 |
| 2026-10-22 | Online v11/LOCAL v5 驗收 | 升版+第 12 節前提缺失 test | 40/40、9/9 PASS |
| 2026-10-28 | Online v12/LOCAL v6 驗收 | 升版+全文件同步+雙套件 | 40/40、9/9 PASS |
| 2026-11-18 | Online v13/LOCAL v7+獨立倉整備 | macOS arm64 雙套件+防空設 test | 44/44、9/9 PASS |
| 2026-11-24 | Online v14/LOCAL v8 驗收 | macOS arm64 雙套件+`python3` 逐 byte 核對 | 44/44、9/9 PASS (Online 10,191 B/89 行、LOCAL 8,057 B/82 行) |
| 2026-11-24 | Online v15/LOCAL v9 驗收 | macOS arm64 雙套件+`check_hooks.sh`+`python3` 逐 byte 核對 | 44/44、9/9 PASS (Online 10,219 B/92 行、LOCAL 8,039 B/85 行) |
| 2026-11-26 | Online v16/LOCAL v10 驗收 | Linux aarch64 雙套件+`check_hooks.sh`+`python3` 逐 byte 核對 | 42/42(ksh SKIP 2)、9/9 PASS，8 倉 hooks OK (Online 12,405 B/93 行、LOCAL 10,015 B/86 行) |
| 2026-11-26 | D40 Skills 封裝與本機安裝 | `sync_skills.sh --check`+`workflow_scan.py`+`install_local_skills.sh`+雙套件 | 3/3 逐 byte 一致、掃 35 目錄抓出 `EnergyDissipation` v12、5 工具目錄 symlink OK、42/42 & 9/9 PASS |
| 2026-11-26 | D40 複審修補（`1A 2A 3A 4A`） | 3 腳本沙盒實測+`sync_skills --check`+`sh/bash/dash -n`+雙套件 | `check_hooks` 單倉/無參 OK、`workflow_scan` 4 盲點與 `install_local_skills` 防誤刪/孤兒清理全過、42/42 & 9/9 PASS |

---

## 2026-11-27 封存：D1～D39 決策明細、G 區舊封存與 v17 台帳

> 自 `COMPONENT_MAP.md` §2/§4 與 `LLM_MEMORY.md` C/G 區移出封存（維持雙檔 `< 16 KB`，零丟棄）：

### D1～D39 歷史決策詳文（v1～v16）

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

### 舊 G 區封存結論（2026-08-11 ～ 2026-11-26）

- 08-11～08-27：補五檔英文編碼聲明(v9/v4)；36/36、9/9 PASS；`src/Online/` 演練殘留已刪。
- 09-12～10-22：全機稽核 `hooksPath` 空值與 `.gitignore` 引號失效(D29～D33)；v10 三層架構回移；升 v11/v5(D29～D34，40/40、9/9 PASS，11:05 簽結)；增 `LLM_Skills/PLAYBOOK.md`。
- 10-28～11-18：升 v12/v6(D35，Grok 初/複審結)；搬入 `UserPersonalizedMemory/`(§6 待裁)；五項邊界審計後升 v13/v7(D36)、補獨立倉 hook/`.gitattributes`、全 12 倉(35 處)同步(44/44、9/9 PASS，19:39 簽結)。
- 11-20～11-24 13:51：拆常駐 `修憲提案.md` 與一次性 `修憲草案.md`；另機 11-21 09:37 與本機 16:28 全 12 倉推同步；11-23 16:46 另機 `2A`/`4A`/`5A` 轉入 `修憲提案.md` 並於 D38 落地；11-24 13:47～13:51 v14/v8 草案複審修訂(`1A`～`6A`)經 Gemini 4 Argon 審結(`53c14fd..c29c36b`)。
- 11-24 14:00～14:07：升 Online v14/LOCAL v8(D37，`10,191 B`/`8,057 B`，44/44、9/9 PASS，同次 `git rm 修憲草案.md`)並佈署全 12 倉 35 處(`DLN/Linux`、`Qrcode` 補 `COMPONENT_MAP.md`)，14:31 簽結。
- 11-24 14:28～15:06：完成雙機語意合併與全 12 倉推送；定稿 v15/v9 `修憲草案.md`(8 項，電報體＋單 token 原詞＋去裝飾標記＋模板 2 去重複註解)並瘦身本倉(`5943b9a..b17b095`)，經 Gemini 4 Argon 審結通過。
- 11-24 15:21～15:56：升 Online v15/LOCAL v9(`48a03ae`，D38)、增 `check_hooks.sh`、同次 `git rm 修憲草案.md`(44/44、9/9 PASS)，佈署全 12 倉 35 處與瘦身 5 處超標記憶，15:54 user 簽結並推全 12 倉 `origin/main`。
- 11-25 13:46～15:37：user 明示純更新 `修憲提案.md` 免審（寫入 `README.md` 與 `修憲提案.md`，進草案/升版再審）；`ARCHIVE.md` 方案由初版 `search_archive.py` 收斂為 16 KB＋檔頭 `## 0. 索引總表`＋輕量唯讀 subagent 兜底（否決腳本與獨立索引檔）。
- 11-25 15:55～23:34：收錄分層語系 `1B` 至 `修憲提案.md`（否決全英 `1C`）；Argon 審結提案轉定稿 v16/v10 `修憲草案.md` 並推 `origin/main`；Neon 審結 `20aa944..82ef9a0` 通過並推遠端（建議 `B-Step 4` 補索引位置註記，已入 D39）。
- 11-26 09:22～09:29：Claude Opus 5.5、Gemini 4 Neon、Gemini 4 Argon 三方複審 `修憲草案.md` 均推 `1A 2A 3A 4A`（刪未實測 token 數守 D30、§3 留繁中範例、雙版 §0 拆 `ARCHIVE.md > 16 KB` 蓋全搬入源、§4 改 `this file's dir prevails`；見 D39）。
- 11-26 09:44～10:35：Neon 依 `1A 2A 3A 4A` 修草案，Opus 5.5 審結通過(`b51602c..9993f52`)；升 Online v16/LOCAL v10(D39，42/42、9/9 PASS，同次 `git rm 修憲草案.md`)，10:35 user 簽結並全 8 倉 36 處同步推 `origin/main`。
- 11-26 11:09～16:32：核實跨 5 倉 9 處 `>16 KB` `ARCHIVE.md` 皆已補建 `## 0. 索引總表` 並同步遠端；將 `UserPersonalizedMemory/` 搬遷至 `AndyLee18_WorkSpace` 並自本倉 `git rm -r`（`29cf203..36d0ca7`，16:32 user 簽結推送）。
- 11-26 22:35～23:35：落地 D40 標準 Skills（`agent-workflow`/`agent-git-sync` `1B`、`sync_skills`/`install_local_skills`、依 `1A 2A 3B 4C` 刪 `agent-handover-review` 並遷 `4C` 入 DLN `645c31f`）；Opus 5.5 審結初版(`9e98077..5708c3d`)，Neon 複審與 `1A～4A` 修補(`fd96653..dd0f918`)於 11-27 08:58 審結。

### v17 前段驗證台帳（2026-11-27）

| 日期 | 項目 | 環境/方法 | 結果 |
|---|---|---|---|
| 2026-11-27 | D40 巢狀子目錄修補（`1A 2A`） | 子工作流與空目錄沙盒實測+`sync_skills --check`+雙套件 | `workflow_scan` 向上尋 `git_root` 消假 `MISMATCH`、`check_hooks` 子目錄回退倉根且 `0 倉 exit 2`、42/42 & 9/9 PASS |
| 2026-11-27 | Online v17/LOCAL v11 驗收 | Linux aarch64 雙套件+`sync_skills --check`+`check_hooks`+`workflow_scan`+逐 byte 核對 | 42/42(ksh SKIP 2)、9/9 PASS，3/3 SSOT、8 倉 hooks OK、本倉 v17 clean (Online 12,791 B/93L、LOCAL 10,404 B/86L) |
| 2026-11-27 | `workflow_upgrade.py` 與跨平台修補驗收 | `/tmp` 11+4 情境沙盒(Hook/無根 monorepo/CRLF/中文空白路徑/Win 引號)+全機 dry-run+雙套件 | 全數 PASS、全機 35/35 `UP_TO_DATE`、3/3 SSOT、42/42 & 9/9 PASS |

---

## 2026-12-09 封存：v18/v19 驗證台帳（2026-11-27）

| 日期 | 項目 | 環境/方法 | 結果 |
|---|---|---|---|
| 2026-11-27 | Windows 實機全套驗證＋3 項相容修補 | Win PowerShell + Python 3.13 + Git Bash (`core.autocrlf=true`) 雙套件＋21 項沙盒＋Skills 安裝沙盒 | 42/42、9/9、21/21、3/3 SSOT、3/3 `check_hooks` 全 PASS；修 `run_e2e` MSYS2 路徑傳參、`install_local_skills` Win fallback 與 `.gitattributes` LF |
| 2026-11-27 | D43 複審(`802b0e5..96cca3d`)＋Online v18／LOCAL v12 正式升版＋Skills 修補 | Linux aarch64：`test_skills`＋`run_hook_tests`＋`run_e2e`＋`sync_skills --check`＋`check_hooks`＋`workflow_scan`＋逐 byte 核對 | 1A 複審 29/29 PASS；升版與修下壓尾端空白／階段註解解析／動態版號後 31/31、42/42(ksh SKIP 2)、9/9、3/3 SSOT、8/8 hooks 全 PASS（Online 13,278 B/95L、LOCAL 10,891 B/88L） |
| 2026-11-27 | Online v19／LOCAL v13（D45 純憲法同步免寫記憶）＋新版 `pre-commit`＋`workflow_upgrade` | Linux aarch64：全套雙套件＋`test_skills`＋`sync_skills --check`＋逐 byte 核對 | 49/49(ksh SKIP 2)、9/9、33/33(0 SKIP)、3/3 SSOT 全 PASS（Online 13,590 B/95L、LOCAL 11,047 B/88L） |

---

## 2026-12-09 封存：11-27～12-09 已結案交接摘要

- 12-09 13:52～15:25：D49 `config/models.json`＋`agent-council` 三級強度與 `.py` 假 CLI（14:16 user 實測簽結 `594c03d..1a82732`）；`models_file_from_marker()` 標記檔反推對照檔＋D50 省 token harness 化定案計畫（15:25 跨模型 Neon 審 `1a82732..13cf835` 通過，詳 `COMPONENT_MAP.md` D49/D50）。
- 12-03 08:53～09:02：審 `Model_Council` `871a7d2` 通過；補 agy deny 黑名單 10 項並同步 `skills/agent-council/`（09:02 user 簽結 `808367c..0efafa1` 併 `b08daba`）。
- 12-02 11:16～14:46：D46 新增 `agent-council` skill、D47 升 Online v20 全倉同步（11:21 user 免審結案）；`--add-dir` 指示與副本同步（14:29 new session 審過）；D48 MIT 授權（14:46 user 簽結）。詳 `COMPONENT_MAP.md` D46～D48。
- 11-27 09:22～12-02 09:35：D40 巢狀修補、D41 v17/v11、Win 實機相容修補、D42 九項修補、D43 無 symlink 受管副本、D44 v18/v12、D45 v19/v13 純憲法同步免寫記憶、macOS Bash 3.2／`/var` 相容全數審結（詳 `COMPONENT_MAP.md` D40～D45、`docs/skills-runtime.md`）。

---

## 2026-12-10 封存：12-09 v21/D50 已結案交接摘要

- 12-09 20:45～21:01：D50 `12529c7..HEAD` 會審首輪 FAIL（`_workflow_lib.py` B1 下壓章節空行／縮排、B2 縮排計數重複）→ 20:51 依裁決修正並補測（56 項）→ 21:01 會審複審 PASS（`C=opus/medium`、`A=gemini-4-neon-high`，1 輪 5 呼，0 blocking），清阻塞點並覆寫基準 `827c094`。
- 12-09 16:50～16:59：user 簽結 Online v21/LOCAL v14（`c3e4d58..12529c7`）；D50 P1～P4 設計會審收斂並完成 Step 1～5（`_workflow_lib.py`、`handover.py`、`workflow_check.py`、`scripts/run_tests.py`、`council.py` `runs.jsonl`），5/5 測試全過。
- 12-09 15:30：依 user 裁 1B 升 Online v21/LOCAL v14（D51 回覆篇幅上限＋快速修憲門檻）並同步全 9 倉 39 處 `AGENTS.md`（D45 純憲法同步免寫他倉記憶）。

---

## 2026-12-11 封存：12-10 D11～D14 與 Grok 修復已結案交接摘要

- 12-10 19:46～20:03：修復 `Model_Council` Grok headless 3 根因（`--disallowed-tools CreatePlan --sandbox enabled --allow "Bash(*)"`＋`GROK_DENY_ARGS`、`parse_json_text()` 擷取尾端 JSON、test 56→57）並同步 `skills/agent-council/`（11/11 逐 byte 一致）；20:03 依 §2.1 會審（抽 A/C/O/G、審 A/C、合 C，`converged` 1 輪 8 呼、`degraded=None`）併審 `97917d9..12264bd` → **會審通過（0 blocking）**，覆寫基準 `12264bd`。
- 12-10 19:01～19:33：首輪會審 `77d8056..af63fcc` FAIL（`lib/council.py` 4 blocking：B1 `--spec ""` 繞過互斥、B2 單稿首棒查漏、B3 Claude/Grok 異常型別致 `AttributeError`、B4 `sources` 未核對交稿者）→ 19:22 依裁決修正並同步副本（5/5 PASS，council 56）→ 19:33 會審複審 `77d8056..57764e0`（抽 A/C/O、審 A/C、合 C，`converged` 1 輪 8 呼）→ **會審通過（0 blocking）**，覆寫基準 `57764e0`。
- 12-10 15:57～17:11：同步 `Model_Council` D11 多方盲抽、D12 統一代號、D13/D14 對話框簡化選單＋終端機 `pick`＋快速代號／句點分組＋Smoke Test 至 `skills/agent-council/SKILL.md`、`README.md` 與執行檔（11/11 OK，5 套 PASS）。

## 2026-12-11 封存：12-11 10:11～11:24 拆檔與 D15 同步已結案交接摘要

- 12-11 11:24：同步 `Model_Council` D15 單審至 `skills/agent-council/`（`SKILL.md` 步驟 3 Solo review `[MC <code>]`：恰 1 代號、1 呼、沿用降級輸出、不算會審/§2.1；`sync_skills.sh` 同步 `lib/council.py`）；`run_tests.py` 5/5 PASS（council 58、hooks 51）。11:49 user 簽結 `f9f744e..e46be56`。
- 12-11 10:58：§2.1 會審（抽/審 A=`gemini-4-neon-medium`/C=`opus/medium`、合 C，`converged` 1 輪 5 呼）`5a1435c..c297263` → **會審通過（0 blocking）**，覆寫基準 `c297263`；suggest 未套用：`--check` 反向驗證、`mktemp` trap、split_playbook 負向測試、COMPONENT_MAP skills 55→56。
- 12-11 10:11：skill 內 Playbook 副本拆檔：`sync_skills.sh` 文末〈版本紀錄〉移 `references/playbook-{online,local}-changelog.md`（online 81→48 KB、local 53→37 KB），`SKILL.md` 分支 C 加讀 changelog；src/ 與模板零變動、不升版；5/5 PASS，主檔＋changelog 與 src/ cmp 逐 byte 一致。

## 2026-12-12 封存：12-11 11:44～11:49 D15 單審與簽結交接摘要

#### 2026-12-11 11:49 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 使用者於 2026-12-11 11:49 明示「簽結」— **使用者已審閱結案** `f9f744e..e46be56`（`skills/agent-council` D15 單審同步，經 `MC cah` 實打跑通且單審 0 blocking），清〈阻塞點〉並覆寫交接基準為 `e46be56`。
- 驗證方式: `git diff --name-only` 僅異動本檔（純簽結免再審）；`workflow_check.py .` 0 FAIL；`git diff --check`。
- 下一個 agent 該做什麼: 無（本倉與 `Model_Council` 均無待審；下次寫 `COMPONENT_MAP.md` 前須先分流，現 15,634 B ≈95%）。
- 地雷警告: 僅本地提交未 `push`。

#### 2026-12-11 11:44 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 執行 D15 單審 `solo-review-20261211-pending`（`MC cah`，單審 `C=opus/high`；`status=unresolved`、`degraded=claude`、0 輪 1 呼，非跨模型共識；原改動為 Opus 撰寫屬同模型複查）併審 `f9f744e..HEAD`：**0 blocking，建議 user 可簽結**（`SKILL.md` 單審說明與實作一致、`lib/council.py`/`council.sh`/`prompts`/`schemas` 副本零漂移、兩處記憶基準與門檻合規）。未套用 suggest：`SKILL.md` 補「1 call 失敗重試 1 次」與 `[會審 <code>]`／裸代號觸發說明、單審降級文案優化、未實跑 `run_tests.py`。已下壓 `11:24` 待審入〈阻塞點〉、封存 12-10 已結案 7 筆入 `ARCHIVE.md` 減重，基準守 `f9f744e`。
- 驗證方式: `council.sh run --spec cah`（exit 0，`final.md` 原樣摘錄）；`workflow_check.py .` 0 FAIL；`git diff --check`。
- 下一個 agent 該做什麼: 單審不算 §2.1 審結；待 user 簽結（「我看過，結案」）或改跑跨模型會審後再覆寫基準。
- 地雷警告: 僅改記憶與封存檔（免再審）並刪 `/tmp` 暫存；未 `push`；單審禁當 §2.1 通過。

## 2026-12-17 封存：12-11 15:02～15:24 D52 規劃與定案交接原文

#### 2026-12-11 15:24 [plan] Claude Code (Opus 5.5)

- 完成了什麼: user 15:24「全照推薦」裁 D52：2A（LOCKED 標記）＋3A（台北時間，`TZ=UTC-8`）＋R1～R4 全納入；〈C〉D52 改狀態「已定案」、待裁改裁示、步驟④ 8→9 倉。僅改本檔。
- 驗證方式: `workflow_check.py .`；`git diff --check`；`wc -c` <16 KB。
- 下一個 agent 該做什麼: 階段仍 plan；user 宣告切 build 後依 D52 步驟①實作 5 檢（含 R1～R4）＋正/負向 test，改 `scripts/hooks/*` 已由定案授權。
- 地雷警告: 未切 build 前禁動 `scripts/hooks/`。

#### 2026-12-11 15:14 [plan] Claude Code (Opus 5.5)

- 完成了什麼: user 指示直接審，new session（`/clear` 後，非會審）審 D52 草稿 `7c3b085..64f638e`（僅 `LLM_MEMORY.md`）**通過**：階段 plan、僅改本檔，合 §1；15:04 列 6 檢查項逐項作答並寫入〈C〉D52「審閱意見」R1～R4（檢2 擋勾選、3B 實為 +8 h 硬擋、檢3 漏抓搬移致死連結、8/9 倉不一致）。§0：F 區 10:11～11:24 三筆移 `ARCHIVE.md`＋索引。覆寫基準。
- 驗證方式: 讀 `scripts/hooks/{pre-commit,commit-msg}`；`run_hook_tests.sh` 49 PASS／1 SKIP；`run_tests.py` 4/5（`Model_Council` `test_unwritable_log_best_effort...` 於 root 容器 FAIL，非本次改動）；`grep` 回查 3 項分類原文；`wc -c` 本檔 <16 KB。
- 下一個 agent 該做什麼: 等 user 裁 2A/2B、3A/3B 與是否納入 R1～R4，再宣告定案切 build；定案前禁動 `scripts/hooks/`。
- 地雷警告: root 身分跑 test 時權限類案例 SKIP/FAIL（Linux 雲端容器），macOS 一般使用者不受影響。

#### 2026-12-11 15:04 [plan] Claude Code (Opus 5.5)

- 完成了什麼: 依 user「切到 plan 寫提案」切 `plan`，將 15:02 提案寫成〈C〉D52 完整草稿（動機、39 項分類依據、五檢規則與擋/警告分界、perl 依賴、2A/2B 與 3A/3B 待裁、不涵蓋項、步驟與驗收）。僅改本檔。
- 驗證方式: `workflow_check.py .`；`git diff --check`；未驗證草案技術可行性（待會審）。
- 下一個 agent 該做什麼: 本次改動需要審閱：user 換機器 `[會審]` D52 草稿，brief＝三檔＋`git diff 7c3b085..HEAD -- LLM_MEMORY.md`。逐項核：①五檢各自誤報情境（含 merge commit、封存搬移日誌、改寫舊標題）②擋/警告分界是否合理③`commit-msg` 能否取得 staged diff 判鎖定區④perl 在 Win Git Bash／macOS 可用性⑤是否與既有 `pre-commit` 記憶檔強制衝突⑥39 項分類抽 3 項回查原文。結論後由 user 裁 2A/2B、3A/3B 並定案；定案前禁動 `scripts/hooks/`。
- 地雷警告: 階段 `plan`，build 前須 user 再宣告；15:08 依 user 指示快轉併入 `main` 並推送（user 工作流單一 main）。

#### 2026-12-11 15:02 [build] Claude Code (Opus 5.5)

- 完成了什麼: 唯讀盤點 9 倉 §2.1／會審不通過紀錄 39 項：C 語意/事實/實機 22、B 機械檢查可擋 10、A 補 test 可擋 7；審閱層非疊床架屋，但約 44% 放錯層。提案 hook 五檢（草案）：①日誌標題時間（未來擋、早 >3h 警告）②非 `[plan]` commit 改〈已定案〉區擋（配 `commit-msg`）③md 相對連結死檔擋、錨點警告④新增行含韓文警告⑤已刪 code 字串殘留 docs 警告；Unicode 處理建議依賴 perl；預估覆蓋 B 類 6/10。
- 驗證方式: 未驗證（純分析未改 code）；分類報告僅存 session scratchpad 未入庫。
- 下一個 agent 該做什麼: 待 user 裁示：1 是否切 `[plan]` 寫入 B 區草案；2〈已定案〉標記 2A `<!-- LOCKED:START/END -->`／2B 沿用「狀態: 已定案」；3 時區 3A 固定 `Asia/Taipei`／3B 本機時區。注意 §1 build 禁改 `scripts/hooks/*`，實作須 plan 定案明示授權後再補 `tests/run_hook_tests.sh` 並同步 8 倉。
- 地雷警告: 接手時 `core.hooksPath` 為空，已設 `scripts/hooks`＋`chmod +x`；雲端容器時區 UTC，本筆時間以 `TZ=Asia/Taipei date` 取得。

## 2026-12-17 封存：12-17 09:21 分層記憶提案交接原文

#### 2026-12-17 09:21 [plan] Claude Code (Opus 5.5)

- 完成了什麼: 與 user 議定分層記憶（聯邦制 L0～L4＋職人層）方向，寫入 `修憲提案.md`〈待裁提案〉；user 裁：職人層做全域 skill、收錄門檻 OS/工具類 1 次／領域類 ≥2 倉、併入 `[套WF]` 稽核收件、各倉加「相關職人主題」行；依 user 指定加首批職人候選 `CR-AGENT-001`（Duet＋Remote Control 多倉長流程）。依 user 選 A：D52 待審下壓〈阻塞點〉延後會審，本次未審 D52、未覆寫基準；封存 12-11 10:11～11:49 已結案 5 筆入 `ARCHIVE.md` 減重。
- 驗證方式: `workflow_check.py .`；`git diff --check`；提案內容未驗證（逐字稿未擬）。
- 下一個 agent 該做什麼: ①D52 仍待 user 換機器 `[會審]`（見〈阻塞點〉）；②分層記憶提案待 user 裁〈待裁〉細項（可例外條款、L2 觸發情境、skill 名、試行倉）後建 `修憲草案.md` 擬逐字稿。`修憲提案.md` 依 2026-11-25 user 規則免審。
- 地雷警告: 階段仍 `plan`；未 push。
