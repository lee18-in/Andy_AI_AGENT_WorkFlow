# ARCHIVE.md — LLM 工作記憶已封存紀錄（AI_AGENT_WorkFlow 專案）

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

> [!NOTE]
> 本檔案依據 `AGENTS.md` §0 防膨脹維護規範建立。
> 本檔收錄 `AI_AGENT_WorkFlow` 專案過往已完成、已定案或已被新版本取代之歷史交接日誌與封存結論。
> **本檔案不在 AI Agent 每次任務開頭的強制閱讀清單中**。僅在需要追溯舊決策背景、歷史缺陷修復過程或舊版演進脈絡時才需查閱。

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
