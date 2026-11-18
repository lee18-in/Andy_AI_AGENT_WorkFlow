> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

# AGENTS 下次要改的清單（Online v13 ／ LOCAL v7 草案）

> **狀態**：修訂草案（2026-11-18 依審閱結論與使用者拍板之「術語純英文化＋條文解析度優化」改寫；**先存草案，未獲使用者明確同意前絕對不可擅自開工**）。**尚未套用**至 `AGENTS.md`、`src/AI_AGENT_Playbook_Online.md` 與 `src/AI_AGENT_Playbook_LOCAL.md`。
>
> **用法**：待新 session 審閱本草案並獲使用者明確通知開工後，再依本檔改寫憲法與兩份 Playbook；改完後清空或標記為已落地。`憲法候選議題-宣告未驗證.md` 是已結案事證，非本清單；2026-10-28 九條已於 Online v12／LOCAL v6 落地清空。

---

## 一、修憲設計原則與本輪改動摘要

### 兩項新增修憲體例原則（2026-11-18 拍板）

1. **條文解析度優化**：憲法只留無歧義的 **What / When / Never**（規範、門檻、優先序、紅線），抽離重複說教與推導型註解；消除 §0／§2／§2.1 多處「第一件事」衝突與模糊字眼。
2. **技術術語純英文化**：無貼切中文之 AI／Git／CS 術語直接使用純英文，禁止中英混寫或括號轉譯；原有自然中文概念（階段、交接日誌、審閱、阻塞點、防膨脹）維持繁體中文。
   - **統一術語表**：`bytes`（取代「位元組」）、`hash`／`commit hash`（取代「雜湊」）、`working tree`（取代「工作樹」）、`session`／`new session`（取代「對話／新對話／同一輪接手」）、`Git index`（取代「Git stage 索引」）、`conflict hunk`（取代「衝突區塊」）、`temp dir`（取代「暫存目錄」）、`.gitignore` 規則（取代「忽略規則」）、`context`／`context window`（取代「上下文／窗口」）、`micro-loop`（取代「微迴圈」）、`adapter`／`launcher`（取代「轉接頭／啟動器」）、`code block`（取代「圍籬」）。

### 要修正

- **§0〈強制第一步〉＋〈接手環境自檢〉**（Online／LOCAL 對應同步；自檢僅 Online）｜合併 §0／§2／§2.1 為單一「接手順序」；Online 自檢先確認 repo 根目錄存在 `scripts/hooks/` **且含 `pre-commit`／`commit-msg` 腳本**再啟用，若不存在則**保留空值勿強設無效路徑**（修原草案「勿設空路徑」語意反指）｜2A＋解析度優化
- **§2.1〈Review Loop〉**（Online／LOCAL 同步）｜免審清單收斂為 **3 檔**（`LLM_MEMORY.md`、`README.md`、`ARCHIVE.md`），移出 `COMPONENT_MAP.md`；去掉標題冗餘轉譯、`議案清單` 改為通用詞 `計畫／提案文件`、`對話` 統一為 `session`｜4＝M1＋純英文術語
- **§2 基準段、§4、§6**（Online／LOCAL 對應同步）｜統一 `commit hash`／`working tree`／`turn`／`commit-msg` 白名單對齊，精簡重複之數學推導說明（已詳載於模板 2 註解）｜解析度優化＋純英文術語
- **`Step 1`、`B-Step 1` 與模板 1／2／5**（Online／LOCAL 同步）｜補列 `COMPONENT_MAP.md`；移除模板 1 存檔聲明之舊 monorepo 名稱（保留 `⚠️ 本檔為模板` 相容測試）；Online 模板 2 L356「總結封存」改「交接日誌」壓縮搬入｜5A

### 要新增

- **§0〈三份檔案的分工〉＋〈防膨脹維護〉**（Online／LOCAL 同步）｜補寫入紀律（`COMPONENT_MAP.md` 僅存已驗證事實與已定案決策，未驗證猜想與未定案討論嚴禁寫入），並設 **16 KB**（`bytes`）門檻與三向分流（失效歷史進 `ARCHIVE.md`、有效長明細外移按需子檔如 `docs/`、主檔留核心紅線與精確一句指路）｜1A＋4 寫入紀律
- **§2〈交接協定〉Git 同步衝突處理**（僅 Online）｜**全面禁止對含雙方異動檔案以 `--ours`／`--theirs` 機械整檔覆蓋**（尤以大量衝突 `> 3` 檔或單檔 `> 3` `conflict hunk`）；優先讀 `Git index` 或系統 `temp dir`（`/tmp/` 或 `$TEMP`）合完即刪禁留 `working tree`；補齊 `LLM_MEMORY.md` A 區〈目前階段〉問使用者／〈交接基準 commit〉保留原值、〈交接日誌〉降序＋待審下壓；優先 `merge`（受 `pre-commit` 與 `commit-msg` 含 `Merge` 白名單／§3 約束）；`rebase` 基準失效退路；業務二選一或 `AGENTS.md` 衝突停手問使用者｜3A 修訂版

### 要刪除

- 憲法內重複的說教／數學推導段落與冗餘括號中譯（不削弱任何硬規則或邊界條件）。

---

## 二、憲法與模板條文逐字草案（高解析度＋純英文術語版）

### 草案 1（1A ＋ 2A ＋ 4 寫入紀律 ＋ §0 解析度優化）：§0 完整重寫草案

**Online 版 `AGENTS.md` §0 擬改為**：

```markdown
## 0. 強制第一步

任何動作前，先讀**本檔（`AGENTS.md`）所在目錄的** `LLM_MEMORY.md` 與 `COMPONENT_MAP.md` 取得狀態與長期知識（認檔位不認 CWD：勿寫 `./LLM_MEMORY.md`，防巢狀導入指錯上層）。
接手順序：**讀三檔 → 執行環境自檢 → 若有待審先審閱（§2.1）→ 覆蓋 `交接基準 commit`（§2）→ 開工**。完成工作段落後，須更新同一份 `LLM_MEMORY.md` 的〈交接日誌〉與〈目前狀態〉。
- **接手環境自檢**：每次接手執行 `git config --get core.hooksPath`：若為空值，先確認 repo 根目錄存在 `scripts/hooks/` 且含 `pre-commit`／`commit-msg` 腳本，再執行 `git config core.hooksPath scripts/hooks` 與 `chmod +x scripts/hooks/*` 啟用，並於當次〈地雷警告〉記一筆；**若該目錄或腳本不存在，保留空值勿強設無效路徑**，改於〈地雷警告〉註明尚未安裝 hook（獨立成新條目視同追加，須先走〈待審下壓保護〉）。若已為其他非空值（如 Cursor Cloud Agent 的 `agent-hooks`），勿覆寫；`chmod` 失敗不中斷接手，皆不必每輪問使用者。

### 三份檔案的分工（依衰減速度切分）

| 檔案 | 存什麼 | 特性 |
|---|---|---|
| `AGENTS.md`（本檔） | 規則 | 不變 |
| `LLM_MEMORY.md` | **會衰減的**：目前狀態、下一步、交接事件流水帳 | 隨時間失效，日誌會被封存 |
| `COMPONENT_MAP.md` | **不衰減的**：專案結構與跨模組契約、決策與否決理由、環境隱性條件、驗證台帳 | 長期有效，超標須精煉外移 |

`COMPONENT_MAP.md` 與 `LLM_MEMORY.md` 皆以**本檔所在目錄**為準（同 §4）。每次接手三份必讀；`COMPONENT_MAP.md` 開頭須有〈六十秒進入狀況〉（缺則補上），且**僅存已驗證事實與已定案決策，未驗證猜想與未定案討論嚴禁寫入**。若本檔所在目錄真的無此檔，先建含〈六十秒進入狀況〉的空殼再讀。

> 按衰減速度切分而不按主題切，避免封存日誌連帶丟失長期事實。

### 防膨脹維護

- **〈交接日誌〉區塊超過 10 KB 時**（以 `bytes` 計，非筆數）：先確認不衰減知識已寫入 `COMPONENT_MAP.md`（若前人未分流，封存者須補萃取，不得直接丟棄），再將最舊條目壓縮移入〈已封存結論〉至低於門檻；〈已封存結論〉過長時整段搬至同目錄 `ARCHIVE.md`（不在強制閱讀清單，需要才查）。
- **`COMPONENT_MAP.md` 超過 16 KB 時**：須精煉分流至門檻以下（核心紅線與契約不為湊字數硬刪）：
  * **已失效／被取代之歷史**（已拆除架構、過期台帳）→ 移入同目錄 `ARCHIVE.md`。
  * **仍有效但冗長之明細**（完整欄位表、大型規格契約、長驗證紀錄）→ 外移至同目錄按需子檔（如 `docs/`），**嚴禁混入專存失效歷史的 `ARCHIVE.md`**。
  * **主檔必留**：〈六十秒進入狀況〉、核心契約與環境紅線、外移子檔一句精確指路（路徑＋範圍）；禁刪成模糊結論，亦禁過度拆碎害日常任務反覆翻找。
- **此項不綁定階段**：任何 agent 在任何階段發現超標皆須順手處理，不得推託。

### 交接日誌書寫規範

- **寫入時分流（優先於本節以下條目）**：〈交接日誌〉只記**事件**（完成了什麼、驗證方式、下一個 agent 該做什麼、地雷警告）；不衰減知識（為什麼這樣決定、試過什麼方案不行、驗證結果、環境隱性條件、跨次踩坑）一律**當場寫進 `COMPONENT_MAP.md`**，日誌「為何改」僅留一行指路。
- **必填〈驗證方式〉欄**：每筆須含 `驗證方式:`（未驗證明寫「未驗證」；宣告某機制或 `.gitignore` 規則已啟用，須附實際指令輸出如 `git check-ignore -v`）。
- **單筆上限約 1200 bytes**（繁中約 400 字）；超標多因未將「為什麼這樣決定」分流進 `COMPONENT_MAP.md`。
- **待審下壓保護**：追加新條目前（含環境自檢或保存現場〈地雷警告〉獨立成新條目時），若原最上方條目含未結案「需要審閱」，須先抄入 A 區〈阻塞點〉（含基準 `commit` 範圍）始得插入。
- 追加前務必重讀 `LLM_MEMORY.md` 最新版；新條目時間戳須晚於原最上方那筆（否則代表讀到舊版，先重讀再插，防併發錯位）。
- **時間戳須以系統指令實際取得**，禁止推算；插入前掃過整份日誌確認時序無錯亂。
- 同一 `session` 內的連續小修改，更新最上方條目即可；僅在換手、換階段（§1）或出現重大進度／阻塞時新增條目。
- 「下一個 agent 該做什麼」禁寫套話，須寫可執行下一步；無則寫「無」。
```

**LOCAL 版 `AGENTS.md` §0 與 Online 版對齊差異**（其餘〈三份檔案的分工〉、〈防膨脹維護〉與 Online 逐字一致）：
1. 開頭改為：`任何動作前，先讀本檔（AGENTS.md）所在目錄的 LLM_MEMORY.md 與 COMPONENT_MAP.md 取得狀態與長期知識（勿寫 ./，防指錯目錄）。接手順序：**讀三檔 → 若有待審先審閱（§2.1）→ 開工**。完成工作段落後，須更新同一份 LLM_MEMORY.md 的〈交接日誌〉與〈目前狀態〉；交接歷程記錄於 _handover/，程序見 _handover/HOWTO.md。`（無環境自檢條目）。
2. 〈交接日誌書寫規範〉對應兩處變體差：
   - 必填〈驗證方式〉欄：`凡宣告某機制已啟用，須附實際輸出或檢查結果`。
   - 待審下壓保護：`（含〈地雷警告〉獨立成新條目時）`、`（含快照範圍）`。

---

### 草案 2（2A）：獨立對應標記

> 已完整併入上方 **草案 1（Online §0〈接手環境自檢〉）**，不重複張貼。核心修正：先驗 `scripts/hooks/` 含 `pre-commit`／`commit-msg` 腳本，不存在則保留空值勿強設無效路徑。

---

### 草案 3（3A 修訂版 ＋ §2 瘦身）：§2〈交接協定〉（僅 Online）

**擬替換 Online `AGENTS.md` §2 全段**（含衝突處理完整防呆＋純英文術語＋去冗餘推導）：

```markdown
## 2. 交接協定（硬規則）

- **覆蓋 `交接基準 commit`（先審後覆蓋）**：無待審或完成 §2.1 審閱後，將當下 `git log -1 --format='%h %s'` 實際輸出寫入〈目前狀態〉「交接基準 commit」欄覆蓋舊值；本次工作期間**不再更動**（HEAD 領先屬正常）。
- **禁止改填本次 `commit hash`**：寫入即改變 `hash` 屬自我指涉無解（詳見 `LLM_MEMORY.md` 註解）。
- 若記載之 `hash` 已不存在（`rebase`／`amend` 改寫歷史），勿猜測還原，改以 `git log --oneline -10` 判斷範圍並記於〈地雷警告〉。
- 切換 agent 前必須 commit（允許 WIP commit，格式見 §3）；接手 agent 僅依交接基準 commit ＋ `LLM_MEMORY.md` 起手，禁止推測未記錄意圖。
- 接手時若 `working tree` 不乾淨（前一手違規未 commit）：先以 `[takeover] WIP: 接手時發現未提交變更` commit 保存現場並記於〈地雷警告〉後再開工。
- **同步衝突處理**：遠端／分支同步衝突時，無語意歧義之小衝突可自動語意合併；**全面禁止對含雙方異動之檔案以 `--ours`／`--theirs` 機械整檔覆蓋**——尤以**大量衝突**（衝突檔 `> 3` 個，或單檔 `> 3` 個 `conflict hunk`／語意交錯）須先完整讀過雙方 `context` 後語意合併，並於〈交接日誌〉記錄合併方式與驗證：
  * **對照與暫存**：優先讀 `Git index`（`git show :1:/:2:/:3:<path>`）；若須另存比對，一律寫入 `working tree` 外的系統 `temp dir`（如 `/tmp/` 或 `$TEMP`）並於合完即刪，**禁止留於 `working tree`**（防 `[takeover]` 誤提交或外洩）。
  * **記憶檔合併**：`LLM_MEMORY.md` 保留雙方〈交接日誌〉並依時間戳降序重排（未結案待審依下壓保護抄入〈阻塞點〉）；A 區〈目前階段〉衝突須問使用者（§1）、〈交接基準 commit〉保留本次接手原值（§2）。`COMPONENT_MAP.md` 保留雙方有效條目並去重。
  * **方式與紅線**：同步優先用 `merge`（解衝突手動 commit 仍受 `pre-commit` 與 `commit-msg` 含 `Merge` 白名單／§3 約束）；`rebase` 致基準 `hash` 失效依前述退路處理。涉**業務邏輯二選一**或 **`AGENTS.md` 衝突**禁止擅裁，須列差異停手請使用者決定；合併後未經指示仍禁 `push`。
- 未經使用者明確指示：禁止 `push`、禁止 `force-push`、禁止改動遠端分支。
```

---

### 草案 4（4＝M1 ＋ 術語純英文化）：§2.1〈Review Loop〉（Online／LOCAL 同步）

**Online 版 §2.1 擬改為**：

```markdown
### 2.1 Review Loop

- 本次 commit 若異動 `LLM_MEMORY.md`、`README.md`、`ARCHIVE.md` 以外之檔案（含程式碼、設定、`AGENTS.md`、`COMPONENT_MAP.md`、外移知識子檔與計畫／提案文件等），不加 commit 標籤、不設獨立欄位，直接於〈交接日誌〉「完成了什麼」寫明改了什麼、為何改（僅留一行，「為什麼這樣決定」進 `COMPONENT_MAP.md`），並於「下一個 agent 該做什麼」開頭寫「本次改動需要審閱：<檢查點／風險>」。
- 純粹更新 `LLM_MEMORY.md`／`README.md`／`ARCHIVE.md` 不必寫「需要審閱」。
- **待審堆積軟性提醒**：接手時若未結案「需要審閱」（含 A 區〈阻塞點〉）達 2 筆以上，agent 開頭須主動列出並詢問使用者當場簽結或另開 `new session` 審閱，但**不硬擋本次提交**；此提醒不免除審閱，「不硬擋」僅管提交，不管跳過審閱開工。
- 讀到「需要審閱」時，接手第一件事須扮演 Code Reviewer，以 `git diff <交接基準 commit>..HEAD` 檢視上一手完整異動（單一 `new session` 可批次審結多筆），務必於覆蓋基準欄前執行（見 §0／§2），逐項確認：
  1. 是否符合既有架構與規則，未破壞既有邏輯。
  2. 若上一手聲稱做過測試／驗證，〈交接日誌〉是否留有驗證紀錄。
  - 通過：於新條目記錄結論並自 A 區〈阻塞點〉移除，始得繼續原定工作。
  - 不通過：不得自行修正上一手內容，僅於〈交接日誌〉具體記錄問題，停手待使用者裁示。
- **禁止左手審右手**：寫下「需要審閱」之 agent 嚴禁在同一 `session` 自審剛提交的異動；無其他工具或 `new session` 時，須於 commit 後**停手**，寫「等待 `new session`／新工具審閱」並提醒使用者另開（可同工具但須獨立起手，不沿用原推理脈絡）。
- **雙軌結案（使用者簽結與事前豁免）**：
  * **使用者簽結（事後審結）**：使用者檢視後明示「這筆我看過，結案」（或同義語），記錄時間與「使用者已審閱結案」並自〈阻塞點〉移除，效力等同 `new session` 通過。
  * **使用者豁免（事前逃生口）**：使用者明示「本次不需審閱」，記錄「使用者於 `<時間>` 明示豁免本次審閱」後可直接繼續；agent 不得自行豁免。
```

**LOCAL 版 §2.1 對齊差異**：
- 第一點「commit」改為「交接」，無「不加 commit 標籤、不設獨立欄位」。
- 第三點「不硬擋本次提交」改為「不硬擋本次工作交接」；「僅管提交」改為「僅管交接」。
- 第四點審閱方式為「依 `_handover/HOWTO.md`〈二、比對兩份快照〉檢視上一手異動」，並**保留**「**審閱結果必須先列出「新增／刪除／修改」三類檔案清單**，證明無漏看任何檔案，再逐項說明；該清單為最低要求，不得省略」。
- 第五點「提交」改為「交接」。

---

### 草案 5（5A ＋ 完整升版檢查點）：Playbook 導入步驟與模板修補（Online／LOCAL 同步）

1. **`Step 1` 與 `B-Step 1` 盤點清單補列 `COMPONENT_MAP.md`**：
   - Online `Step 1`（L28）：`例如 .git、AGENTS.md、README.md、LLM_MEMORY.md、COMPONENT_MAP.md 等`
   - Online `B-Step 1`（L96）：`回報 AGENTS.md、CLAUDE.md、GEMINI.md、LLM_MEMORY.md、COMPONENT_MAP.md、README.md 在此專案中的存在狀況與大小…`
   - LOCAL `Step 1`（L50）：`例如 AGENTS.md、README.md、LLM_MEMORY.md、COMPONENT_MAP.md、_handover/ 等`
   - LOCAL `B-Step 1`（L112）：`回報 AGENTS.md、CLAUDE.md、GEMINI.md、LLM_MEMORY.md、COMPONENT_MAP.md、README.md、_handover/ 在此專案中的存在狀況與大小…`
2. **模板 5（`README.md` 頂端註解，Online L376／LOCAL L380）**：
   - 原文：`<!-- AI AGENTS: Read ./AGENTS.md first, then ./LLM_MEMORY.md.`
   - 擬改：`<!-- AI AGENTS: Read ./AGENTS.md first, then ./LLM_MEMORY.md and ./COMPONENT_MAP.md.`
3. **模板 1 開頭存檔聲明（Online L192／LOCAL L207）**：
   - 原文：`> ⚠️ 本檔為模板：複製到實際專案後才生效。在 Development_Learning_Notes 筆記庫中僅為存檔，規則不適用於本庫。`
   - 擬改：`> ⚠️ 本檔為模板：複製到實際專案並刪除此行後才生效；存放在 Playbook 來源專案中時僅為範本，規則不適用。`（保留 `⚠️ 本檔為模板` 相容 `run_e2e_playbook_tests.sh`）
4. **Online 模板 2〈D. 已封存結論〉（L356）**：
   - 原文：`## D. 已封存結論(自〈總結封存〉搬入,唯讀)`
   - 擬改：`## D. 已封存結論(自〈交接日誌〉壓縮搬入,唯讀)`
5. **正式升版同步檢查點（開工時逐項核對）**：
   - `Online.md`／`LOCAL.md`：文首版號、`Playbook-Version`（`13`／`7`）、`C-Step 1` 內文版號範例（Online L153／LOCAL L168）、文末〈版本紀錄〉。
   - 本倉記憶與文件：`AGENTS.md`（與 Online 模板 1 除存檔聲明外逐行一致）、`README.md`（版號與 16 KB 說明）、`COMPONENT_MAP.md`（§0／§1 版號升 `v13`／`v7`、§2 定案為 `D36` 並移出已結案之「下版修憲候選方向」、§4 補雙套件實測台帳）、`LLM_MEMORY.md`（`P1` Review Loop 觸發改 3 檔、`P3`、`B2`、`E`、`D5`／`D34` 取代註記＋`D36`）。

---

### 草案 6（§4／§6 解析度與術語對齊，Online／LOCAL 同步）

- **Online §4 末條**：`- 本專案 commit 受 scripts/hooks/ 內 Git Hook 檢查（訊息格式符合 §3／commit-msg 白名單、已含管轄 LLM_MEMORY.md 變更），未通過直接擋下；不得用 --no-verify 等方式略過（尚未安裝 hook 之倉庫見 §0 自檢）。`
- **Online／LOCAL §6〈對人訂正〉**：
  ```markdown
  ## 6. 對人訂正

  - **只限本輪 turn 剛做的回答**：使用者指證有誤且確認無異議時，簡短承認後直接修正並繼續，禁止再耗費 `token` 解釋上次為何做錯。
  - 已交接之 commit（LOCAL：快照）、已定案計畫仍走 §1 與 §2.1。
  ```
- **LOCAL 模板 2 同步檢查**：模板 2 註解若出現「同一輪接手」視需要對齊為 `同一 session`（保留「換階段」指 §1）。

---

## 三、延後討論與擱置項目（尚未定案，不入本輪升版）

### 延後討論之舊議案（2026-11-18 裁示：暫緩待議）

- **D 區：`build micro-loop` 規範** — 暫保留原狀，日後再議（待確認是否不入通用憲法或僅作程式碼倉可選原則）。
- **D 區：補充 Playbook `B-Step 2` 掃描對照表** — 暫保留原狀，日後再議（實況掃描屬 `B-Step 4`；待確認是否需再補技術棧對照表）。
- **E 區：多 LLM 生態分化規則** — 暫保留原狀，日後再議（待確認是否僅放 `adapter`／`launcher` 而非寫進憲法本體）。
- **新增第 4 份文件紀錄專案建議 `context window`** — 暫緩不處理，日後有需求再議（本輪先由草案 1 控制 `COMPONENT_MAP.md` 16 KB 上限）。

### 擱置／暫不開工項目（2026-11-18 裁示：**絕對不要擅自開工**）

- **正式落實 Online v13／LOCAL v7 升版**：待新 session 審閱本草案並獲使用者明確指示開工後，再修改 `AGENTS.md` 與 `src/`。
- **本獨立倉工程整備**：
  1. 補裝本倉 `scripts/hooks/pre-commit`、`scripts/hooks/commit-msg` 與 `.gitattributes`（`scripts/hooks/* text eol=lf`）並啟用 `core.hooksPath`。
  2. 修復 `tests/run_e2e_playbook_tests.sh` 拆倉遺留路徑（L11–15／L39 寫死 `AI_AGENT_WorkFlow/src/...`）與 `python`／`python3` 相容問題，以及更新 `COMPONENT_MAP.md` §0／§1 舊 monorepo 目錄說明。
