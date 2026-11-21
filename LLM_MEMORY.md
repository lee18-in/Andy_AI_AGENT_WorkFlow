# LLM_MEMORY.md — 工作記憶（本專案用）

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態

- 目前階段: build
- 最後更新: 2026-11-21 09:37 / 當時階段: build
- 交接基準 commit: f173421 [build] 依 §2.1 記錄使用者簽結並更新交接基準與記憶
- 進行中任務: 已完成 Online v13／LOCAL v7 升版、獨立倉整備及全 12 倉盤點與推送（`Development_Learning_Notes` 已推 `c829a25..d552504`，其餘 10 倉已與遠端同步，本倉隨本筆提交推送，`taiwan_web_cam` 遠端領先 `3de418e` 未推未拉）；`UserPersonalizedMemory/` §6 仍待使用者裁定。
- 阻塞點: 無（`2823b5e..4c18594` 已於 2026-11-18 19:39 由使用者簽結；`UserPersonalizedMemory/` §6 仍待使用者裁定；`taiwan_web_cam` 遠端領先待指示是否拉取）。
- 已解除: ~~`2823b5e..4c18594` Online v13／LOCAL v7 升版、獨立倉整備與記憶壓縮待審~~ → 使用者於 2026-11-18 19:39 明示「我看過結案」，依 §2.1 正式簽結並將交接基準覆蓋為 `4c18594`。
- 已解除: ~~2026-11-18 15:32 修訂版修憲草案待審（`7ceae3a..2823b5e`）~~ → 2026-11-18 15:37 由新 session（Antigravity）依 `git diff 7ceae3a..2823b5e` 逐項核對通過結案（維持純草案未開工）。
- 已解除: ~~`abb6175..7ceae3a` 修憲草案（`AGENTS下次要改的清單.md`）依 §2.1 審閱不通過，尚有 4 項實質缺口待裁示／修訂~~ → 2026-11-18 15:28 使用者裁示依 15:27 審閱結論與建議修訂草案，已完成存檔並維持先不開工。
- 已解除: ~~`1900803..abb6175` 修憲草案條文待依審閱意見裁示／修訂~~ → 2026-11-18 15:19 使用者檢視審閱結論後採納「術語純英文化＋條文解析度優化」並指示先存草案勿開工，已改寫 `AGENTS下次要改的清單.md`。
- 已解除: ~~2026-11-18 13:39 修憲邊界分析待審（`7bdf46b..1900803`）~~ → 2026-11-18 14:46 由新 session（Antigravity）依 `git diff 7bdf46b..1900803` 核對未動 `AGENTS.md`/`src/` 且條目事實相符，審閱通過結案。
- 已解除: ~~2026-11-17 09:10 `AGENTS下次要改的清單.md` Git 衝突處理 TODO 待審（`74ca4da..7bdf46b`）~~ → 2026-11-18 13:26 由新 session（Antigravity）依 `git diff 74ca4da..7bdf46b` 核對與清單格式一致且未動 `AGENTS.md`/`src/`，審閱通過結案。
- 已解除: ~~2026-10-28 13:21 `UserPersonalizedMemory/` 搬移待審閱（`07f3d1d..74ca4da`）~~ → 2026-11-17 09:10 由新 session（Antigravity）比對 `AndyLee18_Personal_Resume@3505c03~1` 確認四檔一致且未動 `src/`，審閱通過結案。
- 已解除: ~~2026-10-28 Online v12／LOCAL v6 升版待審閱~~ → 2026-10-28 經 Grok 初審通過（「v12 的 AGENTS.md 可以過」），兩處微調直接併入 v12／LOCAL v6 後，再於 11:08 經 Grok 複審確認「後來補上的兩句我也看過，同意 v12 憲法 AGENTS.md 審完結案」。
- 已解除: ~~2026-10-28 10:28 新增 `AGENTS下次要改的清單.md` 待審閱~~ → 2026-10-28 10:32 由全新 session（Antigravity）完成 `git diff 52b12eb..b5d72fa` 與九條對照審閱通過結案，並依使用者指示直接落實為 Online v12／LOCAL v6。
- 已解除: ~~2026-10-22 11:01 本次正式升版異動（`AGENTS.md`、Online v11、LOCAL v5、`run_hook_tests.sh`）待審閱~~ → 使用者於 2026-10-22 11:05 明示「這筆我看過，結案」，依 v11 §2.1 使用者簽結條款正式結案。
- 已解除: ~~(1) `src/Online/` 刪除、(2) 根目錄 `ARCHIVE.md`、(3) `Xiushui_Home_Network_Topology/` 記憶搬入、(4) `憲法候選議題-宣告未驗證.md`、(5) `LLM_Skills/PLAYBOOK.md`、(6) 本檔〈B5〉Playbook v11 候選條文待新 session 審閱~~ → 2026-10-22 10:25 由全新 session 逐項完成 `git diff` 核對與雙測試套件實跑（36/36、9/9 PASS），全數審閱通過結案。
- 已解除: ~~使用者已授權主專案退回 plan 做防膨脹維護，尚未執行／D26 不得代改~~ → 2026-08-27 17:48 使用者明示「往上讀全部記憶，檔案太大則依規則整理剪切歸檔」，已在根目錄執行（交接日誌 31→20 筆，舊結論搬入 `Development_Learning_Notes/ARCHIVE.md`）
- 已解除: ~~`src/Online/` 第三層巢狀工作流根目錄與 B2 不符、待使用者裁示~~ → 2026-08-27 使用者採納建議，從版控移除該目錄（演練殘留，不修 B2）
- 已解除: ~~檔頭缺乏明確編碼指示導致 Cursor 載入重複偵測~~ → 2026-08-11 模板 1、2、5 與 `ARCHIVE.md` 檔頭皆已補齊預設標記，Playbook 升級至 Online v9 / LOCAL v4
- 已解除: ~~本檔超過 20 筆門檻與舊結論過長~~ → 2026-08-11 已完成防膨脹維護，歷史交接日誌與已封存結論已壓縮並搬遷至 `./ARCHIVE.md`（檔體由 148KB 降至約 25KB，大幅節省 Token）
- 已解除: ~~v7（Online）與 v2（LOCAL）待審閱~~ → 2026-08-11 由全新 Session 獨立完成審閱並通過（檢查點 1~5 全數驗證 OK）
- 已解除: ~~兩份 Playbook 真實專案端對端導入實測仍未做~~ → 2026-08-11 已建立 `tests/run_e2e_playbook_tests.sh` 實測套件，9 項場景測試 100% 通過
- 已解除: ~~本 repo hook 落後交付物兩版、缺 `.gitattributes`~~ → 2026-08-11 已同步為 v8 原文安裝版並補上 `.gitattributes`

## B. 專案架構（已定案）

### B1. 核心決策

| # | 決策 | 理由 | 狀態 |
|---|------|------|------|
| D1 | 外層本身是正常開發專案（用 AGENTS.md + LLM_MEMORY.md） | 清晰區分：專案本身的工作流 vs 交付的 playbook | 已定案 |
| D2 | 整合為單一 `AI_AGENT_Playbook.md` | playbook 範本與導入指南合一，包含自動偵測全新/既有專案分支 | **已取代（見 D14）** |
| D3 | 不用 PLAYBOOK_MEMORY.md，改用標準的 LLM_MEMORY.md | 對其他 AI 清晰，本質上就是正常專案 | 已定案 |
| D4 | 移除非必要的 `NewProject/` 獨立資料夾 | 簡化專案目錄結構，讓使用者與 Agent 皆僅需專注於單一 Playbook 入口 | 已定案 |
| D5 | Review Loop 只在異動 `LLM_MEMORY.md`/`README.md`/`ARCHIVE.md` 以外的檔案時觸發審閱（原含 `COMPONENT_MAP.md`，已由 D36 移出） | 避免拖慢日常記憶/文件維護性 commit 的節奏，同時把關長期記憶品質 | 已定案（D36 調整） |
| D6 | Git Hook 腳本做成第 6 份範本，隨 Playbook 一起匯出給所有匯入的專案 | 使用者要求全面推行約束力，而非僅供本專案內部驗證 | 已定案 |
| D7 | `pre-commit` 偵測到本次 commit 未包含 `LLM_MEMORY.md` 時完全硬擋，不留例外通道 | 使用者要求嚴格執行，避免例外慢慢變成慣例 | 已定案 |
| D8 | Review Loop 禁止同一個 session/對話自己審閱自己剛寫的待審閱異動 | 使用者明確拒絕左手審右手的假審閱 | 已定案 |
| D9 | Review Loop 的「待審閱」標示改用交接日誌條目文字描述 | 避免額外的 commit 標籤與獨立欄位成為多餘形式主義 | 已定案 |
| D10 | AI_AGENT_WorkFlow 自我實踐 (dogfooding) 採用 Review Loop + Git Hook | `.git` 是整個 monorepo 共用的，`pre-commit` 限定本專案路徑 | 已定案 |
| D11 | Playbook 版本號採用簡單整數 (v1, v2...) | 直覺分辨新舊版，嵌在 AGENTS.md 開頭第一行 | 已定案 |
| D12 | AGENTS.md 採整份覆蓋制，LLM_MEMORY.md 只追加不改寫 | 保障目標專案既有任務資料不遺失，且憲法規則一致 | 已定案 |
| D13 | AGENTS.md §5「技術脈絡」移至 `COMPONENT_MAP.md` | 憲法零例外，依專案而異的不衰減資訊歸入 `COMPONENT_MAP.md` | 已定案 |
| D14 | 交付 Playbook 拆為兩份變體：`Online` (Git) 與 `LOCAL` (無 Git) | 滿足純本地無 Git 專案需求，避免污染 GitHub | 已定案 |
| D15 | 本地版定義：完全不使用 Git 的純資料夾架構 | 使用 Git 但不接遠端的專案直接套用 Online 版即可 | 已定案 |
| D16 | 本地版模板總數維持六份，改用 `_handover/HOWTO.md` 手冊代替腳本 | 跨平台無執行環境依賴，Agent 即跨平台 Runtime | 已定案 |
| D17 | 交接程序兩層分工：AGENTS.md 寫規則，HOWTO.md 寫步驟 | 憲法保持規範性，細節可隨實況演進而不改動憲法 | 已定案 |
| D18 | 快照不設保留上限，Agent 不自動刪除舊快照 | 避免誤刪唯一還原點，多留幾份成本低於刪錯成本 | 已定案 |
| D19 | 排除清單放 `COMPONENT_MAP.md`，`_handover/` 為硬規則排除 | 防止快照無限遞迴指數成長 | 已定案 |
| D20 | Review Loop 審閱規定最低要求（列出異動檔案清單） | 防止不同工具審閱品質參差不齊 | 已定案 |
| D21 | `_handover/HOWTO.md` 寫成可照做的步驟清單 | 導向執行步驟而非設計原理 | 已定案 |
| D22 | 快照目錄名格式為 `YYYY-MM-DD-HHMM-<階段>` | 字典排序即時間排序，階段一目了然 | 已定案 |
| D23 | 不要求接手 Agent 偵測工作目錄與快照不一致 | 最低接手成本，避免手動修改被誤判為漏記變更 | 已定案 |
| D24 | 硬規則排除清單擴充敏感檔 (`.env`, `*.key`, `credentials*`) | 防止密碼隨快照打包外洩 | 已定案 |
| D25 | Online 版 A 區欄位改為「交接基準 commit」 | 消滅自我指涉死結，且涵蓋前一手多筆 commit | 已定案 |
| D26 | 巢狀導入管轄權：以當下目錄那套為準 | 管轄範圍僅限本目錄，`pre-commit` 自動判定管轄記憶檔 | 已定案 |
| D27 | Online 版覆蓋舊自訂規則時採 Git 原生保留機制 | 利用 Git log/show 找回舊規則，不另建重複檔案 | 已定案 |
| D28 | 平行開發衝突裁決：以架構上消滅缺陷類別為基準 | 自動判定優於手動設定，交接基準 commit 優於前一筆 commit | 已定案 |
| D29 | §0 接手環境自檢 `core.hooksPath`（取代 D31 狀態欄） | 每次接手自動確認並修復本機 hook 設定，消滅 clone 後靜默空轉 | 已定案（v11） |
| D30 | 交接日誌必填〈驗證方式〉欄與長期地雷分流 `COMPONENT_MAP.md` | 消滅宣告未驗證，確保長期踩坑知識不隨日誌封存遺失 | 已定案（v11） |
| D31 | A 區新增〈約束層狀態〉欄 | 與 D29 自動自檢重複且淪為手動形式主義 | **已否決（v11）** |
| D32 | `run_hook_tests.sh` 補「前提缺失（未設 `hooksPath`）」對照測試 | 證明測試套件具備偵測保護未開啟之能力 | 已定案（v11） |
| D33 | 隨 Playbook 交付〈跨專案已知陷阱清單〉 | 通用 Git/Python 常識不應塞入交接憲法；hook 陷阱已由 D29 根除 | **已否決（v11）** |
| D34 | §2.1 雙軌結案（使用者簽結）、批次審閱、待審堆積軟性提醒、待審下壓保護與 `ARCHIVE.md` 免審（D36 移出 `COMPONENT_MAP.md`） | 解決使用者看過卻因未開新 session 導致待審無限堆積與下壓漏審問題 | 已定案（v11 / LOCAL v5） |
| D35 | §0 路徑／空殼／同一輪接手／非空 `hooksPath`／地雷下壓、§2.1 為何改劃界與軟性提醒寫死、新增 §6〈對人訂正〉及全文去贅字 | 修補 v11 實戰發現之 8 項語意邊界死角並縮減每次讀憲法的上下文 Token 成本 | 已定案（v12 / LOCAL v6） |
| D36 | §0 單一接手順序、`COMPONENT_MAP.md` 16 KB 三向分流＋寫入紀律、環境防空設、§2 Git 衝突防呆、§2.1 收斂 3 檔免審＋人類決議詳述、導入補齊與純英文術語精簡 | 防止知識庫膨脹與聊天錯沉澱、消除 hook 空設與大衝突覆蓋風險，並降低憲法 `context` 成本 | 已定案（v13 / LOCAL v7） |

### B2. 文件結構

```
Andy_AI_AGENT_WorkFlow/           ← 獨立 git 倉庫（自 Development_Learning_Notes 拆出）
├── .gitattributes                ← 鎖定 scripts/hooks/* text eol=lf
├── scripts/hooks/pre-commit      ← 模板 6 原文安裝：自動找成對 AGENTS.md + LLM_MEMORY.md 判定管轄
├── scripts/hooks/commit-msg      ← 模板 6 原文安裝：檢查 commit 標籤格式與 Merge/Revert 白名單
├── README.md                     ← 說明專案結構與兩份交付 Playbook
├── AGENTS.md                     ← 本專案工作規則（Online v13）
├── CLAUDE.md                     ← @./AGENTS.md
├── GEMINI.md                     ← @./AGENTS.md
├── LLM_MEMORY.md                 ← 本專案進度與記憶（會衰減層）← 你在這
├── COMPONENT_MAP.md              ← 長期知識庫（不衰減層）
├── ARCHIVE.md                    ← 歷史過時/久遠記憶封存庫
├── AGENTS下次要改的清單.md       ← 下次憲法與 Playbook 改動收集籃（v13/v7 後已清空）
├── 憲法候選議題-宣告未驗證.md     ← 已結案事證材料（D29～D33）
├── UserPersonalizedMemory/       ← 使用者個人化記憶（2026-10-28 自 AndyLee18_Personal_Resume 搬入）
├── LLM_Skills/PLAYBOOK.md        ← 外部 LLM 工具／技能／記憶架構參考目錄
├── tests/                        ← 回歸測試與端對端導入測試套件
└── src/
    ├── AI_AGENT_Playbook_Online.md ← 【交付物】線上版：目標專案有用 git（v13）
    └── AI_AGENT_Playbook_LOCAL.md  ← 【交付物】本地版：目標專案完全不用 git（v7）
```

### B3. 已定案設計細節

#### P1. Review Loop（交接日誌審閱提示）— 已定案
- **觸發時機**：異動到 `LLM_MEMORY.md`、`README.md`、`ARCHIVE.md` 以外的檔案（含 `COMPONENT_MAP.md` 與外移子檔）時觸發。
- **標記方式**：直接在〈交接日誌〉本筆條目的「完成了什麼」寫清楚改了什麼、為何改（僅留一行，「為什麼這樣決定」進 `COMPONENT_MAP.md`）；並在「下一個 agent 該做什麼」開頭明確寫「本次改動需要審閱：<具體要檢查什麼/風險點>」。
- **接手 agent 義務**：讀到「需要審閱」時，先扮演 Code Reviewer，用 `git diff <交接基準 commit>..HEAD` 檢視上一手完整異動並核對檢查點（單一 `new session` 可一次批次審結多筆待審）；需人類決議時須詳述待決內容、提供建議參考選項並附優缺點分析。
- **禁止左手審右手** (D8)：寫下待審閱的同一 `session` 不得審閱自己剛寫的異動；支援使用者事後簽結與事前豁免雙軌結案（D34）。

#### P2. Git Hooks 強制約束 — 已定案
- `commit-msg` hook：驗證 commit 訊息符合 `[plan/build/maintain/takeover]` 格式（放行 `Merge/Revert/fixup!/squash!`）。
- `pre-commit` hook：檢查 staged 檔案是否包含管轄的 `LLM_MEMORY.md`，沒有則硬擋；搭配 §0 接手環境自檢 `core.hooksPath`（D29/D35/D36 防空設）。

#### P3. Playbook 版本化（分支C）— 已定案
- 版本號整數 (Online目前 v13 / LOCAL目前 v7)，`<!-- Playbook-Version: N -->` 嵌在模板1第一行。
- 分支 C 依版本紀錄升級，`AGENTS.md` 走覆蓋制，`LLM_MEMORY.md` 只追加不改寫。

### B4. 專案技術脈絡（建置／測試指令）

| 項目 | 內容 |
|------|------|
| 建置指令 | 無（純文件專案） |
| **測試指令** | `sh tests/run_hook_tests.sh`（於 repo 根目錄執行）<br>`sh tests/run_e2e_playbook_tests.sh`（於 repo 根目錄執行） |
| 測試涵蓋範圍 | 模板 6 兩支 Git Hook、前提缺失自檢與防空設 44 項情境 + 兩份 Playbook 分支 A/B/C 端對端導入 9 項情境 |

---

## C. 短期目標（本週）

- [x] 依 `AGENTS下次要改的清單.md` 執行 Online v13／LOCAL v7 升版（1A/2A/3A/4收斂3檔免審+寫入紀律+審查決議呈現/5A/術語純英文化與精簡）與本獨立倉整備（補裝 `scripts/hooks/`、`.gitattributes`、修 `run_e2e_playbook_tests.sh` 舊路徑與 `python3` 相容；2026-11-18 獲准開工完成）
- [x] 重構 AGENTS.md（改為正常專案邏輯）
- [x] 建立 LLM_MEMORY.md（替代 PLAYBOOK_MEMORY.md）
- [x] 更新 README.md（說明雙層結構）
- [x] 引入 Review Loop 與 Git Hooks 強制約束
- [x] Playbook 拆分為 Online (v13) 與 LOCAL (v7) 兩套獨立變體
- [x] 建立完整測試套件 (`run_hook_tests.sh` 44/44 PASS, `run_e2e_playbook_tests.sh` 9/9 PASS)
- [x] 執行 `LLM_MEMORY.md` 防膨脹減重維護，將久遠無效記憶整理封存至 [`ARCHIVE.md`](file:///C:/git/Development_Learning_Notes/AI_AGENT_WorkFlow/ARCHIVE.md)

---

## D. 中期目標（本月）

- [x] 修正 Online 版兩個致命 bug (B1 Merge/Revert 白名單 / B2 巢狀管轄)
- [x] 評估並回寫本地版缺陷至 Online 版
- [x] 修復模板 2「最新 commit」欄位自我指涉死結（更名為交接基準 commit）
- [ ] 引入建置微迴圈 (Micro-Loop) 規範（11-18 裁示暫緩待議）
- [ ] 補充 Playbook B-Step 2 掃描對照表（11-18 裁示暫緩待議）

---

## E. 長期目標

- [ ] 支援多 LLM 生態的分化規則（11-18 裁示暫緩待議）
- [x] Playbook 版本管理與相容性檢查（Online v13 / LOCAL v7）
- [ ] 累積典型專案導入套案

---

## F. 交接日誌

### 2026-11-21 09:37 [build] 使用工具: Antigravity

- 完成了什麼: 依「全推」盤點 `/home/winbug3/GitHub/` 全 12 倉：(1) 推送 `Development_Learning_Notes` `c829a25..d552504` 至 `origin/main`；(2) 其餘 10 倉（含 `buswatch` 雙分支與 3 倉 tag）原已同步，本倉記錄後同步推送；(3) `taiwan_web_cam` 無本機待推提交、落後遠端 `3de418e`（未推未拉）；覆蓋基準 `f173421`。
- 驗證方式: 12 倉 `git push --dry-run`、3 倉 `--tags`、`buswatch --all` 核對；`Development_Learning_Notes` `push` 輸出 `c829a25..d552504 main -> main`；`core.hooksPath=scripts/hooks`；F 區 `< 10 KB`、本筆 `< 1200 B`。
- 下一個 agent 該做什麼: 待指示是否拉取 `taiwan_web_cam`（`86533ca`→`3de418e`），或續辦 `UserPersonalizedMemory/` §6 裁定（純更新 `LLM_MEMORY.md`，無新待審）。
- 地雷警告: 接手自檢本倉原 `core.hooksPath` 空，已設 `scripts/hooks` 並 `chmod +x`；`taiwan_web_cam` 落後未拉；`buswatch` 有未追蹤 `data/*.log`、`Development_Learning_Notes` 有 `web/__pycache__/`；不動 `~/github/`。

### 2026-11-18 19:39 [build] 使用工具: Antigravity

- 完成了什麼: 使用者於 2026-11-18 19:39 明示「我看過結案」，依 §2.1 正式簽結 `2823b5e..4c18594`（Online v13／LOCAL v7 升版、獨立倉整備、`UserPersonalizedMemory/` v13 升級與本檔防膨脹壓縮），自〈阻塞點〉移入〈已解除〉並覆蓋 `交接基準 commit` 為 `4c18594`。
- 驗證方式: `git diff --name-only` 僅動 `LLM_MEMORY.md`；〈F. 交接日誌〉`< 10 KB`、本筆 `< 1200 B`。
- 下一個 agent 該做什麼: 等待使用者確認是否執行全 12 倉 `git push`，或承接 `UserPersonalizedMemory/` §6 裁定與各倉既有待決項（無新待審）。
- 地雷警告: 12 倉目前皆未 push；`Development_Learning_Notes/CLI_IDE_Setting/SSH 斷線後保持 LLM 運作.md` 仍未追蹤留存。

### 2026-11-18 16:02 [build] 使用工具: Antigravity

- 完成了什麼: 依「並升級全 12 專案的憲法」指示完成剩餘 34 處（全 12 倉共 35 處）`AGENTS.md` 覆蓋為 Online v13，均保留原有 `進行中任務`、依 §2/§0 守「先審後覆蓋」與待審下壓保護，並通過各倉 `pre-commit`/`commit-msg` commit（`UserPersonalizedMemory` `f2a1058`、其餘 11 倉見〈驗證方式〉；`f575fc7` 待審依下壓抄入〈阻塞點〉）。為何改：全機同步 v13 憲法。
- 驗證方式: `python3` 驗全 35/35 處 `AGENTS.md` 與本倉逐位元組一致；12 倉 commit 均退出碼 0；`sh tests/run_hook_tests.sh`（44/44 PASS）、`sh tests/run_e2e_playbook_tests.sh`（9/9 PASS）。
- 下一個 agent 該做什麼: 等待 `new session` 依 `git diff 2823b5e..HEAD` 批次審閱本倉 v13／v7 升版、獨立倉整備及 `UserPersonalizedMemory/` 升級；其餘 11 倉各留 `new session` 待審。
- 地雷警告: `Development_Learning_Notes/CLI_IDE_Setting/SSH 斷線後保持 LLM 運作.md` 原未追蹤已留存未動；6 倉 `COMPONENT_MAP.md` >16KB 另報使用者；12 倉皆未 push。

### 2026-11-18 15:58 [build] 使用工具: Antigravity

- 完成了什麼: 依「開工」指示完成 Online v13／LOCAL v7 升版與獨立倉整備：(1) 升版 `Online.md`（v13）、`LOCAL.md`（v7）、`AGENTS.md`（v13）、`README.md`、`COMPONENT_MAP.md`（D36）並清空清單；(2) 安裝 `scripts/hooks/`、`.gitattributes` 並啟用 `core.hooksPath=scripts/hooks`；(3) `run_hook_tests.sh` 補防空設測項、`run_e2e_playbook_tests.sh` 修為 `python3`／`SELF_DIR` 可攜版；(4) 壓縮 10-28／11-17 舊日誌入〈G〉。為何改：落實 D36（詳 `COMPONENT_MAP.md` §2）。
- 驗證方式: `sh tests/run_hook_tests.sh`（44/44 PASS）；`sh tests/run_e2e_playbook_tests.sh`（9/9 PASS）；`git config --get core.hooksPath` 輸出 `scripts/hooks`。
- 下一個 agent 該做什麼: 本次改動需要審閱：以 `git diff 2823b5e..HEAD` 核對雙 Playbook、`AGENTS.md`、`tests/`、`scripts/hooks/` 及 `.gitattributes`。等待 `new session` 審閱。
- 地雷警告: 本倉已啟用 `scripts/hooks`；其餘 11 倉尚有待審及 `Development_Learning_Notes` 未追蹤檔；未 push。

### 2026-11-18 15:37 [build] 使用工具: Antigravity

- 完成了什麼: 依 §2.1 審結 `7ceae3a..2823b5e` `AGENTS下次要改的清單.md`（Online v13／LOCAL v7 純草案）**通過**，覆蓋交接基準為 `2823b5e`：(1) 4 缺口＋4 優化全補齊且雙版一致；(2) §2.1「需人類決議時詳述待決內容、建議參考選項與優缺點分析（日誌守 1200B）」雙版一致；(3) 15 處行號與體積相符，10-28 壓縮項已存 `COMPONENT_MAP.md`，未動 `AGENTS.md`／`src/`／`tests/`。為何改：新 `session` 審查結案。
- 驗證方式: `git diff 7ceae3a..HEAD -- AGENTS.md src/ tests/` 無輸出；`python3` 驗 15 行號全符、術語無誤、Online 12906B→10487B、本筆 `<1200B`、F 區 `<10KB`；`git config --get core.hooksPath` 空值且無 `scripts/`。
- 下一個 agent 該做什麼: 待使用者明示開工後方依 `AGENTS下次要改的清單.md`（含草案 5 #5）執行升版與雙套件實跑；未獲明示前禁動 `AGENTS.md`／`src/`／`tests/`。
- 地雷警告: 本獨立倉無 `scripts/hooks/`（`core.hooksPath` 空值），勿強設無效路徑；未 push。

### 2026-11-18 15:32 [build] 使用工具: Antigravity

- 完成了什麼: 依使用者裁示修訂 `AGENTS下次要改的清單.md`：(1) 補齊 15:27 審閱 4 缺口＋4 優化（LOCAL §2.1／§0／§2、Online §2 自足、`§2.1` 位置限定、§0 髒樹保存、§5／§6、模板 2 術語、D32 測項）；(2) 依 15:32 指示於雙版 §2.1 增列「需人類決議時須詳述待決內容、建議參考選項與優缺點分析（日誌仍守 1200B）」；並壓縮 10-28 兩筆舊日誌入〈G〉；未動 `AGENTS.md`/`src/`/`tests/`。為何改：補齊雙版一致與審查決議呈現規範。
- 驗證方式: `git diff 7ceae3a -- AGENTS.md src/ tests/` 無輸出；`python3` 驗 18 行號、8 區塊零舊詞、Online 12906B→10510B（-18.6%）、本筆 `<1200B`、F 區 `<10KB`。
- 下一個 agent 該做什麼: 本次改動需要審閱：以 `git diff 7ceae3a..HEAD` 核對 `AGENTS下次要改的清單.md` 4 缺口＋4 優化及 §2.1 人類決議條文雙版一致，未動 `AGENTS.md`/`src/`/`tests/`。等待 `new session` 審閱，禁擅自開工。
- 地雷警告: 無 `scripts/hooks/`（`core.hooksPath` 空值），勿強設無效路徑；未 push。

### 2026-11-18 15:27 [build] 使用工具: Antigravity

- 完成了什麼: 依 §2.1 審閱 `abb6175..7ceae3a`（極簡純英文術語版 v13/v7 草案）：(1) 核對通過：未動 `AGENTS.md`/`src/`/`tests/`、15:07 舊缺陷全修、16 處行號全對、Online 體積減 20.1%；(2) **§2.1 結論：不通過（不代改），須修 4 項缺口**：① LOCAL §2.1 漏刪「覆蓋基準欄」且第五點「提交」與 `commit` 錯位；② Online §2「見 `LLM_MEMORY.md` 註解」懸空且失 `--amend`、LOCAL §0 懸空引用「同 §4」；③ §2.1 第四點刪位置限定恐誤觸舊條目；④ 草案 6 標題寫 §3～§6 卻漏 LOCAL §2/§3 及 Online 模板 2 L308/L351 術語。為何改：依 §2.1 留審查結論並走下壓。
- 驗證方式: `git diff abb6175..HEAD -- AGENTS.md src/ tests/` 無輸出；`python3` 驗 16 行號、術語、體積（12906B→10307B）、本筆 `<1200B`、F 區 `<10KB`。
- 下一個 agent 該做什麼: 等使用者依 15:27 意見裁示修訂 `AGENTS下次要改的清單.md`（禁開工；依 §2.1 禁代改）。
- 地雷警告: 無 `scripts/hooks/`（`core.hooksPath` 空值），勿強設無效路徑；未 push。

### 2026-11-18 15:21 [build] 使用工具: Antigravity

- 完成了什麼: 依使用者檢視 15:07 審閱結論後的拍板（「先存草案、絕對不要動工」＋「去贅字省 `context`」），將 AI/Git 術語純英文化、高解析度紅線修補（草案 2/3/4/5）與 §0～§6 無損精簡完整改寫為 `AGENTS下次要改的清單.md`（延後／擱置項置底）；未動 `AGENTS.md`/`src/`/`tests/`。為何改：固化極簡定稿供複核與日後開工。
- 驗證方式: `git diff abb6175..HEAD -- AGENTS.md src/ tests/` 無輸出；`python3` 驗草案條文零語意缺損、本筆 `<1200B`、F 區 `<10KB`、時序遞減。
- 下一個 agent 該做什麼: 本次改動需要審閱：以 `git diff abb6175..HEAD` 核對 `AGENTS下次要改的清單.md`（草案 1～6）去贅字未損及任何硬規則／邊界、雙版一致、術語純英文化，且未動 `AGENTS.md`／`src/`／`tests/`。未獲使用者明示前絕對不要開工。
- 地雷警告: 本倉尚無 `scripts/hooks/`（`core.hooksPath` 空值），勿強設無效路徑；未 push；使用者明令先存草案絕對不要動工。

### 2026-11-18 15:07 [build] 使用工具: Antigravity

- 完成了什麼: 依 §2.1 審閱 `1900803..abb6175`（v13/v7 修憲逐字草案）：(1) 核對 4 檢查點均符：未動 `AGENTS.md`/`src/`/`tests/`、草案 1/4 雙版一致、草案 5 所引 11 處行號全對、項目 6/7 置底未作定論；(2) **§2.1 結論：暫不通過直接入憲，待使用者裁示修訂**——草案 2「勿設空路徑」語意反指且未檢腳本存在；草案 3 隱含小衝突可 `--ours`/`--theirs`、漏 `Merge` 白名單、缺 A 區階段／基準合併與 `$TEMP`；草案 5 #5 漏同步 `COMPONENT_MAP.md` 與 `LLM_MEMORY.md`（`P1`）。為何改：依 §2.1 留存審查結論不代改。
- 驗證方式: `git diff 1900803..abb6175`（`-- AGENTS.md src/ tests/` 無輸出）；`python3` 核對 Online/LOCAL 11 處行號、本筆 `<1200B`、F 區 `<10KB`。
- 下一個 agent 該做什麼: 等待使用者依本次審閱意見裁示修訂草案 2/3/5 或通知開工；依 §2.1 不通過不得自行修改上一手草案。
- 地雷警告: 本倉尚無 `scripts/hooks/`（`core.hooksPath` 空值），勿強設無效路徑；未 push。

---

## G. 已封存結論（已搬遷）

> 2026-07-05 至 2026-08-10 的長日誌在 [`ARCHIVE.md`](file:///C:/git/Development_Learning_Notes/AI_AGENT_WorkFlow/ARCHIVE.md)。
> 2026-10-20 再壓縮 2026-08-11～08-27：
> - 08-11 檔頭補 UTF-8／繁體中文；Playbook 記為 Online v9／LOCAL v4；測試 36/36、9/9。
> - 08-12 當時核對 hook 已開啟。09-12 普查發現生產環境曾全空，現況以 `git config --get core.hooksPath` 自檢為準。
> - 08-24 將演練殘留 `src/Online/` 六檔進版控；08-27 依使用者裁示刪除（已於 10-22 審結）。
> 2026-10-28 壓縮 2026-09-12～09-14 與已結案之〈B5〉v11 候選過程：
> - 09-12 全機稽核 12 repo `hooksPath` 為空與 `.gitignore` 引號失效，建立 `憲法候選議題-宣告未驗證.md` 提出 D29～D33，並發現 VoltMatch v10 分岔。
> - 09-14 將 VoltMatch 之 v10（`COMPONENT_MAP.md` 三層架構、10KB 門檻、單筆 1200B 上限）回移植至本專案 `AGENTS.md` 與 `AI_AGENT_Playbook_Online.md`。
> - 10-22 完成 Online v11／LOCAL v5 升級（D29～D34）與雙測試套件 40/40、9/9 驗證結案；不衰減決策與地雷已全數收錄於 B 區 D1–D35 與 [`COMPONENT_MAP.md`](file:///C:/git/Development_Learning_Notes/AI_AGENT_WorkFlow/COMPONENT_MAP.md)。
> 2026-11-18 壓縮 2026-10-20～11-18 15:01 九筆已結案舊日誌：
> - 10-20 新增 `LLM_Skills/PLAYBOOK.md`（收錄 pstack v0.15.29 與 TencentDB Agent Memory 四欄表；該資料夾無獨立 `AGENTS.md`，歸本目錄管轄，10-22 已審結）。
> - 10-22 〈B5〉v11 提案初審與正式升版 Online v11／LOCAL v5（40/40、9/9 PASS，使用者於 11:05 簽結）；永久決策已存 B 區與 `COMPONENT_MAP.md`。
> - 10-28 九條修憲清單審結並正式升版 Online v12／LOCAL v6（D35；40/40、9/9 PASS，Grok 初審＋複審結案）；同日整夾搬入 `UserPersonalizedMemory/`（四檔已比對一致，`UPM.md` §6 待裁；見 `COMPONENT_MAP.md` §1）。
> - 11-17～11-18 15:01 整理 Git 衝突 TODO 與五項修憲邊界審計，產出 Online v13／LOCAL v7 初版逐字草案並審結後落實為 D36（詳 `COMPONENT_MAP.md` §2）。

<!-- 專案技術脈絡（建置指令、測試指令、程式碼慣例）自 v10 起一律記載於同目錄的 COMPONENT_MAP.md（見 AGENTS.md §0 與 §5）。 -->
