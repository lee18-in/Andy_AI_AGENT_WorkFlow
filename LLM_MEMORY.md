# LLM_MEMORY.md — 工作記憶（本專案用）

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態

- 目前階段: build
- 最後更新: 2026-10-28 10:28 / 當時階段: build
- 交接基準 commit: 52b12eb [build] 更新秀水網路拓撲架構圖：補充 Wi-Fi SSID AIH 設備清單
- 進行中任務: `AGENTS下次要改的清單.md` 已寫並初審，待新 session 審過再改憲法與兩份 Playbook。D 區微迴圈、B-Step 2 仍未做。
- 阻塞點: 無。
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
| D5 | Review Loop 只在異動 `LLM_MEMORY.md`/`README.md` 以外的檔案時觸發審閱 | 避免拖慢日常 LLM_MEMORY/README 等內部記錄性 commit 的節奏 | 已定案 |
| D6 | Git Hook 腳本做成第 6 份範本，隨 Playbook 一起匯出給所有匯入的專案 | 使用者要求全面推行約束力，而非僅供本專案內部驗證 | 已定案 |
| D7 | `pre-commit` 偵測到本次 commit 未包含 `LLM_MEMORY.md` 時完全硬擋，不留例外通道 | 使用者要求嚴格執行，避免例外慢慢變成慣例 | 已定案 |
| D8 | Review Loop 禁止同一個 session/對話自己審閱自己剛寫的待審閱異動 | 使用者明確拒絕左手審右手的假審閱 | 已定案 |
| D9 | Review Loop 的「待審閱」標示改用交接日誌條目文字描述 | 避免額外的 commit 標籤與獨立欄位成為多餘形式主義 | 已定案 |
| D10 | AI_AGENT_WorkFlow 自我實踐 (dogfooding) 採用 Review Loop + Git Hook | `.git` 是整個 monorepo 共用的，`pre-commit` 限定本專案路徑 | 已定案 |
| D11 | Playbook 版本號採用簡單整數 (v1, v2...) | 直覺分辨新舊版，嵌在 AGENTS.md 開頭第一行 | 已定案 |
| D12 | AGENTS.md 採整份覆蓋制，LLM_MEMORY.md 只追加不改寫 | 保障目標專案既有任務資料不遺失，且憲法規則一致 | 已定案 |
| D13 | AGENTS.md §5「技術脈絡」移至 LLM_MEMORY.md〈E. 專案技術脈絡〉 | 憲法零例外，變動性高的技術細節回歸 LLM_MEMORY 管理 | 已定案 |
| D14 | 交付 Playbook 拆為兩份變體：`Online` (Git) 與 `LOCAL` (無 Git) | 滿足純本地無 Git 專案需求，避免污染 GitHub | 已定案 |
| D15 | 本地版定義：完全不使用 Git 的純資料夾架構 | 使用 Git 但不接遠端的專案直接套用 Online 版即可 | 已定案 |
| D16 | 本地版模板總數維持六份，改用 `_handover/HOWTO.md` 手冊代替腳本 | 跨平台無執行環境依賴，Agent 即跨平台 Runtime | 已定案 |
| D17 | 交接程序兩層分工：AGENTS.md 寫規則，HOWTO.md 寫步驟 | 憲法保持規範性，細節可隨實況演進而不改動憲法 | 已定案 |
| D18 | 快照不設保留上限，Agent 不自動刪除舊快照 | 避免誤刪唯一還原點，多留幾份成本低於刪錯成本 | 已定案 |
| D19 | 排除清單放 LLM_MEMORY E 區，`_handover/` 為硬規則排除 | 防止快照無限遞迴指數成長 | 已定案 |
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
| D34 | §2.1 雙軌結案（使用者簽結）、批次審閱、待審堆積軟性提醒、待審下壓保護与 `ARCHIVE.md` 免審 | 解決使用者看過卻因未開新 session 導致待審無限堆積與下壓漏審問題 | 已定案（v11 / LOCAL v5） |

### B2. 文件結構

```
Development_Learning_Notes/       ← .git 在這一層(整個 monorepo 共用)
├── scripts/hooks/pre-commit      ← 自我實踐(D10)：路徑限定，只管 AI_AGENT_WorkFlow/ 底下的 commit
├── scripts/hooks/commit-msg      ← 自我實踐(D10)：檢查 commit 標籤格式，全 repo 適用
└── AI_AGENT_WorkFlow/  ← 正常開發專案
    ├── README.md       ← 說明專案結構與兩份交付 Playbook
    ├── AGENTS.md       ← 本專案工作規則(已含 §2.1 Review Loop)
    ├── CLAUDE.md       ← @./AGENTS.md
    ├── GEMINI.md       ← @./AGENTS.md
    ├── LLM_MEMORY.md   ← 本專案進度與記憶 ← 你在這
    ├── ARCHIVE.md      ← 歷史過時/久遠記憶封存庫
    └── src/
        ├── AI_AGENT_Playbook_Online.md ← 【交付物】線上版：目標專案有用 git
        └── AI_AGENT_Playbook_LOCAL.md  ← 【交付物】本地版：目標專案完全不用 git
```

### B3. 已定案設計細節

#### P1. Review Loop（交接日誌審閱提示）— 已定案
- **觸發時機**：異動到 `LLM_MEMORY.md`、`README.md` 以外的檔案時觸發。
- **標記方式**：直接在〈交接日誌〉本筆條目的「完成了什麼」寫清楚改了什麼、為何改；並在「下一個 agent 該做什麼」開頭明確寫「本次改動需要審閱：<具體要檢查什麼/風險點>」。
- **接手 agent 義務**：讀到「需要審閱」時，先扮演 Code Reviewer，用 `git diff <交接基準 commit>..HEAD` 檢視上一手完整異動並核對檢查點。
- **禁止左手審右手** (D8)：寫下待審閱的同一 session 不得審閱自己剛寫的異動。

#### P2. Git Hooks 強制約束 — 已定案
- `commit-msg` hook：驗證 commit 訊息符合 `[plan/build/maintain/takeover]` 格式。
- `pre-commit` hook：檢查 staged 檔案是否包含管轄的 `LLM_MEMORY.md`，沒有則硬擋。

#### P3. Playbook 版本化（分支C）— 已定案
- 版本號整數 (Online目前 v11 / LOCAL目前 v5)，`<!-- Playbook-Version: N -->` 嵌在模板1第一行。
- 分支 C 依版本紀錄升級，`AGENTS.md` 走覆蓋制，`LLM_MEMORY.md` 只追加不改寫。

### B4. 專案技術脈絡（建置／測試指令）

| 項目 | 內容 |
|------|------|
| 建置指令 | 無（純文件專案） |
| **測試指令** | `sh AI_AGENT_WorkFlow/tests/run_hook_tests.sh`（於 repo 根目錄執行）<br>`sh AI_AGENT_WorkFlow/tests/run_e2e_playbook_tests.sh`（於 repo 根目錄執行） |
| 測試涵蓋範圍 | 模板 6 兩支 Git Hook 40 項情境 + 兩份 Playbook 分支 A/B/C 端對端導入 9 項情境 |

### B5. Playbook v11（Online v11／LOCAL v5）條文與複審結論（已定案並實作）

> 來源：2026-10-22 對照 `LLM_Skills/PLAYBOOK.md`（pstack 原則／劇本、TencentDB Agent Memory L0–L3 分層）、`憲法候選議題-宣告未驗證.md`（D29～D33），以及使用者痛點「自己看過沒問題就繼續加新內容，未叫其他 LLM 審導致待審一直累積」。先由同一串對話整理 16 項提案，再於同串對話切換模型（Gemini 4 Argon）完成初審除錯，留待全新 session 複審與使用者宣告 `plan` 階段後實作。

#### 一、原始 16 項提案與初審發現的 6 個問題

1. **【真漏洞 1】原提案 #4「依檔案類型分流：只有憲法、hook、會執行的程式、刪檔、改 git 歷史才必須換新對話審；筆記、目錄、封存、記憶搬移使用者看過就能關」**
   - **問題**：純文件專案（如本專案 `AI_AGENT_WorkFlow`）的核心交付物是 `src/AI_AGENT_Playbook_Online.md` 與 `LOCAL.md`，屬 `.md` 文件而非可執行程式或 `AGENTS.md` 本身；若照字面分流，改壞核心交付物竟免強制審閱。且讓 AI 自行判斷「筆記 vs 規格」，極易被 AI 從寬認定為筆記而跳過審閱。
   - **初審修正**：**觸發不放寬，結案放寬**——不採 #4（不讓 AI 猜檔案性質），維持現行「除 `LLM_MEMORY.md`、`COMPONENT_MAP.md`、`README.md`、`ARCHIVE.md` 外預設皆觸發待審」，但採納 #3（使用者說一句「看過結案」即正式結案），無灰色地帶。
2. **【真漏洞 2】原提案 #11「開頭英文與 §4 中文語言規定重複，留一處即可」**
   - **問題**：`LLM_MEMORY.md` 第 15 行與 `Playbook_Online.md` v9 版本紀錄明載，檔頭 `> - **Language and Encoding Standards**: ...` 是為了解決 Cursor 等編輯器載入時重複編碼偵測才特別加在第一行的，刪掉會退化回 v8 前的舊 bug。
   - **初審修正**：**保留檔頭英文標記不動**；僅精簡 §4 重複的中文語言條文、統一全形標點，並於 §0 第一句補上 `COMPONENT_MAP.md`。
3. **【真漏洞 3】原提案 #5「必須換人審的同時最多留 2 筆，滿了先清再寫新的」**
   - **問題**：使用者常多線並行（Zorin、UVC、秀水、R9 等），現場調校硬體／網路時需立即 commit 保存現場；若因掛滿 2 筆待審就硬擋新 commit，會卡死日常紀錄。
   - **初審修正**：改為**軟性提醒**——接手時若發現未結案待審達 2 筆以上，agent 必須在開頭主動提醒使用者是否當場簽結（「看過結案」）或另開新對話審閱，但**不硬性阻擋本次工作提交**。
4. **【冗餘 1】原提案 #1（接手自檢 `core.hooksPath`）與 #2（D31：`LLM_MEMORY.md` A 區新增〈約束層狀態〉欄）重複**
   - **問題**：只要 #1 入憲（§0 規定接手必跑 `git config --get core.hooksPath`，未設即設為 `scripts/hooks`），每次接手都會自動確保生效；A 區再留一個手動維護的狀態欄只會淪為複製貼上的形式主義，且增加模板 2 長度。
   - **初審修正**：**採 #1、不採 #2（否決 D31）**，並於實作時一併移除本檔 A 區試行的〈約束層狀態〉欄。
5. **【冗餘 2】原提案 #13（D33：隨 Playbook 交付〈跨專案已知陷阱清單〉）定位不合**
   - **問題**：所列 `.gitignore` 不支援引號、`venv*/`、`.DS_Store` 屬通用 Git／Python 常識，放進交接工作流會變成大雜燴；唯一與工作流相關的「`core.hooksPath` 不隨 clone 帶走」已由 #1 從根源自動修復。
   - **初審修正**：**不採 #13（否決 D33）**。
6. **【實作必踩坑】原提案 #14（LOCAL 版同步更新）的版本落差**
   - **問題**：`src/AI_AGENT_Playbook_Online.md` 已於 2026-09-14 升至 v10（引入 `COMPONENT_MAP.md` 三層架構、10KB 門檻、1200 bytes 上限），但 `src/AI_AGENT_Playbook_LOCAL.md` 仍停在 v4（兩層架構，尚無 `COMPONENT_MAP.md`）。
   - **初審修正**：更新 LOCAL 版時，必須**先補齊 v10 的三層架構規範，再疊加本次新條文**，一併升級為 LOCAL v5。

#### 二、初審修正後的最終候選清單（供新 session 複審與使用者拍板）

| 編號 | 決策方向 | 具體條文與改動內容 | 對應來源 |
|------|----------|--------------------|----------|
| **#1** | **採納** | **§0 接手環境自檢**：接手時執行 `git config --get core.hooksPath`，若為空則立即執行 `git config core.hooksPath scripts/hooks` 與 `chmod +x scripts/hooks/*`，並在當次交接日誌〈地雷警告〉記一筆（註：若值已為 Cursor Cloud Agent 的 `agent-hooks` 則不覆寫）。 | D29 / `prove-it-works` |
| **#3 + #6** | **採納** | **§2.1 雙軌結案與批次審閱**：增列「使用者簽結」為正式結案管道——使用者於對話中明示「這筆我看過，結案」（或同義語），agent 於日誌記錄時間與「使用者已審閱結案」並自阻塞點移除，效力等同新 session 審閱通過（與「未看先豁免」區分）。另明文規定「單一新對話可一次審結多筆待審」。 | 解決待審堆積痛點 |
| **#5（修正）** | **改軟性提醒** | **§2.1 待審堆積提醒**：接手時若未結案之「需要審閱」達 2 筆以上，agent 開頭須主動列出並詢問使用者是否當場簽結，但不硬擋當次提交。 | 解決待審堆積痛點 |
| **#7** | **採納** | **§2.1 免審清單擴充**：免觸發審閱之純記憶／文件維護清單，由 `LLM_MEMORY.md`、`COMPONENT_MAP.md`、`README.md` 擴充加入 `ARCHIVE.md`。 | `laziness-protocol` |
| **#8** | **採納** | **交接日誌必填〈驗證方式〉**：日誌結構於「完成了什麼／下一個 agent 該做什麼／地雷警告」外，新增必填欄「驗證方式:」（未驗證須明寫「未驗證」；凡宣告某機制／忽略規則已啟用，須附實際指令輸出，如 `git check-ignore -v`）。 | D30 / `prove-it-works` |
| **#9** | **採納** | **待審下壓保護**：〈交接日誌書寫規範〉增列「追加新條目前，若原最上方條目含未結案之『需要審閱』，必須先將該待審項目（含基準 commit 範圍）抄入 A 區〈阻塞點〉，始得插入新條目」。 | 事證三防漏 |
| **#10** | **採納** | **長期地雷分流**：〈交接日誌書寫規範〉補半句「地雷警告若屬長期有效的環境隱性條件或跨次踩坑事實，同樣須寫入 `COMPONENT_MAP.md`，日誌僅留一行指路」。 | TencentDB L1 Atom |
| **#11（修正）** | **採納** | **文字整理（保留檔頭英文）**：保留檔頭英文 `Language and Encoding Standards` 不動；§0 第一句改為「先讀本目錄的 `LLM_MEMORY.md` 與 `COMPONENT_MAP.md`」；刪除 §4 重複的中文語言條文；全文統一全形標點。 | 文字精簡 |
| **#14A** | **採納（含複審補正）** | **雙變體同步升版**：`AGENTS.md` 與 `src/AI_AGENT_Playbook_Online.md` 升至 **v11**；`src/AI_AGENT_Playbook_LOCAL.md` 補齊 v10 三層架構＋本次通用條文（#3/#5/#6/#7/#8/#9/#10/#11），升至 **v5**。<br>⚠️ **2026-10-22 複審補充 2 項實作必改細節**：<br>① **模板 2（`LLM_MEMORY.md`）與導入步驟同步對齊三層架構**：Online v10 升級時僅改了模板 1 §0/§5 指向 `COMPONENT_MAP.md`，但模板 2 底部仍殘留〈E. 專案技術脈絡〉，且 A-Step 1/3、B-Step 2/3/4、C-Step 3 仍寫搬往 `LLM_MEMORY.md` E 區；Online v11 與 LOCAL v5 必須同步修正模板 2 與分支步驟（LOCAL 版「快照額外排除項目」亦須明訂放 `COMPONENT_MAP.md` 或保留於 E 區並統一指路）。<br>② **C-Step 1 內文版本號範例同步**：Online 版第 154 行與 LOCAL 版第 168 行仍寫 `online 目前 v7、local 目前 v2`，升版時須一併更新或改為不寫死版號。 | 版本同步 |
| **#15A** | **採納** | **補前提缺失測試**：`tests/run_hook_tests.sh` 新增「未設 `core.hooksPath` 時違規 commit 會通過（證明保護未開）」與「啟用後攔截」之對照測試。 | D32 |
| **#2 / #4 / #12 / #13** | **不採納** | 不加 A 區〈約束層狀態〉欄（#2，並移除本檔試行欄）、不讓 AI 依檔案類型自判免審（#4）、不放寬同對話自審限制（#12）、不另建跨專案陷阱清單（#13）。 | 初審剔除 |
| **#16** | **脫鉤處理** | 三個 repo 歷史中殘留之 128.5 MB 是否 rewrite history，屬獨立專案維運決定，不綁定 v11 憲法改版。 | 議題分離 |

---

## C. 短期目標（本週）

- [x] 重構 AGENTS.md（改為正常專案邏輯）
- [x] 建立 LLM_MEMORY.md（替代 PLAYBOOK_MEMORY.md）
- [x] 更新 README.md（說明雙層結構）
- [x] 引入 Review Loop 與 Git Hooks 強制約束
- [x] Playbook 拆分為 Online (v9) 與 LOCAL (v4) 兩套獨立變體
- [x] 建立完整測試套件 (`run_hook_tests.sh` 36/36 PASS, `run_e2e_playbook_tests.sh` 9/9 PASS)
- [x] 執行 `LLM_MEMORY.md` 防膨脹減重維護，將久遠無效記憶整理封存至 [`./ARCHIVE.md`](file:///C:/git/Development_Learning_Notes/AI_AGENT_WorkFlow/ARCHIVE.md)

---

## D. 中期目標（本月）

- [x] 修正 Online 版兩個致命 bug (B1 Merge/Revert 白名單 / B2 巢狀管轄)
- [x] 評估並回寫本地版缺陷至 Online 版
- [x] 修復模板 2「最新 commit」欄位自我指涉死結（更名為交接基準 commit）
- [ ] 引入建置微迴圈 (Micro-Loop) 規範
- [ ] 補充 Playbook B-Step 2 掃描對照表

---

## E. 長期目標

- [ ] 支援多 LLM 生態的分化規則
- [x] Playbook 版本管理與相容性檢查（Online v9 / LOCAL v4）
- [ ] 累積典型專案導入套案

---

## F. 交接日誌

### 2026-10-28 10:28 [build] 使用工具: Cursor Grok 4.7

- 完成了什麼: 新增 `AGENTS下次要改的清單.md`（九條，同對話初審後改寫）。未改 `AGENTS.md` 與 `src/`。要點在清單：刪贅字排後、`ARCHIVE` 改認檔案位置、缺地圖先確認目錄再建空殼、為何改劃界、同一輪接手、對人訂正只限本輪回答、hooksPath 僅 online、新地雷條目先下壓、兩筆以上只多問一句且 LOCAL 分開寫。
- 驗證方式: `git diff -- AI_AGENT_WorkFlow/AGENTS.md` 無輸出；`git config --get core.hooksPath` 為 `scripts/hooks`。未動 `src/`，未跑測試。
- 下一個 agent 該做什麼: 本次改動需要審閱：清單九條是否與憲法及 Online／LOCAL 差異一致（對人訂正範圍、LOCAL「不硬擋交接」）。審過前不要改憲法與 `src/`。
- 地雷警告: 無。

### 2026-10-22 11:05 [build] 使用工具: Cursor Gemini 4 Argon

- 完成了什麼: (1) 全新 session 批次審結 A 區 6 項舊阻塞點並建 `COMPONENT_MAP.md`；(2) `$env:TEMP` 沙箱模擬驗證通過；(3) 正式產出第 11 版 `AGENTS.md`，同步升級 `AI_AGENT_Playbook_Online.md`（v11）、`AI_AGENT_Playbook_LOCAL.md`（v5）、`tests/run_hook_tests.sh`（加第 12 節共 40 項），移除 D31 試行欄並補 D29～D34；(4) 使用者於 2026-10-22 11:05 明示「這筆我看過，結案」，依 v11 §2.1 使用者簽結條款記錄「使用者已審閱結案」並清空 A 區阻塞點。
- 驗證方式: `git config --get core.hooksPath` 輸出 `scripts/hooks`；`run_e2e_playbook_tests.sh` 9/9 PASS，`run_hook_tests.sh` 40/40 PASS；`AGENTS.md` 與模板 1 逐行一致。
- 下一個 agent 該做什麼: 本筆已由使用者於 2026-10-22 11:05 審閱簽結，無待審阻塞。後續可接手 D 區未完成項（建置微迴圈規範或補充 Playbook B-Step 2 掃描對照表）。
- 地雷警告: 無。

### 2026-10-22 10:03 [build] 使用工具: Cursor Grok 4.7 → Gemini 4 Argon

- 完成了什麼: 對照 `LLM_Skills/PLAYBOOK.md`、`憲法候選議題-宣告未驗證.md`（D29～D33）與「待審堆積」痛點，提出 Playbook v11 原始 16 項建議並於同對話切換 Gemini 4 Argon 完成初審（抓出 3 個漏洞、2 項冗餘、1 個 LOCAL v4 落差坑）。完整 16 項問題分析與初審修正後清單已寫入本檔〈B5〉，並將上一筆 `2026-10-20 16:29` 待審（`d849b12..ddd17a3`）抄入 A 區〈阻塞點〉。本次僅更新 `LLM_MEMORY.md`，未動 `AGENTS.md` 與 `src/`。
- 下一個 agent 該做什麼: 請新 session 審閱本檔〈B5〉之 v11 初審修正版清單（可與 A 區既有阻塞點一併審結，或由使用者明示「看過結案」）；待使用者宣告 `plan` 階段後，再依〈B5〉定案並執行 Online v11／LOCAL v5 升級與測試。
- 地雷警告: (1) 檔頭英文標記防 Cursor 重複編碼偵測（v9），勿刪。(2) `Playbook_LOCAL.md` 尚在 v4，升 v5 須連 v10 三層架構一併補齊。

### 2026-10-20 16:29 [build] 使用工具: Cursor Grok 4.7

- 完成了什麼: 新增 `LLM_Skills/PLAYBOOK.md`，收 pstack v0.15.29 與 TencentDB Agent Memory（分支 `feat/server_team`）。四欄為套件名稱、分類、功能、簡述。pstack 對過 56 個技能目錄與 23 份劇本。日誌超 10KB，08-11～08-27 已壓入〈G〉；不衰減決策仍在 B／H。
- 下一個 agent 該做什麼: 本次改動需要審閱：核對兩節有無漏列，以及 OpenCode、`sdk/memory-core` 有沒有寫成上游沒說的能力。等待新 session 審閱。續收其他工具時沿同一四欄追加。
- 地雷警告: `LLM_Skills/` 沒有自己的 AGENTS.md。交接基準已覆蓋為 `d849b12`。

### 2026-09-14 10:25 [maintain] 使用工具: Antigravity

- 完成了什麼: 將 `AI_AGENT_Playbook_Online.md` 內嵌之模板 1 (AGENTS.md) 同步升級至 Playbook v10，文首版本更新為 v10，並於文末補齊 v10 版本紀錄。
- 下一個 agent 該做什麼: 使用者明示推送到 GitHub（豁免本次審閱）。請後續接手的 agent 依各自專案階段推進任務。
- 地雷警告: 無

### 2026-09-14 10:20 [maintain] 使用工具: Antigravity

- 完成了什麼: 依使用者指示，將 AGENTS.md 升級至 Playbook v10（三層架構規範、防膨脹門檻改為 10KB、單筆長度上限約 1200 bytes、Review Loop 排除 COMPONENT_MAP.md）。
- 下一個 agent 該做什麼: 使用者明示推送到 GitHub（豁免本次審閱）。請後續接手的 agent 依各自專案階段推進任務。
- 地雷警告: 無

### 2026-09-12 11:00 [build] 使用工具: Claude Opus 5 (Cursor)

- 完成了什麼: 使用者於本日全帳號 repo 稽核後明示「虛擬資料夾被推上遠端、HOOK 根本都沒實作，我要當我進版憲法的材料」。新增 `憲法v11候選議題-宣告未驗證.md`，把三起同型事故整理成可裁示材料，並提出 D29~D33 候選條文（接續 §B1 現有 D28）。`README.md`〈文件結構〉補上該檔與 `tests/` 三支腳本（原本未登錄）。**未修改 `AGENTS.md`，未修改 `src/` 兩份交付 Playbook**——本檔僅為材料，升為條文需使用者宣告 `plan` 階段後另案執行。
- 三起事故的共同根因: 憲法宣告某約束已生效，但該約束依賴一個不在版控內或不會被複查的前提，前提失效時完全靜默，且憲法沒有欄位可回報「自己的前提為假」。(1) §4 無條件斷言「commit 會被 hook 擋下」，實測 12/12 repo 的 `core.hooksPath` 為空，hook 自 2026-07-06 導入起從未執行；Playbook 僅在導入階段（`src/AI_AGENT_Playbook_Online.md` 第 81／133／373 行）要求啟用，§2 交接協定無任何複查。(2) `QrcodeGenerator/.gitignore` 的 `"venv/"` 含引號、語法無效，1327 檔／32.9 MB 進遠端；而 `VoltMatch/COMPONENT_MAP.md` §6 #4 早在 2026-07-29 就記下應寫 `.venv*/`，知識鎖在單一專案無法傳播。(3) 既有紀錄（`VoltMatch/COMPONENT_MAP.md` §8 附帶發現 a）：v9 升級標了「需要審閱」卻被後續條目蓋過、未審即封存。
- 測試盲點（重點發現）: `tests/run_hook_tests.sh:85` 與 `tests/run_e2e_playbook_tests.sh:70` 在 setup 階段**自行執行** `git config core.hooksPath scripts/hooks`。兩支測試在「前提已成立」的沙箱裡驗證 hook 腳本邏輯（這部分確實有效且測出腳本是好的），但無論跑幾次都不可能發現生產環境未啟用。一般原則：測試若自造前提，就不能用來保證該前提在生產環境成立。對應 D32。
- 驗證紀錄: 12 repo 的 `core.hooksPath` 逐一以 `git config --get` 普查，全數空值；`git check-ignore -v venv` 在修正前無輸出（證實舊規則失效）、修正後命中 `.gitignore:4:venv*/`；兩支 hook 各做一次反向測試（漏 `LLM_MEMORY.md` → pre-commit 擋下；訊息缺階段標籤 → commit-msg 擋下），皆正確攔截並回報預期訊息。Playbook 三處行號以 `grep -n 'hooksPath'` 實際取得。本檔所有數據均為本日實測，非推估。
- 下一個 agent 該做什麼: 本次改動需要審閱: ①D29~D33 五條提案是否與現有 D1~D28 衝突（特別是 D29 放 §0 或 §2 的取捨、D31 新增 A 區欄位是否違反「憲法不記載依專案而異內容」）；②事證一引用的 Playbook 行號 81／133／373 與 §4 條文原文是否準確；③事證三引用的 VoltMatch 紀錄是否被過度推論。**審閱者請注意本檔 A 區已試行加入〈約束層狀態〉欄（D31），該欄尚未入憲，若否決提案需一併移除。** 等待新 session/新工具審閱。
- 追加（11:08，同一 session 同階段）: 使用者指出 v10 來自 VoltMatch，質疑本檔編號。實測全機 21 份 `AGENTS.md`：**僅 `VoltMatch` 為 v10，其餘 20 份含母本 `AI_AGENT_WorkFlow/AGENTS.md` 與 `src/AI_AGENT_Playbook_Online.md`（第 7 行）皆為 v9**。VoltMatch 2026-09-03 日誌自述新條文「已刻意寫成專案無關以便回移植」，但**回移植從未執行**，v10 成為只存在於單一專案的孤立分岔。故檔名去掉版本號：`憲法v11候選議題-宣告未驗證.md` → `憲法候選議題-宣告未驗證.md`（`git mv`，兩份 README 引用同步更新），並在檔內新增〈先解決版本分岔，再談本檔的編號〉一節與事證四。**正確順序應為：先把 VoltMatch 的 v10 回移植母本，再疊本檔提案**，否則會出現兩條各自編號的 v10。使用者明示 push。
- 地雷警告: ①本日 10:20 我對 `AndyLee18_Personal_Resume` 的 commit `1e43772` 未依 §0 更新該專案記憶檔即通過並 push，正是 hook 空轉的實際後果，已於 `0026bac` 補記——此事例可作為 D29 的代價證據。④**母本 v9 與 VoltMatch v10 分岔未解**，動任何憲法層改動前須先確認以哪一份為基準。②`core.hooksPath` 已重設，但不隨 clone 帶過來，換機器或重新 clone 必須再設一次。③本次移出版控的 128.5 MB 仍在三個 repo 的 git 歷史中，未 rewrite history。

---

## G. 已封存結論（已搬遷）

> 2026-07-05 至 2026-08-10 的長日誌在 [`./ARCHIVE.md`](file:///C:/git/Development_Learning_Notes/AI_AGENT_WorkFlow/ARCHIVE.md)。
> 2026-10-20 再壓縮 2026-08-11～08-27：
> - 08-11 檔頭補 UTF-8／繁體中文；Playbook 記為 Online v9／LOCAL v4；測試 36/36、9/9。
> - 08-12 當時核對 hook 已開啟。09-12 普查發現生產環境曾全空，現況以 A 區〈約束層狀態〉為準。
> - 08-24 將演練殘留 `src/Online/` 六檔進版控；08-27 依使用者裁示刪除。該刪除、根目錄 `ARCHIVE.md`、秀水記憶搬入仍列在 A 區阻塞點，待新 session 審閱。
> - 不衰減決策已在 B 區 D1–D28、H 區與 [`./COMPONENT_MAP.md`](file:///C:/git/Development_Learning_Notes/AI_AGENT_WorkFlow/COMPONENT_MAP.md)。

---

## H. 專案技術脈絡（憲法 `AGENTS.md` §5 指向本節）

- **建置指令**：無（純文件專案）
- **測試指令**（於 repo 根目錄 `Development_Learning_Notes/` 執行）：
  - `sh AI_AGENT_WorkFlow/tests/run_hook_tests.sh` — 模板 6 兩支 Git Hook 的 36 項情境
  - `sh AI_AGENT_WorkFlow/tests/run_e2e_playbook_tests.sh` — 兩份 Playbook 分支 A／B／C 端對端導入的 9 項情境
- **程式碼慣例**：
  - 文件語言 Markdown；一律 UTF-8 編碼、繁體中文。
  - commit 訊息 `[階段] 動作簡述`（`[plan]` / `[build]` / `[maintain]` / `[takeover]`）。
  - **改動 `src/` 底下任一份 Playbook 後，commit 前必須跑上述兩套測試並在〈交接日誌〉留下結果**；動到範本規則時另需在沙箱複製一份，端對端驗證「自 Playbook 導入 → 目標專案可正常工作」。
  - **導入專案的使用者反饋不得直接寫進範本**，須先評估是否為通用模式再併入。
  - 開發檔與 `src/` 交付 Playbook 必須同步；對外文件為 `README.md` + `src/` 底下兩份 Playbook。
