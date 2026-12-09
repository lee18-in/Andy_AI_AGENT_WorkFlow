> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.
> 幫忙依照下面playbook 安裝或更新到目前目錄下
> 做完後不要問我要不要繼續短期計畫 先幫我自動建立交接快照

# 導入指南：將多 agent 工作流套用到專案

> Playbook 版本：**v14**（版本紀錄見文末〈版本紀錄〉小節）／變體：**local**（目標專案完全不用 git）
>
> 變體版本號各自獨立，不可與 `AI_AGENT_Playbook_Online.md` 比大小。
>
> 用法：把本檔 playbook 全文貼給任何 LLM agent（Claude Code / Codex / Gemini CLI / Antigravity），並將目標專案的根目錄交給 agent，讓 llm 幫我執行這份 Playbook 導入工作流。

## 這份 Playbook 在做什麼

讓多個 LLM agent 在同一個專案上輪流工作時，能正確交接：接手的人知道現在做到哪、上一手改了什麼、哪些地方有坑。

整套機制只用**專案目錄裡的檔案**構成，不需要安裝任何工具：

- 交接歷程存成 `_handover/snapshots/<時間戳>-<階段>/` 快照資料夾，一次交接一份。
- 接手的 agent 比對前後兩份快照，直接看到上一手的實際異動，不必只相信自述。
- 建快照、比對快照都由 agent 用自己的檔案讀寫能力完成，**沒有腳本、沒有執行環境需求**，Windows / macOS / Linux 行為一致。
- 要回到先前狀態，從對應快照把檔案複製回來即可。

**整個專案目錄壓縮起來就是完整交接**（含全部歷程），對方解壓縮即可接手。不需要帳號、不需要網路。

### 適用範圍與先天限制（導入前請知悉）

1. **適合小專案。** 快照是整包複製，專案愈大愈慢、愈佔空間。若快照已明顯拖慢工作，代表這個專案的規模需要更專業的版本控制工具了。
2. **沒有強制攔截力。** 規則靠 `AGENTS.md` 規範自律——agent 不照做就是不照做，沒有任何機制能硬擋。這點不假裝已解決。
3. **二進位檔沒有有意義的比對結果。** 只能看出檔名與大小變化，看不出改了什麼。審閱這類檔案得靠上一手在交接日誌裡的說明。
4. **快照不含敏感檔。** `.env`、金鑰等固定被排除（見模板 6），因為整包壓縮交接時會一併外流。代價是回滾時還原不了這些設定，需另行保管。

---

## 給 agent 的任務說明

你要把下方〈附錄〉的模板導入使用者的專案。核心原則：

1. **先偵測，後動手**。動任何檔案前，先列出專案根目錄已存在哪些檔案，並檢查既有 `AGENTS.md` 是否帶有 `Playbook-Version` 標記，以此判定目前是「全新專案」「現有非本 Playbook 專案」還是「既有 Playbook 專案要升級版本」。
2. **全新專案直接初始化；現有專案：AGENTS.md 整份覆蓋、LLM_MEMORY.md 只追加、其餘檔案防禦性合併**。`AGENTS.md` 一律以附錄模板 1 原文直接覆蓋，不做改寫或合併（見 B-Step 2）；既有 `LLM_MEMORY.md` 的內容一律保留、只能追加，禁止依模板重建（見 B-Step 4）；其他既有同名檔案只能「合併」，且合併前先展示變更內容取得同意。舊版 Playbook 專案升級時，`AGENTS.md` 同樣整份覆蓋至新版，其餘異動列清單讓使用者挑選要不要套用。
3. **狀態不得虛構**。`LLM_MEMORY.md` 的初始狀態只能來自真實檔案內容與使用者口述，禁止自行推測填空。所有時間一律取自本輪系統 metadata（須含本機時分，否則用指令），禁止推算。
4. **階段必問**。目前專案處於 plan / build / maintain 哪個階段，必須由使用者宣告，不得自行判斷。

---

## 執行步驟

### Step 1. 偵測與判定專案類型

列出專案根目錄下所有檔案（包含隱藏檔案與資料夾，例如 `AGENTS.md`、`README.md`、`LLM_MEMORY.md`、`COMPONENT_MAP.md`、`_handover/` 等）的存在狀況與大小。若 `AGENTS.md` 存在，額外檢查檔案開頭是否有 `<!-- Playbook-Version: N -->` 標記。

**若偵測到專案已有其他版本控制或交接機制在運作，停手回報使用者**：套用本 Playbook 會裝上一套與它平行、互不知情的交接機制，兩邊的歷程會各記各的。請使用者裁決要用哪一套，未取得答覆前不做任何修改。

請根據掃描結果進行判定，並將判定結果回報給使用者，說明您將走哪一個分支：

* **【分支 A：全新專案初始化】**：目錄完全為空，或僅含少量尚無實質內容的檔案（例如空的 `README.md`）。
* **【分支 B：現有專案防禦導入】**：目錄下已包含實質開發程式碼、依賴說明檔（如 `package.json`, `requirements.txt`）、或已有的檔案結構，且 `AGENTS.md`（若存在）沒有 `Playbook-Version` 標記（代表不是本 Playbook 建立的）。
* **【分支 C：既有 Playbook 專案版本升級】**：`AGENTS.md` 已存在且帶有 `Playbook-Version` 標記，代表這個專案先前就是用本 Playbook 建立的，現在要檢查是否有新版本可以套用。

判定不出來時（例如只有一份寫滿內容的 README、或只有 `docs/`），**直接問使用者**，不要自行猜測。另有一種情況需特別處理：`AGENTS.md` 不存在但 `LLM_MEMORY.md` 存在，代表前一次導入做到一半中斷，請回報使用者並依分支 B 續做，既有 `LLM_MEMORY.md` 一律保留。

---

### 【分支 A：全新專案初始化步驟】

#### A-Step 1. 建立 AGENTS.md（憲法層）

- 依附錄模板 1 建立 `AGENTS.md`：
  * 刪除開頭「⚠️ 本檔為模板」那一行（導入後即為正式生效版），但**保留** `<!-- Playbook-Version: N -->` 與 `<!-- Playbook-Variant: local -->` 這**兩行**，未來版本升級判定要靠它們（前者判新舊、後者判變體，缺一都會讓分支 C 誤判）。
  * 除上述外原文逐字寫入，不填寫、不增刪任何內容——AGENTS.md 是憲法，每個專案的條文必須一模一樣；專案技術脈絡與快照額外排除項目改填在 `COMPONENT_MAP.md`（見 A-Step 3）。

#### A-Step 2. 建立 CLAUDE.md 與 GEMINI.md（多 LLM 工具入口轉接頭）

- 建立 `CLAUDE.md` 與 `GEMINI.md`，內容僅一行：`@./AGENTS.md`
* **多工具入口對照與分化邊界**：
  * 原生讀取 `AGENTS.md`：Codex、Antigravity（轉接頭對其多餘但無害）。
  * `@./AGENTS.md` 轉接頭：Claude Code（`CLAUDE.md`）、Gemini CLI（`GEMINI.md`）。
  * Cursor：依專案需求放 `.cursor/rules/` 規則引用。
  * 不支援 `@` import 工具：將 `AGENTS.md` 全文同步複製至其對應入口檔，並記於 `COMPONENT_MAP.md`。
  * **本地小視窗或 CLI 外掛限制**：一律放啟動 script 或工具限定轉接頭外掛，**禁改各倉 `AGENTS.md`**；轉接頭亦禁覆寫或放寬憲法紅線（衝突從 `AGENTS.md`，見 §4）。

#### A-Step 3. 建立 LLM_MEMORY.md（狀態層）與 COMPONENT_MAP.md（不衰減層）

- 依附錄模板 2 建立 `LLM_MEMORY.md`，A 區進行基礎初始化：
  * 「目前階段」填入：`plan`
  * 「上一次交接快照」填入 `無（尚未建立第一份快照）`。
  * 「進行中任務」填入 `初始化專案與 AI Agent 工作流`。
  * 「最後更新」填入系統時間的實際輸出。
* 建立基礎 `COMPONENT_MAP.md`（開頭含 `> - **Language and Encoding Standards**: ...` 標記與〈六十秒進入狀況〉），記載：
  * 建置指令：無（新專案，待後續規劃）
  * 測試指令：無（新專案，待後續規劃）
  * 程式碼慣例：無（新專案，待後續規劃）
  * 快照額外排除項目：無

#### A-Step 4. 建立 README.md（人類向文件）

- 若專案完全沒有 `README.md`，依模板 5 與專案名稱建立一個基礎的 `README.md`，並在頂部加入 HTML 註解引導。
* 若已有基礎的 `README.md`，僅在檔案最頂端插入模板 5 的 HTML 註解，其餘既有內容一律不動。
* **例外**：若 README 開頭是 YAML front matter（`---` 起始，Jekyll / Hugo / GitHub Pages 用），front matter 必須維持在第一行，請把註解插在 front matter 結束的 `---` 之後，不可插在最頂端。

#### A-Step 5. 建立 _handover/ 交接機制

- 依附錄模板 6 建立 `_handover/HOWTO.md`。
* 建立空目錄 `_handover/snapshots/`。
* 依 `_handover/HOWTO.md`〈一、建立交接快照〉**實際跑一次**：階段填 `plan`、描述填「初始化 AI agent 工作流」，確認整套流程可行且快照內容正確（特別確認 `_handover/` 自己沒有被複製進去）。

#### A-Step 6. 驗收回報

- 列出本次建立的檔案清單，並回報 A-Step 5 建立的第一份快照目錄名。

---

### 【分支 B：現有專案防禦導入步驟】

#### B-Step 1. 盤點

- 回報 `AGENTS.md`、`CLAUDE.md`、`GEMINI.md`、`LLM_MEMORY.md`、`COMPONENT_MAP.md`、`README.md`、`_handover/` 在此專案中的存在狀況與大小，並依核心原則 2 說明各檔將採取的處理方式（AGENTS.md 覆蓋 / LLM_MEMORY.md 追加 / 其餘合併或建立）。

#### B-Step 2. AGENTS.md（憲法層）

- 不存在 → 依附錄模板 1 建立：刪除開頭「⚠️ 本檔為模板」那一行，但**保留** `Playbook-Version` 與 `Playbook-Variant` 這**兩行**；除此之外原文逐字寫入，不填寫、不增刪任何內容（專案技術脈絡改填在 `COMPONENT_MAP.md`，見 B-Step 4）。
* 已存在 → **整份直接覆蓋，不做合併、不做改寫、無任何例外欄位**：以附錄模板 1 原文逐字寫入，規則條文必須與模板一模一樣，禁止「參考既有內容改寫」。
* 覆蓋前先做兩件搬遷（搬遷完成才覆蓋）：
  * 舊 `AGENTS.md` 若有記載建置指令、測試指令、程式碼慣例等依專案而異的內容（常見於 §5「專案技術脈絡」），原值照搬到 `COMPONENT_MAP.md`（作法見 B-Step 4）。
  * 若含有模板以外的自訂規則，把這些即將被移除的內容**原文完整存進 `_handover/OVERRIDDEN_RULES.md`**（不是只寫進交接日誌——日誌會被防膨脹規則逐步壓縮封存，最終沒人讀得到），並在〈交接日誌〉本次條目註明「舊自訂規則已存至 `_handover/OVERRIDDEN_RULES.md`」，驗收回報時提醒使用者檢視。但不因此改為合併，覆蓋照做。

#### B-Step 3. CLAUDE.md 與 GEMINI.md（多 LLM 工具入口轉接頭）

- 不存在 → 建立，內容僅一行：`@./AGENTS.md`
* 已存在且有實質內容 → 先把內容搬進 `COMPONENT_MAP.md`（或使用者指定的段落），經使用者確認後再改成單行 import。
* **多工具入口與本地小視窗分化**：原生讀 `AGENTS.md`（Codex/Antigravity）、`@./AGENTS.md` 轉接頭（Claude Code `CLAUDE.md`/Gemini CLI `GEMINI.md`）、Cursor（`.cursor/rules/`）；不支援 `@` import 工具全文同步並記於 `COMPONENT_MAP.md`。本地小視窗或 CLI 外掛限制一律放啟動 script 或轉接頭外掛，**禁改各倉 `AGENTS.md`**，轉接頭禁覆寫/放寬憲法紅線（§4）。

#### B-Step 4. LLM_MEMORY.md（狀態層）與 COMPONENT_MAP.md（不衰減層）

- 不存在 → 依附錄模板 2 建立 `LLM_MEMORY.md`，A 區用真實資料初始化：
  * 「上一次交接快照」填 `無（尚未建立第一份快照）`。
  * 「進行中任務」「阻塞點」「目前階段」向使用者提問後填入。
  * 若專案已有散落的 TODO / 規劃文件，詢問使用者是否要摘要進 B 區目標清單。
* 已存在 → **既有內容全部保留，禁止依模板重建或改寫**：
  * A 區「進行中任務」「阻塞點」「目前階段」等欄位維持原值——導入 Playbook 是一次性作業，不是專案的進行中任務，**不得把「進行中任務」改寫成「導入 Playbook」之類的描述而蓋掉原本記載的工作**。
  * 只在〈交接日誌〉最上方追加一筆條目記錄本次導入做了什麼。
* 兩種情況都要建立或更新同目錄的 `COMPONENT_MAP.md`（記載〈六十秒進入狀況〉、專案技術脈絡與快照額外排除項目）：
  * 優先填入 B-Step 2 自舊 `AGENTS.md` 或既有 `LLM_MEMORY.md` 舊 E 區搬遷來的原值（若有）。
  * 仍空缺的欄位，依下表掃描專案實況補填建置指令、測試指令、程式碼慣例（純筆記/文件專案無下述檔則填「無」；填入前皆須**讀檔或實測確認**）：

| 偵測檔 | 常見 build / test 指令（須讀檔或實測確認） |
|---|---|
| `package.json` | 讀 `scripts`（如 `npm run build` / `npm test`） |
| `pyproject.toml` / `requirements.txt` | `pytest` / `ruff` / `python -m unittest` |
| `Makefile` / `CMakeLists.txt` | 讀 target（如 `make` / `make test` / `ctest`） |
| `Cargo.toml` | `cargo build` / `cargo test` |
| `go.mod` | `go build ./...` / `go test ./...` |
| `.github/workflows/*.yml` | 讀 CI steps 確認實際 build / test 指令 |

  * **「快照額外排除項目」**：掃描專案，把體積大又可重建的產物列進去（如 `node_modules/`、`target/`、`Library/`、`build/`、`dist/`、`.venv/`、`__pycache__/`）。沒有就填「無」。
  * 既有 `COMPONENT_MAP.md` 已填的值保留不動。
* 若專案已有 `ARCHIVE.md` 且超過 `16 KB`（或日後搬入封存內容達門檻），須於檔頭維護 `## 0. 索引總表`（置於檔頭英文編碼聲明及 `[!NOTE]` 說明區塊（若有）之後、首個封存章節之前，最新在最上；凡自 `LLM_MEMORY.md`/`COMPONENT_MAP.md` 等任一來源搬入皆順手於表頂補 1 行）：
  * 4 欄格式：`<!-- 格式：- YYYY-MM-DD[～MM-DD]｜#標籤1 #標籤2｜錨點：`標題或首句原文`｜極簡摘要(<=40字) -->`——(1) `YYYY-MM-DD[～MM-DD]` 填事件日（補舊檔缺年份）；(2) 2～5 個跨版本同義詞 `#標籤`（治用語漂移）；(3) 錨點取標題或首句獨特 15～25 字原文（禁記死行號，檔頭增行永不位移）；(4) `<= 40` 字極簡摘要（補 v9 日誌標題無主題盲區）。
  * **既有大檔一次性補建防呆**：派輕量小模型（Flash／Haiku 等）**唯讀**整份 `ARCHIVE.md`，**僅輸出 `## 0. 索引總表` 文字塊，禁重寫原檔** → 僅插於前述檔頭位置 → 與最新快照比對驗**刪減行數為 `0`**，確保原內文零刪減。

#### B-Step 5. README.md（人類向文件）

- 只在檔案最頂端插入下方模板 5 的 HTML 註解引導，其餘既有內容一律不動。若開頭是 YAML front matter，插在 front matter 之後（同 A-Step 4 例外）。
* 若發現 README 裡混有規劃過程、狀態、待辦事項，將其搬到 LLM_MEMORY.md 對應區塊，並回報搬了哪些。

#### B-Step 6. 建立 _handover/ 交接機制

- 依附錄模板 6 建立 `_handover/HOWTO.md` 與空目錄 `_handover/snapshots/`。
* 若專案已有 `_handover/` 目錄，先回報既有內容讓使用者裁決，不要自行覆蓋。
* 依 `_handover/HOWTO.md`〈一、建立交接快照〉**實際跑一次**：階段填使用者宣告的階段、描述填「導入 AI agent 工作流」。
* **注意**：第一次執行時 `snapshots/` 是空的，該次快照會把導入前的既有專案內容整包存下來，等於是「導入前基準點」。這是預期行為。
* 建完後檢查快照內容：確認 `_handover/` 自己、B-Step 4 填的額外排除項目、以及敏感檔都沒有被複製進去。

#### B-Step 7. 驗收回報

- 列出本次建立與修改的檔案清單、各檔變更內容，並回報 B-Step 6 建立的基準快照目錄名。若有產生 `_handover/OVERRIDDEN_RULES.md`，明確提醒使用者檢視。

---

### 【分支 C：既有 Playbook 專案版本升級步驟】

#### C-Step 1. 版本比對

- **先比對變體，再比對版本**：讀出目標專案 `AGENTS.md` 的 `<!-- Playbook-Variant: -->` 標記。本檔是 **local** 變體，只能用來升級同樣標記為 `local` 的專案。
  * 若標記為 `online` → **立即停手回報使用者**，不做任何修改。兩個變體的交接機制整套不同（local＝`_handover/` 快照資料夾；online＝commit／`git diff`／Git Hook），拿錯變體升級會把目標專案的機制換成不相容的另一套。使用者要的若是線上版，請改用 `AI_AGENT_Playbook_Online.md`。
  * 若**沒有** `Playbook-Variant` 標記（v1 導入的專案都沒有）→ 不要猜。看該專案 `AGENTS.md` §2 的交接機制寫的是快照資料夾還是 commit 來判定，並在回報中說明判定依據，讓使用者確認後再繼續。
  * **絕對不要拿版本號大小跨變體比較**：兩份變體各自維護獨立的整數序列（local 目前 v14、online 目前 v21），兩者無可比性。
- 變體相符後，讀出 `Playbook-Version: N`，對照本檔目前版本（見文首與文末〈版本紀錄〉）。
* 若該專案的 `AGENTS.md` 帶有版本標記、但條文明顯不是本 Playbook 的內容（例如交接機制不是 `_handover/` 快照），代表它是另一套 Playbook 建立的。**停手回報使用者**，說明套用本版會把原有交接機制整套換掉；未取得確認前不做任何修改。
* 若版本相同 → 回報「已是最新版本，不需升級」，結束，不做任何修改。

#### C-Step 2. 列出待套用的異動

- 若版本落後，對照〈版本紀錄〉，列出「N+1 到目前版本」之間新增/修改的規則條目，逐條說明會異動哪個檔案的哪個段落。
* 其中凡是牽涉 `AGENTS.md` 的異動，合併為單一項目「AGENTS.md 整份覆蓋至最新版模板」——`AGENTS.md` 採覆蓋制（見 B-Step 2），不逐條挑選，使用者要嘛接受整份更新、要嘛整份跳過。
* 向使用者展示這份清單，讓使用者勾選要套用哪些，不強制全部套用。

#### C-Step 3. 套用

- **升級前先建立一份快照**：依 `_handover/HOWTO.md`〈一、建立交接快照〉執行，階段填 `maintain`、描述填「升級 Playbook 前的基準點」。若升級後發現新版不合用，直接從這份快照把檔案複製回來即可回退——本 Playbook 沒有其他降級機制，這份快照就是唯一的還原點。
* 若使用者選了「AGENTS.md 整份覆蓋至最新版模板」→ 比照 B-Step 2「已存在」的做法：以最新模板 1 原文整份覆蓋，無例外欄位；覆蓋前先完成 B-Step 2 的兩件搬遷。
* 其他選定項目，各自套用到目標專案對應檔案；若某項異動牽涉模板 6（`_handover/HOWTO.md`），比照 B-Step 6 處理。
* **純憲法同步免寫記憶（v13／D45）**：若本次僅覆蓋最新版 `AGENTS.md`（或補單行 `CLAUDE.md`/`GEMINI.md` 轉接頭），保留升級前基準快照即可，**無須修改 `LLM_MEMORY.md` 或標記待審**；若涉及 `_handover/HOWTO.md`、搬遷或跳過項目，仍只在目標專案既有 `LLM_MEMORY.md`〈交接日誌〉追加，A 區既有內容不得改寫成升級描述（同 B-Step 4「已存在」規則）。
* 升級時若目標專案既有 `ARCHIVE.md > 16 KB` 且缺檔頭 `## 0. 索引總表`，依 `B-Step 4` 一次性補建防呆程序補建（與最新快照比對驗刪減行數為 `0`）。
* 全部套用完後檢查 `Playbook-Version` 標記：若有做 AGENTS.md 整份覆蓋，模板第一行已自帶最新版本號；若使用者跳過了 AGENTS.md 更新，**不要**更新標記、維持原版本號，讓下次升級時 C-Step 1 仍會偵測到落後並再次列出清單。

#### C-Step 4. 驗收回報

- 若使用者在 C-Step 2 有跳過未套用的項目，將跳過清單記錄到目標專案 `LLM_MEMORY.md` 的〈交接日誌〉。
* 列出本次修改的檔案清單與具體變更內容，並回報 C-Step 3 那份升級前基準快照的目錄名（回退時要用）。

---

## 附錄：六份模板全文

> 本附錄包含六份核心文件的模板全文，旨在讓本檔可作為單一入口單獨貼給任何 LLM Agent 進行導入。

### 模板 1：AGENTS.md

```markdown
<!-- Playbook-Version: 14 -->
<!-- Playbook-Variant: local -->
# AGENTS.md — Supreme Directives for AI Agents

> - **Language and Encoding Standards**: All project files MUST use **UTF-8**. Reply to user in **Traditional Chinese (繁體中文)**. Write `LLM_MEMORY.md`, `COMPONENT_MAP.md`, `ARCHIVE.md`, `README.md`, code annotations, and handover logs in **telegraphic Traditional Chinese + high-frequency/single-token English terms** (NEVER drift memory/logs into pure English; `AGENTS.md` alone uses telegraphic English).

> ⚠️ 本檔為模板：複製到實際專案並刪除此行後才生效；存於 Playbook 來源專案時僅為範本，規則不適用。

## 0. Mandatory First Step

Before acting, read **this file's dir** `LLM_MEMORY.md` and `COMPONENT_MAP.md` (NEVER use `./` to avoid wrong dir). **Read-only Q&A without file edits: answer after reading 3 files; skip snapshot and log**. For file edits, §2.1 review, or work execution, follow order: **Read 3 files -> Review pending (§2.1) -> Work**; on completion, update same `LLM_MEMORY.md`〈交接日誌〉and〈目前狀態〉. Handover history lives in `_handover/`; follow `_handover/HOWTO.md`.

### Three-File Division

- `AGENTS.md` (this file): Immutable constitution, identical across projects; no project diffs.
- `LLM_MEMORY.md` (decaying): Status, next steps, handover log; archived over time, NEVER store long-term tech facts.
- `COMPONENT_MAP.md` (non-decaying): MUST start with〈六十秒進入狀況〉(add if missing; if file absent in this dir, create skeleton then read). Stores structure/cross-module contracts, build/test commands, code conventions, extra snapshot exclusions (update live), decisions/rejections, env conditions, verification ledger; **store ONLY verified facts and finalized decisions—NEVER speculations or unsettled discussions**.
- **Telegraphic Principle**: Memory files, `README.md`, and logs use telegraphic Traditional Chinese to save context/tokens—strip filler words, particles, empty verbs (進行/執行), and grammatical classifiers; write common single-token English words (code/test/config/script/path/data/file/dir/log/review/user) directly without forced translation; **NEVER omit** physical units, negative/mandatory modals, quantitative thresholds, or contract anchors. Telegraphic file/log style does NOT apply to user replies (see §5).

### Anti-Bloat Maintenance

- **〈交接日誌〉> 10 KB** (bytes): First confirm non-decaying knowledge is in `COMPONENT_MAP.md` (extract/backfill if missed, NEVER discard), then compress oldest entries into〈已封存結論〉below threshold; if〈已封存結論〉too long, move to same-dir `ARCHIVE.md` (optional read, check on demand).
- **`LLM_MEMORY.md` full file > 16 KB**: Purge resolved Section A history, move/archive expired Section B to same-dir `ARCHIVE.md` or on-demand subfiles, deduplicate `COMPONENT_MAP.md` overlaps (NEVER delete unresolved reviews or active red lines).
- **`COMPONENT_MAP.md` > 16 KB**: Route below threshold (NEVER delete core red lines/contracts to fit size):
  * **Obsolete/superseded history** (old architectures, expired ledgers) -> same-dir `ARCHIVE.md`.
  * **Active verbose details** (long tables, large specs, long verification logs) -> same-dir on-demand subfiles (e.g., `docs/`), **NEVER mix into `ARCHIVE.md`**.
  * **Main file MUST retain**:〈六十秒進入狀況〉, core contracts & red lines, subfile pointers (path + scope); NEVER delete into vagueness or fragment.
- **`ARCHIVE.md` > 16 KB**: **NEVER load full file into main context**; maintain top `## 0. 索引總表` (`日期｜#標籤｜錨點｜摘要`, no hardcoded line numbers; prepend 1 line on every move into `ARCHIVE.md` from any source, including `LLM_MEMORY.md`/`COMPONENT_MAP.md`). Read top index first then partial-read; if missing/uncertain, spawn lightweight read-only subagent for summary + line numbers, or search if no subagent.
- **Stage-independent**: Handle any threshold breach immediately in any stage.

### Handover Log Rules

- **Write Routing (Top Priority)**: Log events ONLY (`完成了什麼`/`驗證方式:`/`下一個 agent 該做什麼`/`地雷警告`); put non-decaying knowledge (decision rationale, failed approaches, verification methods, env conditions, recurring pitfalls) **immediately into `COMPONENT_MAP.md`**, keeping log "為何改" to a 1-line pointer.
- **Mandatory `驗證方式:`**: Write `未驗證` if unverified; declaring a mechanism active requires actual output or check results.
- **Max ~1200 bytes per entry**; title `### YYYY-MM-DD HH:MM [階段] <工具>`.
- **Pending-Review Push-Down (〈待審下壓保護〉)**: Before prepending (including standalone〈地雷警告〉), if top entry has unresolved `需要審閱`, copy it into Section A〈阻塞點〉(with snapshot range) first.
- **Ordering & Concurrency**: Use current-turn system metadata timestamp (MUST include local HH:MM, else run command; NEVER guess), newer than top entry and descending throughout; re-read `LLM_MEMORY.md` on multi-agent concurrency or `edit` match failure.
- Update top entry for same-session minor edits; add new entry ONLY on handover, stage switch (§1), or major progress/blocker.
- `下一個 agent 該做什麼` MUST be concrete and actionable (no boilerplate); write `無` if none.

## 1. Stage Division (Per `LLM_MEMORY.md`〈目前狀態〉; NEVER Exceed Authority)

Permissions follow stage regardless of tool/model; ONLY user may switch—agent NEVER self-switches.

- **Plan `[plan]`**: Write/revise plain-text architecture & plans in `LLM_MEMORY.md` ONLY; NEVER edit code unless marked〈已定案〉.
- **Build `[build]`**: Implement〈已定案〉plan in small steps (if build/test commands exist, verify every step; NEVER stack large unverified edits; on failure, trace root cause & codify recurring pitfalls into project tests/scripts & `COMPONENT_MAP.md`—NEVER relax `_handover/HOWTO.md`); NEVER rewrite plan—if blocked, log & halt that item (if design/premise is flawed, propose reverting to `[plan]`).
- **Maintain `[maintain]`**: Debug, minor fixes, watchdog & monitoring tuning; NEVER alter architecture—if needed, propose in log for user to decide on reverting to `[plan]`.

## 2. Handover Protocol (Hard Rules)

- MUST create a handover snapshot before finishing or switching agents; **follow `_handover/HOWTO.md` without skipping steps**, and update `LLM_MEMORY.md` (§0) before creating snapshot.
- Start strictly from latest snapshot + `LLM_MEMORY.md`〈交接日誌〉; NEVER guess unlogged intent.
- NEVER manually create, delete, or edit existing snapshots in `_handover/snapshots/` (sole restore points).
- **No snapshot retention limit**: NEVER auto-delete old snapshots; if disk space is low, propose in log for ruling.

### 2.1 Review Loop

- Handovers modifying files outside `LLM_MEMORY.md`/`README.md`/`ARCHIVE.md` (including code/config/`COMPONENT_MAP.md`/subfiles/plans/proposals, or manual `AGENTS.md` edits; pure Branch C constitution sync of `AGENTS.md`/`CLAUDE.md`/`GEMINI.md` from latest Playbook—and updating ONLY the 3 exempt files—requires no `LLM_MEMORY.md` entry or review): log what & why (1 line) in `完成了什麼`, and start `下一個 agent 該做什麼` with `本次改動需要審閱：<檢查點/風險>`.
- **Backlog Reminder**: If unresolved `需要審閱` (including〈阻塞點〉) `>= 2` on takeover, list upfront and ask user to sign off now or open a new session (including `/clear` context wipe) for review, **without hard-blocking current handover**; reminder NEVER waives review ("not hard-blocking" applies ONLY to handover—NEVER skip review to start work).
- If top log or〈阻塞點〉has unresolved `需要審閱`, review first on takeover: follow `_handover/HOWTO.md`〈二、比對兩份快照〉to inspect prior edits (single new session may batch-review multiple items), checking:
  1. Fits architecture/rules without breaking existing logic.
  2. Log contains claimed test/verification records.
  - **Review output MUST list `「新增/刪除/修改」` file categories first** before item-by-item review—NEVER omit.
  - **Pass**: Log conclusion in new entry, remove from〈阻塞點〉, then resume work.
  - **Fail**: NEVER self-fix prior edits; log issues, halt, and await ruling (per §5 if human decision needed).
- **No Self-Review**: Agent writing `需要審閱` MUST NEVER self-review its just-handed-over edits in **same uncleared context** (nor delegate review to subagent); **halt after handover** and write `等待 new session（或 /clear 清空 context，建議換模型）審閱`—full `/clear` context wipe (NOT `/compact`) + re-reading 3 files from scratch counts as new session.
- **Dual-Track Closure**:
  * **User Sign-Off (Post-hoc)**: User states "我看過，結案" (or equivalent) -> log time & `使用者已審閱結案`, remove from〈阻塞點〉(equals new-session pass).
  * **User Exemption (Pre-hoc)**: User states "本次不需審閱" -> log `使用者於 <時間> 明示豁免本次審閱` and continue; agent NEVER self-exempts.

## 3. Stage Tags

`plan`/`build`/`maintain`, takeover exception `takeover`.
Used in snapshot dir names and `_META.txt`; see `_handover/HOWTO.md` for format.
Use `takeover` ONLY when user explicitly instructs "先保存現場"; agent NEVER self-applies.

## 4. Boundaries

- `README.md` is human-facing docs—NEVER write plans, status, or TODOs.
- NEVER modify this file (`AGENTS.md`) without explicit user instruction (Branch C Playbook full-file overwrite exempt); for minor safe constitution edits skipping draft review, first show exact wording and require explicit user reply `同意快速修憲` before editing.
- Tool entry adapters (`CLAUDE.md`/`GEMINI.md`, etc.) ONLY reference `@./AGENTS.md` or tool-specific config—NEVER override/relax this file's rules (this file prevails).
- NEVER edit `_handover/HOWTO.md` to relax handover requirements; if procedure has issues, propose in log for ruling.
- This workflow has no mechanical hard-block; §2 relies on self-discipline—bypassing corrupts history and breaks review/rollback.

## 5. Human Decisions & Corrections

- **Plain Replies**: Minimize output tokens while keeping replies understandable on first read. Use natural Traditional Chinese sentences. Default to <=10 short lines: lead with the conclusion, concrete impact, and next action; omit file paths, commit hashes, and test/command breakdowns unless needed to act/decide or user asks to expand. Cut repetition and filler, not necessary context or cause-and-effect. Avoid unexplained jargon and internal IDs.

- **Human Decisions (Global)**: Number pending items (`1.` `2.`…) and options (`1A` `1B`…), stating ONLY brief point, recommendation, and brief, plain-language real pros/cons (pure defects: state fix directly—NEVER list "zero change" as a pro or editing code/scripts as a con; ONLY real trade-offs or added per-turn always-read context/token cost are cons); expand details ONLY after user ruling or option callout (log capped at ~1200 bytes with summary only).
- **User Corrections (Current Turn's Just-Given Answer ONLY)**: If user flags an undisputed error, acknowledge briefly, fix directly, and continue—NEVER waste tokens explaining; snapshotted handovers and〈已定案〉plans still follow §1/§2.1.
```

### 模板 2：LLM_MEMORY.md

```markdown
# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態(每次交接必更新)

- 目前階段: [plan / build / maintain 擇一;僅使用者可改]
- 最後更新: YYYY-MM-DD HH:MM / 當時階段: [plan / build / maintain]
- 上一次交接快照: <_handover/snapshots/ 底下最新那份的資料夾名>
- 進行中任務: <一句話>
- 阻塞點: <無 / 描述>

## B. 規劃(規劃階段 [plan] 專屬區;狀態: 草稿 | 已定案)

### B1. 架構決策(已定案後鎖定,建置/維運階段不得改)

| # | 決策 | 理由 | 狀態 |
|---|------|------|------|

### B2. 短期目標(本週)

- [ ]

### B3. 中期目標(本月)

- [ ]

### B4. 長期目標

- [ ]

## C. 交接日誌(只追加,不刪改;最新在最上,每筆一個小節)

<!-- 規則見 AGENTS.md §0/§2；標題：### YYYY-MM-DD HH:MM [階段] <工具>；欄：完成了什麼/驗證方式/下一個 agent 該做什麼/地雷警告 -->

## D. 已封存結論(自〈交接日誌〉壓縮搬入,唯讀)

<!-- 專案技術脈絡（建置指令、測試指令、程式碼慣例、快照額外排除項目）自 v5 起一律記載於同目錄的 COMPONENT_MAP.md（見 AGENTS.md §0）。 -->
```

### 模板 3：CLAUDE.md（整檔一行）

```markdown
@./AGENTS.md
```

### 模板 4：GEMINI.md（整檔一行）

```markdown
@./AGENTS.md
```

### 模板 5：README.md 頂端插入區塊

```markdown
<!-- AI AGENTS: Read ./AGENTS.md first, then ./LLM_MEMORY.md and ./COMPONENT_MAP.md.
     Do NOT write planning content into this file. -->

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.
```

### 模板 6：_handover/HOWTO.md

> 存成 `_handover/HOWTO.md`，並建立空目錄 `_handover/snapshots/`。
> 本檔是操作手冊，不需要任何工具或執行環境，agent 用自己的檔案讀寫能力照做即可。

```markdown
# _handover/HOWTO.md — 交接程序

> 本檔是操作手冊,規則與禁止事項見 `../AGENTS.md` §2。兩者衝突時以 AGENTS.md 為準。

## 一、建立交接快照

1. **先更新記憶**。確認 `LLM_MEMORY.md` 的〈交接日誌〉與〈目前狀態〉已寫好本次內容。
   還沒寫就先寫,不要先建快照。

2. **取得現在時間**。取自本輪系統 metadata（須含本機時分，否則用指令）,**不要憑印象或推算**。

3. **決定快照目錄名**,格式 `YYYY-MM-DD-HHMM-<階段>`:
   - 階段為 `plan` / `build` / `maintain` / `takeover` 四選一。
   - 例:`2026-08-04-2015-build`
   - 若同名目錄已存在,在**最尾端**加 `-01`;再衝突就 `-02`,依此類推。

4. **建立目錄** `_handover/snapshots/<上一步決定的名稱>/`。

5. **把專案根目錄下的所有檔案與資料夾複製進該快照目錄**。

   **固定排除(不可省略)**:
   - `_handover/` — 排除自己。不排除的話,第 N 份快照會包含前 N-1 份,大小指數成長。
   - `.env`、`*.key`、`*.pem`、`credentials*` — 密碼與金鑰。
     本工作流的用法是整包壓縮交給別人,這些東西會一併外流。

   **額外排除**:`COMPONENT_MAP.md`（或舊版 `LLM_MEMORY.md` E 區）的「快照額外排除項目」所列項目。

   其餘檔案一律複製,包含 `.editorconfig`、`.vscode/` 這類隱藏檔——
   隱藏檔常常是設定的關鍵,少了它們快照就還原不回來。

6. **在快照目錄下寫入 `_META.txt`**,五行,格式如下:

       階段: build
       描述: 重寫設定檔解析
       時間: 2026-08-04 20:15:33
       工具: Claude Code
       上一份快照: 2026-08-04-1830-plan

   - 「描述」寫這次做了什麼,一句話,不可空白。
   - 「上一份快照」填執行本次交接**之前**目錄裡最新的那份;沒有就填「無」。

7. **不要刪任何舊快照**。本工作流不設保留上限(見 AGENTS.md §2)。

8. **完成後檢查一次**:打開剛建立的快照目錄,確認 `_handover/` 沒有出現在裡面。
   出現了就是第 5 步做錯,立刻刪掉重建。

## 二、比對兩份快照(審閱用)

1. **找出要比對的兩份**。`_handover/snapshots/` 底下按名稱排序,最後兩份就是最近一次的異動前後。
   (目錄名時間戳在前,字典排序等於時間排序。)

2. **列出檔案層級的差異**,分成三類:
   - **新增**:只出現在新快照的檔案
   - **刪除**:只出現在舊快照的檔案
   - **修改**:兩邊都有、但內容不同的檔案

3. **逐一讀取「修改」類檔案的兩個版本,比對內容差異**。
   手邊有 diff 類工具可用時直接用;沒有也不影響——讀兩份檔案自行比對即可。
   二進位檔無法有意義地比對,只回報檔名與大小變化。

4. **輸出審閱結果時,必須先列出第 2 步的三類清單**,再逐項說明。
   這是 AGENTS.md §2.1 的最低要求,用途是證明沒有漏看任何檔案,不得省略。

## 三、回到先前狀態

1. 選定要還原的快照目錄。
2. 把該目錄下的檔案複製回專案根目錄,覆蓋現有檔案。
3. **注意**:快照不含 `.env` 等敏感檔(見一之 5),那些需另行保管、手動還原。
4. 還原後在〈交接日誌〉記一筆:從哪份快照還原、為什麼還原。
```

## 版本紀錄

> 供分支 C 版本升級判定使用：每次對模板的規則有實質新增/修改時才 +1，純文字潤飾不算版本異動。

* **v1**（2026-08-04）：初版。內容包含：
  * **模板 1 AGENTS.md**：§0 強制第一步（含防膨脹維護、交接日誌書寫規範）、§1 階段分工（plan / build / maintain）、§2 交接協定（快照制，含禁止手動改快照、不設保留上限）、§2.1 Review Loop（含禁止左手審右手、使用者豁免逃生口、審閱須先列三類檔案清單）、§3 階段標籤、§4 邊界（含誠實載明本工作流無機制層強制攔截力）、§5 技術脈絡指向 LLM_MEMORY E 區。
  * **模板 2 LLM_MEMORY.md**：A 區目前狀態、B 區規劃、C 區交接日誌、D 區已封存結論、E 區專案技術脈絡（含「快照額外排除項目」）。A 區「上一次交接快照」刻意記錄「這次交接之前的狀態」而非本次快照——本欄位寫進檔案的時間點必然早於快照建立，若要求填本次快照名，寫下去就是錯的。
  * **模板 3／4 CLAUDE.md、GEMINI.md**：單行 `@./AGENTS.md` 轉接頭。
  * **模板 5**：README.md 頂端 HTML 註解引導。
  * **模板 6 `_handover/HOWTO.md`**：交接程序操作手冊，三節——建立快照、比對兩份快照、回到先前狀態。不依賴任何工具或執行環境，agent 用自己的檔案讀寫能力照做即可，故 Windows / macOS / Linux 行為一致。
  * **導入流程**：分支 A（全新專案初始化）／分支 B（現有專案防禦導入）／分支 C（既有 Playbook 專案版本升級）三種，Step 1 自動判定走哪一支。

* **v2**（2026-08-11）：新增變體標記。**升級時 `AGENTS.md` 需整份覆蓋（新增了 `Playbook-Variant` 標記行）。**
  1. **新增 `<!-- Playbook-Variant: local -->` 標記，解決「導入後的專案無法自我表明屬哪個變體」**：本 Playbook 有 local／online 兩個變體，交接機制整套不同（local＝`_handover/` 快照資料夾，online＝commit／`git diff`／Git Hook），但 v1 導入後的 `AGENTS.md` 只帶版本號、不帶變體，**拿錯 Playbook 跑分支 C 會把目標專案的機制換成不相容的另一套**。標記加在模板 1 第二行，C-Step 1 新增「先比對變體，再比對版本」——變體不符立即停手回報，沒有標記時不准用猜的、要看 §2 交接機制判定並請使用者確認。同時明文禁止跨變體比較版本號大小（兩份各自維護獨立序列，`local v2` 與 `online v7` 無可比性）。A-Step 1／B-Step 2 的「保留標記」指示同步改為保留**兩行**。文首補上變體標示。
  * 本次**只動變體標記相關條文**，交接快照機制、模板 6 `_handover/HOWTO.md`、三支導入分支的其餘內容全部未觸碰。

* **v3**（2026-08-11）：模板 1 AGENTS.md 新增語言與編碼硬性規範——本專案所有系統文件、代碼註解、記憶檔（`LLM_MEMORY.md`）與交接日誌，預設統一採用 UTF-8 編碼與繁體中文（Traditional Chinese）。升級時 `AGENTS.md` 需整份覆蓋。

* **v4**（2026-08-11）：模板 1 (`AGENTS.md`)、模板 2 (`LLM_MEMORY.md`) 與模板 5 (`README.md`) 的預設產出內容檔頭統一加上 `> - **Language and Encoding Standards**: All system files, code annotations, memory files (LLM_MEMORY.md), and handover logs for this project are uniformly encoded in UTF-8 and Traditional Chinese by default.` 標記；並於指令中要求建立 `ARCHIVE.md` 時檔頭亦比照放置，解決 Cursor 等編輯器讀檔時重複編碼偵測的問題。

* **v5**（2026-10-22）：一次補齊 Online v10 三層架構與 Online v11 通用條文。**升級時 `AGENTS.md` 需整份覆蓋，並建立 `COMPONENT_MAP.md`。**
  1. **引入三層架構（對齊 Online v10）**：按衰減速度切分為不變的規則層 `AGENTS.md`、隨時間衰減的狀態／日誌層 `LLM_MEMORY.md`、以及長期不衰減的知識庫層 `COMPONENT_MAP.md`；防膨脹門檻由 20 筆改為位元組門檻（10 KB）；交接日誌單筆長度上限約 1200 bytes；專案技術脈絡與「快照額外排除項目」移至 `COMPONENT_MAP.md`。
  2. **交接日誌必填〈驗證方式〉、待審下壓保護與長期地雷分流（對齊 Online v11）**：每筆交接日誌新增必填欄 `驗證方式:`；追加新條目前若原最上方條目含未結案「需要審閱」，須先抄入 A 區〈阻塞點〉；長期有效地雷分流寫入 `COMPONENT_MAP.md`。
  3. **§2.1 雙軌結案（使用者簽結）、批次審閱與軟性提醒**：增列「使用者簽結（事後審結）」為正式結案管道；單一新對話可一次批次審結多筆待審；未結案待審達 2 筆以上時於開頭主動軟性提醒（不硬擋交接）；免審清單擴充納入 `COMPONENT_MAP.md` 與 `ARCHIVE.md`。
  4. **文字整理**：保留檔頭英文編碼標記，刪除 §4 重複的中文語言條文並統一全形標點。

* **v6**（2026-10-28）：修補 §0 與 §2.1 邊界死角、新增 §6〈對人訂正〉，並精簡全文贅字（對齊 Online v12 通用條文）。**升級時 `AGENTS.md` 需整份覆蓋。**
  1. **§0 路徑、空殼建立與詞彙對齊**：防膨脹搬遷路徑 `./ARCHIVE.md` 改為「本檔所在目錄的 `ARCHIVE.md`」（消除 `./` 工作目錄歧義）；明訂 `COMPONENT_MAP.md` 開頭須有〈六十秒進入狀況〉（缺則補上），且不存在時改為「先確認本檔所在目錄真的沒有，再建立含〈六十秒進入狀況〉的空殼，然後讀」；模板 1 與模板 2 的「同一工作階段」統一改為「同一輪接手」（保留「換階段」指 §1）。
  2. **§0 待審下壓邊界補強**：明文規定〈地雷警告〉若獨立成新條目，視同追加，須先走〈待審下壓保護〉。
  3. **§0 與 §2.1「為什麼」範圍劃界與軟性提醒寫死**：劃清「為什麼這樣決定」進 `COMPONENT_MAP.md`、交接日誌「完成了什麼」的「為何改」只留一行；於 §2.1 寫死「未結案達 2 筆時，軟性提醒是多問一句，不免除審閱；『不硬擋本次工作交接』管的是交接，不管跳過審閱去開工」。
  4. **新增 §6〈對人訂正〉（獨立於 §4 邊界）**：只限本輪對話裡剛做的回答——人類使用者指證有錯誤，且判斷確實有錯、無異議時，簡短承認後直接修正並繼續，禁止再花 token 與時間解釋上一次為什麼做錯；已交接的快照、已定案計畫仍走 §1 與 §2.1。
  5. **全文去贅字**：在不改語意、邏輯、架構下刪減贅字贅詞，縮短每次讀取憲法的上下文成本。

* **v7**（2026-11-18）：對齊 Online v13 通用條文（16 KB 三向分流與寫入紀律、§2.1 收斂 3 檔免審與人類決議詳述規範、導入補齊），並以純英文術語＋條文解析度優化精簡全文。**升級時 `AGENTS.md` 需整份覆蓋。**
  1. **§0 單一接手順序、`COMPONENT_MAP.md` 寫入紀律與 16 KB 三向分流**：定死單一接手順序（讀三檔 → 有待審先審閱 → 開工），並移除 〈三檔分工〉懸空引用「`（同 §4）`」；`COMPONENT_MAP.md` 嚴禁寫入未驗證猜想與未定案討論，超過 16 KB 時分流（失效歷史進 `ARCHIVE.md`、有效明細外移按需子檔如 `docs/`、主檔必留核心紅線與指路）。
  2. **§2.1 收斂 3 檔免審與審查決議呈現規範**：移出 `COMPONENT_MAP.md`，僅純更新 `LLM_MEMORY.md`／`README.md`／`ARCHIVE.md` 免寫「需要審閱」；審查模式需人類決議時，回覆須詳述待決內容、建議參考選項與各選項優缺點分析（日誌仍守 1200 `bytes`），並保留三類檔案清單最低要求。
  3. **導入步驟、模板補齊與術語純英文化**：`Step 1`、`B-Step 1` 盤點補列 `COMPONENT_MAP.md`；模板 1 存檔聲明去舊 monorepo 名稱（保留 `⚠️ 本檔為模板` 相容測試）；模板 5 HTML 註解補 `COMPONENT_MAP.md`；LOCAL §0／§2／§4／§5／§6 與模板 2 統一純英文術語並精簡贅字。

* **v8**（2026-11-24）：對齊 Online v14 通用條文（全域人類決議極簡編號化、純唯讀問答免建快照與免寫日誌、時間戳優先用系統 `metadata` 與按需重讀記憶檔、`§2.1` 明訂 `/clear` 視同 `new session` 且禁派 `subagent` 代審、清表併原 §5）。**升級時 `AGENTS.md` 需整份覆蓋。**
  1. **§5〈對人決議與訂正〉（全域人類決議極簡編號化＋原 §6 單行化遞補）**：將原 §2.1 人類決議規範升為全域適用，要求逐條編號（`1.` `2.`…）且選項編號（`1A` `1B`…），僅簡述待決點、建議方向與極簡優缺點，待使用者拍板或點名編號再展開細節；原 §6〈對人訂正〉壓為單行併入。
  2. **§0 純唯讀免交接、省工具呼叫與併原 §5**：純唯讀問答且不改檔時，讀畢三檔即可回答，免建快照與免寫日誌（涉及改檔、§2.1 審閱或開工才走完整接手順序）；時間戳優先取自本輪系統 `metadata`（須含本機時分，否則用指令；禁推算）；改為多 agent 併發或 `edit` 匹配失敗時才先重讀 `LLM_MEMORY.md`；清掉〈三檔分工〉Markdown 表格（順修舊標題錯字 `三份分工` → `三檔分工`）並併入原 §5〈專案技術脈絡〉（保留快照額外排除項目、「（隨實況更新）」與「缺則補」）。
  3. **§2.1 精簡防洞與模板同步對齊**：合併 §2.1 正反重複之 3 檔免審條文，明訂 `/clear` 完全清空 `context`（非 `/compact`）重讀三檔獨立起手視同 `new session`，並全面禁止派 `subagent` 代審剛交異動（守住 D8）；任務說明 #3、模板 2 註解與模板 6 `_handover/HOWTO.md` 同步對齊 `metadata` 時間戳、按需重讀與檔尾引用（`見 AGENTS.md §0`）；五檔頂端英文 UTF-8／繁中編碼聲明維持不刪。

* **v9**（2026-11-24）：對齊 Online v15 通用條文（`LLM_MEMORY.md` 整檔 16 KB 防膨脹、Build Micro-Loop、`B-Step 4` 掃描對照表、多 LLM 生態分化＋轉接頭紅線、全文電報體精省＋單 token 原詞＋去裝飾標記、模板 2 去重複註解與短標題）。**升級時 `AGENTS.md` 需整份覆蓋。**
  1. **`LLM_MEMORY.md` 整檔 16 KB 防膨脹（§0）**：§0〈防膨脹維護〉增 `LLM_MEMORY.md` 整檔 `> 16 KB` 清 A 區已解除舊紀錄、外移/封存過期 B 區至 `ARCHIVE.md` 或按需子檔並去重（禁刪未結待審與紅線）。
  2. **Build Micro-Loop（§1 `[build]`）**：明訂「小步實作（有 build/test 指令每步改完即驗，禁堆大段未驗變更）」，純筆記專案無指令則零干擾。
  3. **`B-Step 4` 掃描對照表與多 LLM 生態分化（`A-Step 2`/`B-Step 3`/`B-Step 4`/§4）**：`B-Step 4` 補 6 列常見專案偵測與 build/test 指令速查表（保留快照額外排除項目，純筆記填「無」，須讀檔或實測確認）；§4 補工具入口轉接頭禁覆寫/放寬憲法紅線，`A-Step 2`/`B-Step 3` 補多工具入口與本地小視窗外掛指引（守 D12/D13 各專案 `AGENTS.md` 一致）。
  4. **全文電報體精省＋單 token 原詞＋模板 2 去重複註解**：§0〈三檔分工〉明訂精省原則（去贅字、助詞、空泛動詞與純語法量詞；單 token 常見原詞直寫原文；禁省物理單位、否定強制字、量化門檻與契約錨點），全文去多餘反引號與過密粗體（含新增規則後僅 `8,039 B`）；模板 2 刪重複教學註解改留 1 行格式索引，日誌標題省 `使用工具:` 改 `### YYYY-MM-DD HH:MM [階段] <工具>`。

* **v10**（2026-11-26）：對齊 Online v16 兩項定案（`ARCHIVE.md` 16 KB 防膨脹與檔頭索引機制、分層語系將 `AGENTS.md` 改精簡電報體英文）。**升級時 `AGENTS.md` 需整份覆蓋。**
  1. **`ARCHIVE.md > 16 KB` 獨立防膨脹與檔頭 `## 0. 索引總表`（§0/`B-Step 4`/`C-Step 3`）**：§0〈Anti-Bloat Maintenance〉獨立增 `ARCHIVE.md > 16 KB` 條文（與 Online v16 同句）——禁主 context 整檔載入；檔頭維 `## 0. 索引總表`（`日期｜#標籤｜錨點｜摘要`，禁死行號，凡自 `LLM_MEMORY.md`/`COMPONENT_MAP.md` 等任一來源搬入皆於表頂補 1 行）；先讀索引再局部讀，缺漏派輕量唯讀 subagent 回傳摘要＋行號（無 subagent 則搜尋定位）。`B-Step 4`/`C-Step 3` 補 4 欄規範、檔頭位置（英文編碼聲明與 `[!NOTE]` 之後）及既有大檔唯讀小模型一次性補建防呆（與最新快照比對驗刪 0 行）；零新腳本、零新檔、不動 §2.1 三檔免審白名單。
  2. **分層語系 `1B`：`AGENTS.md` 全文改精簡電報體英文（模板 1）**：僅 `AGENTS.md` 改精簡電報體英文以強化 `MUST`/`NEVER` 強制指令遵從度與英文規則精度（`10,015 B`/86 行）；檔頭保留 `Language and Encoding Standards` 前綴並分層鎖定全專案 UTF-8、對人回覆繁中、記憶檔/`README.md`/code 註解/log 維持「電報體繁中＋高頻/單 token 原詞」（防飄純英）；鎖死全數既有繁中欄位、章節、觸發錨點與快照比對項目；模板 2～6 維持不動。

* **v11**（2026-11-27）：對齊 Online v17 兩項定案（§5 消滅假優缺點、§1 `[build]` PDCA Act 閉環補強）。**升級時 `AGENTS.md` 需整份覆蓋。**
  1. **§5〈Human Decisions & Corrections〉禁止假優缺點（與 Online v17 同句）**：純缺陷無真實取捨時直陳修法，禁將「零改動／不改檔（zero change）」列為優點、禁將「寫／改 code 或 script」算作缺點；唯有真實架構／業務取捨或增加每輪必讀常駐檔案的 context/token 成本才列缺點，同時保留 `ultra-short` 精簡限制。
  2. **§1 `[build]` PDCA Act 閉環補強**：維持三階段不動；驗證失敗須追根因並將重複踩坑固化入專案自身 test／script 與 `COMPONENT_MAP.md`（禁放寬 `_handover/HOWTO.md`）；一般受阻仍記 log 並停手該項，若屬設計／前提錯誤則於 log 提議退回 `[plan]` 交使用者裁定（守 §1 僅使用者切換階段）。

* **v12**（2026-11-27）：對齊 Online v18，明訂對人回覆採自然白話繁中、結論先行並節省 output token，不套用記憶檔／日誌電報體。**升級時 `AGENTS.md` 需整份覆蓋。**
  1. **§0 Telegraphic Principle 邊界澄清**：明訂 file／log 電報體不適用對人回覆，指向 §5。
  2. **§5 新增 Plain Replies 並微調 Human Decisions**：規範對人回覆以自然繁中完整白話句精簡 output token、結論先行並說明必要影響與下一步，刪重複與贅詞但保留背景／因果，術語與內部編號僅於有助決策／操作／查證時提供；Human Decisions 之 `ultra-short real pros/cons` 改為 `brief, plain-language real pros/cons`（保留編號、真實取捨與純缺陷直陳修法規則）。

* **v13**（2026-11-27）：對齊 Online v19（D45），純 Branch C 憲法同步（僅覆蓋 `AGENTS.md` 或補單行 `CLAUDE.md`/`GEMINI.md` 轉接頭）免寫 `LLM_MEMORY.md` 與免審閱（升級前基準快照仍保留）；手改 `AGENTS.md` 或混改其他檔案仍照常紀錄與送審。**升級時 `AGENTS.md` 需整份覆蓋。**

* **v14**（2026-12-09）：對齊 Online v21（D51）：§5 `Plain Replies` 補預設篇幅上限（`<=10 short lines`，略去非必要檔名、hash 與測試明細）；§4 明訂小幅安全修憲略過草案前須先呈現字句並獲使用者明確回覆 `同意快速修憲`。**升級時 `AGENTS.md` 需整份覆蓋。**
