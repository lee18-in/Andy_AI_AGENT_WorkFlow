# ARCHIVE.md — LLM 工作記憶已封存紀錄（AI_AGENT_WorkFlow 專案）

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

層級: L4 冷封存

> [!NOTE]
> 本檔案依據 `AGENTS.md` §0 防膨脹維護規範建立。
> 本檔收錄 `AI_AGENT_WorkFlow` 專案過往已完成、已定案或已被新版本取代之歷史交接日誌與封存結論。
> **本檔案不在 AI Agent 每次任務開頭的強制閱讀清單中**。僅在需要追溯舊決策背景、歷史缺陷修復過程或舊版演進脈絡時才需查閱。

---

## 0. 索引總表

<!-- 格式：- YYYY-MM-DD[～MM-DD]｜#標籤1 #標籤2｜錨點：`標題或首句原文`｜極簡摘要(<=40字) -->
- 2026-12-18｜#封存 #v22 #plan #L3｜錨點：`2026-12-18 封存：v22 遷移移出 LLM_MEMORY.md B 區與 C 區已完成項原文`｜v22 L3 只留短期目標：B 區（重複 COMPONENT_MAP）＋C 區 3 項 [x]
- 2026-12-18｜#封存 #v22 #build #審閱｜錨點：`2026-12-18 封存：12-18 17:37～21:08 v22 修正與 macOS 審閱 Fail 原文`｜Fail 四組修正、Bash 3.2 審閱 Fail＋修正（21:11 複審 Pass）
- 2026-12-18｜#封存 #v22 #build｜錨點：`2026-12-18 封存：12-18 16:52～17:06 v22／v15 build 初版與 Codex 審閱 Fail 原文`｜v22/v15 build 初版＋Codex 審閱 Fail 四組（已修並於 21:11 複審 Pass）
- 2026-12-18｜#封存 #修憲草案 #build｜錨點：`2026-12-18 封存：12-18 16:17 修憲草案 r11 定案切 build 原文`｜user 定案 r11＋切 build、覆寫基準 3cd9c48
- 2026-12-18｜#封存 #審閱 #修憲草案｜錨點：`2026-12-18 封存：12-18 16:12～16:14 修憲草案 r11 覆核原文`｜Claude／Codex 覆核 r11 Pass，byte 複算
- 2026-12-18｜#封存 #審閱 #修憲草案｜錨點：`2026-12-18 封存：12-18 16:00～16:03 修憲草案 r11 交接與審閱原文`｜r11 修訂＋Gemini new session 審 r4～r11 Pass
- 2026-12-18｜#封存 #審閱 #修憲草案｜錨點：`2026-12-18 封存：12-18 15:56 修憲草案 r10 審閱原文`｜r10 Fail：②④ 未確認可升版（r11 已修）
- 2026-12-18｜#封存 #修憲草案｜錨點：`2026-12-18 封存：12-18 15:52 修憲草案 r10 交接原文`｜r10 Script-First 補範圍＋採 3 suggest（r11 接續）
- 2026-12-18｜#封存 #審閱 #修憲草案｜錨點：`2026-12-18 封存：12-18 15:48 修憲草案 r4～r9 審閱原文`｜r9 Script-First 範圍阻塞（r10 已修）
- 2026-12-18｜#封存 #修憲草案｜錨點：`2026-12-18 封存：12-18 15:45 修憲草案 r9 交接原文`｜r9 Script-First＋byte 驗證（r10 接續）
- 2026-12-18｜#封存 #修憲草案｜錨點：`2026-12-18 封存：12-18 15:33～15:41 修憲草案 r7／r8 交接原文`｜r7 提案籃類型＋升版原子綁定、r8 解綁單檔自足 `.tmpl`（r9 接續）
- 2026-12-18｜#封存 #修憲草案 #審閱｜錨點：`2026-12-18 封存：12-18 15:22 修憲草案 r6 審閱 Fail 交接原文`｜Codex 審 r4～r6 Fail 2 blocking（提案籃漏辨識、升版可拆選；r7 已修）
- 2026-12-18｜#封存 #修憲草案｜錨點：`2026-12-18 封存：12-18 14:20 修憲草案 r6 交接原文`｜r6 修 LOCAL 4.4～4.6 2 blocking＋全採 8 suggest（r7 已接續修妥）
- 2026-12-18｜#封存 #修憲草案 #會審｜錨點：`2026-12-18 封存：12-18 13:55～14:10 修憲草案 r5 與 r4＋r5 會審 Fail 交接原文`｜r5 補 LOCAL 逐字稿與提案籃規則、r4＋r5 會審 Fail 2 blocking（r6 已修）
- 2026-12-18｜#封存 #修憲草案 #會審｜錨點：`2026-12-18 封存：12-18 13:31～13:50 修憲草案 r4 與 r4 會審 Fail 交接原文`｜r4 提案籃免審修訂、r4 會審 Fail 3 blocking（r5 已修，待審併阻塞點）
- 2026-12-17～12-18｜#封存 #修憲草案 #會審｜錨點：`2026-12-18 封存：12-17 11:58～12-18 13:20 修憲草案 r3 會審與審過交接原文`｜r3 會審 degraded、new session 審 r3 通過＋S1／suggest②
- 2026-12-18｜#封存 #修憲草案 #D52｜錨點：`2026-12-18 封存：12-17 11:06～11:54 D52 同步與修憲草案 r2→r3 交接原文`｜D52 九倉同步、r2 修訂／會審 Fail、r3 修訂、職人候選 5 筆（r3 已審過）
- 2026-12-17｜#會審 #修憲草案 #r2｜錨點：`## 2026-12-17 會審報告：review-draft-r2-1217`｜修憲草案 r2 會審 Fail：2 blocking（LOCKED 遷移死鎖、免審清單漏項）
- 2026-12-17｜#封存 #會審 #D52｜錨點：`## 2026-12-17 封存：12-17 10:54～10:59 會審與 D52 修正交接原文`｜阻塞點會審結果與 D52 兩 blocking 修正 2 筆原文（已簽結）
- 2026-12-17｜#封存 #修憲草案 #分層記憶｜錨點：`## 2026-12-17 封存：12-17 09:29／09:48 修憲草案交接原文`｜修憲草案擬定與 D52 對齊 2 筆原文（待審點併阻塞點）
- 2026-12-17｜#封存 #D52 #hook｜錨點：`## 2026-12-17 封存：12-12 20:31 D52 實作交接原文`｜D52 五檢＋34 項 test 實作日誌原文（待審點已併阻塞點）
- 2026-12-17｜#會審 #D52 #修憲草案｜錨點：`## 2026-12-17 會審報告：review-blockers-1217`｜阻塞點 3 項會審 final.md 原文：①②Fail 7 blocking、③通過
- 2026-12-17｜#封存 #合併 #分流｜錨點：`## 2026-12-17 封存：12-17 09:44～09:45 遠端合併與 COMPONENT_MAP 分流交接原文`｜遠端合併取 build 與 COMPONENT_MAP 分流（會審通過）2 筆原文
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

## 2026-12-17 封存：12-17 09:44～09:45 遠端合併與 COMPONENT_MAP 分流交接原文

#### 2026-12-17 09:45 [build] Claude Code (Opus 5.5)

- 完成了什麼: §0 防膨脹：`COMPONENT_MAP.md` 16,311 B 超門檻，§3 第 6/8 條明細移新子檔 `docs/env-pitfalls.md`（主檔留 1 行指路＋§1 樹更新），未動 LOCKED 區。另依 user 於 `修憲提案.md` 記 Duet 定位＋跟進用途（免審）。
- 驗證方式: `wc -c`；`workflow_check.py .`；內容逐字搬移未改寫。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 952af99..HEAD -- COMPONENT_MAP.md docs/env-pitfalls.md`（逐字搬移無遺漏、指路正確）；可併〈阻塞點〉兩項同 `[會審]`。
- 地雷警告: 無。

#### 2026-12-17 09:44 [build] Claude Code (Opus 5.5)

- 完成了什麼: user「推」→ fetch 見分歧（本地 12 ahead／遠端 3：D52 審過定案＋實作）；〈目前階段〉衝突 plan↔build 停手問 user，user 裁 1A 以遠端 `build` 為準；`git merge --no-commit` 語意合併：本檔取遠端為底＋併本地 12-17 兩筆、阻塞點列兩項待審、本地「D52 草稿待會審」作廢（遠端 12-11 15:14 已審）；`ARCHIVE.md` 兩邊重複封存 12-11 10:11～11:49 去重留遠端版；另封存 12-11 15:02～15:24 D52 規劃 4 筆。
- 驗證方式: 合併樹 `run_tests.py` 5/5 PASS（hooks 85、council 58、skills 56、sync 13、e2e 9）；`workflow_check.py .`；`git diff --check`。
- 下一個 agent 該做什麼: 見〈阻塞點〉兩項待審；`COMPONENT_MAP.md` 16,311 B 超門檻須分流（下一 commit 處理）。
- 地雷警告: 合併前本機 hook 為舊版，12-17 本地 commit 未經 D52 五檢。

## 2026-12-17 會審報告：review-blockers-1217

> `final.md` 原文照抄（修①②時讀此節取 blocking／suggest 行號）。

- 代號：`[MC aax cam. aah cam . cam]`
- 盲抽：A=`gemini-4-neon-xhigh` C=`opus`/`medium`
- 審：A=`gemini-4-neon-high` C=`opus`/`medium`
- 合：C=`opus`/`medium`
- 狀態：converged；輪數 2；呼叫 7 次

### 結論

合併稿 v1 整體判定 Fail：共 7 項 blocking，未達「0 blocking 才通過」。第 1、2 項 Fail，第 3 項 Pass。
(1) D52 hook 五檢實作（75d4bdd..5e79d5c）Fail：2 blocking、12 suggest。功能與 R1～R4 大致到位，但有兩個問題。一是檢3 會把 GFM 註腳和行首「[標籤]:」誤判成相對路徑並硬擋，而憲法禁用 --no-verify。二是模板 6 已改成 D52 hook 卻仍標 v21，workflow_upgrade.py 也不會升級既有的雙 hook。
(2) 分層記憶修憲草案 Fail（就 plan 條文品質判）：5 blocking、10 suggest。實算 AGENTS.md 升版後約 16,508 B，超過 16,384 B 門檻。L1 範圍與 LOCKED 邊界前後矛盾。常設免審沒明列不可豁免哪些檔。ARCHIVE 縮減所託的機檢並不存在。分支 C 的機械搬遷假設失準，v22 清單也漏了 hook 升級。
(3) COMPONENT_MAP.md 分流（85af155）Pass：0 blocking、1 suggest。兩稿一致：第 6/8 條逐字搬移、指路正確、未動 LOCKED 區、主檔 15,755 B。可單獨結案。

### 理由

- 【項目 1｜共識部分】五檢分工與 R1～R4 落實（兩稿一致）。檢1 用 TZ=UTC-8 date 加 timegm：未來超過 120 s 硬擋、早於現在超過 3 h 警告，只看〈交接日誌〉區，並排除同 commit 刪掉的同名標題（R2）。檢2 放在 commit-msg：[plan] 放行，純勾選 - [ ]→- [x] 排除（R1），Merge/Revert/fixup!/squash! 白名單邊界已寫在註解。檢3 依 index 比對，排除 fence、inline code、ARCHIVE.md、外部 URL、跳出 repo 根的 ../，會解 %20 與 <>，刪檔或改名時全倉搜舊路徑（R3）。檢4 含 U+3130–318F（R4）。檢5 只警告。缺 perl 時印 1 行後放行。模板 6 內嵌 hook 與 scripts/hooks/*、references/playbook-online.md 逐字一致，用 workflow_upgrade.py 同款 regex 擷取結果為 True/True。tests §14～19 共 34 項，每一檢都有正、負向測項。
- 【項目 1｜驗證紀錄】日誌 12-17 09:44/09:48 有 run_tests.py 5/5 PASS（hooks 85）。兩稿實測：perl -c 雙檔 OK；macOS perl v5.34.1 能載 Encode/Time::Local；sh -n/bash -n 通過（claude 實跑；gemini 被權限攔，只讀碼）；core.hooksPath=scripts/hooks，952af99 之後的 commit 都經過新 hook；全倉 .md 跑檢3 模擬 0 誤報；workflow_check.py 0 FAIL/0 WARN。test 數字前後一致：tests/run_hook_tests.sh:136-148 對 sh/bash/dash/ksh 各測雙 hook 共 2 項；12-12 Linux 容器無 ksh，1 行 SKIP 實為略過 2 項（基線 51−2＝49，加 34 項 D52＝83 PASS/1 SKIP），macOS 四 shell 全備則為基線 51＋34＝85 PASS（COMPONENT_MAP.md:13 已註明「85 項含 ksh 語法 2 項」），並無記載出入。
- [項目 1｜blocking 1.1]（gemini 提出，合併者讀碼確認）scripts/hooks/pre-commit:214 的 find_links 用 /\A {0,3}\[[^\]]+\]:\s*(<[^>]*>|\S+)/ 抓參考連結定義，會連 [^1]: 這種 GFM 註腳和「[build]: …」「[注意]: …」這類行首標籤都抓進來，把冒號後第一個詞當成相對路徑。line 316-320 再經 resolve_link 解析，path_exists 不成立就 push @errs，結果是硬擋。同一支 regex 也用在 line 342 的 R3 全倉搜尋，模板 6 副本同步受影響。§4 禁 --no-verify，等於合法的中文筆記無法 commit。修法：排除 ^ 開頭的註腳、要求符合 CommonMark 連結定義行尾，並補回歸測項。claude 稿只把 `a[i](j)` 類 inline 誤報列為 suggest，沒發現這條硬擋路徑，所以採 gemini 的 blocking 分級。
- [項目 1｜blocking 1.2]（gemini 判 blocking；claude 也確認是真缺口，但因日誌已自陳③④而判 suggest）合併者已確認 workflow_upgrade.py:163-175 的升級條件：只在 hook 不存在時寫入，或對 pre-v19 pre-commit 升級；已裝 v19～v21 的倉拿不到 D52，commit-msg 已存在者永遠不升級。模板 6 已改但文首、模板 1 仍標 v21，同一個『v21』對應兩套 hook，版號偵測失效。採 blocking 的理由：skill 副本已同步發布，新導入的倉現在就會拿到 D52、舊倉不會，漂移已經發生，不是待辦。自陳不等於可放行。修法二選一：模板 6 改動併入 v22 升版並讓 workflow_upgrade.py 以內容特徵（如 d52_checks／D52_COMMIT_MSG）升級雙 hook；或在 v22 定案前請 user 裁示如何標示 v21 內的 D52 差異。
- 【項目 2｜共識部分】層級表 L1/L2 都在 COMPONENT_MAP.md、每輪必讀，與 §0 讀 3 檔一致。「COMPONENT_MAP 只存已驗證事實／定案」原句保留。§4 豁免條文不動。Supremacy 限定 3 類例外，需日期加 user 原話，agent 不得自宣告，並明文禁止放寬 §1～§4。CR-AGENT-001 符合 §2/§2.1/§4（兩稿一致）。縮減的程序細節大多已有承載：agent-git-sync SKILL.md 第 60～65 行有 index :1:/:2:/:3:、超過 3 檔或 hunk 先讀雙方 context、〈待審下壓保護〉、保留交接基準；草案 §6 步驟0 也要求先驗承載（claude）。
- [項目 2｜blocking 2.1]（gemini 提出，合併者實算確認；推翻 claude 稿「+0.7 KB 可接受」）現行 AGENTS.md 14,602 B。§1.1 新段 2,999 B，減原 Three-File Division 1,169 B，淨 +1,830。§1.2 +870。§1.5 由 136 增至 237 B，+101。§1.6 四段縮減：Env 530→340、ARCHIVE 436→262、Sync 1,015→480、§2.1 530→410，合計 −1,019，不是草案說的 −1.5 KB。加上 gemini 算的 §1.3 +12、§1.4 +112，淨增約 +1,906 B，升版後約 16,508 B，超過 _workflow_lib.py:28 的 AGENTS_MAX_BYTES=16384，全 9 倉 workflow_check 會 WARN，--strict 會 FAIL。草案 line 20 與 §5「+2.2／−1.5／+0.7 KB（≈+5%）」都要更正，並再壓縮 §1.1/§1.2。
- [項目 2｜blocking 2.2]（gemini 判 blocking；claude 以 suggest 提出相關的 Anti-Bloat 衝突，合併提升為 blocking）修憲草案.md 表格 L1＝〈六十秒進入狀況〉＋〈專案根本法〉，line 41 寫「L1 wrapped in LOCKED，ONLY via [plan]」，line 13 卻只把〈專案根本法〉包進 LOCKED，前後矛盾。〈六十秒進入狀況〉有版號、測試數、build/test 指令，[build] 本來就要更新，包進去會擋日常開發。line 42「done goals -> ARCHIVE.md」要刪鎖定區的行，會被檢2 硬擋（R1 只豁免勾選）。Anti-Bloat「任何階段立即處理」也會與 L1 搬移衝突（claude）。須明定只有〈專案根本法〉包 LOCKED，完成的目標在 [build] 勾選、下一次 [plan] 再搬封存，L1 瘦身則提請 user 切 [plan] 或記〈阻塞點〉。
- [項目 2｜blocking 2.3]（兩稿都指出；gemini 判 blocking、claude 判 suggest，採 blocking）Supremacy 例外 (3) 只寫「scripts/config/hooks/L1 ALWAYS reviewed」，漏了一般 code、AGENTS.md／CLAUDE.md／GEMINI.md、COMPONENT_MAP.md L2 與 docs/ 子檔。若某倉設 **/*.md 這類 glob，就可能讓憲法或 L2 免審，正好落在 brief 核對②「例外不得放寬紅線」上，修補成本也低，所以擋。須明列永不免審清單，並在 §6 項 3 讓 workflow_check.py 檢核（WARN）。
- [項目 2｜blocking 2.4]（gemini 提出，合併者確認）§1.6 ARCHIVE 縮減刪了「日期｜#標籤｜錨點｜摘要、no hardcoded line numbers」，改寫成「format checked by workflow_check.py」。但 _workflow_lib.py:37 的 RE_ARCHIVE_IDX 只檢 ^##\s*0\.\s*索引總表 標題，不檢 4 欄格式也不檢死行號，§6 也沒列補機檢。等於刪掉契約卻沒有承載。claude 稿查了 Sync 的承載，沒查這條。須保留簡短格式句，或先補機檢再縮。
- [項目 2｜blocking 2.5]（gemini 判 blocking；claude 判「①③可機械化」劃分合理、只把 v22 綁 D52 時程與漏 hook 升級列 suggest；合併採 blocking）(a) 草案 §3 假定 workflow_upgrade.py 能機械搬 B3/B4 → L1。本倉 LLM_MEMORY.md 實為「## D. 中期目標」「## E. 長期目標」（已確認），而且步驟②由 agent 建〈專案根本法〉之前 L1 還不存在，腳本無從定位。應改為依語意標題匹配，無法匹配時 HOLD 交 agent；③插層級標記可機械化。(b) line 16 把已定案 LOCKED 的 D52 步驟④⑤時程綁到未定案、須試行 2 週的 v22，屬變更定案內容，須 user 在 [plan] 明裁（claude）。§6 的 workflow_upgrade.py 清單也漏了雙 hook 升級；修 1.1 後，「scripts/hooks/* 不改」也要調整。
- [項目 2｜suggest] 共 10 條。(1) Sync Conflicts 縮減刪了「push unresolved reviews to〈阻塞點〉」，建議補回約 25～30 B，防手動 merge 時漏掉待審下壓（both）。(2) line 41「hook-enforced」以及 line 13「機械保證 L1 僅 [plan] 修訂」講過頭：D52 實際是刪改硬擋、純新增只警告，措辭要精確（both）。(3) 例外 (1) 尺寸門檻建議設上限，免得等同關閉 Anti-Bloat（claude）。(4) §2.1 首條改寫成「excluding §4 exemptions」後，語意擴及 §4 (2) bot 資料檔，用語應對準原意（claude）。(5) §1 Plan 的移轉範圍應涵蓋定案決策、〈本專案例外條款〉、職人主題（gemini）。(6) Env self-check 保留「NEVER force invalid path」（gemini）。(7) LOCAL v15 逐字稿待補，開工前須另擬另審（gemini）。(8) 修憲草案.md:6、修憲提案.md:21/27/44 還留著已過期的 T1～T5 待裁、L2 情境觸發讀、待複驗期限等舊紀錄（gemini）。(9) 修憲提案.md:36 CR-AGENT-001 切成 8 欄，與 line 37 的 7 欄定義不符（gemini）。(10) v22 版本紀錄要明記 D52 hook（claude）。
- [項目 1｜suggest] 共 12 條。(1) commit-msg:7 白名單讓任何以 Merge/Revert 開頭的 commit 都能繞過檢2，建議只在 MERGE_HEAD 存在時放行，Revert 照跑檢2（claude）。(2) fence 開頭 regex 沒排除 info string 含反引號，「```inline``` text」會讓整檔之後都被當成 fence，檢2/檢3 跟著失效（gemini）。(3) 刪除 0-byte .md 時 diff 沒有 --- 標頭，R3 會漏（gemini）。(4) index_lines 逐檔 fork git cat-file，大倉（尤其 Win Git Bash）會很慢，建議改 --batch（gemini）。(5) [build] 在 LOCKED 區中間純新增 LOCKED:END 只會警告，等於提前閉合、解鎖下半段，應擋（gemini）。(6) 接手前手 [plan] 未提交的 LOCKED 改動時，[takeover] WIP 會被擋，須在註解寫明解套方式（gemini）。(7) commit-msg:130 把 raw UTF-8 檔名直接傳給 git，建議改傳 SHA 並補中文檔名測項（gemini）。(8) 只有 perl-base、缺 Encode/Time::Local 的環境會 die 硬擋，前置檢查應改用 perl -MEncode -MTime::Local -e 1（gemini）。(9) §19 NOPERL 用 ln -sf 在 Win Git Bash 可能失敗（gemini）。(10) 未包反引號的 a[i](j) 會被當成連結誤報（claude）。(11) 檢5 在封存或壓縮日誌時可能警告洪流（claude）。(12) 誤報率列入步驟⑤試行統計（claude）。
- 【項目 3｜Pass】兩稿一致：docs/env-pitfalls.md §1/§2 與原 §3 第 6/8 條逐字相同，只改標題形式（去編號粗體改小節標題、半形括號轉全形），沒有資訊遺失。COMPONENT_MAP.md 目錄樹已補，line 72/74 一行指路正確。子檔有 UTF-8 聲明與觸發時機，分流到 docs/ 而不是 ARCHIVE.md，符合 §0。LOCKED 區逐 byte 一致；85af155 只動目錄樹與 §3 兩行。主檔由 16,311 B 降到 15,755 B，workflow_check.py 0 FAIL/0 WARN，LLM_MEMORY.md 有 wc -c 驗證紀錄。suggest 3.1：v22 推行時把反引號路徑改成 md 相對連結，納入檢3 保護（gemini）。
- 【取捨總述】兩稿主要分歧在分級。claude 稿判三項全 Pass，但對常駐成本只採信草案估算，沒有實算；合併者逐段量 UTF-8 位元組，結果與 gemini 稿相符（新增約 +2.9 KB、縮減 −1,019 B），因此推翻「可接受」。註腳誤擋經讀碼確認確實會進 @errs 硬擋。所以項目 1、2 改判 Fail。項目 3 兩稿一致 Pass。

### 風險

- [高｜項目 1] 檢3 誤擋 GFM 註腳和行首標籤，又禁用 --no-verify；推到 9 倉後，筆記類倉的合法文件可能無法 commit。
- [高｜項目 1] 模板 6 已含 D52 但仍標 v21，且 upgrade 不升級既有 hook，9 倉 hook 會出現靜默版本漂移，版號也偵測不出來。
- [高｜項目 2] 照現稿升 v22，AGENTS.md 約 16,508 B，超過 16,384 B，全倉 workflow_check 會 WARN、--strict 會 FAIL。〈六十秒進入狀況〉包進 LOCKED 則會擋日常 [build]。
- [中｜項目 2] v22 綁 D52 步驟④⑤，會延後已定案 D52 的落地，屬變更定案時程，需 user 明裁。
- [中｜項目 2] 沒有 agent-git-sync skill 或舊版 workflow_check 的環境，看不到移出的細節（衝突時下壓待審、ARCHIVE 4 欄格式）。分層與縮減同版推出，試行出問題時較難歸因。
- [中｜項目 1] index_lines 逐檔 fork，在 Win Git Bash 大倉可能讓 commit 延遲數秒以上。只有 perl-base 的環境，或非 UTF-8 locale 下 raw 檔名，可能誤擋 commit。
- [中｜項目 1] commit-msg 的 Merge/Revert 白名單與 LOCKED:END 純新增只警告，都可能被利用來繞過 L1 鎖定保護。
- [低｜項目 1] [plan] 留下未提交的 LOCKED 改動後中斷，下一手 [takeover] WIP 會被檢2 擋，需要人工介入。

### 未驗證

- 沒有實跑 scripts/run_tests.py 與 tests/run_hook_tests.sh（會建刪 /tmp 暫存倉，違反唯讀）。5/5 PASS、hooks 85、83 PASS/1 SKIP 都依日誌與草案 §7 採信。
- Windows Git Bash 實機沒測：TZ=UTC-8 與 perl 模組、中文檔名 argv、§19 NOPERL 的 ln -sf、檢5 耗時。只驗過 macOS perl v5.34.1。
- dash/ksh 實跑沒測，只有 sh -n/bash -n 語法檢查（gemini 端 sh 指令被攔，只靠讀碼）。
- §1.3、§1.4 的增量 +12 B、+112 B 引自 gemini 稿，合併者沒有單獨重量（其餘各段都已實算吻合），淨增 +1,906 B 可能差幾十 B，但不影響超過 16 KB 的結論。
- GFM 註腳誤擋是讀碼確認（find_links→resolve_link→path_exists→@errs），合併者沒有在暫存倉實際 commit 重現。
- fence info string、0-byte 刪檔、LOCKED:END 插入等邊界案例是 gemini 稿所稱的實測，合併者沒有重現。
- 其餘 8 個下游倉的目標節標題格式、是否使用 GFM 註腳、是否有自訂 hook，都沒有檢視。
- 修憲提案.md 的 CR-AGENT-001 Duet 實際運作沒有實測，也沒有逐行比對全文。
- GitHub 中文 slug 規則是否與 slugs_of 一致沒有驗證（只影響警告）。

### 出處(v1 合併)

- [both] 項目 3 Pass：逐字搬移、指路正確、未動 LOCKED、15,755 B
- [gemini] 項目 3 suggest：反引號路徑改 md 相對連結
- [both] 項目 1 五檢與 R1～R4 落實、模板 6 逐字一致、34 項 test
- [both] 項目 1 驗證紀錄（perl -c、hooksPath、workflow_check、全倉檢3 模擬 0 誤報、sh -n）
- [claude] hooks 85 vs 84 記載出入
- [gemini] blocking 1.1 檢3 誤擋 GFM 註腳／行首標籤
- [both] blocking 1.2 v21 版號漂移與 workflow_upgrade.py 不升級雙 hook
- [claude] suggest：Merge/Revert 白名單繞過檢2
- [claude] suggest：a[i](j) 誤報、檢5 警告洪流、試行統計
- [gemini] suggest：fence info string、0-byte 刪檔、cat-file 效能、LOCKED:END 插入、takeover 擋、raw UTF-8 檔名、perl-base、NOPERL ln -sf
- [both] 項目 2 層級表與 §0/§2.1/§4 無矛盾、Supremacy 限 3 類、CR-AGENT-001 合規
- [claude] Sync 縮減承載於 agent-git-sync SKILL.md 60～65 行、§6 步驟0
- [gemini] blocking 2.1 常駐成本實算超過 16,384 B
- [gemini] blocking 2.2 L1／LOCKED 範圍矛盾、done goals 搬移被擋
- [claude] L1 LOCKED 與 Anti-Bloat 任何階段處理衝突
- [both] blocking 2.3 常設免審未明列 AGENTS.md／COMPONENT_MAP／code／L2
- [claude] 例外 (1) 尺寸門檻設上限
- [gemini] blocking 2.4 ARCHIVE 格式託付的機檢不存在
- [gemini] blocking 2.5(a) B3/B4 機械搬遷假設失準
- [both] blocking 2.5(b) v22 綁定 D52 步驟④ 須 user 裁示、漏 hook 升級
- [both] suggest：Sync 補回 push unresolved reviews
- [both] suggest：hook-enforced／機械保證措辭過頭
- [claude] suggest：§2.1 excluding §4 exemptions 語意擴大
- [gemini] suggest：Plan 移轉範圍、Env 保留 NEVER force invalid path、LOCAL v15 待補、過期紀錄、CR-AGENT-001 欄數
- [both] 風險：無 skill 環境看不到移出細節、分層＋縮減同版歸因難
- [both] unverified：未實跑 run_tests、Win Git Bash、dash/ksh
- [both] unverified：下游 8 倉結構、CR-AGENT-001 實測
- [claude] unverified：GitHub 中文 slug 一致性

### 未解 blocking（交 user 裁決）

（無）

### 建議（suggest，未套用）

- T1.2 Gemini(A)｜rationale[3]、rationale[10]、rationale[11]｜brief 驗收要求各 blocking 與 suggest 附檔案:行或條文錨點；v1 合併壓縮時略去 GEMINI 原稿已給之部分行號（如 blocking 1.2 之 src/AI_AGENT_Playbook_Online.md:7、206、374-1053，項目 1 suggest (2)～(6)、(8) 與項目 2 suggest (1)、(3)、(6)、(7)），建議補回以利後續實作定位。
- T1.3 Gemini(A)｜rationale[5]、unverified[1]、unverified[3]｜本棒實測全部 9 段 UTF-8 位元組（不含尾換行）：§1.1 1,168→2,998（+1,830）、§1.2 含分段空行 +871、§1.3 160→172（+12）、§1.4 39→151（+112）、§1.5 136→236（+100）、§1.6 四段合計 −1,019，淨增 +1,906 B、升版後 16,508 B，與 v1 總計吻合但可修正段內 ±1 B 細數（如 §1.2 +870、§1.5 +101）並移除 unverified[3]；另 unverified[1] 可補明「僅裝 perl-base 缺 Encode/Time::Local 之精簡 Linux 降級行為未實測」。
- T2.1 Claude(C)｜rationale[3] blocking 1.2｜本棒讀碼確認 workflow_upgrade.py:155-175 只在 hook 不存在時寫入，或在 pre-commit 屬 pre-v19 特徵時才升級，commit-msg 已存在就永遠不升級，這部分事實成立。不過 1.2 能否列為 blocking，取決於『自陳待辦是否可放行』這個政策判斷；建議 conclusion 或 risks 補一句：若 user 依 §2.1 裁示『模板 6 暫留 v21、併 v22 處理』，1.2 可降為已知待辦，方便 user 裁決。本條不改分級。
- T2.2 Claude(C)｜rationale[2] blocking 1.1｜本棒讀碼確認 pre-commit:214 的 /\A {0,3}\[[^\]]+\]:\s*(<[^>]*>|\S+)/ 會匹配 [^1]: 註腳；line 316-320 經 resolve_link 後若 path_exists 不成立就 push @errs，line 341 的 R3 全倉搜尋也用同一支 regex，與稿相符。建議修法另註明：resolve_link 若已把含 ':' 或 '#' 開頭的目標判為外部或錨點，實際誤擋範圍會縮小，請在修法前先以暫存倉實測確認誤擋範圍（unverified[4] 已列）。
- T3.1 Gemini(A)｜unverified[3]｜本棒以唯讀 python3 實作完整套換模擬複驗：`AGENTS.md`（14,602 B）套入 `修憲草案.md` §1.1～§1.6 後精確為 16,508 B（淨增 +1,906 B；§1.3 確為 +12 B、§1.4 確為 +112 B、§1.6 四段合計確為 −1,019 B）。blocking 2.1 數據與結論完全準確，此項可註記已複驗（不影響結論，不擋）。
- T3.2 Gemini(A)｜unverified[4]｜本棒以唯讀 perl 記憶體內執行 `scripts/hooks/pre-commit` 同款 `find_links`＋`resolve_link` 複驗：`[^1]: 這是一段中文註腳`、`[^note]: See section 2 for details`、`[build]: 開始實作階段`、`[注意]: 不要刪除此行` 皆解析為不存在之相對路徑而進入 `@errs` 硬擋；`[^url]: https://...` 經 scheme 排除回空不擋、`[^a]: #heading` 僅進錨點警告（呼應 T2.2）。blocking 1.1 硬擋路徑無誤，暫存倉實 commit 重現留待修法時補回歸測項即可（不擋）。

### issue 紀錄

- T1.1 Gemini(A) [blocking]｜rationale[1]、rationale[10] suggest (11)、conclusion 項目 2 suggest 計數｜事實錯誤：v1 採信 claude 稿稱「12-12 日誌 83 PASS/1 SKIP＝84（基線 50＋34），草案 §7 與 brief 寫 hooks 85，差 1」並將其列為項目 2 suggest (11)。實查 tests/run_hook_tests.sh:136-148，for shell in sh bash dash ksh 每個 shell 跑 pre-commit 與 commit-msg 共 2 項；12-12 Linux 容器無 ksh，1 行 SKIP 實係略過 2 項（基線 51−2＝49 PASS/1 SKIP，加 34 項 D52＝83 PASS/1 SKIP），macOS 四 shell 全備則為基線 51＋34＝85 PASS，COMPONENT_MAP.md:13 亦明記「85 項含 ksh 語法 2 項」。兩份紀錄完全一致、並無出入，於正式 §2.1 審閱報告留下錯誤事實與無效待辦會誤導後續修改。
- T1.2 Gemini(A) [suggest]｜rationale[3]、rationale[10]、rationale[11]｜brief 驗收要求各 blocking 與 suggest 附檔案:行或條文錨點；v1 合併壓縮時略去 GEMINI 原稿已給之部分行號（如 blocking 1.2 之 src/AI_AGENT_Playbook_Online.md:7、206、374-1053，項目 1 suggest (2)～(6)、(8) 與項目 2 suggest (1)、(3)、(6)、(7)），建議補回以利後續實作定位。
- T1.3 Gemini(A) [suggest]｜rationale[5]、unverified[1]、unverified[3]｜本棒實測全部 9 段 UTF-8 位元組（不含尾換行）：§1.1 1,168→2,998（+1,830）、§1.2 含分段空行 +871、§1.3 160→172（+12）、§1.4 39→151（+112）、§1.5 136→236（+100）、§1.6 四段合計 −1,019，淨增 +1,906 B、升版後 16,508 B，與 v1 總計吻合但可修正段內 ±1 B 細數（如 §1.2 +870、§1.5 +101）並移除 unverified[3]；另 unverified[1] 可補明「僅裝 perl-base 缺 Encode/Time::Local 之精簡 Linux 降級行為未實測」。
- T2.1 Claude(C) [suggest]｜rationale[3] blocking 1.2｜本棒讀碼確認 workflow_upgrade.py:155-175 只在 hook 不存在時寫入，或在 pre-commit 屬 pre-v19 特徵時才升級，commit-msg 已存在就永遠不升級，這部分事實成立。不過 1.2 能否列為 blocking，取決於『自陳待辦是否可放行』這個政策判斷；建議 conclusion 或 risks 補一句：若 user 依 §2.1 裁示『模板 6 暫留 v21、併 v22 處理』，1.2 可降為已知待辦，方便 user 裁決。本條不改分級。
- T2.2 Claude(C) [suggest]｜rationale[2] blocking 1.1｜本棒讀碼確認 pre-commit:214 的 /\A {0,3}\[[^\]]+\]:\s*(<[^>]*>|\S+)/ 會匹配 [^1]: 註腳；line 316-320 經 resolve_link 後若 path_exists 不成立就 push @errs，line 341 的 R3 全倉搜尋也用同一支 regex，與稿相符。建議修法另註明：resolve_link 若已把含 ':' 或 '#' 開頭的目標判為外部或錨點，實際誤擋範圍會縮小，請在修法前先以暫存倉實測確認誤擋範圍（unverified[4] 已列）。
- T3.1 Gemini(A) [suggest]｜unverified[3]｜本棒以唯讀 python3 實作完整套換模擬複驗：`AGENTS.md`（14,602 B）套入 `修憲草案.md` §1.1～§1.6 後精確為 16,508 B（淨增 +1,906 B；§1.3 確為 +12 B、§1.4 確為 +112 B、§1.6 四段合計確為 −1,019 B）。blocking 2.1 數據與結論完全準確，此項可註記已複驗（不影響結論，不擋）。
- T3.2 Gemini(A) [suggest]｜unverified[4]｜本棒以唯讀 perl 記憶體內執行 `scripts/hooks/pre-commit` 同款 `find_links`＋`resolve_link` 複驗：`[^1]: 這是一段中文註腳`、`[^note]: See section 2 for details`、`[build]: 開始實作階段`、`[注意]: 不要刪除此行` 皆解析為不存在之相對路徑而進入 `@errs` 硬擋；`[^url]: https://...` 經 scheme 排除回空不擋、`[^a]: #heading` 僅進錨點警告（呼應 T2.2）。blocking 1.1 硬擋路徑無誤，暫存倉實 commit 重現留待修法時補回歸測項即可（不擋）。

## 2026-12-17 封存：12-12 20:31 D52 實作交接原文

#### 2026-12-12 20:31 [build] Claude Code (Opus 5.5)

- 完成了什麼: user 20:21 語音宣告「開始 build」切 build；D52 步驟①：hooks 加 5 檢（含 R1～R4），模板 6 同步＋`sync_skills.sh`；`run_hook_tests.sh` 補 §14～19 共 34 項；2A 本檔〈B〉〈C〉D52 與 `COMPONENT_MAP.md` §2 補 LOCKED；F 區 2 筆移 `ARCHIVE.md`。為何：見 `COMPONENT_MAP.md` D52。
- 驗證方式: `run_hook_tests.sh` 83 PASS／1 SKIP(ksh)；`run_tests.py` 4/5（council 舊失敗，改動前即同）；sh/bash/dash `-n`；`wc -c`。
- 下一個 agent 該做什麼: 本次改動需要審閱：等待 new session（或 /clear 清空 context，建議換模型）審閱 `75d4bdd..HEAD`：①五檢誤報②perl 於 Win Git Bash／macOS 實跑③模板 6 改動是否升 v22（屬修憲，未做）④`workflow_upgrade.py` 不會升級新 hook，步驟④須另補。
- 地雷警告: clone 後 `core.hooksPath` 空，已設＋`chmod +x`；`COMPONENT_MAP.md` 16,311 B 近門檻須先分流；未併 main。

## 2026-12-17 封存：12-17 09:29／09:48 修憲草案交接原文

#### 2026-12-17 09:48 [build] Claude Code (Opus 5.5)

- 完成了什麼: 依 user「跑簡易測試→都寫進草案」：`run_tests.py` 5/5 PASS；`修憲草案.md` 補 D52 對齊（L1 包 LOCKED 由檢2 保護、指路用 md 連結由檢3 擋死鏈、模板 6 五檢併 v22、D52 ④與 v22 同輪同步）、試行起點 `docs/env-pitfalls.md`、Duet 批次＋跟進、§7 驗證紀錄；`修憲提案.md` `CR-AGENT-001` 補架構（本機 CLI→Remote Control→Duet 驅動；app/web 入口；權限沿用本機）；12-17 09:21 日誌移 `ARCHIVE.md`。
- 驗證方式: `run_tests.py` 5/5 PASS（hooks 85）；`workflow_check.py .`；草案條文未驗證。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 952af99..HEAD -- 修憲草案.md 修憲提案.md`（D52 對齊是否與已定案 D52 一致、v22 併模板 6 範圍）；併〈阻塞點〉同 `[會審]`。
- 地雷警告: 無。

#### 2026-12-17 09:29 [plan] Claude Code (Opus 5.5)

- 完成了什麼: 依 user「寫草案」建 `修憲草案.md`（Online v22/LOCAL v15）：模板 1 逐字異動（層級表、L2 指路、例外白名單、Crafts 節、§1 plan 微調）、模板 2 移 B3/B4 至 L1、分支 C 非純同步、LOCAL 待補、開工清單；`修憲提案.md` 狀態改指草案；同 session 依 user 裁 T2＝2A（各倉自列子檔指路表）、T3＝`agent-crafts`、T4＝本倉、T1＝1A、T5＝5B 更新草案＋例外格式＋電報體極限壓縮，無待裁。
- 驗證方式: `workflow_check.py .`；`git diff --check`；草案未驗證（未改 `src/`、未跑 test）。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 7c3b085..HEAD -- 修憲草案.md 修憲提案.md`，核 ①層級表與現行 §0/§2.1/§4 無矛盾 ②例外白名單不放寬紅線 ③分支 C 搬遷可機械化範圍 ④+2.2 KB 常駐成本是否可接受；⑤常設免審與縮減未放寬紅線。等待 new session（或 /clear 清空 context，建議換模型）審閱；可與〈阻塞點〉D52 併同 `[會審]`。
- 地雷警告: 階段 `plan`；未 push；定案前禁動 `src/`/`AGENTS.md`。

## 2026-12-17 封存：12-17 10:54～10:59 會審與 D52 修正交接原文

#### 2026-12-17 10:59 [build] Claude Code (Opus 5.5)

- 完成了什麼: user 裁 1A 修 D52 兩 blocking：①檢3 參考連結定義排除 `[^註腳]:`、行尾僅容 title、目標須含 `/ . #` 或 `<>`（`[標籤]: 說明` 不再誤擋）②兩 hook 加 `# hook-rev: 1`（模板 6 修訂號，獨立 Playbook-Version），`workflow_upgrade.py` 改依標準簽名＋rev 落後覆寫雙 hook（取代僅升 pre-v19 pre-commit）；模板 6 加修訂號說明；`sync_skills.sh`。未升 v22（屬修憲）。
- 驗證方式: `run_tests.py` 5/5 PASS（skills 57、hooks 87：新增註腳／標籤放行、參考定義死連結仍擋、無 rev 標準雙 hook 自動升級）；perl `-c` 抽出段 OK；`sync --check` 13/13。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff eb5397b..HEAD`（regex 漏抓／誤擋、hook-rev 升級是否誤覆自訂 hook）。等待 new session（或 /clear 清空 context，建議換模型）審閱；②user 裁 2A：D52 不綁 v22，複審過即④同步 9 倉；修憲草案 5 blocking 待 user 切 `[plan]` 修。
- 地雷警告: 往後改 hook 必 `hook-rev` +1，否則既有倉不升級。

#### 2026-12-17 10:54 [build] Claude Code (Opus 5.5)

- 完成了什麼: user `[MC aax cam. aah cam . cam]` 會審〈阻塞點〉3 項（抽 A=gemini-4-neon-xhigh C=opus/medium｜審 A=gemini-4-neon-high C=opus/medium｜合 C=opus/medium；converged，2 輪 7 呼叫，A 首抽 10 min timeout 重試成功）。結論照抄：①D52 實作 Fail（2 blocking、12 suggest）②修憲草案 Fail（5 blocking、10 suggest）③`COMPONENT_MAP.md` 分流 `會審通過`（0 blocking，suggest：v22 推行時反引號路徑改 md 相對連結）。§0 防膨脹：F 區 09:44/09:45 兩筆移 `ARCHIVE.md`＋索引。基準未覆寫（①②待裁）。
- 驗證方式: 會審 `final.md`（原文封存 `ARCHIVE.md`；模型讀碼＋唯讀 perl/python 複驗註腳誤擋與 16,508 B 實算）；未實跑 `run_tests.py`。
- 下一個 agent 該做什麼: 等 user 裁示①②之 blocking 修法（含 1.2 是否「模板 6 暫留 v21、併 v22」降為已知待辦）；裁後依階段修正，再 new session／會審複審。禁自修。
- 地雷警告: 階段 build，②修法屬草案條文須 user 切 `[plan]`。

## 2026-12-17 會審報告：review-draft-r2-1217

> `final.md` 原文照抄（修 r3 時讀此節取 blocking／suggest）。

- 代號：`[MC aax cam . aam cam . cam]`
- 盲抽：A=`gemini-4-neon-xhigh` C=`opus`/`medium`
- 審：A=`gemini-4-neon-medium` C=`opus`/`medium`
- 合：C=`opus`/`medium`
- 狀態：converged；輪數 2；呼叫 7 次

### 結論

判 Fail（2 項 blocking、9 項 suggest；規則是 0 blocking 才能通過）。前版 5 blocking 的處理：B2.1、B2.2、B2.4 兩方都認為已解決。B2.5 的語意標題比對加 HOLD:L1_MIGRATE、v22 與 D52 脫鉤也都已處理。升版後 AGENTS.md 實算 16,043 B，換成 CRLF 是 16,155 B，低於 16,384 B；餘量偏緊，但可以接受。新增條文與現行 §0～§5、D52 LOCKED 在字面上沒有衝突。仍待修的兩項：
【blocking 1｜B2.5 延伸】Branch C（v21→v22）遷移會撞上已部署的 D52 commit-msg 檢2，形成死鎖。已含 LOCKED 標記的倉（本倉也是）在 [build]/[maintain] 下重組〈專案根本法〉時，必然刪改鎖定行而被硬擋。但 Playbook C-Step 4、workflow_upgrade.py、§1 都禁止自行切階段，§4 也禁 --no-verify。草案 §3 與 §6-3 須寫明：遷移既有 LOCKED 區必須在 [plan] 進行；workflow_upgrade.py 要預檢並回 HOLD。§1.5 的 Plan 條文也要同步擴充：現行只授權寫 LLM_MEMORY，以及在 user 定案時把內容移入 L1，必須再授權 Branch C 的 L1 遷移與重包 LOCKED、把完成目標封存到 ARCHIVE、淘汰 L1 條目，否則切到 [plan] 也無權執行。§6-6 也要註明本倉試行的 L1 遷移在 [plan] 完成。
【blocking 2｜B2.3 只解一部分】Supremacy (3) 的永不免審清單漏列 plans/proposals（現行 §2.1 明列必審），也漏列承載憲法或指令的 md，例如 src/ 的 Playbook 模板、skills/**/SKILL.md、crafts/。某倉若設 **/*.md 這類寬 glob 並經 user 核可，這些檔就可能常設免審，再經同步擴散到各倉。清單須補上這幾類，§6-3 的機檢清單同步補。兩項修補都只動草案的 §0 Supremacy、§1.5、§3、§6 字句；兩項都會增加 AGENTS.md 位元組，須守 341 B 的餘量。

### 理由

- [取捨總則] 兩稿結論都是 Fail，各提 1 項 blocking，但不是同一項，兩者也不互斥。合併者已唯讀實查，兩項都成立，所以並列，合計 2 項 blocking。claude 稿判 B2.3 只解一部分，gemini 稿判 B2.3 已解；gemini 自己的 suggest 2(b) 也承認 **/*.md 這類 glob 可以繞過，兩稿實際上有交集，因此採較嚴的判定（理由見 blocking 2）。gemini 判 B2.5『部分已解』，claude 判『已解』；死鎖已實查成立，因此採 gemini 的判定。
- [diff 範圍與合規] 9970522..HEAD 的 diff 與附件 r2.diff 一致。這段範圍沒有動 src/ 或 AGENTS.md，符合 [plan] 與 §4。LLM_MEMORY.md 有 12-17 11:27 的紀錄、實算驗證與待審標記。
- [B2.1 已解] sim_v22.py 實跑結果：原檔 14,602 B，升版後 16,043 B（+1,441 B），餘 341 B；換成 Windows CRLF 是 16,155 B，餘 229 B。門檻是 _workflow_lib.py:28 的 AGENTS_MAX_BYTES=16384。模擬腳本的 9 段錨點都對得上現行 AGENTS.md。草案 §5 已自陳『日後增條須先縮』，因此可以接受。
- [B2.2 已解] 修憲草案.md:42 只把〈專案根本法〉包進 LOCKED，措辭『hook blocks edits, warns on additions』與 commit-msg 檢2（刪改擋、純新增警告、R1 純勾選放行）一致。L43 規定 [build] 只勾選、下次 [plan] 再移到 ARCHIVE；非 [plan] 遇 L1 超門檻改記〈阻塞點〉並提議切 [plan]，不再與檢2 正面衝突。
- [B2.4 已解] 修憲草案.md:84 保留了四欄索引格式（日期｜#標籤｜錨點｜摘要）、no hardcoded line numbers、prepend 1 line per move from any source，以及 NEVER load full file，不再託付給不存在的機檢（_workflow_lib.py 只檢標題）。
- [B2.5 已解的部分] §3（L113）改成依語意標題比對，含『中期目標／長期目標』字樣；比對不到或多重符合時回 HOLD:L1_MIGRATE，與 workflow_upgrade.py 既有的 HOLD 機制（exit 3）一致。L17、L18 寫明模板 6 以 hook-rev 獨立升級、與 v22 脫鉤，workflow_upgrade.py 確實已有 hook_rev 比對；D52 也已同步 9 倉。
- [blocking 1 實查] commit-msg:81-89 把 LOCKED:START/END 標記行本身也算進鎖定區；:140-153 在非 [plan] 時，刪改鎖定行會 exit 1，只有純勾選例外。本倉 LLM_MEMORY.md:16-23（已定案架構）與 COMPONENT_MAP.md:46-64 都已包 LOCKED。v21→v22 步驟①要把目標從 LLM_MEMORY 搬到 L1，步驟②要重包 LOCKED，兩步都必然刪改鎖定行。src/AI_AGENT_Playbook_Online.md:195（C-Step 4）規定沿用原階段、禁止升級器自行切階段，workflow_upgrade.py:695 也是用原 stage 組 commit 訊息；§1 禁自切階段，§4 禁 --no-verify。結論：非 [plan] 的倉無法 commit，只會留下半遷移的髒樹。草案 §3、§6-3 沒有規定先切 [plan] 或做預檢 HOLD，§6 卻把本倉試行排在『定案後 [build]』。只規定切 [plan] 也不夠：草案 §1.5（L69）的 Plan 條文只授權『在 LLM_MEMORY.md 寫計畫（ONLY）』，以及『on user〈已定案〉時把定案內容移入 L1』。重包 LOCKED、把 COMPONENT_MAP 各條歸到 L1/L2、封存完成目標到 ARCHIVE、淘汰 L1 條目，在 [plan] 都沒有授權，所以 Plan 條文必須一併擴充。
- [blocking 2 實查] 修憲草案.md:41 的清單沒有 plans/proposals、src/ 模板、skills/、crafts/；§6-3 的機檢清單也沒有。草案 §2.1（L96）的 including 清單雖然仍列 plans/proposals，Supremacy 也有 NEVER relax other §2.1 clauses，但 L96 同句把 standing-exempt paths 列為免審範圍，與 including 清單的優先順序有歧義，而機檢無法執行這條兜底句。這正是前版 B2.3 要擋的情境，所以列為 blocking；這條判定有爭議，見 risks。
- [核對 2：新增條文沒有新矛盾] 各項逐一確認：Crafts 縮成 1 條（L52），保留全部紅線。例外 (1)(2) 加了 2x 上限。§2.1 改成 excluding pure Branch C constitution sync (§4)，不再擴及 §4 (2) 的 bot 資料檔。Plan 移轉範圍涵蓋 goals/architecture/decisions/exceptions（遷移授權的缺口見 blocking 1）。Env 保留 NEVER force invalid path。Sync 補回待審下壓、保留交接基準、stage 衝突時停手問 user。被移出的 Sync 細節確實由 skills/agent-git-sync/SKILL.md:57-65 承載。模擬的 v22 全文沒有斷掉的 § 參照。
- [核對 3：與現行 §0～§5 相容] §4 豁免條文、No Self-Review、Council、Dual-Track、§3、§5 都沒動。〈本專案例外條款〉須附日期加 user 原話，agent 不得自行宣告。新增或修改例外條款要改 COMPONENT_MAP.md，本身就觸發 §2.1 審閱，有自我保護。修憲提案.md 的 CR-AGENT-001 已併回 7 欄。
- [suggest 1] §1.2 錨點過期：修憲草案.md:47 寫『### Three-File Division 後新增』，但 §1.1 已把該節改名為 Layered Memory，應改成『### Layered Memory 後』。
- [suggest 2] 目標範圍措辭：L43 的完成目標處理掛在 LLM_MEMORY 條下，容易被誤解成只管短期目標；實際上也涵蓋 L1 的中／長期目標與 [maintain]，建議寫成『goals: short-term ONLY』之類，與 L1 分開描述。（Plan 條文的封存與淘汰授權已併入 blocking 1。）
- [suggest 3] 交叉指引：現行 Stage-independent 規定任何階段都要立即處理超門檻，新條文的 L1 例外與它是例外關係，建議加『(L1 except: §Layered Memory)』指引。另外『L1 over threshold』實際上是指 COMPONENT_MAP.md 超過 16 KB（L1 沒有獨立門檻），應寫明；有效的 L1 要完整保留，過期的才移走。這些修改都須守 341 B（CRLF 229 B）的餘量。
- [suggest 4] 例外連動腳本：§6-3 沒寫 workflow_check／workflow_upgrade／handover 要讀〈本專案例外條款〉的 2x 放寬，_workflow_lib.py:24-29 寫死的門檻會對合法例外誤報 WARN／FAIL 或 HOLD:BLOAT。§6-3 有兩處重複描述 workflow_check，應整併。glob 檢查應抽樣比對禁止免審的路徑，以防 **/* 這類寬 glob 繞過。§3（L112）的例外格式只給了 Supremacy (3) 的範例，應補 (1)(2) 的數值格式；Supremacy (3) 也可補上非 docs/ 的 L2 子檔。
- [suggest 5] 骨架與升級細節：改模板 2 時，一併修 B1 標題副標（Playbook:327 寫『已定案後鎖定』，與草稿區定位不符）。§3 骨架應明寫兩行獨立的 LOCKED 標記，指路表改用 md 相對連結，以對齊 pre-commit 檢3。workflow_upgrade.py 遇 v21→v22 須停用 D45 v19_exempt 快速路徑（:337-350），納入已定案架構的遷移提示，並在寫入後檢查 COMPONENT_MAP 大小；本倉現已 15,967 B，距 16 KB 只剩 417 B。
- [suggest 6] check_hooks 指涉：§1.6（L78）的 audit: check_hooks.sh 沒標明屬於 agent-workflow skill，下游倉並沒有這支 script。§5（L122）殘留的說法宜改成 check_hooks.sh。
- [suggest 7] 範圍與承載：§0『無待裁項』宜限定在 Online 條文。LOCAL v15 逐字稿仍待另擬另審；現行 v14 模板 1 為 11,194 B，空間充足；LOCAL 的 Supremacy (3) 宜用 _handover/ 取代 hooks。§6-2 建 agent-crafts SKILL.md 時，須承載 7 欄格式、指路、轉 script/test 與退役流程。
- [suggest 8] 修憲提案.md 有兩處過期：L27 仍寫 L2『情境觸發讀』，與草案 L35『主檔每輪必讀』不符；L43 仍寫『同步 9 倉＋hook』，與 r2 脫鉤 D52、本案不改 hook 不符。
- [suggest 9] 位元組防線：餘量只剩 341 B，建議 §6 補一條 test，斷言升版後 AGENTS.md <16,384 B（LF 與 CRLF 都要測）。

### 風險

- 高｜blocking 1：若照現稿進入 [build]，執行本倉試行或交 Duet 批次升級時，[build]/[maintain] 中且有 LOCKED 的倉會被檢2 硬擋，留下半遷移的髒樹，也會形成違反 §1／§4 的壓力。即使切到 [plan]，若 Plan 條文沒有擴充，遷移仍然越權。
- 高｜blocking 2：若照現稿升版，某倉用寬 glob 經 user 核可後，修憲提案或憲法來源模板可能不經 §2.1 審閱就 commit，再經同步擴散到 9 倉。gemini 稿判 B2.3 已解，理由是 L96 仍列 plans/proposals，加上 NEVER relax §2.1；裁決時可權衡這條兜底句是否足夠，但機檢無法執行它。
- 中：升版後只剩 341 B（CRLF 229 B）餘量，兩項 blocking 的修補都會增加位元組，之後任何微調都可能超過 16,384 B，全倉 workflow_check 會 WARN、--strict 會 FAIL。
- 中：例外 (1)(2) 的 2x 放寬若沒有和腳本連動，會持續誤報 FAIL／HOLD:BLOAT，可能讓人習慣性忽略 WARN。
- 中：本倉 COMPONENT_MAP.md 現為 15,967 B，v21→v22 插入骨架並搬入目標後會立即超過 16 KB，須同步把 §3 第 4/6/8 條移到 crafts/，或分流到 L2 子檔。
- 中：L1 包進 LOCKED 後，build 新增決策時的『純新增警告』可能大量出現；D52 試行期已有誤報紀錄（LLM_MEMORY.md:76）。
- 低～中：分層與縮減同一版推出（5B），試行出問題時難歸因；沒有 agent-git-sync／agent-crafts skill 的工具看不到被移出的細節，只剩憲法上的紅線句。

### 未驗證

- 沒有檢查其餘 8 倉的目標節標題樣式、目前階段，以及是否已標 LOCKED；語意比對能否全部命中、死鎖會影響幾倉，都未知。
- 因唯讀限制，沒有跑 run_tests.py、run_hook_tests.sh、workflow_check.py、workflow_upgrade.py --dry-run；§7 的 5/5 PASS 與 38 個工作流 UP_TO_DATE 都依日誌採信。
- LOCAL v15 逐字稿還沒寫，升版後大小未實算；只實算了現行 v14 模板 1，為 11,194 B。
- skills/agent-crafts、crafts/ 尚未實作，承載完整度無法驗證。
- 沒有確認 src/、skills/、crafts/ 以外是否還有其他承載規範的 md 應列入永不免審清單。
- 沒有實機驗證檢2 對 L1『純新增』與『搬移封存』的實際判定；blocking 1 是由 commit-msg 程式碼推論，未實跑 commit。
- CR-AGENT-001（Duet 驅動本機 CLI）的跨倉權限與 hook 互動沒有實測。

### 出處(v1 合併)

- [both] 結論 Fail、0 blocking 才能通過
- [both] B2.1 已解：16,043 B，餘 341 B，可接受
- [gemini] Windows CRLF 16,155 B，餘 229 B
- [claude] sim_v22 的 9 段錨點對得上現行 AGENTS.md
- [both] B2.2 已解：只有〈專案根本法〉包 LOCKED，措辭與檢2 一致
- [both] B2.4 已解：保留索引格式句
- [both] B2.5：語意比對加 HOLD、v22 與 D52 脫鉤（hook-rev）
- [gemini] diff 與 r2.diff 一致、未動 src/AGENTS.md
- [gemini] blocking 1：v21→v22 LOCKED 遷移撞上檢2、C-Step 4、§1／§4 形成死鎖，須補 [plan] 前置條件加預檢 HOLD
- [claude] blocking 2：Supremacy (3) 漏列 plans/proposals、src 模板、skills、crafts
- [both] 新增條文（Crafts、2x、§2.1 excluding、Plan 移轉、Env、Sync 待審下壓）無新矛盾；Sync 細節由 agent-git-sync SKILL 承載
- [claude] 與現行 §0～§5 相容；例外條款改 COMPONENT_MAP 本身觸發審閱
- [claude] suggest：§1.2 錨點寫 Three-File，已過期
- [both] suggest：Plan 條文須授權封存 done goals；L43 用語易誤讀
- [both] suggest：Stage-independent 交叉指引、L1 超門檻定義
- [both] suggest：2x 例外須和腳本連動
- [gemini] suggest：§6-3 整併、glob 抽樣防繞過、補 (1)(2) 格式、非 docs/ 的 L2 子檔
- [gemini] suggest：B1 副標、LOCKED 兩行、md 連結、停用 v19_exempt、檢查 COMPONENT_MAP 大小
- [gemini] suggest：check_hooks.sh 歸屬不明、§5 殘留說法
- [both] suggest：§0 限定 Online、LOCAL v15 另審、agent-crafts 承載
- [gemini] suggest：修憲提案.md L27／L43 過期
- [claude] suggest：補 AGENTS.md <16,384 B 的 test
- [both] risk：341 B 餘量偏緊
- [gemini] risk：本倉 COMPONENT_MAP 15,967 B 遷移後會超量
- [claude] risk：LOCKED 純新增警告噪音
- [both] risk：分層與縮減同版（5B），難歸因
- [both] unverified：其餘 8 倉、測試未跑、LOCAL v15、crafts 未實作
- [gemini] unverified：CR-AGENT-001 未實測
- [claude] unverified：其他規範 md、檢2 實機判定

### 未解 blocking（交 user 裁決）

（無）

### 建議（suggest，未套用）

（無）

### issue 紀錄

- T2.1 Claude(C) [blocking]｜conclusion【blocking 1】／rationale[blocking 1 實查]｜blocking 1 的修補方向是「遷移既有 LOCKED 區必須在 [plan] 進行」，但不完整。草案 §1.5（修憲草案.md:69）的 Plan 條文只授權兩件事：在 LLM_MEMORY.md 寫計畫（ONLY），以及「on user〈已定案〉」時把定案內容移入 L1。v21→v22 遷移還包含重包 LOCKED、重組或拆分 COMPONENT_MAP 各條到 L1/L2、把完成目標封存到 ARCHIVE，這幾項在 [plan] 都沒有授權；[build]/[maintain] 又會被檢2 硬擋。只規定切 [plan]，遷移仍然沒有任何階段能合法執行，死鎖只是換了位置。所以修補必須同時擴充 §1.5 Plan 條文，授權 Branch C 的 L1 遷移、重包 LOCKED，以及封存完成目標和淘汰 L1 條目。這是把原 suggest 2 的前半升為 blocking 1 修補的必要部分，沒有改回前棒的任何修改。

## 2026-12-18 封存：12-17 11:06～11:54 D52 同步與修憲草案 r2→r3 交接原文

### 2026-12-17 11:54 [plan] Claude Code (Opus 5.5)

- 完成了什麼: 依 user「這要是一個職人記憶」於 `修憲提案.md` 加職人候選 `CR-AGENT-002`（遠端代理不認本機 skill 啟動詞→Remote Control 頁原文直送／代理加前綴）、`CR-AGENT-003`（結果推手機，待驗）；Claude 本機記憶改指此 SSOT（Gemini 亦適用）。修正 11:49 日誌時間。
- 驗證方式: `git diff --check`；002 依 user 實測 Duet 不認 `[MC]`；003 手機實收未確認。
- 下一個 agent 該做什麼: 無（`修憲提案.md` 免審）；r3 會審進行中，結果待寫回。
- 地雷警告: 無。

### 2026-12-17 11:49 [plan] Claude Code (Opus 5.5)

- 完成了什麼: user 裁 1A：`修憲草案.md` r3 修 r2 會審 2 blocking：①§1.5 Plan 授權 L1 重組（遷移、重包 LOCKED、封存／淘汰）僅限 `[plan]`；§3 遷移須於 plan＋`workflow_upgrade.py` 預檢 `HOLD:NEED_PLAN`；§6-6 本倉試行於 plan ②Supremacy (3) 補 plans/proposals／`src/`／`skills/`／`crafts/`，§6-3 機檢補列＋寬 glob（`**/*.md`）偵測；壓 L2 段抵銷。
- 驗證方式: 模擬套用 16,153 B（CRLF 16,265）<16,384；`git diff --check`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 75b923b..HEAD -- 修憲草案.md`（2 blocking 是否真解、餘 231 B）。依 user 1A 同 session 送 `[會審]`。
- 地雷警告: 無。

### 2026-12-17 11:47 [plan] Claude Code (Opus 5.5)

- 完成了什麼: user `[MC aax cam . aam cam . cam]` 會審草案 r2（抽 A=gemini-4-neon-xhigh C=opus/medium｜審 A=gemini-4-neon-medium C=opus/medium｜合 C=opus/medium；converged，2 輪 7 呼叫）。結論照抄：Fail，2 blocking、9 suggest；前版 B2.1／B2.2／B2.4／B2.5 已解，16,043 B（CRLF 16,155）<16,384 可接受。blocking 見〈阻塞點〉；`final.md` 原文封存 `ARCHIVE.md`。
- 驗證方式: 會審 `final.md`（模型唯讀＋`sim_v22.py` 複算）。
- 下一個 agent 該做什麼: 等 user 裁示 2 blocking 修法（plan 內修草案 r3）；禁自修。
- 地雷警告: 未 push（本筆）。

### 2026-12-17 11:27 [plan] Claude Code (Opus 5.5)

- 完成了什麼: user「切規劃寫草案」切 plan；`修憲草案.md` r2 修會審 5 blocking（壓常駐至 16,043 B、僅〈專案根本法〉LOCKED、永不免審清單、留 ARCHIVE 格式句、分支 C 語意比對＋刪綁 D52）＋suggest 7 項；`修憲提案.md` 清過期待裁。11:29 user「推」：9 倉全推（3 倉先 merge 遠端分歧）。
- 驗證方式: scratchpad 模擬套 §1 九段實算 16,043 B；推後 9 倉 `status -sb` 與 origin 同步。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 9970522..HEAD -- 修憲草案.md 修憲提案.md`（blocking 是否真解、餘 341 B、免審清單完整）。等待 new session（或 /clear 清空 context，建議換模型）或 `[會審]`。
- 地雷警告: 禁動 `src/`／`AGENTS.md`。D52 試行誤報（僅警告）：merge 帶入舊日誌觸發檢1、bot `health.json` 韓文標題觸發檢4 → build 評估。跨倉升級前須先 fetch。

### 2026-12-17 11:06 [build] Claude Code (Opus 5.5)

- 完成了什麼: user「我看過 直接部屬」→ D52 實作＋修正簽結、覆寫基準；D52 步驟④：`workflow_upgrade.py ~/github --apply` 同步雙 hook（hook-rev 1）至 6 倉（AndyLee18_WorkSpace、AndyToolBox、ko-cli、launcher、my-uav-backup、taiwan_web_cam），各倉改寫升級器自動日誌為實況並 commit；11:12 依 user「封存」將 Development_Learning_Notes／buswatch 已結案舊日誌移各自 `ARCHIVE.md`（含索引）後補同步，9 倉全完成。F 區 09:29/09:48 移 `ARCHIVE.md`。
- 驗證方式: 8 倉 hook 與本倉 `cmp` 一致、各倉 commit 經新 hook 通過、`status` 乾淨；`workflow_upgrade.py --dry-run` 38 工作流 `UP_TO_DATE`／0 HOLD；未 push。
- 下一個 agent 該做什麼: ⑤試行至 2026-12-31 統計誤報（各倉日誌／user 回報）。
- 地雷警告: 升級器對「AGENTS 未變、只升 hook」仍寫「v21→v21 整份覆蓋」日誌，須人工改寫。

## 2026-12-18 封存：12-17 11:58～12-18 13:20 修憲草案 r3 會審與審過交接原文

### 2026-12-18 13:20 [plan] Claude Code (Opus 5.5)

- 完成了什麼: /clear 後 new session 審 r3（`git diff 75b923b..HEAD -- 修憲草案.md`）→ **通過**：R3-1 §1.5／§3 `HOLD:NEED_PLAN`／§6-6 解 LOCKED 遷移死鎖；R3-2 Supremacy (3)＋§6-3 補清單＋寬 glob；與 D52 檢2 純勾選排除（R1）相容。suggest：①S1 需 user 裁 ②§0 Anti-Bloat `Stage-independent` 未加「L1 例外」，與新句「非 plan 時 L1 超門檻記阻塞」字面衝突，建議補 1 短語（餘 231 B 內）。覆寫基準。
- 驗證方式: diff 中 §1 異動行 byte 差 +110，16,043+110=16,153 與宣稱相符；`AGENTS.md` 現 LF（CRLF 數僅 Windows checkout 參考）。
- 下一個 agent 該做什麼: user 裁 S1（保留 `修憲提案.md` 免審須改 Supremacy (3) 或列例外；廢止則改 `修憲提案.md`〈使用規則〉）＋是否採 suggest②，再 plan 修 r4／定案。
- 地雷警告: 無。

### 2026-12-17 11:58 [plan] Claude Code (Opus 5.5)

- 完成了什麼: r3 `[會審]`（同組合）status=unresolved、degraded=claude（1 輪 6 呼叫）；單側結論 Pass 0 blocking、10 suggest（S1 高優先：`修憲提案.md` 常設免審與新清單衝突待 user 裁）。依 §2.1 degraded 不算會審通過。
- 驗證方式: 會審 `final.md`（已刪，摘要見〈阻塞點〉）。
- 下一個 agent 該做什麼: 本次改動需要審閱：new session（或 /clear）審 `75b923b..HEAD -- 修憲草案.md`，或 user 重跑 `[會審]`；並請 user 裁 S1。
- 地雷警告: 用量上限中斷；本批 commit 未 push。

## 2026-12-18 封存：12-18 13:31～13:50 修憲草案 r4 與 r4 會審 Fail 交接原文

### 2026-12-18 13:50 [plan] Claude Code (Opus 5.5)

- 完成了什麼: `[MC aah cam . cam aah . cam]` 會審草案全文＋r4 diff `a062e5d..HEAD`：status=converged、2 輪 6 呼叫，**結論 Fail 3 blocking**：B1 純構想提案籃界線不可機檢（§6-3 限單一明確檔名、glob／目錄 WARN；Supremacy (3) 括號移清單尾 0 B 或獨立分句 −1 B，禁長句超 CRLF 門檻）；B2 例外條款日期 `2025-11-25`→`2026-11-25`；B3 LOCAL v15 逐字稿缺，與 §0「無待裁項」、§6-1 改 LOCAL 矛盾（擇一：本次只定案 Online／拆兩次升版）。12 suggest 未套用（S1 `(L1/LOCKED: [plan] only)`、S6「九段」→「十段」、S10〈使用規則〉放免審籃有放寬風險等）。byte 16,237 B 雙方驗算吻合。
- 驗證方式: 會審 `final.md`（已刪）；未改草案。
- 下一個 agent 該做什麼: user 裁 B3（3A 只定案 Online／3B 拆兩次）後，plan 修 r5（B1/B2/B3＋選採 suggest），修完再送審。依 §2.1 Fail 禁自修，未覆寫基準。
- 地雷警告: CRLF 餘量僅 35 B。

### 2026-12-18 13:31 [plan] Claude Code (Opus 5.5)

- 完成了什麼: user 裁 S1＝1B「提案免審 因為變草案會審一次」→ `修憲草案.md` r4：Supremacy (3)／§2.1／§6-3 `proposals`→`drafts`，純構想提案籃可常設免審（user why：提案＝概念發想，審了阻礙創意；草案才審，審完才修憲，已記草案 §0 與 `修憲提案.md`）；§6-6 本倉〈本專案例外條款〉列 `修憲提案.md`。user 1A：§1.3 `Stage-independent` 補 `(L1: [plan] only)`。
- 驗證方式: §1 異動 byte 差 +64、+20 → 16,237 B（CRLF 16,349）<16,384；`git diff --check`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff a062e5d..HEAD -- 修憲草案.md`（drafts／proposal basket 界線是否可機檢、是否誤放行設計提案）。等待 new session（或 /clear）審閱。
- 地雷警告: 常駐餘量僅 147 B（CRLF 35 B），再增條須先縮。

## 2026-12-18 封存：12-18 13:55～14:10 修憲草案 r5 與 r4＋r5 會審 Fail 交接原文

### 2026-12-18 14:10 [plan] Claude Code (Opus 5.5)

- 完成了什麼: `[MC aah cam . cam aah . cam]` 會審 r4＋r5 `a062e5d..HEAD -- 修憲草案.md`：status=converged、2 輪 6 呼叫（抽/審 A=gemini-4-neon-high、C=opus/medium；合 C=opus/medium），**結論 Fail 2 blocking**：BL1 LOCAL §4.4 `cross-repo`、§4.5 `(same commit)` 照搬 Online 進無 Git 之 LOCAL → 拆獨立 block 改 `cross-project`（+3 B）／`(same handover)`（+2 B）；BL2 LOCAL §4.6 §2.1 首條拆 v14 括號致破折號不成對、Branch C 豁免語意反轉 → 補回括號或比照 Online `excluding…`。前次 B1～B3 確認修妥；Online byte 16,236（CRLF 16,348）、LOCAL 13,615（CRLF 13,719）兩方重現。8 suggest 未套用（S1 禁用檔名改不分大小寫詞界比對＋adr／計劃／規格／設計、S4「規則條文」定義、S5 §4.9 快照標籤、S6 模板 2 B1 標題等）。
- 驗證方式: 會審 `final.md`（已刪）；未改草案，未覆寫基準。
- 下一個 agent 該做什麼: user 裁 BL2 修法（A 補回括號／B 比照 Online excluding）及是否採 suggest 後，plan 修 r6 再送審；依 §2.1 Fail 禁自修。
- 地雷警告: Online CRLF 餘量僅 36 B；`.gitattributes` 未鎖 `AGENTS.md` LF。

### 2026-12-18 13:55 [plan] Claude Code (Opus 5.5)

- 完成了什麼: user 13:54 裁 3C（Online／LOCAL 同次升版）→ `修憲草案.md` r5：B1 Supremacy (3) 提案籃句移出 NEVER 清單成獨立分句（−1 B）＋§3／§6-3 提案籃限單一明確檔名、禁 glob／目錄／禁用位置與檔名樣式（WARN 機檢）；B2 日期→2026-11-25；B3 §4 補 LOCAL v15 逐字稿 4.1～4.9（LOCKED 無 hook 改審閱、Crafts user 手動收件、保留快照排除／Branch C 括號、C-Step 手動遷移須 plan）；S6 九段→十段。其餘 11 suggest 未採。
- 驗證方式: scratchpad `sim.py` 套 13 block 入 Online `AGENTS.md`／LOCAL 模板 1，每處 assert 唯一：Online 16,236 B（CRLF 16,348）、LOCAL 13,615 B（CRLF 13,719）；`git diff --check`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff a062e5d..HEAD -- 修憲草案.md`（r4＋r5 一併）：LOCAL 逐字稿是否漏 LOCAL 獨有條文、Supremacy LOCAL 版去 hooks 加 `_handover/` 是否妥、提案籃規則可否機檢。等待 new session（或 /clear）或 `[會審]` 審閱。
- 地雷警告: Online CRLF 餘量僅 36 B。

## 2026-12-18 封存：12-18 14:20 修憲草案 r6 交接原文

### 2026-12-18 14:20 [plan] Claude Code (Opus 5.5)

- 完成了什麼: user 14:15 裁「2A 3處理」→ `修憲草案.md` r6：BL1 LOCAL 4.4／4.5 拆獨立 block（`cross-project`／`(same handover)`）；BL2 LOCAL 4.6 §2.1 首條補回 v14 括號（`per §0 Supremacy (including …)`）；8 suggest 全採：S1 提案籃單一檔案路徑＋不分大小寫詞界禁用詞（加 adr／計劃／規格／設計）、S2 §6-3 例外辨識、S3 改記 §5 風險（不增常駐 byte）、S4 規則條文定義、S5 遷移快照填 `plan`＋勾選連動、S6 模板 2 B1 標題、S7 骨架註 LOCKED、S8 LOCAL 禁 `_handover/`＋byte 口徑。封存 13:31／13:50 日誌防 16 KB。
- 驗證方式: 每處替換 python assert 唯一命中；LOCAL 逐行 byte 差 +8 → 13,623 B（CRLF 13,727）；Online 未動 16,236 B；`git diff --check`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff a062e5d..HEAD -- 修憲草案.md`（r4～r6 一併；重點 LOCAL 4.4～4.6 句法、提案籃詞界規則可否機檢且不誤殺）。等待 new session（或 /clear）或 `[會審]` 審閱。
- 地雷警告: Online CRLF 餘量僅 36 B。

## 2026-12-18 封存：12-18 15:22 修憲草案 r6 審閱 Fail 交接原文

### 2026-12-18 15:22 [plan] Codex

- 完成了什麼: 新 session 審 r4～r6，LOCAL 前次 2 項已解；Fail 2 項。①§6-3 關鍵字辨識漏 §3 自帶範例、`ideas/**/*.md` 裁示「構想籃免審」；提案籃用明確類型套單一檔案規則。②Online 手動 C-Step 2 仍可分選憲法／遷移，版號先改會跳過重試；LOCAL 僅單向綁定。兩版同綁、遷移完成才更新版號。
- 驗證方式: `git diff --check`、依兩版原文唯一匹配套稿；CRLF 16,348／13,727 B；依 §6-3 模擬辨識、核對兩版 C-Step。
- 下一個 agent 該做什麼: user 裁示後改 r7 §3／§6-3、§4.9；驗 `修憲提案.md` 可過、`ideas/**/*.md` 提案籃告警、兩版遷移失敗或取消時版號不變，再交 new session 審。
- 地雷警告: 保留原基準。

## 2026-12-18 封存：12-18 15:33～15:41 修憲草案 r7／r8 交接原文

### 2026-12-18 15:41 [plan] Antigravity (Gemini 4 Neon High)

- 完成了什麼: user 15:36 裁「解綁單檔自足、省 token、`src/` 獨立現行檔直接指令覆蓋」＋1B → 修 `修憲草案.md` r8（新增 §4B 並同步 §0/§2/§3/§4.8/§4.9/§5/§6）：Playbook 瘦身純步驟、模板拆 `src/templates/{online,local}/*.tmpl`（防誤判錨點/IDE 並去警語行）、changelog 拆 `src/CHANGELOG_*.md`、hooks 唯留 `scripts/hooks/*`；升版直接複製覆蓋（v22/v15 守先遷移後覆蓋）；`sync_skills.sh` 改 `sync_one`＋SSOT 互驗、退役 `extract_template.py`。不動憲法本文。§0：14:20 移 `ARCHIVE.md`＋索引。
- 驗證方式: 核對 `pre-commit`/`_workflow_lib.py`/`install_local_skills.sh`/`sync_skills.sh`/tests；15 block 未變；`workflow_check.py .` 0 FAIL/0 WARN；`git diff --check`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff a062e5d..HEAD -- 修憲草案.md`（r4～r8；驗 r7 兩阻塞＋r8 §4B `.tmpl` 契約與同步/測試清單）。等待 new session（或 /clear，建議換模型）或 `[會審]` 審閱。
- 地雷警告: 保留原基準 `2808d93`；Online CRLF 餘 36 B；r7＋r8 未 push。

### 2026-12-18 15:33 [plan] Antigravity (Gemini 4 Neon High)

- 完成了什麼: `[全同步]` 快轉 `5e79d5c..a2558b1` 複核 r6 2 blocking，依 user「直接改草案」修 `修憲草案.md` r7：①§0/§3/§4.9/§5/§6-3/§6-6 提案籃改明確類型 `常設免審（提案籃）` 強制單一檔案路徑，一般 `常設免審` 留防呆 WARN；②§3（Online 手動＋`workflow_upgrade.py`）與 §4.9（LOCAL）將升版與遷移①～④綁成單一選項，先 `[plan]` 預檢並完成遷移才覆蓋 `AGENTS.md` 改版號（HOLD/失敗/取消不改）。不動憲法本文。§0：13:55/14:10 兩筆移 `ARCHIVE.md`＋索引。
- 驗證方式: 套稿 15 block 唯一命中（Online 16,236/CRLF 16,348 B；LOCAL 13,623/CRLF 13,727 B）；提案籃 10 案例全過；`workflow_check.py .` 0 FAIL/0 WARN；`git diff --check`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff a062e5d..HEAD -- 修憲草案.md`（r4～r7；驗提案籃類型與防呆、兩版原子升版與失敗不改版號）。等待 new session（或 /clear，建議換模型）或 `[會審]` 審閱。
- 地雷警告: 保留原基準 `2808d93`；Online CRLF 餘 36 B；未 push。

## 2026-12-18 封存：12-18 15:45 修憲草案 r9 交接原文

### 2026-12-18 15:45 [plan] Antigravity (Gemini 4 Neon High)

- 完成了什麼: 依 user 15:42～15:43 指示（重複調用功能／測試優先規劃跑程式指令、一次性不寫程式、一切省 token）修 `修憲草案.md` r9：Online §1.0 與 LOCAL §4.0 於 `## 0. Mandatory First Step` 頂端加高優先權 `Script-First (High Priority, Minimize Tokens)`；同步於本草案 §1.1/1.2/1.5/1.6 與 §4.1/4.2/4.5 等量精簡措辭（零刪紅線與門檻），反增 CRLF 餘量至 44 B。§0：15:22 Codex 審閱紀錄移 `ARCHIVE.md`＋索引。
- 驗證方式: 模擬套稿 16 block 逐處唯一命中＋實算：Online 16,227 B（CRLF 16,340，餘 44 B）、LOCAL 13,646 B（CRLF 13,750）；`workflow_check.py .` 0 FAIL/0 WARN；`git diff --check`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff a062e5d..HEAD -- 修憲草案.md`（r4～r9；驗 r9 `Script-First` 條文與精簡是否保紅線、r8 §4B `.tmpl` 契約、r7 兩阻塞）。等待 new session（或 /clear，建議換模型）或 `[會審]` 審閱。
- 地雷警告: 保留原基準 `2808d93`；r7～r9 皆未 push。

## 2026-12-18 封存：12-18 15:48 修憲草案 r4～r9 審閱原文

### 2026-12-18 15:48 [plan] Claude Code (Opus 5.5)

- 完成了什麼: new session 審 `a062e5d..875ae70 -- 修憲草案.md 修憲提案.md`（r4～r9）→ **Fail 1 blocking**：r9 `Script-First (High Priority…)` 未限 §1 階段權限、「LLM ONLY where code cannot decide」可讀成 test 過免 §2.1 審閱；須補範圍（如 `within §1; NEVER replaces §2.1 review`）並等量縮（CRLF 餘 44 B）。suggest：①§4B 舊 Playbook 大小誤（實測 Online 101,875 B／LOCAL 53,361 B，非 ~45／~20 KB）②`workflow_upgrade.py` 末步覆蓋者未定、重跑須冪等③r9 壓縮 Env self-check `else` 語意變寬、COMPONENT_MAP 句丟 `in this dir`。r7／r8／提案籃 why 通過。§0：15:33／15:41 兩筆移 `ARCHIVE.md`＋索引。
- 驗證方式: 讀 diff 全文；HEAD `AGENTS.md` 14,602 B（工作樹 CRLF 14,701）與草案基準一致；`pre-commit` L287 `base_name eq 'LLM_MEMORY.md'` 判檢1，`.tmpl` 免疫屬實；未重跑模擬套稿。
- 下一個 agent 該做什麼: 等 user 裁 blocking 修法（補範圍＋等量縮或其他）；修後 r10 仍須 new session／會審。
- 地雷警告: 審閱 Fail 未覆蓋基準，維持 `2808d93`。

## 2026-12-18 封存：12-18 15:52 修憲草案 r10 交接原文

### 2026-12-18 15:52 [plan] Claude Code (Opus 5.5)

- 完成了什麼: 依 user 15:50「依照你全建議修」修 `修憲草案.md` r10：B1 `Script-First` 補 `Within §1`＋`NEVER replaces §2.1 review`；S1 §4B／§5 舊 Playbook 大小更正；S2 `workflow_upgrade.py` 冪等重跑＋末步 `--finalize` 複驗 ①～④ 才覆蓋 `AGENTS.md`；S3 Env self-check 改 `if empty:` 分支補 `chmod +x scripts/hooks/*`、COMPONENT_MAP 句補 `in this dir`；等量縮 Layer Map／表格分隔線／L0 列／`LLM_MEMORY.md` 句抵銷。
- 驗證方式: r9 實算＋r10 異動字串 byte 差（非整檔重模擬）：Online 16,234 B（CRLF 16,347，餘 37 B）、LOCAL 13,635 B（CRLF 13,739）；每處替換 assert 命中數；`git diff --check`；`workflow_check.py .`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff a062e5d..HEAD -- 修憲草案.md`（r4～r10；重點驗 r10 `Script-First` 範圍措辭、`--finalize` 契約、等量縮是否保紅線；建議整檔重跑模擬套稿驗 byte）。等待 new session（或 /clear，建議換模型）或 `[會審]` 審閱。
- 地雷警告: 本 session 寫 r10，禁自審；基準維持 `2808d93`；未 push。

## 2026-12-18 封存：12-18 15:56 修憲草案 r10 審閱原文

### 2026-12-18 15:56 [plan] Codex

- 完成了什麼: 審 `a062e5d..c557291` 草案／提案，Fail 1 blocking：§3／§6-3 `--finalize` 查標題、層級、舊區消失，即使 ②未歸類、④未標候選仍可升版。前次 Script-First 阻塞已解。建議同步釐清無 ARCHIVE 倉與已搬後重跑，校正 LOCAL byte。
- 驗證方式: 整檔套稿 LF／CRLF：Online 16,234／16,347 B（餘 37 B），LOCAL 13,701／13,807 B（與草案數字異；仍低於門檻）；依草案列舉條件模擬 ②④ 未完成反例；`workflow_check.py .`、`git diff --check`。
- 下一個 agent 該做什麼: 等 user 裁示；草案須明訂 ②④ 逐項確認或不適用，補未完成不得升版的反例驗收，再送 new session 審閱。
- 地雷警告: Fail 保留原基準；草案未改。

## 2026-12-18 封存：12-18 16:00～16:03 修憲草案 r11 交接與審閱原文

#### 2026-12-18 16:03 [plan] Antigravity (Gemini 4 Neon High)

- 完成了什麼: new session 併審 `a062e5d..1b1a140`（`修憲草案.md` r4～r11＋`修憲提案.md`）→ **Pass（0 blocking）**：r11 補齊 ②④ 確認＋雜湊比對、`--finalize` 門檻、Git 管理目錄重跑與無封存檔分支，與 §4.9／§6-4 一致；r4～r10（提案籃、`.tmpl`、`Script-First`、兩版逐字稿）均合規。建議：`[build]` 給 `workflow_upgrade.py` 補確認寫入子指令自動算雜湊，免手編 `.git/`。解〈阻塞點〉並覆寫基準 `1b1a140`；15:52 移 `ARCHIVE.md`＋索引。
- 驗證方式: 讀 diff 與全文；重套兩版整檔唯一命中（Online 16,234／CRLF 16,347 B，LOCAL 13,701／CRLF 13,807 B）；`workflow_check.py --strict .` 0 FAIL/0 WARN；`git diff --check`。
- 下一個 agent 該做什麼: 等 user 定案並切 `[build]`，依 `修憲草案.md` §6 開工（本筆僅動記憶／封存，免審）。
- 地雷警告: 草案未定案，勿提前改 `src/`／`AGENTS.md`；r4～r11 未 push。

#### 2026-12-18 16:00 [plan] Codex

- 完成了什麼: user「依照你想法建議修」→ 修憲草案 r11：升版前查 ②④ 確認與檔案雜湊；用 Git 遷移紀錄辨識中斷重跑；無 ARCHIVE 不建空檔；LOCAL 用升級前快照複核。校正 LOCAL byte，§6 加驗收案例；15:48 日誌移 `ARCHIVE.md`＋索引。
- 驗證方式: 兩版整檔套稿與 r10 逐 byte 相同；CRLF Online 16,347 B／LOCAL 13,807 B；草案條件模擬 13/13；`workflow_check.py --strict .`、`git diff --check`；升版工具待 build 實測。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 162fa25..HEAD -- 修憲草案.md`，驗 §3 ②④ 門檻、重跑與 §4.9／§6-4 一致；併審〈阻塞點〉範圍。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: r11 草案未定案，勿升版。

## 2026-12-18 封存：12-18 16:12～16:14 修憲草案 r11 覆核原文

#### 2026-12-18 16:14 [plan] Codex

- 完成了什麼: 審上一手，Pass，0 阻塞；15:56 封存原文與索引一致。
- 驗證方式: 重套 r11 LF／CRLF：Online 16,234／16,347 B，LOCAL 13,701／13,807 B；strict check、diff check 通過。
- 下一個 agent 該做什麼: 等 user 定案切 build。
- 地雷警告: Online CRLF 餘 37 B；遷移實測待 build。

#### 2026-12-18 16:12 [plan] Claude Code (Opus 5.5)

- 完成了什麼: /clear 後覆核上一手（16:03 Gemini 審閱，僅動記憶／封存，免審）與上上一手（16:00 Codex r11 `162fa25..1b1a140`）→ 皆 Pass、0 blocking，與 16:03 結論一致。suggest：①`workflow_upgrade.py` 補「記錄 ②④ 確認」子指令自動寫遷移紀錄＋雜湊（同 16:03）；②r11 狀態行缺時間（nit）。覆寫基準 `b920c1b`；超 16 KB 移 15:56 日誌至 `ARCHIVE.md`＋索引。
- 驗證方式: 逐行讀 r11 diff＋grep 全文核 §3／§4.9／§6-3／§6-4 一致；`workflow_check.py --strict .` OK；`git diff --check` 乾淨。**未驗**：未重跑套稿 byte（採信 Online CRLF 16,347 B 餘 37 B）、未通讀全文、未重推 13 案模擬、未重看 r4～r10。
- 下一個 agent 該做什麼: user 若要補驗 → 寫 script 把 §1／§4 逐字套入現行 `AGENTS.md`／LOCAL 模板 1，重算 LF／CRLF byte；否則等 user 定案切 `[build]`。
- 地雷警告: Online 餘量僅 37 B，byte 數未經本 session 獨立複算；r4～r11 未 push。

## 2026-12-18 封存：12-18 16:17 修憲草案 r11 定案切 build 原文

#### 2026-12-18 16:17 [build] Claude Code (Opus 5.5)

- 完成了什麼: user「修憲開工 先修本倉 其他倉叫雲代理慢慢跑」→ 記 `修憲草案.md` r11 定案＋切 build；覆寫基準 `3cd9c48`；16:00／16:03 日誌移 `ARCHIVE.md`＋索引。
- 驗證方式: 上一手無待審；`core.hooksPath=scripts/hooks` 已設。
- 下一個 agent 該做什麼: 依草案 §6 步驟 0→4 實作（模板拆 `.tmpl`、Playbook 瘦身、sync／scan／upgrade／check script、test）。
- 地雷警告: 本倉 L1 遷移與 LOCKED 重包須 `[plan]`（草案 §6-6），build 完成後須 user 切 plan 才能遷移本倉記憶。

## 2026-12-18 封存：12-18 16:52～17:06 v22／v15 build 初版與 Codex 審閱 Fail 原文

#### 2026-12-18 17:06 [build] Codex

- 完成了什麼: 審 `3cd9c48..8e1899f`，Fail。① 整區計數，等值中長期只搬一處；錯節照過。② dry-run 寫確認；log 寫入失敗版號已升；無效紀錄 `[]` 崩潰，收尾未列遷移檔與②④證據。③ 提案籃禁區、空範圍、敏感 glob 漏 WARN。④ 雙版 C-Step 3 提前列覆蓋；LOCAL E2E 直接覆蓋，缺未確認守衛。
- 驗證方式: diff check、sync `--check`、E2E 9/9、遷移／稽核 15/15、會審 58/58；暫存重現錯節、乾跑寫入、log 寫入失敗升版、禁範圍漏警告。Hook 83 PASS／2 FAIL／1 SKIP，缺 perl 兩項為隔離 PATH 的 `sh` 啟動 rc=127；全套重跑中止。
- 下一個 agent 該做什麼: 待 user 裁示修正；按此清單補 regression，再交 new session 複審。
- 地雷警告: 保留 `3cd9c48` 基準；本倉及他倉暫停升版。

#### 2026-12-18 16:52 [build] Claude Code (Opus 5.5)

- 完成了什麼: 草案 §6 步驟 0～4：模板拆 `src/templates/*/*.tmpl`（套 v22／v15）、Playbook 瘦身＋`CHANGELOG_*`、`sync_skills.sh` 逐 byte＋孤兒＋根互驗、`_l1_migrate.py`＋upgrade `--confirm-*`／`--finalize`、check 層級／例外條款、scan 列 `#職人候選`、`crafts/`＋`agent-crafts`；刪 `extract_template.py`。
- 驗證方式: Online 16,234 B（＝草案）／LOCAL 13,700 B；sync `--check` rc=0；e2e 9/9；test_skills 72 OK（3 skip，含遷移 10＋稽核 5 新測項）；hooks 83/85（缺 perl 2 項 Win rc=127 找不到 sh，環境限制，hook 未改）。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 3cd9c48..HEAD`，查遷移冪等／HOLD 邊界、例外條款規則對 §3、Playbook 瘦身漏規則否。等待 new session（或 /clear，建議換模型）審閱；審過 user 切 `[plan]` 遷移本倉＋根 `AGENTS.md` 升 v22。
- 地雷警告: 根 `AGENTS.md` 仍 v21（sync 標 PENDING 屬預期）；`修憲草案.md` 待升版完成同次 `git rm`。

## 2026-12-18 封存：12-18 17:37～21:08 v22 修正與 macOS 審閱 Fail 原文

#### 2026-12-18 21:08 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: user「你直接修」→ 修 21:04 審閱 1 blocking＋2 順修：`scripts/sync_skills.sh:117` 與 `tests/run_e2e_playbook_tests.sh:212/228/311` 補 `${VAR}` 防 macOS Bash 3.2 全形標點誤解析；`skills/agent-workflow/SKILL.md:59` 補 `--apply`；`tests/test_skills.py` 補 `test_shell_scripts_brace_vars_before_non_ascii` 固化紅線。
- 驗證方式: macOS 跑 `python3 scripts/run_tests.py --only sync,skills,hooks,e2e` 全過（sync 31/31＋PENDING 正常印出、skills 84 OK、hooks 87 PASS、e2e 14 PASS）；`workflow_check.py` 0 FAIL／0 WARN（`Model_Council` 未動）。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 3cd9c48..HEAD`（含 v22/v15 build、17:37 修正與本次 macOS 修正＋regression）。等待 new session（或 `/clear` 清空 context，建議換模型）審閱；過後 user 切 `[plan]` 遷移本倉。
- 地雷警告: 保留 `3cd9c48` 基準；未 push；根 `AGENTS.md` 仍 v21，他倉暫停升版。

#### 2026-12-18 21:04 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 審 `3cd9c48..a39ced1`，Fail（1 blocking＋2 順修）。17:06 四組皆已修妥，但 macOS 實跑揪出 `scripts/sync_skills.sh:117` `v$_tpl_ver（` 違 Bash 3.2 `${VAR}` 接全形標點紅線（`set -u` 爆 unbound variable，sync 與 `test_sync_zero_drift` 雙 FAIL）。順修：`run_e2e_playbook_tests.sh:212/228/311` 同類變數空展開；`skills/agent-workflow/SKILL.md:59` `--confirm-item` 範例漏 `--apply`。
- 驗證方式: macOS 跑 `python3 scripts/run_tests.py`：hooks 87 PASS、e2e 14 PASS、sync FAIL(`line 117: _tpl_ver（: unbound variable`)、skills 82/83(`test_sync_zero_drift` 同因 FAIL)、council 57/58(既有環境項，未動)；核對 `AGENTS.md.tmpl` Online 16,234 B／LOCAL 13,700 B 符 r11。
- 下一個 agent 該做什麼: 待 user 裁示修正上列 1 blocking＋2 順修（皆改 `${VAR}`／補 `--apply`），跑過 `run_tests.py` 再交 new session 複審 `3cd9c48..HEAD`。
- 地雷警告: 保留 `3cd9c48` 基準；未自修；本倉及他倉暫停升版。

#### 2026-12-18 17:37 [build] Claude Code (Opus 5.5)

- 完成了什麼: user「可以開工 修四項嗎 修完直接推」→ 修 17:06 Fail 四組。① 只計目標標題下、佔位＝空、合併「短／中／長期」標題 HOLD；② `--confirm-item` 無 `--apply` 只預覽、壞紀錄 HOLD、先寫 LLM 再 `os.replace` AGENTS（失敗回滾不升版）、收尾列遷移檔＋②④ 依據；③ 提案籃套禁區、空範圍 WARN、glob 實展開判敏感；④ 雙版 Playbook 覆蓋移到遷移第 4 步後。
- 驗證方式: test_skills 83 OK（新 11 項）；e2e 14/14（新增 Online／LOCAL 未確認必擋 5 項）；hooks 85 PASS／1 SKIP；sync `--check` 只剩 PENDING；council 58 項 1 FAIL 為既有環境項（改前即 FAIL，`Model_Council` 未動）。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 3cd9c48..HEAD`（含 v22 build＋本次修正），重點複查 17:06 四組。等待 new session（或 /clear，建議換模型）審閱；過後 user 切 `[plan]` 遷移本倉。
- 地雷警告: 根 `AGENTS.md` 仍 v21；他倉暫停升版；合併目標標題刻意 HOLD 不自動拆。

## 2026-12-18 封存：v22 遷移移出 LLM_MEMORY.md B 區與 C 區已完成項原文

> 原 B 區已由 `COMPONENT_MAP.md`〈專案根本法〉／〈專案環境〉取代；版號為當時值。

### B. 專案架構（已定案）

- **B1 核心決策(D1～D51)**與 **B4 建置/測試指令**：不重複存放，詳見同 dir `COMPONENT_MAP.md` §0 與 §2。
- **B2 結構**：外層獨立 repo（`.gitattributes`、`scripts/hooks/{pre-commit,commit-msg}`、`scripts/{check_hooks,sync_skills,install_local_skills}.sh`、`skills/{agent-workflow,agent-git-sync,agent-council}/`、`docs/`、`AGENTS.md` v21、`CLAUDE.md`/`GEMINI.md`、`LLM_MEMORY.md`、`COMPONENT_MAP.md`、`ARCHIVE.md`、`修憲提案.md`、`LLM_Skills/PLAYBOOK.md`、`tests/`）；交付物 `src/AI_AGENT_Playbook_{Online(v21),LOCAL(v14)}.md`。
- **B3 契約摘要**：
  - **P1 Review Loop**：異動 `LLM_MEMORY.md`/`README.md`/`ARCHIVE.md` 外 file 觸發（純 Branch C 憲法同步 `AGENTS.md`/`CLAUDE.md`/`GEMINI.md` 免寫記憶與免逐倉重審，D45）；`git diff <交接基準 commit>..HEAD -- <本 dir>` review；禁未清空同 context 自審與派 subagent 代審(D8)；`/clear`(非 `/compact`)重讀三檔獨立起手視同 new session；支援事後簽結與事前豁免(D34)；待決採 §5 白話優缺點編號呈現（純缺陷禁假優缺點，D41/D44）。
  - **P2 Git Hooks**：`commit-msg` 驗 `[plan|build|maintain|takeover]`(白名單 `Merge/Revert/fixup!/squash!`)；`pre-commit` 強制帶管轄 `LLM_MEMORY.md`（僅放行同層純憲法同步 `AGENTS.md`/`CLAUDE.md`/`GEMINI.md`，D45），配 §0 自檢防空設與母本 `scripts/check_hooks.sh`。
  - **P3 版本化(分支 C)**：整數版號（Online v20／LOCAL v13），`AGENTS.md` 整份覆蓋、`LLM_MEMORY.md` 只追加不改寫（純同步不碰記憶）。

### C. 短期目標（已完成項）

- [x] Online v18/LOCAL v12 正式升版、Skills 修補、`README.md` 重構與全 8 倉升級（2026-11-27 14:41 user 簽結）
- [x] Online v19/LOCAL v13（D45 純憲法同步免寫記憶）、新版 `pre-commit`、`workflow_upgrade.py` 與全 8 倉同步＋清理 v10～v18 洗版日誌並推送（2026-11-27，本倉 v19 審結通過）
- [x] **省 token harness 化(已定案 D50，2026-12-09 Step 0→5 實作＋B1/B2 修正均已會審通過結案)**：
  - P1 交接 script `skills/agent-workflow/scripts/handover.py`：自動取本機時間、`git log -1` 填基準、產日誌骨架(4 欄＋標題格式)、檢大小門檻並提示封存；輸出精簡。
  - P2 檢查 script(同 dir)：驗日誌標題 regex、4 欄必填、單筆 ≤~1200 B、〈交接日誌〉>10 KB、三檔/`ARCHIVE.md` >16 KB、`ARCHIVE.md` 索引存在；由 `agent-workflow` 稽核呼叫；**禁**改 `scripts/hooks/`。
  - P3 統一 test runner(如 `scripts/run_tests.py`)：跑 `test_skills.py`＋`Model_Council` unittest(＋hooks/E2E)，成功每套 1 行、失敗只印失敗項，`--verbose` 看全文。
  - P4 會審紀錄：`Model_Council/lib/council.py` 每次 `run` 結束附 1 行 JSONL 至本機(如 `~/.config/agent-council/runs.jsonl`：日期/id/兩側模型＋強度/呼叫數/status)，`sync_skills.sh` 同步；ko-cli 同款紀錄另於該倉做。
  - 完成後：`SKILL.md`/`README.md`/`COMPONENT_MAP.md` 同步指令用法。
