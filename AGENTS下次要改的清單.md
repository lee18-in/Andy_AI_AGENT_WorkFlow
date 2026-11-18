> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

# AGENTS 下次要改的清單（Online v13 ／ LOCAL v7 草案）

> **狀態**：極簡高解析度草案（2026-11-18 依審閱結論與拍板原則改寫；**先存草案，未獲使用者明示前絕對不開工**）。尚未套用至 `AGENTS.md`、`src/AI_AGENT_Playbook_Online.md` 與 `src/AI_AGENT_Playbook_LOCAL.md`。
>
> **用法**：待 `new session` 審閱並獲使用者明示開工後，依本檔改寫憲法與兩份 Playbook，完畢後清空。`憲法候選議題-宣告未驗證.md` 為已結案事證，非本清單。

---

## 一、修憲原則與改動摘要

### 兩項體例原則（2026-11-18 拍板）

1. **條文解析度優化＋去贅字**：只留無歧義 **What / When / Never**（規範、門檻、先後順序、紅線），刪除不影響語意之贅字與重複推導；合併 §0／§2／§2.1「第一件事」衝突。
2. **技術術語純英文化**：無貼切中文之 AI／Git／CS 術語直寫純英文，禁中英混寫或括號轉譯；原有自然中文概念（階段、交接日誌、審閱、阻塞點、防膨脹）維持繁中。
   - **統一術語表**：`bytes`、`hash`／`commit hash`、`working tree`、`CWD`、`session`／`new session`、`turn`、`token`、`Git index`、`conflict hunk`、`temp dir`、`.gitignore` 規則、`context`／`context window`、`micro-loop`、`adapter`／`launcher`、`code block`。

### 要修正

- **§0〈強制第一步〉＋〈環境自檢〉**（Online／LOCAL 對應同步；自檢僅 Online）｜定死單一「接手順序」（Online 含髒樹保存）；Online 先驗 repo 根目錄 `scripts/hooks/` 含 `pre-commit`／`commit-msg` 再設 `core.hooksPath`，缺目錄或腳本則**保留空值勿強設無效路徑**；LOCAL 刪 §0 懸空引用 `（同 §4）`｜2A＋去贅字
- **§2.1〈Review Loop〉**（Online／LOCAL 同步）｜免審縮為 **3 檔**（`LLM_MEMORY.md`、`README.md`、`ARCHIVE.md`），移出 `COMPONENT_MAP.md`；刪冗餘轉譯、`議案清單` 改 `計畫／提案`、`對話` 統一 `session`；保留觸發位置限定與 LOCAL 精確差異；新增**需人類決議時須詳述待決內容、建議參考選項與優缺點分析**（日誌仍守 1200 `bytes`）｜4＝M1＋純英文術語＋決議呈現規範
- **LOCAL §2、雙版 §3～§6 精簡與模板 2 術語同步**（Online／LOCAL 同步）｜刪除重複說明與無實義虛詞，統一 `commit hash`／`working tree`／`turn`／`.gitignore` 規則／`commit-msg` 白名單對齊（雙版 §3 維持原文）｜解析度＋去贅字
- **`Step 1`、`B-Step 1` 與模板 1／2／5**（Online／LOCAL 同步）｜補列 `COMPONENT_MAP.md`；模板 1 存檔聲明去舊 monorepo 名稱（保留 `⚠️ 本檔為模板` 相容測試）；Online 模板 2 L356「總結封存」改「交接日誌」壓縮搬入｜5A

### 要新增

- **§0〈三檔分工〉＋〈防膨脹維護〉**（Online／LOCAL 同步）｜`COMPONENT_MAP.md` 僅存已驗證事實與已定案決策，設 **16 KB**（`bytes`）門檻與三向分流（失效歷史進 `ARCHIVE.md`、有效明細外移按需子檔如 `docs/`、主檔留核心紅線＋指路）｜1A＋4 寫入紀律
- **§2 Git 同步衝突**（僅 Online）｜**禁對含雙方異動檔案用 `--ours`／`--theirs` 機械覆蓋**（尤以大量衝突 `> 3` 檔或單檔 `> 3` `conflict hunk`）；讀 `Git index` 或系統 `temp dir`（`/tmp/`、`$TEMP`）合完即刪禁留 `working tree`；補 `LLM_MEMORY.md` A 區〈目前階段〉問使用者／〈交接基準 commit〉留原值、日誌降序＋下壓；優先 `merge`（受 `pre-commit` 與 `commit-msg` 含 `Merge` 白名單／§3 約束）；`rebase` 基準失效退路；業務二選一或 `AGENTS.md` 衝突停手問使用者｜3A 修訂版

---

## 二、憲法與模板條文逐字草案（去贅字＋純英文術語版）

### 草案 1（1A ＋ 2A ＋ 4 寫入紀律 ＋ §0／§1 精簡）：§0 與 §1 草案

**Online 版 `AGENTS.md` §0 與 §1 擬改為**：

```markdown
## 0. 強制第一步

動作前先讀**本檔所在目錄** `LLM_MEMORY.md` 與 `COMPONENT_MAP.md`（認檔位不認 `CWD`，勿寫 `./`，防巢狀導入指錯上層）。
接手順序：**讀三檔 → 環境自檢 → 髒樹先保存（§2）→ 有待審先審閱（§2.1）→ 覆蓋 `交接基準 commit`（§2）→ 開工**。完成段落須更新同一份 `LLM_MEMORY.md`〈交接日誌〉與〈目前狀態〉。
- **環境自檢**：接手執行 `git config --get core.hooksPath`：為空且 repo 根目錄有 `scripts/hooks/`（含 `pre-commit`／`commit-msg`）時，執行 `git config core.hooksPath scripts/hooks` 與 `chmod +x scripts/hooks/*` 並記於〈地雷警告〉；**缺目錄或腳本則保留空值勿強設無效路徑**，改於〈地雷警告〉註記未裝 hook（兩者若獨立新條目皆須先走〈待審下壓保護〉）。已有他值（如 Cursor Cloud Agent 的 `agent-hooks`）勿覆寫；`chmod` 失敗不中斷接手，皆不必每輪問使用者。

### 三檔分工（依衰減速度）

| 檔案 | 存什麼 | 特性 |
|---|---|---|
| `AGENTS.md`（本檔） | 規則 | 不變 |
| `LLM_MEMORY.md` | **會衰減**：狀態、下一步、交接流水帳 | 隨時間失效，會封存 |
| `COMPONENT_MAP.md` | **不衰減**：結構與跨模組契約、決策／否決理由、環境條件、驗證台帳 | 長期有效，超標外移 |

三份必讀，皆認本檔目錄（同 §4）。`COMPONENT_MAP.md` 開頭須有〈六十秒進入狀況〉（缺則補），且**僅存已驗證事實與已定案決策，嚴禁寫入未驗證猜想與未定案討論**。若本目錄確無此檔，建含〈六十秒進入狀況〉空殼再讀。

> 不按主題切，防封存連帶丟失長期事實。

### 防膨脹維護

- **〈交接日誌〉超過 10 KB 時**（計 `bytes`，非筆數）：先確認不衰減知識已入 `COMPONENT_MAP.md`（漏分流者須補萃取，禁丟棄），再將最舊條目壓縮入〈已封存結論〉至低於門檻；〈已封存結論〉過長整段搬至同目錄 `ARCHIVE.md`（非必讀，需要才查）。
- **`COMPONENT_MAP.md` 超過 16 KB 時**：分流至門檻以下（核心紅線與契約不為湊字數硬刪）：
  * **失效／被取代歷史**（舊架構、過期台帳）→ 移入同目錄 `ARCHIVE.md`。
  * **有效冗長明細**（長表、大規格、長驗證紀錄）→ 外移同目錄按需子檔（如 `docs/`），**嚴禁混入 `ARCHIVE.md`**。
  * **主檔必留**：〈六十秒進入狀況〉、核心契約與紅線、外移子檔指路（路徑＋範圍）；禁刪成模糊結論或拆碎。
- **不綁階段**：任何階段發現超標皆須順手處理。

### 交接日誌書寫規範

- **寫入分流（優先於以下各條）**：日誌只記事件（完成了什麼、驗證方式、下一步、地雷警告）；不衰減知識（決策理由、失敗方案、驗證方法、環境條件、跨次踩坑）**當場寫進 `COMPONENT_MAP.md`**，日誌「為何改」只留一行指路。
- **必填 `驗證方式:`**：未驗證明寫「未驗證」；宣告機制或 `.gitignore` 規則已啟用須附實測輸出（如 `git check-ignore -v`）。
- **單筆上限約 1200 `bytes`**；超標多因未將決策理由分流進 `COMPONENT_MAP.md`。
- **待審下壓保護**：追加前（含環境自檢或保存現場〈地雷警告〉獨立新條目），原首筆若含未結「需要審閱」，須先抄入 A 區〈阻塞點〉（含基準 `commit` 範圍）。
- **防併發錯位**：追加前重讀 `LLM_MEMORY.md`；新條目時間戳須晚於首筆（否則重讀再插）。
- **時間戳**：以系統指令取得，禁推算；插入前掃全份日誌確認時序無誤。
- 同 `session` 連續小改更新首筆即可；換手、換階段（§1）或重大進度／阻塞才新增。
- 「下一個 agent 該做什麼」須寫可執行下一步，禁套話；無則寫「無」。

## 1. 階段分工（依 `LLM_MEMORY.md`〈目前狀態〉執行，不越權）

權限跟階段走，無關工具／模型；階段僅使用者可切換，agent 禁自切。

- **規劃 [plan]**：只產出／修訂純文字架構與計畫進 `LLM_MEMORY.md`；未標〈已定案〉禁改程式碼。
- **建置 [build]**：依〈已定案〉計畫實作；禁重寫計畫，有問題於日誌留言並停該項。
- **維運 [maintain]**：`debug`、小修、看門狗與監控優化；禁動架構，需動時於日誌提案待使用者決定是否退回 `[plan]`。
```

**LOCAL 版 `AGENTS.md` §0 與 Online 版差異**（其餘逐字一致）：
1. §0 開頭：`動作前先讀本檔所在目錄 LLM_MEMORY.md 與 COMPONENT_MAP.md（勿寫 ./，防指錯目錄）。接手順序：讀三檔 → 有待審先審閱（§2.1）→ 開工。完成段落須更新同一份 LLM_MEMORY.md〈交接日誌〉與〈目前狀態〉；交接歷程記於 _handover/，程序見 _handover/HOWTO.md。`（無環境自檢與髒樹保存）。
2. 〈三檔分工〉下方：刪 `（同 §4）`（LOCAL §4 無巢狀管轄條文），寫為「三份必讀，皆認本檔目錄。」。
3. 〈交接日誌書寫規範〉變體差：`驗證方式:` 改「宣告機制已啟用須附實際輸出或檢查結果」；待審下壓改「（含〈地雷警告〉獨立新條目）」、「（含快照範圍）」。

---

### 草案 2（2A）：獨立對應標記

> 已併入草案 1 Online §0〈環境自檢〉，不重複張貼。

---

### 草案 3（3A 修訂版 ＋ §2 去贅字）：§2〈交接協定〉（僅 Online）

**擬替換 Online `AGENTS.md` §2 全段**：

```markdown
## 2. 交接協定（硬規則）

- **覆蓋 `交接基準 commit`（先審後覆蓋）**：無待審或完成 §2.1 審閱後，將 `git log -1 --format='%h %s'` 輸出寫入〈目前狀態〉「交接基準 commit」覆蓋舊值；工作期間**不再更動**（HEAD 領先屬正常）。
- **禁填本次 `commit hash`**：寫入即改 `hash` 屬自我指涉無解（`--amend` 亦同）。
- 基準 `hash` 失效（`rebase`／`amend`）時勿猜測還原，改用 `git log --oneline -10` 判範圍並記〈地雷警告〉。
- 切換 agent 前須 commit（允許 WIP，見 §3）；接手僅依基準 commit ＋ `LLM_MEMORY.md` 起手，禁推測未記意圖。
- 接手時 `working tree` 不乾淨：先以 `[takeover] WIP: 接手時發現未提交變更` commit 保存並記〈地雷警告〉再開工。
- **同步衝突**：無歧義小衝突可自動語意合併；**禁對含雙方異動之檔案用 `--ours`／`--theirs` 機械覆蓋**——尤以**大量衝突**（`> 3` 檔，或單檔 `> 3` `conflict hunk`／語意交錯）須先讀雙方 `context` 再語意合併，並於日誌記下方式與驗證：
  * **對照／暫存**：優先讀 `Git index`（`git show :1:/:2:/:3:<path>`）；另存比對一律放 `working tree` 外系統 `temp dir`（如 `/tmp/`、`$TEMP`）合完即刪，**禁留 `working tree`**（防 `[takeover]` 誤交或外洩）。
  * **記憶檔合併**：`LLM_MEMORY.md` 留雙方日誌依時間戳降序重排（未結待審依下壓入〈阻塞點〉）；A 區〈目前階段〉衝突問使用者（§1）、〈交接基準 commit〉留接手原值（§2）。`COMPONENT_MAP.md` 留雙方有效條目並去重。
  * **方式／紅線**：優先 `merge`（手動解衝突 commit 受 `pre-commit` 與 `commit-msg` 含 `Merge` 白名單／§3 約束）；`rebase` 致基準 `hash` 失效走前述退路。涉**業務二選一**或 **`AGENTS.md` 衝突**停手列差異問使用者；未經指示仍禁 `push`。
- 未經使用者明示：禁 `push`、`force-push`、改動遠端分支。
```

---

### 草案 4（4＝M1 ＋ 去贅字 ＋ 純英文術語）：§2.1〈Review Loop〉（Online／LOCAL 同步）

**Online 版 §2.1 擬改為**：

```markdown
### 2.1 Review Loop

- commit 異動 `LLM_MEMORY.md`、`README.md`、`ARCHIVE.md` 外之檔案（含程式、設定、`AGENTS.md`、`COMPONENT_MAP.md`、外移子檔、計畫／提案等），不加標籤或獨立欄位，於日誌「完成了什麼」寫明改了什麼與為何改（一行，決策理由進 `COMPONENT_MAP.md`），「下一個 agent 該做什麼」開頭寫「本次改動需要審閱：<檢查點／風險>」。
- 純更新 `LLM_MEMORY.md`／`README.md`／`ARCHIVE.md` 免寫「需要審閱」。
- **待審堆積提醒**：接手時未結「需要審閱」（含〈阻塞點〉）達 2 筆以上，開頭主動列出並問使用者當場簽結或開 `new session` 審閱，**不硬擋本次提交**；提醒不免除審閱，「不硬擋」僅指提交，禁跳過審閱開工。
- 首筆日誌或〈阻塞點〉含未結「需要審閱」時，接手須先審閱：以 `git diff <交接基準 commit>..HEAD` 檢視上一手完整異動（單一 `new session` 可批次審多筆），務必於覆蓋基準欄前執行（§0／§2），核對：
  1. 是否符合架構與規則、未破壞既有邏輯。
  2. 聲稱做過之測試／驗證於日誌是否留有紀錄。
  - 通過：新條目記結論並自〈阻塞點〉移除，始得續做原工作。
  - 不通過：禁自改上一手內容，僅於日誌記問題並停手待裁。
  - **需人類決議時**：回覆使用者須**詳述待決內容**、提供**建議參考選項**並附各選項**優缺點分析**（日誌仍守 1200 `bytes` 僅記摘要）。
- **禁左手審右手**：寫「需要審閱」之 agent 嚴禁在同一 `session` 自審剛交異動；無他工具或 `new session` 時，commit 後**停手**，寫「等待 `new session`／新工具審閱」並提醒使用者另開（可同工具，須獨立起手）。
- **雙軌結案**：
  * **使用者簽結（事後）**：使用者明示「我看過，結案」（或同義語），記時間與「使用者已審閱結案」並自〈阻塞點〉移除，效力同 `new session` 通過。
  * **使用者豁免（事前）**：使用者明示「本次不需審閱」，記「使用者於 `<時間>` 明示豁免本次審閱」後可直接續做；agent 禁自行豁免。
```

**LOCAL 版 §2.1 對齊差異**：
- 第一點「commit」改「交接」，刪「不加標籤或獨立欄位」。
- 第三點「提交」改「工作交接」／「交接」；第五點「commit」改「交接」。
- 第四點審閱改「依 `_handover/HOWTO.md`〈二、比對兩份快照〉檢視上一手異動」、**刪「，務必於覆蓋基準欄前執行（§0／§2）」**，並**保留**「**審閱結果須先列出『新增／刪除／修改』三類檔案清單**，再逐項說明，不得省略」。

---

### 草案 5（5A ＋ 升版檢查點）：Playbook 導入步驟與模板修補（Online／LOCAL 同步）

1. **`Step 1` 與 `B-Step 1` 盤點清單補列 `COMPONENT_MAP.md`**：
   - Online `Step 1`（L28）：`例如 .git、AGENTS.md、README.md、LLM_MEMORY.md、COMPONENT_MAP.md 等`
   - Online `B-Step 1`（L96）：`回報 AGENTS.md、CLAUDE.md、GEMINI.md、LLM_MEMORY.md、COMPONENT_MAP.md、README.md 在此專案中的存在狀況與大小…`
   - LOCAL `Step 1`（L50）：`例如 AGENTS.md、README.md、LLM_MEMORY.md、COMPONENT_MAP.md、_handover/ 等`
   - LOCAL `B-Step 1`（L112）：`回報 AGENTS.md、CLAUDE.md、GEMINI.md、LLM_MEMORY.md、COMPONENT_MAP.md、README.md、_handover/ 在此專案中的存在狀況與大小…`
2. **模板 5（`README.md` 頂端註解，Online L376／LOCAL L380）**：
   - 原：`<!-- AI AGENTS: Read ./AGENTS.md first, then ./LLM_MEMORY.md.`
   - 改：`<!-- AI AGENTS: Read ./AGENTS.md first, then ./LLM_MEMORY.md and ./COMPONENT_MAP.md.`
3. **模板 1 存檔聲明（Online L192／LOCAL L207）**：
   - 原：`> ⚠️ 本檔為模板：複製到實際專案後才生效。在 Development_Learning_Notes 筆記庫中僅為存檔，規則不適用於本庫。`
   - 改：`> ⚠️ 本檔為模板：複製到實際專案並刪除此行後才生效；存於 Playbook 來源專案時僅為範本，規則不適用。`（保留 `⚠️ 本檔為模板` 相容 `run_e2e_playbook_tests.sh`）
4. **Online 模板 2〈D. 已封存結論〉（L356）**：
   - 原：`## D. 已封存結論(自〈總結封存〉搬入,唯讀)`
   - 改：`## D. 已封存結論(自〈交接日誌〉壓縮搬入,唯讀)`
5. **升版同步檢查點**：
   - `Online.md`／`LOCAL.md`：文首版號、`Playbook-Version`（`13`／`7`）、`C-Step 1` 範例（Online L153／LOCAL L168）、〈版本紀錄〉。
   - 本倉：`AGENTS.md`、`README.md`（版號與 16 KB）、`COMPONENT_MAP.md`（§0／§1 版號、§2 定案 `D36` 並移出草案項、§4 補雙套件測試紀錄）、`LLM_MEMORY.md`（`P1` 改 3 檔、`P3`、`B2`、`E`、`D5`／`D34` 註記＋`D36`）。
   - 測試：`tests/run_hook_tests.sh` 第 12 節新增「無 `scripts/hooks/` 或缺腳本時自檢保留空值、不誤設 `core.hooksPath`」對照測項（對應 2A／D32）。

---

### 草案 6（LOCAL §2、雙版 §3～§6 精簡與模板 2 術語同步）

- **LOCAL §2 對應精簡**：
  ```markdown
  ## 2. 交接協定（硬規則）

  - 結束段落或切換 agent 前須建交接快照；**依 `_handover/HOWTO.md` 執行，禁略步驟**，且建快照前須先更新 `LLM_MEMORY.md`（§0）。
  - 接手僅依最新快照 ＋ `LLM_MEMORY.md`〈交接日誌〉起手，禁推測未記意圖。
  - 禁手動建立、刪除或修改 `_handover/snapshots/` 既有快照（唯一還原點）。
  - **不設快照保留上限**，禁自行刪舊快照；空間不足時於日誌提案待使用者裁定。
  ```
- **Online／LOCAL §3**：Online §3（`Commit 格式`）與 LOCAL §3（`階段標籤`）原文已足夠精煉，**維持原文不動**。
- **Online §4 擬改為**：
  ```markdown
  ## 4. 邊界

  - **作用範圍限本檔目錄及其子目錄**（巢狀時皆以本目錄為準）：
    * 規則衝突從本檔，不依上層改變做法。
    * **禁改上層 `AGENTS.md`、`LLM_MEMORY.md`、`COMPONENT_MAP.md`**，禁將本目錄日誌寫入上層，各自獨立交接。
    * 上層可讀（理解 `context`）；需動本目錄外檔案須先報請使用者同意。
  - `README.md` 為人類向文件，禁寫規劃、狀態、待辦。
  - 未經使用者明示禁改本檔（`AGENTS.md`）。
  - commit 受 `scripts/hooks/` 檢查（§3／`commit-msg` 白名單＋管轄 `LLM_MEMORY.md`），未過硬擋；禁 `--no-verify` 略過（未裝 hook 見 §0 自檢）。
  ```
- **LOCAL §4 對應精簡**（保留分支 C 覆蓋例外與無強制攔截力聲明）：
  ```markdown
  ## 4. 邊界

  - `README.md` 為人類向文件，禁寫規劃、狀態、待辦。
  - 未經使用者明示禁改本檔（`AGENTS.md`）；**例外**：執行分支 C 升級時視為明示，由 Playbook 整份覆蓋。
  - 禁改 `_handover/HOWTO.md` 放寬交接要求；流程有誤於日誌提案待裁。
  - 本工作流無機制層硬擋，§2 靠自律；繞過會使歷程失真，無法審閱或回退。
  ```
- **Online §5 擬改為**（LOCAL 版於「程式碼慣例」後補「、快照額外排除項目」）：
  ```markdown
  ## 5. 專案技術脈絡

  - 建置／測試指令、程式碼慣例等實況一律記於本目錄 `COMPONENT_MAP.md`（見 §0）並隨實況更新，禁放會封存之 `LLM_MEMORY.md`。
  - 本檔為憲法，不記專案差異；各專案 `AGENTS.md` 條文完全一致。
  ```
- **Online §6 擬改為**（LOCAL 版「commit」改「快照」）：
  ```markdown
  ## 6. 對人訂正

  - **限當前 `turn` 剛做的回答**：使用者指證有誤且確認無異議時，簡短承認直接修正並繼續，禁耗 `token` 解釋上次為何做錯。
  - 已交接 commit、已定案計畫仍走 §1 與 §2.1。
  ```
- **Online／LOCAL 模板 2 術語同步**：
  - Online L308：`禁止改填本次 commit 的雜湊` → `禁止改填本次 commit hash`
  - Online L351：`凡宣告某機制或忽略規則已啟用` → `凡宣告某機制或 .gitignore 規則已啟用`
  - Online L345／LOCAL L349：`同一輪接手` → `同一 session`（保留「換階段」指 §1）

---

## 三、延後討論與擱置項目（尚未定案，不入本輪升版）

### 延後討論（2026-11-18 裁示：暫緩待議）

- **D 區：`build micro-loop` 規範** — 待定是否不入通用憲法或僅作程式碼倉可選原則。
- **D 區：補充 `B-Step 2` 掃描對照表** — 實況掃描屬 `B-Step 4`；待定是否補技術棧對照表。
- **E 區：多 LLM 生態分化規則** — 待定是否僅放 `adapter`／`launcher` 而非進憲法。
- **第 4 份文件紀錄 `context window`** — 暫緩，本輪先由草案 1 控管 `COMPONENT_MAP.md` 16 KB 上限。

### 擱置／暫不開工（2026-11-18 裁示：**絕對不擅自開工**）

- **Online v13／LOCAL v7 正式升版**：待 `new session` 審閱本草案並獲使用者明示開工後再改 `AGENTS.md` 與 `src/`。
- **本獨立倉整備**：補裝 `scripts/hooks/`、`.gitattributes`（`scripts/hooks/* text eol=lf`）並啟用 `core.hooksPath`；修 `tests/run_e2e_playbook_tests.sh` 舊路徑（L11–15／L39）與 `python3` 相容，更新 `COMPONENT_MAP.md` §0／§1 舊 monorepo 說明。
