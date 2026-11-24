# LLM_MEMORY.md — 工作記憶（本專案用）

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態

- 目前階段: build
<<<<<<< HEAD
- 最後更新: 2026-11-24 14:07 / 當時階段: build
- 交接基準 commit: 13de58e [build] 審閱通過 53c14fd..c29c36b Online v14/LOCAL v8 複審修訂草案並覆蓋交接基準
- 進行中任務: 已完成 Online v14／LOCAL v8 正式升版、同次移除 `修憲草案.md`、雙套件驗證及全 12 倉（35 處 `AGENTS.md`）Online v14 同步佈署與個別 commit（均未 push），待 `new session`（或 `/clear`）／使用者審結；`UserPersonalizedMemory/` §6 仍待使用者裁定。
- 阻塞點: `13de58e..26746b8` Online v14／LOCAL v8 升版與 `git rm 修憲草案.md` 待審（基準 `13de58e..HEAD` 另含 `UserPersonalizedMemory/` 升級 `f016a5b`）；`UserPersonalizedMemory/` §6 仍待使用者裁定。
- 已解除: ~~2026-11-24 13:47 複審修訂 `修憲草案.md`／`修憲提案.md`（`1A`～`5A`＋`6A`）與 F→G 壓縮待審（`53c14fd..c29c36b`）~~ → 2026-11-24 13:51 由新模型（Gemini 4 Argon）依 `git diff 53c14fd..c29c36b` 逐項核對 `1A`～`5A`＋`6A`、雙版體積／行數、§3 全數行號與 F→G 壓縮無誤，審閱通過結案。
=======
- 最後更新: 2026-11-23 16:46 / 當時階段: build
- 交接基準 commit: 53c14fd [build] 合併遠端 db38d2a 並記錄 Mac 全 12 倉同步推送結果
- 進行中任務: 已完成 Online v13／LOCAL v7 升版、全 12 倉（35 處）v13 同步推送與跨 12 行政區實測稽核；`修憲草案.md`（Online v14／LOCAL v8）已併入 `2A`／`4A`／`5A` 重訂，待新 `session` 重審通過後開工升版；`UserPersonalizedMemory/` §6 仍待使用者裁定。
- 阻塞點: `2026-11-23 16:46` `修憲草案.md` 併入 `2A`／`4A`／`5A`（Online v14／LOCAL v8 重訂版）待新 `session`（或 `/clear`）重審（`53c14fd..HEAD`）；`UserPersonalizedMemory/` §6 仍待使用者裁定。
>>>>>>> origin/main
- 已解除: ~~2026-11-20 16:59 雙檔拆改（`修憲提案.md`／`修憲草案.md`）與 Online v14／LOCAL v8 修訂定稿草案待審（`d5db417..92ece6c`）~~ → 2026-11-20 17:05 由新模型（Gemini 4 Argon）依 `git diff d5db417..92ece6c` 逐項核對 `1A`～`7A`、§3 22 處同步行號與雙檔分工全數無誤，審閱通過結案。
- 已解除: ~~`79f4d71..4be2cc1` Online v14／LOCAL v8 定稿草案（`AGENTS下次要改的清單.md`）依 §2.1 審閱不通過，尚有 4 項實質缺口待裁示／修訂~~ → 2026-11-20 16:57 使用者拍板全部採納建議（`1A`～`7A`＋`A2` 拆為 `修憲提案.md`／`修憲草案.md`＋`C1` 先存草案），已完成修訂並另待新模型審閱。
- 已解除: ~~2026-11-20 14:16 待修憲清單新增（人類決議全域極簡編號化＋`[NEON 自提議案 #1～#8]`）、C/D/E 清理與 F→G 壓縮待審（`f173421..79f4d71`）~~ → 2026-11-20 16:27 由新 session（Antigravity）依 `git diff f173421..79f4d71` 逐項核對通過結案。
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
| D37 | 全域人類決議極簡編號化（新 §5 併原 §6）、§0 純唯讀免交接與 `metadata` 時間戳／按需重讀／清表併原 §5、§2 衝突濃縮、§2.1 `/clear` 視同 `new session` 且禁 `subagent` 代審、保留五檔編碼聲明 | 降低問答與工具回合浪費、封死 `subagent` 代審後門並統一決議互動格式 | 已定案（v14 / LOCAL v8） |

### B2. 文件結構

```
Andy_AI_AGENT_WorkFlow/           ← 獨立 git 倉庫（自 Development_Learning_Notes 拆出）
├── .gitattributes                ← 鎖定 scripts/hooks/* text eol=lf
├── scripts/hooks/pre-commit      ← 模板 6 原文安裝：自動找成對 AGENTS.md + LLM_MEMORY.md 判定管轄
├── scripts/hooks/commit-msg      ← 模板 6 原文安裝：檢查 commit 標籤格式與 Merge/Revert 白名單
├── README.md                     ← 說明專案結構與兩份交付 Playbook
├── AGENTS.md                     ← 本專案工作規則（Online v14）
├── CLAUDE.md                     ← @./AGENTS.md
├── GEMINI.md                     ← @./AGENTS.md
├── LLM_MEMORY.md                 ← 本專案進度與記憶（會衰減層）← 你在這
├── COMPONENT_MAP.md              ← 長期知識庫（不衰減層）
├── ARCHIVE.md                    ← 歷史過時/久遠記憶封存庫
├── 修憲提案.md                   ← 常駐：憲法與 Playbook 未拍板點子／待裁提案收集籃（目前清空）
├── 憲法候選議題-宣告未驗證.md     ← 已結案事證材料（D29～D33）
├── UserPersonalizedMemory/       ← 使用者個人化記憶（2026-10-28 自 AndyLee18_Personal_Resume 搬入）
├── LLM_Skills/PLAYBOOK.md        ← 外部 LLM 工具／技能／記憶架構參考目錄
├── tests/                        ← 回歸測試與端對端導入測試套件
└── src/
    ├── AI_AGENT_Playbook_Online.md ← 【交付物】線上版：目標專案有用 git（v14）
    └── AI_AGENT_Playbook_LOCAL.md  ← 【交付物】本地版：目標專案完全不用 git（v8）
```

### B3. 已定案設計細節

#### P1. Review Loop（交接日誌審閱提示）— 已定案
- **觸發時機**：異動到 `LLM_MEMORY.md`、`README.md`、`ARCHIVE.md` 以外的檔案（含 `COMPONENT_MAP.md` 與外移子檔）時觸發。
- **標記方式**：直接在〈交接日誌〉本筆條目的「完成了什麼」寫清楚改了什麼、為何改（僅留一行，「為什麼這樣決定」進 `COMPONENT_MAP.md`）；並在「下一個 agent 該做什麼」開頭明確寫「本次改動需要審閱：<具體要檢查什麼/風險點>」。
- **接手 agent 義務**：讀到「需要審閱」時，先扮演 Code Reviewer，用 `git diff <交接基準 commit>..HEAD` 檢視上一手完整異動並核對檢查點（單一 `new session` 可一次批次審結多筆）；需人類決議時依 §5 採逐條／選項編號極簡呈現。
- **禁止左手審右手** (D8)：嚴禁在未清空之同一 `context` 自審剛交異動（亦禁派 `subagent` 代審）；`/clear` 完全清空 `context`（非 `/compact`）重讀三檔獨立起手視同 `new session`；支援使用者事後簽結與事前豁免雙軌結案（D34）。

#### P2. Git Hooks 強制約束 — 已定案
- `commit-msg` hook：驗證 commit 訊息符合 `[plan/build/maintain/takeover]` 格式（放行 `Merge/Revert/fixup!/squash!`）。
- `pre-commit` hook：檢查 staged 檔案是否包含管轄的 `LLM_MEMORY.md`，沒有則硬擋；搭配 §0 接手環境自檢 `core.hooksPath`（D29/D35/D36 防空設）。

#### P3. Playbook 版本化（分支C）— 已定案
- 版本號整數 (Online目前 v14 / LOCAL目前 v8)，`<!-- Playbook-Version: N -->` 嵌在模板1第一行。
- 分支 C 依版本紀錄升級，`AGENTS.md` 走覆蓋制，`LLM_MEMORY.md` 只追加不改寫。

### B4. 專案技術脈絡（建置／測試指令）

| 項目 | 內容 |
|------|------|
| 建置指令 | 無（純文件專案） |
| **測試指令** | `sh tests/run_hook_tests.sh`（於 repo 根目錄執行）<br>`sh tests/run_e2e_playbook_tests.sh`（於 repo 根目錄執行） |
| 測試涵蓋範圍 | 模板 6 兩支 Git Hook、前提缺失自檢與防空設 44 項情境 + 兩份 Playbook 分支 A/B/C 端對端導入 9 項情境 |

---

## C. 短期目標（本週）

<<<<<<< HEAD
- [x] 依已審結之 `修憲草案.md`（Online v14／LOCAL v8 定稿與 §3 同步清單）執行升版、實跑雙測試套件，並於升版當次 commit 一併 `git rm 修憲草案.md` 及清除三檔目錄樹殘留行
- [x] 完成全 12 倉（35 處 `AGENTS.md`）Online v14 同步佈署（各倉均已 commit、未 push；待 `new session`／使用者審結）
=======
- [ ] 待新 `session` 重審通過 `修憲草案.md`（含 `2A`／`4A`／`5A`）並獲使用者明示開工後，依 §3 同步清單執行 Online v14／LOCAL v8 升版、新增 `scripts/check_hooks.sh`、實跑雙測試套件，並於升版審結後 `git rm 修憲草案.md`
>>>>>>> origin/main

---

## D. 中期目標（本月）

- [ ] 引入建置微迴圈 (Micro-Loop) 規範（11-18 裁示暫緩待議）
- [ ] 補充 Playbook B-Step 2 掃描對照表（11-18 裁示暫緩待議）

---

## E. 長期目標

- [ ] 支援多 LLM 生態的分化規則（11-18 裁示暫緩待議）

---

## F. 交接日誌

<<<<<<< HEAD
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

### 2026-11-24 13:51 [build] 使用工具: Antigravity (Gemini 4 Argon)

- 完成了什麼: 依 §2.1 審結 `53c14fd..c29c36b`（`修憲草案.md`／`修憲提案.md` 複審修訂 `1A`～`5A`＋`6A` 與 F→G 壓縮）**通過**，覆蓋交接基準為 `c29c36b`：確認 §0 明訂 `§2.1 審閱`、補本輪系統 `metadata`（須含本機時分，否則用指令）與 `（隨實況更新）`、§2.1 排除 `/compact` 去重、§3 補 Online L153 後半句並改升版同次 `git rm` 與清三檔目錄樹；F→G 壓縮 4 筆舊日誌無遺失知識，未動憲法／`src/`／`tests/`。
- 驗證方式: `hooksPath=scripts/hooks`；`git diff 53c14fd..c29c36b -- AGENTS.md src/ tests/` 空；`python3` 驗 Online `10191 B`/89 行、LOCAL `8057 B`/82 行、§3 行號全符、F 區 `< 10 KB`、本筆 `< 1200 B`。
- 下一個 agent 該做什麼: 待使用者明示開工後，依 `修憲草案.md` §2／§3 執行 Online v14／LOCAL v8 升版、雙套件驗證及同次 `git rm 修憲草案.md`（純更新本檔免審；未獲明示禁動憲法／`src/`／`tests/`）。
- 地雷警告: 本倉未 push；升版同次 commit 須 `git rm 修憲草案.md` 並清三檔目錄樹。

### 2026-11-24 13:47 [build] 使用工具: Antigravity (Gemini 4 Neon)

- 完成了什麼: 複審 `修憲草案.md`（Online v14／LOCAL v8）並依拍板 `1A`～`5A`＋`6A` 修訂 `修憲草案.md` 與 `修憲提案.md`（未開工，未動憲法／`src/`／`tests/`）：§0 明訂 `§2.1 審閱`、補 `metadata` 須含本機時分退路與 `（隨實況更新）`；§2.1 排除 `/compact` 並去重；§3 補 Online L153 後半句並改升版同次 `git rm` 與清三檔目錄樹；覆蓋基準 `53c14fd` 並壓縮 11-20 四筆舊日誌入〈G〉。為何改：補邊界歧義並免清理二次審閱。
- 驗證方式: `hooksPath=scripts/hooks`；`git diff -- AGENTS.md src/ tests/` 空；`python3` 驗 Online `10191 B`/89 行、LOCAL `8057 B`/82 行、§3 行號全符、F 區 `< 10 KB`、本筆 `< 1200 B`。
- 下一個 agent 該做什麼: 本次改動需要審閱：以 `git diff 53c14fd..HEAD` 核對 `修憲草案.md`／`修憲提案.md`（`1A`～`5A`、雙版一致與 §3）及 F→G 壓縮，確認未動憲法／`src/`／`tests/`。等待 `new session`／新工具審閱（或使用者簽結）與明示開工。
- 地雷警告: 本倉未 push；依 §2.1 本 `session` 禁自審。
=======
### 2026-11-23 16:46 [build] 使用工具: Antigravity

- 完成了什麼: 依決議將 12 行政區稽核 `2A`/`4A`/`5A` 併入 `修憲草案.md`（Online v14／LOCAL v8；`2B`/`3B` 不改）：①Online §2 `[takeover]` 限本目錄、§2.1 改 `git diff <基準>..HEAD -- <本目錄>`；②Online §4 明訂 CI Bot 純資料檔豁免（不動 hook）；③雙版 §0 補 `LLM_MEMORY` 整檔 16 KB 防膨脹，§3 補 L316、`README`/本檔與 `scripts/check_hooks.sh`。覆蓋基準 `53c14fd`，壓縮 11-20 13:56/14:16 入〈G〉。為何改：補跨區缺口一次升版。
- 驗證方式: `hooksPath=scripts/hooks`；`git diff 53c14fd..HEAD -- AGENTS.md src/ tests/` 空；`python3` 驗 Online `10749 B`/90 行、LOCAL `8244 B`/83 行、§3 行號吻合、F 區 `< 10 KB`、本筆 `< 1200 B`。
- 下一個 agent 該做什麼: 本次改動需要審閱：以 `git diff 53c14fd..HEAD` 核對 `修憲草案.md`（12 項定案、`2A`/`4A`/`5A` 雙版一致、§3 行號）且未動憲法／`src/`／`tests/`。等待 `new session`（或 `/clear`）重審。
- 地雷警告: 僅本地提交未 `push`；依 §2.1 本 `session` 禁自審；未獲明示禁動憲法／`src/`／`tests/`。
>>>>>>> origin/main

### 2026-11-21 16:28 [build] 使用工具: Antigravity (Gemini 4 Argon)

- 完成了什麼: 依「幫我全推」完成 `/Users/leeandy/Github` 全 12 倉遠端同步：(1) `taiwan_web_cam` Rebase `e1f3a7b` 並推送 `04f8b9e`（`3ba8492`）；(2) `Development_Learning_Notes` Rebase `d552504` 並推送 `c26f607`（`064fe6f`）；(3) 本倉 Merge `db38d2a`（保留 09:37 日誌與本機 `0f248bd..5c12646` 14 筆修憲草案審結紀錄）後推送 `origin/main`；覆蓋交接基準為 `5c12646`。
- 驗證方式: 全 12 倉 `git status -sb` 均與 `origin/main` 同步（無 `ahead`/`behind`）；`python3` 驗本檔無衝突標記、F 區 `< 10 KB`、本筆 `< 1200 B`。
- 下一個 agent 該做什麼: 待使用者明示開工後，依 `修憲草案.md` §2／§3 執行 Online v14／LOCAL v8 升版與雙套件驗證（純更新 `LLM_MEMORY.md` 免審；未獲明示禁動 `AGENTS.md`/`src/`/`tests/`）。
- 地雷警告: 升版審結後須 `git rm 修憲草案.md`；`CLI_IDE_Setting/SSH 斷線後保持 LLM 運作.md` 為既有刻意保留之未追蹤檔，勿誤加。

### 2026-11-21 09:37 [build] 使用工具: Antigravity

- 完成了什麼: 依「全推」盤點 `/home/winbug3/GitHub/` 全 12 倉：(1) 推送 `Development_Learning_Notes` `c829a25..d552504` 至 `origin/main`；(2) 其餘 10 倉（含 `buswatch` 雙分支與 3 倉 tag）原已同步，本倉記錄後同步推送；(3) `taiwan_web_cam` 無本機待推提交、落後遠端 `3de418e`（未推未拉）；覆蓋基準 `f173421`。
- 驗證方式: 12 倉 `git push --dry-run`、3 倉 `--tags`、`buswatch --all` 核對；`Development_Learning_Notes` `push` 輸出 `c829a25..d552504 main -> main`；`core.hooksPath=scripts/hooks`；F 區 `< 10 KB`、本筆 `< 1200 B`。
- 下一個 agent 該做什麼: 待指示是否拉取 `taiwan_web_cam`（`86533ca`→`3de418e`），或續辦 `UserPersonalizedMemory/` §6 裁定（純更新 `LLM_MEMORY.md`，無新待審）。
- 地雷警告: 接手自檢本倉原 `core.hooksPath` 空，已設 `scripts/hooks` 並 `chmod +x`；`taiwan_web_cam` 落後未拉；`buswatch` 有未追蹤 `data/*.log`、`Development_Learning_Notes` 有 `web/__pycache__/`；不動 `~/github/`。

### 2026-11-20 17:05 [build] 使用工具: Antigravity (Gemini 4 Argon)

- 完成了什麼: (1) 依 §2.1 審結 `d5db417..92ece6c`（拆 `修憲提案.md`／`修憲草案.md` 與 Online v14／LOCAL v8 定稿）**通過**，覆蓋交接基準為 `92ece6c`：`1A`～`7A` 全到位（禁 `subagent` 代審、`/clear` 清空 `context` 重讀三檔消歧義、補「缺則補」、改「唯讀」、§2 留三列點、雙版 `10131 B`/89 行與 `7997 B`/82 行），§3 22 處行號全吻合且未動憲法／`src/`／`tests/`；(2) 依 §0 壓縮 11-18 四筆舊日誌入〈G〉（D36 已存 `COMPONENT_MAP.md`）。
- 驗證方式: `hooksPath=scripts/hooks`；`git diff d5db417..92ece6c -- AGENTS.md src/ tests/` 空；`python3` 驗雙版行數／位元組、§3 22 處行號、`COMPONENT_MAP.md` `< 16 KB`、F 區 `< 10 KB`、本筆 `< 1200 B`。
- 下一個 agent 該做什麼: 待使用者明示開工後，依 `修憲草案.md` §2／§3 執行 Online v14／LOCAL v8 升版與雙套件驗證（純更新 `LLM_MEMORY.md` 免審；未獲明示禁動 `AGENTS.md`/`src/`/`tests/`）。
- 地雷警告: 全 12 倉未 push；升版審結後須 `git rm 修憲草案.md`。

### 2026-11-20 16:59 [build] 使用工具: Antigravity

- 完成了什麼: 依拍板採納 `1A`～`7A`＋`A2`＋`C1`：(1) 移除 `AGENTS下次要改的清單.md`，拆為常駐 `修憲提案.md` 與一次性 `修憲草案.md`（升版後 `git rm`），同步 `COMPONENT_MAP.md` §1、`README.md` 與本檔〈B2/C〉；(2) `修憲草案.md` 補 7 項修訂（禁 `subagent`、消 `/clear` 歧義、§3 同步清單、雙版行數、改唯讀、補缺則補、§2 三列點）；覆蓋基準 `d5db417`，未動憲法／`src/`／`tests/`。為何改：補缺口並分離提案／草案。
- 驗證方式: `git diff d5db417..HEAD -- AGENTS.md src/ tests/` 空；`python3` 驗 Online `10131 B`/`89 行`、LOCAL `7997 B`/`82 行`、§3 22 處行號全符、`COMPONENT_MAP` `<16 KB`、F 區 `<10 KB`、本筆 `<1200 B`。
- 下一個 agent 該做什麼: 本次改動需要審閱：以 `git diff d5db417..HEAD` 核對 `修憲提案.md`、`修憲草案.md`（`1A`～`7A`、雙版一致、§3 清單）與 `COMPONENT_MAP.md`/`README.md` 同步，未動 `AGENTS.md`/`src/`/`tests/`。等待新模型審閱與明示開工。
- 地雷警告: 全 12 倉未 push；依 §2.1 本 `session` 禁自審。

<<<<<<< HEAD
=======
### 2026-11-20 16:50 [build] 使用工具: Antigravity

- 完成了什麼: 依 §2.1 審閱 `79f4d71..4be2cc1`（v14／v8 定稿草案），結論：**不通過**（禁自改，留基準 `79f4d71` 並下壓入〈阻塞點〉）。未動 `AGENTS.md`/`src/`/`tests/`，但有 4 缺口：(1) §2.1「同 `context` 之 `subagent`」開獨立 `context` 代審後門；(2) `/clear`「換模型或重讀三檔」`或` 字歧義；(3) `4be2cc1` 誤刪同步註記，漏模板 2／`HOWTO.md`／Playbook 8 處衝突與 §5 錯指；(4) L29／L149 誤報 Online `82 行`（實 `86 行`）。另 3 潤飾詳回覆。
- 驗證方式: `hooksPath=scripts/hooks`；`git diff 79f4d71..HEAD --name-only` 僅清單與本檔；`python3` 驗 Online `10112 B`/`86 行`、LOCAL `7981 B`/`82 行`、8 處錯指、F 區 `< 10 KB`、本筆 `< 1200 B`。
- 下一個 agent 該做什麼: 停手待使用者裁示 4 缺口與 3 潤飾修法，拍板後再修草案送新審（純改本檔免審；未獲明示禁動憲法／`src/`／`tests/`）。
- 地雷警告: 全 12 倉未 push；基準留 `79f4d71`。

### 2026-11-20 16:42 [build] 使用工具: Antigravity

- 完成了什麼: (1) 依 §2.1 審結 `f173421..79f4d71` 通過並覆蓋基準為 `79f4d71`（`cc4057e`）；(2) 依決議將獲准 6 項（`0A`/`1A`/`2A`/`5A` 清 §0 表併 §5/`6A 前半`/`8A`）及 `Argon #1～#4` 裁定（`1A` 純問答免自檢交接、`2A` 衝突濃縮、`3` `/clear` 換模型視同 `new session` 且禁同 `context` `subagent` 代審、`4A` 留編碼聲明）整併入 `AGENTS下次要改的清單.md` v14／v8 草案；未動 `AGENTS.md`/`src/`/`tests/`。為何改：完成 v14/v8 定稿草案。
- 驗證方式: `git diff 79f4d71..HEAD --name-only` 僅含該清單與 `LLM_MEMORY.md`；`python3` 驗 Online v14 草案 `10112 B`（82 行）、F 區 `< 10 KB`、本筆 `< 1200 B`。
- 下一個 agent 該做什麼: 本次改動需要審閱：以 `git diff 79f4d71..HEAD` 核對 `AGENTS下次要改的清單.md` v14／v8 草案（含 `/clear` 換模型視同 `new session` 等 9 項）雙版一致無損紅線，未動 `AGENTS.md`/`src/`/`tests/`。等待 `new session`（或 `/clear` 換模型）審閱與明示開工。
- 地雷警告: 全 12 倉皆未 push；依 §2.1 本 `session` 禁自審。

>>>>>>> origin/main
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
> 2026-11-20 壓縮 2026-11-18 15:07～19:39 八筆已結案舊日誌：
> - 11-18 15:07～15:37 經兩輪獨立審閱修補草案 2/3/5 及 4 缺口＋4 優化、術語純英文化與 §2.1 人類決議規範，終審通過 `7ceae3a..2823b5e`。
> - 11-18 15:58～19:39 完成本倉 Online v13／LOCAL v7 升版、獨立倉 `scripts/hooks/`＋`.gitattributes` 整備、雙測試套件（44/44、9/9 PASS）及全 12 倉共 35 處 `AGENTS.md` Online v13 同步 commit，並由使用者簽結 `2823b5e..4c18594`（D36 與整備細節已存 `COMPONENT_MAP.md` §2～§4）。
> 2026-11-24 壓縮 2026-11-20 13:56～16:50 四筆已結案舊日誌：
> - 11-20 13:56～16:50 清理 C/D/E 目標僅留 3 項待議（已存 `COMPONENT_MAP.md` §2）、匯整人類決議極簡編號化與 NEON/Argon 提案成 v14／v8 初版定稿草案，初審 `79f4d71..4be2cc1` 抓出 4 缺口（均已於 16:59 修補並於 17:05 拆檔審結）。

<<<<<<< HEAD
<!-- 專案技術脈絡（建置指令、測試指令、程式碼慣例）自 v10 起一律記載於同目錄的 COMPONENT_MAP.md（見 AGENTS.md §0）。 -->
=======
> 2026-11-23 壓縮 2026-11-20 13:56～14:16 兩筆已結案舊日誌：
> - 11-20 13:56～14:16 清理〈C/D/E〉已完成項並收斂人類決議編號化與 `[NEON 自提議案 #1～#8]`（16:27 審結，後續定稿見 `修憲草案.md`）。

<!-- 專案技術脈絡（建置指令、測試指令、程式碼慣例）自 v10 起一律記載於同目錄的 COMPONENT_MAP.md（見 AGENTS.md §0 與 §5）。 -->
>>>>>>> origin/main
