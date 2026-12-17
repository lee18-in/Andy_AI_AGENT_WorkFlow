> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.
> 幫忙依照下面playbook 安裝或更新到目前目錄下
> 做完後不要問我要不要繼續短期計畫 先幫我 自動 commit 和 push

# 導入指南：將多 agent 工作流套用到專案（通用版）

> Playbook 版本：**v21**（版本紀錄見文末〈版本紀錄〉小節）／變體：**online**（目標專案有在用 git）
>
> 變體版本號各自獨立，不可與 `AI_AGENT_Playbook_LOCAL.md` 比大小。
>
> 用法：把本檔 playbook 全文貼給任何 LLM agent（Claude Code / Codex / Gemini CLI / Antigravity），並將目標專案的根目錄交給 agent，讓 llm 幫我執行這份 Playbook 導入工作流。

## 給 agent 的任務說明

你要把下方〈附錄〉的六份模板導入使用者的專案。核心原則：

1. **先偵測，後動手**。動任何檔案前，先列出專案根目錄已存在哪些檔案，並檢查既有 `AGENTS.md` 是否帶有 `Playbook-Version` 標記，以此判定目前是「全新專案」「現有非本 Playbook 專案」還是「既有 Playbook 專案要升級版本」。
2. **全新專案直接初始化；現有專案：AGENTS.md 整份覆蓋、LLM_MEMORY.md 只追加、其餘檔案防禦性合併**。`AGENTS.md` 一律以附錄模板 1 原文直接覆蓋，不做改寫或合併（見 B-Step 2）；既有 `LLM_MEMORY.md` 的內容一律保留、只能追加，禁止依模板重建（見 B-Step 4）；其他既有同名檔案只能「合併」，且合併前先展示變更內容取得同意。舊版 Playbook 專案升級時，`AGENTS.md` 同樣整份覆蓋至新版，其餘異動列清單讓使用者挑選要不要套用。
3. **狀態不得虛構**。`LLM_MEMORY.md` 的初始狀態只能來自真實 git 紀錄與使用者口述，禁止自行推測填空。
4. **階段必問**。目前專案處於 plan / build / maintain 哪個階段，必須由使用者宣告，不得自行判斷。

---

## 執行步驟

### Step 1. 偵測與判定專案類型

列出專案根目錄下所有檔案（包含隱藏檔案與資料夾，例如 `.git`、`AGENTS.md`、`README.md`、`LLM_MEMORY.md`、`COMPONENT_MAP.md` 等）的存在狀況與大小。若 `AGENTS.md` 存在，額外檢查檔案開頭是否有 `<!-- Playbook-Version: N -->` 標記。

**額外檢查上層目錄（巢狀導入判定）**：往使用者指定的目錄**上層**逐層查看是否也存在 `AGENTS.md` / `LLM_MEMORY.md`。若有（常見於 monorepo 的子專案，或先前已在上層導入過本 Playbook）：

* 回報給使用者：上層在哪一層、是哪個版本（若帶有 `Playbook-Version` 標記）。
* 明確聲明本次導入**只作用於使用者指定的這一層目錄**，不會讀取上層的規則來替代本次要寫入的內容，也不會修改上層任何檔案。
* 分支判定一律只看**指定目錄自己**的檔案狀況，上層有沒有 Playbook 都不影響本次走 A / B / C 哪一支。
* 導入完成後，該目錄的 agent 依 AGENTS.md §4「作用範圍僅限本檔所在目錄」運作，與上層那套各自獨立交接。

請根據掃描結果進行判定，並將判定結果回報給使用者，說明您將走哪一個分支：

* **【分支 A：全新專案初始化】**：目錄完全為空，或者僅包含 Git 基礎初始化檔案（例如 `.git/`, `.gitignore`、不包含實質開發代碼的空 `README.md`）。
* **【分支 B：現有專案防禦導入】**：目錄下已包含實質開發程式碼、依賴說明檔（如 `package.json`, `requirements.txt`）、或已有的檔案結構，且 `AGENTS.md`(若存在)沒有 `Playbook-Version` 標記(代表不是本 Playbook 建立的，或是早於版本化之前建立的)。
* **【分支 C：既有 Playbook 專案版本升級】**：`AGENTS.md` 已存在且帶有 `Playbook-Version` 標記，代表這個專案先前就是用本 Playbook 建立的，現在要檢查是否有新版本可以套用。

判定不出來時（例如只有一份寫滿內容的 README、或只有 `docs/`），**直接問使用者**，不要自行猜測。另有一種情況需特別處理：`AGENTS.md` 不存在但 `LLM_MEMORY.md` 存在，代表前一次導入做到一半中斷，請回報使用者並依分支 B 續做，既有 `LLM_MEMORY.md` 一律保留。

---

### 【分支 A：全新專案初始化步驟】

#### A-Step 1. 建立 AGENTS.md（憲法層）

- 依附錄模板 1 建立 `AGENTS.md`：
  * 刪除開頭「⚠️ 本檔為模板」那一行（導入後即為正式生效版），但**保留** `<!-- Playbook-Version: N -->` 與 `<!-- Playbook-Variant: online -->` 這**兩行**，未來版本升級判定要靠它們（前者判新舊、後者判變體，缺一都會讓分支 C 誤判）。
  * 除上述外原文逐字寫入，不填寫、不增刪任何內容——AGENTS.md 是憲法，每個專案的條文必須一模一樣；專案技術脈絡與不衰減知識一律記載於 `COMPONENT_MAP.md`（見 A-Step 3）。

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
  * 「交接基準 commit」填入 `git log -1 --format='%h %s'` 的實際輸出（語意＝導入前專案停在哪）。如果尚未有 commit，填入 `無 commit 紀錄`。**不要**在導入 commit 完成後回頭改寫這一欄（理由見模板 1 §2）。
  * 「進行中任務」填入 `初始化專案與 AI Agent 工作流`。
  * 「最後更新」填入目前時間。
* 建立基礎 `COMPONENT_MAP.md`（開頭含 `> - **Language and Encoding Standards**: ...` 標記與〈六十秒進入狀況〉），記載：
  * 建置指令：無（新專案，待後續規劃）
  * 測試指令：無（新專案，待後續規劃）
  * 程式碼慣例：無（新專案，待後續規劃）

#### A-Step 4. 建立 README.md（人類向文件）

- 若專案完全沒有 `README.md`，依模板 5 與專案名稱建立一個基礎的 `README.md`，並在頂部加入 HTML 註解引導。
* 若已有基礎的 `README.md`，僅在檔案最頂端插入模板 5 的 HTML 註解，其餘既有內容一律不動。
* **例外**：若 README 開頭是 YAML front matter（`---` 起始，Jekyll / Hugo / GitHub Pages 用），front matter 必須維持在第一行，請把註解插在 front matter 結束的 `---` 之後，不可插在最頂端。

#### A-Step 5. 安裝 Git Hook（強制約束層）

- 若專案尚未 `git init`，先初始化。
* 依附錄模板 6 建立 `scripts/hooks/pre-commit` 與 `scripts/hooks/commit-msg`，並執行 `git config core.hooksPath scripts/hooks` 啟用。
* 在類 Unix 環境下對兩支腳本執行 `chmod +x`；Windows 上使用 Git Bash 執行 git 指令時可直接生效，不需額外設定。
* **必做**：在 repo 根目錄的 `.gitattributes` 新增或追加 `scripts/hooks/* text eol=lf`（檔案不存在就建立）。理由見模板 6 說明——CRLF 會讓這兩支腳本在 Linux 上整個失效且訊息難以聯想。
* `pre-commit` **原文安裝即可，不需依專案修改任何設定**——它會對每個異動檔案往上找「最近的一個工作流根目錄」（同時有 `AGENTS.md` 與 `LLM_MEMORY.md` 的那一層）自動判定管轄，裝在 repo 根目錄或 monorepo 子目錄都正確。

#### A-Step 6. 驗收回報

- 列出本次建立的檔案清單，提醒使用者以 `[plan] 初始化 AI agent 工作流` 為訊息自行 commit（依 AGENTS.md §2，未經指示不得 push；commit 會被 A-Step 5 安裝的 Git Hook 檢查訊息格式與 LLM_MEMORY.md 是否已包含在內）。

---

### 【分支 B：現有專案防禦導入步驟】

#### B-Step 1. 盤點

- 回報 `AGENTS.md`、`CLAUDE.md`、`GEMINI.md`、`LLM_MEMORY.md`、`COMPONENT_MAP.md`、`README.md` 在此專案中的存在狀況與大小，並依核心原則 2 說明各檔將採取的處理方式（AGENTS.md 覆蓋 / LLM_MEMORY.md 追加 / 其餘合併或建立）。

#### B-Step 2. AGENTS.md（憲法層）

- 不存在 → 依附錄模板 1 建立：刪除開頭「⚠️ 本檔為模板」那一行（導入後即為正式生效版），但**保留** `<!-- Playbook-Version: N -->` 與 `<!-- Playbook-Variant: online -->` 這**兩行**，未來版本升級判定要靠它們；除此之外原文逐字寫入，不填寫、不增刪任何內容（專案技術脈絡改填在 `COMPONENT_MAP.md`，見 B-Step 4）。
* 已存在 → **整份直接覆蓋，不做合併、不做改寫、無任何例外欄位**：以附錄模板 1 原文逐字寫入（保留開頭的 `Playbook-Version` 與 `Playbook-Variant` 兩行標記、刪除「⚠️ 本檔為模板」那一行），規則條文必須與模板一模一樣，禁止「參考既有內容改寫」。
* 覆蓋前先做兩件搬遷（搬遷完成才覆蓋）：
  * 舊 `AGENTS.md` 若有 §5「專案技術脈絡」已填寫的值（v2 之前的版本寫在這裡），原值照搬到 `COMPONENT_MAP.md`（作法見 B-Step 4）。
  * 若含有模板以外的自訂規則：git 版的安全網是版本歷史本身——只要覆蓋前的 `AGENTS.md` 已經 commit 過（既有專案通常本來就是），舊內容永遠可以用 `git show <hash>:AGENTS.md` 找回，不需要另外複製一份存檔。仍要在 `LLM_MEMORY.md`〈交接日誌〉本次條目摘錄這些即將被移除的規則重點，並記下 hash 方便日後查找——**hash 取 `git log -1 --format='%h' -- AGENTS.md`（最後一次動到 `AGENTS.md` 的那筆），不是隨手抓 HEAD**，這樣日後 `git show <hash>:AGENTS.md` 一定拿得到被覆蓋前的版本。若覆蓋前的 `AGENTS.md` 剛建立、尚未 commit 過（此指令會沒有輸出），先提醒使用者 commit 一次再繼續，避免舊內容連 git 歷史都沒有。驗收回報時提醒使用者檢視。但不因此改為合併，覆蓋照做。

#### B-Step 3. CLAUDE.md 與 GEMINI.md（多 LLM 工具入口轉接頭）

- 不存在 → 建立，內容僅一行：`@./AGENTS.md`
* 已存在且有實質內容 → 先把內容搬進 `COMPONENT_MAP.md`（或使用者指定的段落），經使用者確認後再改成單行 import。
* **多工具入口與本地小視窗分化**：原生讀 `AGENTS.md`（Codex/Antigravity）、`@./AGENTS.md` 轉接頭（Claude Code `CLAUDE.md`/Gemini CLI `GEMINI.md`）、Cursor（`.cursor/rules/`）；不支援 `@` import 工具全文同步並記於 `COMPONENT_MAP.md`。本地小視窗或 CLI 外掛限制一律放啟動 script 或轉接頭外掛，**禁改各倉 `AGENTS.md`**，轉接頭禁覆寫/放寬憲法紅線（§4）。

#### B-Step 4. LLM_MEMORY.md（狀態層）與 COMPONENT_MAP.md（不衰減層）

- 不存在 → 依附錄模板 2 建立 `LLM_MEMORY.md`，A 區用真實資料初始化：
  * 「交接基準 commit」填 `git log -1 --format='%h %s'` 的實際輸出（語意＝導入前專案停在哪）。**不要**在導入 commit 完成後回頭改寫這一欄（理由見模板 1 §2）。
  * 「進行中任務」「阻塞點」「目前階段」向使用者提問後填入。
  * 若專案已有散落的 TODO / 規劃文件，詢問使用者是否要摘要進 B 區目標清單。
* 已存在 → **既有內容全部保留，禁止依模板重建或改寫**：
  * A 區「進行中任務」「阻塞點」「目前階段」等欄位維持原值——導入 Playbook 是一次性作業，不是專案的進行中任務，**不得把「進行中任務」改寫成「導入 Playbook」之類的描述而蓋掉原本記載的工作**。
  * **唯一例外——欄位遷移**：A 區若有舊的「最新 commit」欄位（v2 以前的寫法），改名為「交接基準 commit」並填入當下 `git log -1 --format='%h %s'` 的輸出。這是欄位語意變更（見版本紀錄 v3），不是改寫既有工作內容；舊值本身無保留價值，因為它記錄的是一個永遠落後一筆的錯誤值。
  * 只在〈交接日誌〉最上方追加一筆條目記錄本次導入做了什麼（含 B-Step 2 覆蓋 `AGENTS.md` 時摘錄的舊自訂規則，若有）。
* 兩種情況都要建立或更新同目錄的 `COMPONENT_MAP.md`（記載〈六十秒進入狀況〉、專案技術脈絡、長期決策與環境地雷）：
  * 優先填入 B-Step 2 自舊 `AGENTS.md` §5 或既有 `LLM_MEMORY.md` 舊 E 區搬遷來的原值（若有）。
  * 仍空缺的欄位，依下表掃描專案實況補填建置指令、測試指令、程式碼慣例（純筆記/文件專案無下述檔則填「無」；填入前皆須**讀檔或實測確認**）：

| 偵測檔 | 常見 build / test 指令（須讀檔或實測確認） |
|---|---|
| `package.json` | 讀 `scripts`（如 `npm run build` / `npm test`） |
| `pyproject.toml` / `requirements.txt` | `pytest` / `ruff` / `python -m unittest` |
| `Makefile` / `CMakeLists.txt` | 讀 target（如 `make` / `make test` / `ctest`） |
| `Cargo.toml` | `cargo build` / `cargo test` |
| `go.mod` | `go build ./...` / `go test ./...` |
| `.github/workflows/*.yml` | 讀 CI steps 確認實際 build / test 指令 |

  * 既有 `COMPONENT_MAP.md` 已填的值保留不動。
* 若專案已有 `ARCHIVE.md` 且超過 `16 KB`（或日後搬入封存內容達門檻），須於檔頭維護 `## 0. 索引總表`（置於檔頭英文編碼聲明及 `[!NOTE]` 說明區塊（若有）之後、首個封存章節之前，最新在最上；凡自 `LLM_MEMORY.md`/`COMPONENT_MAP.md` 等任一來源搬入皆順手於表頂補 1 行）：
  * 4 欄格式：`<!-- 格式：- YYYY-MM-DD[～MM-DD]｜#標籤1 #標籤2｜錨點：`標題或首句原文`｜極簡摘要(<=40字) -->`——(1) `YYYY-MM-DD[～MM-DD]` 填事件日（補舊檔缺年份）；(2) 2～5 個跨版本同義詞 `#標籤`（治用語漂移）；(3) 錨點取標題或首句獨特 15～25 字原文（禁記死行號，檔頭增行永不位移）；(4) `<= 40` 字極簡摘要（補 v15 日誌標題無主題盲區）。
  * **既有大檔一次性補建防呆**：派輕量小模型（Flash／Haiku 等）**唯讀**整份 `ARCHIVE.md`，**僅輸出 `## 0. 索引總表` 文字塊，禁重寫原檔** → 僅插於前述檔頭位置 → 以 `git diff -- ARCHIVE.md` 驗**刪減行數為 `0`**，確保原內文零刪減。

#### B-Step 5. README.md（人類向文件）

- 只在檔案最頂端插入下方模板 5 的 HTML 註解引導，其餘既有內容一律不動。若開頭是 YAML front matter，插在 front matter 之後（同 A-Step 4 例外）。
* 若發現 README 裡混有規劃過程、狀態、待辦事項，將其搬到 LLM_MEMORY.md 對應區塊，並回報搬了哪些。

#### B-Step 6. 安裝 Git Hook（強制約束層）

- 依附錄模板 6 建立 `scripts/hooks/pre-commit` 與 `scripts/hooks/commit-msg`，並執行 `git config core.hooksPath scripts/hooks` 啟用。
* 在類 Unix 環境下對兩支腳本執行 `chmod +x`；Windows 上使用 Git Bash 執行 git 指令時可直接生效，不需額外設定。
* **必做**：在 repo 根目錄的 `.gitattributes` 新增或追加 `scripts/hooks/* text eol=lf`（同 A-Step 5；既有 `.gitattributes` 只追加這一行，其餘不動）。
* 若專案已有自訂的 `core.hooksPath` 或既有 `.git/hooks/` 腳本，先回報衝突內容讓使用者裁決，不要自行覆蓋。
* `pre-commit` **原文安裝即可，不需依專案修改任何設定**（自動判定管轄記憶檔，同 A-Step 5）。
* **若專案的 `.gitignore` 忽略了 `LLM_MEMORY.md`**（少數專案會把 `*_MEMORY.md` 之類的樣式一起忽略），必須先把它移出忽略清單再裝 hook——否則記憶檔永遠進不了 staged，該目錄下的 commit 會被永久擋下。新版 `pre-commit` 偵測到此情況會印出可操作的說明，但預防勝於事後解讀錯誤訊息。

#### B-Step 7. 驗收回報

- 列出本次建立與修改的檔案清單、各檔變更內容，提醒使用者以 `[plan] 導入 AI agent 工作流` 為訊息自行 commit（依 AGENTS.md §2，未經指示不得 push；commit 會被 B-Step 6 安裝的 Git Hook 檢查訊息格式與 LLM_MEMORY.md 是否已包含在內）。

---

### 【分支 C：既有 Playbook 專案版本升級步驟】

#### C-Step 1. 版本比對

- **先比對變體，再比對版本**：讀出目標專案 `AGENTS.md` 的 `<!-- Playbook-Variant: -->` 標記。本檔是 **online** 變體，只能用來升級同樣標記為 `online` 的專案。
  * 若標記為 `local` → **立即停手回報使用者**，不做任何修改。兩個變體的交接機制整套不同（online＝commit／`git diff`／Git Hook；local＝`_handover/` 快照資料夾），拿錯變體升級會把目標專案的機制換成不相容的另一套。使用者要的若是本地版，請改用 `AI_AGENT_Playbook_LOCAL.md`。
  * 若**沒有** `Playbook-Variant` 標記（v6 以前導入的專案都沒有）→ 不要猜。看該專案 `AGENTS.md` §2 的交接機制寫的是 commit 還是快照資料夾來判定，並在回報中說明判定依據，讓使用者確認後再繼續。
  * **絕對不要拿版本號大小跨變體比較**：兩份變體各自維護獨立的整數序列（online 目前 v21、local 目前 v14），`local v14` 不是「比 online v20 舊」，兩者無可比性。
- 變體相符後，讀出 `Playbook-Version: N`，對照本檔目前版本（見文首與文末〈版本紀錄〉）。
* 若版本相同 → 回報「已是最新版本，不需升級」，結束，不做任何修改。

#### C-Step 2. 列出待套用的異動

- 若版本落後，對照〈版本紀錄〉，列出「N+1 到目前版本」之間新增/修改的規則條目（例如「vN+1 新增 §2.1 Review Loop」），逐條說明會異動哪個檔案的哪個段落。
* 其中凡是牽涉 `AGENTS.md` 的異動，合併為單一項目「AGENTS.md 整份覆蓋至最新版模板」——`AGENTS.md` 採覆蓋制（見 B-Step 2），不逐條挑選，使用者要嘛接受整份更新、要嘛整份跳過。
* 向使用者展示這份清單，讓使用者勾選要套用哪些，不強制全部套用；使用者可以跳過不想要的項目。

#### C-Step 3. 套用

- 若使用者選了「AGENTS.md 整份覆蓋至最新版模板」→ 比照 B-Step 2「已存在」的做法：以最新模板 1 原文整份覆蓋，無例外欄位；覆蓋前先完成 B-Step 2 的兩件搬遷，**細節一律以 B-Step 2 的敘述為準，不要只照這裡的摘要做**：(1) 舊 §5 或 `LLM_MEMORY.md` 舊 E 區已填值搬到目標專案 `COMPONENT_MAP.md`；(2) 被移除的模板外自訂規則摘錄到〈交接日誌〉留檔，**並同樣要確認覆蓋前的 `AGENTS.md` 已 commit 過、記下 `git log -1 --format='%h' -- AGENTS.md` 的 hash**。
* 其他選定項目，各自套用到目標專案對應檔案；若某項異動牽涉模板6（Git Hook），比照 B-Step 6 處理。
* **純憲法同步免寫記憶（v19／D45）**：若目標工作流本次僅覆蓋最新版 `AGENTS.md`（或補單行 `CLAUDE.md`/`GEMINI.md` 轉接頭），且未改動 `scripts/hooks/*`、`.gitattributes` 或其他專案檔，**無須修改 `LLM_MEMORY.md`、無須下壓待審、亦免逐倉重審**（版本歷程由 `git log -- AGENTS.md` 留存，v19 `pre-commit` 會自動放行；若目標倉尚為舊版 `pre-commit`，首次同步新版 hook 時該層仍須依規則寫入 `LLM_MEMORY.md`）。若涉及 hook／搬遷／跳過項目或手動處理，仍只在目標專案既有 `LLM_MEMORY.md`〈交接日誌〉追加，A 區「進行中任務」「阻塞點」等既有內容不得改寫成升級描述（同 B-Step 4「已存在」規則）。唯一例外是 v3 的欄位遷移：舊的「最新 commit」欄改名為「交接基準 commit」並填入當下 `git log -1 --format='%h %s'`（見 B-Step 4「已存在」的欄位遷移條）。
* 升級時若目標專案既有 `ARCHIVE.md > 16 KB` 且缺檔頭 `## 0. 索引總表`，依 `B-Step 4` 一次性補建防呆程序補建（`git diff -- ARCHIVE.md` 驗刪減行數為 `0`）。
* 若本次升級套用了模板 6（Git Hook），務必以新版 `pre-commit` **整份覆蓋**舊檔——v2 以前的版本寫死只認 repo 根目錄的 `LLM_MEMORY.md`，工作流裝在子目錄的專案沿用舊檔會被每一筆 commit 擋下（見版本紀錄 v3）。
  **並且必須同時補上 `.gitattributes` 的 `scripts/hooks/* text eol=lf` 那一行**（v6 新增，做法見 B-Step 6）——`.gitattributes` 是模板 6 以外的**獨立檔案**，「覆蓋腳本」這個動作不會順帶做到，漏掉它的專案一旦有人在 Linux 上 clone，兩支 hook 會因 CRLF 而每一筆 commit 都掛掉。
* 全部套用完後檢查 `Playbook-Version` 標記：若有做 AGENTS.md 整份覆蓋，模板第一行已自帶最新版本號；若使用者跳過了 AGENTS.md 更新，**不要**更新標記、維持原版本號，讓下次升級時 C-Step 1 仍會偵測到落後並再次列出清單。

#### C-Step 4. 驗收回報

- 若使用者在 C-Step 2 有跳過未套用的項目，將跳過清單記錄到目標專案 `LLM_MEMORY.md` 的〈交接日誌〉——因為 C-Step 3 已把版本標記更新為最新，下次升級時 C-Step 1 會判「已是最新」，不會再列出這些被跳過的項目，此紀錄是唯一線索。
* 列出修改 file 與具體內容，沿用目標 `LLM_MEMORY.md` 的 `目前階段`，以 `[<stage>] 升級 AI agent 工作流至 Playbook vX` 為 commit 訊息（例如原階段 `build` 用 `[build]`）；禁止由升級器自行切階段。依 AGENTS.md §2，未經指示不得 push。

---

## 附錄：六份模板全文

> 本附錄包含六份核心文件的模板全文，旨在讓本檔可作為單一入口單獨貼給任何 LLM Agent 進行導入。

### 模板 1：AGENTS.md

```markdown
<!-- Playbook-Version: 21 -->
<!-- Playbook-Variant: online -->
# AGENTS.md — Supreme Directives for AI Agents

> - **Language and Encoding Standards**: All project files MUST use **UTF-8**. Reply to user in **Traditional Chinese (繁體中文)**. Write `LLM_MEMORY.md`, `COMPONENT_MAP.md`, `ARCHIVE.md`, `README.md`, code annotations, and handover logs in **telegraphic Traditional Chinese + high-frequency/single-token English terms** (NEVER drift memory/logs into pure English; `AGENTS.md` alone uses telegraphic English).

> ⚠️ 本檔為模板：複製到實際專案並刪除此行後才生效；存於 Playbook 來源專案時僅為範本，規則不適用。

## 0. Mandatory First Step

Before acting, read **this file's dir** `LLM_MEMORY.md` and `COMPONENT_MAP.md` (resolve by file path, not CWD; NEVER use `./` to avoid parent dir). **Read-only Q&A without file edits: answer after reading 3 files; skip self-check, baseline overwrite, and log**. For file edits, §2.1 review, or work execution, follow order: **Read 3 files -> Env self-check -> Save dirty tree (§2) -> Review pending (§2.1) -> Overwrite `交接基準 commit` (§2) -> Work**; on completion, update same `LLM_MEMORY.md`〈交接日誌〉and〈目前狀態〉.
- **Env self-check**: Run `git config --get core.hooksPath`. If empty and repo root has `scripts/hooks/` (with `pre-commit`/`commit-msg`), set `git config core.hooksPath scripts/hooks` and `chmod +x scripts/hooks/*`, log in〈地雷警告〉; **if dir/script missing, leave empty (NEVER force invalid path)** and note missing hook in〈地雷警告〉(standalone new entry MUST follow〈待審下壓保護〉first). NEVER overwrite existing values (e.g., `agent-hooks`); `chmod` failure is non-fatal—do not ask user every turn.

### Three-File Division

- `AGENTS.md` (this file): Immutable constitution, identical across repos; no project diffs.
- `LLM_MEMORY.md` (decaying): Status, next steps, handover log; archived over time, NEVER store long-term tech facts.
- `COMPONENT_MAP.md` (non-decaying): MUST start with〈六十秒進入狀況〉(add if missing; if file absent in this dir, create skeleton then read). Stores structure/cross-module contracts, build/test commands & code conventions (update live), decisions/rejections, env conditions, verification ledger; **store ONLY verified facts and finalized decisions—NEVER speculations or unsettled discussions**.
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
- **Mandatory `驗證方式:`**: Write `未驗證` if unverified; declaring a mechanism or `.gitignore` active requires actual output (e.g., `git check-ignore -v`).
- **Max ~1200 bytes per entry**; title `### YYYY-MM-DD HH:MM [階段] <工具>`.
- **Pending-Review Push-Down (〈待審下壓保護〉)**: Before prepending (including standalone〈地雷警告〉from env self-check or dirty-tree save), if top entry has unresolved `需要審閱`, copy it into Section A〈阻塞點〉(with baseline commit range) first.
- **Ordering & Concurrency**: Use current-turn system metadata timestamp (MUST include local HH:MM, else run command; NEVER guess), newer than top entry and descending throughout; re-read `LLM_MEMORY.md` on multi-agent concurrency, remote pull, or `edit` match failure.
- Update top entry for same-session minor edits; add new entry ONLY on handover, stage switch (§1), or major progress/blocker.
- `下一個 agent 該做什麼` MUST be concrete and actionable (no boilerplate); write `無` if none.

## 1. Stage Division (Per `LLM_MEMORY.md`〈目前狀態〉; NEVER Exceed Authority)

Permissions follow stage regardless of tool/model; ONLY user may switch—agent NEVER self-switches.

- **Plan `[plan]`**: Write/revise plain-text architecture & plans in `LLM_MEMORY.md` ONLY; NEVER edit code unless marked〈已定案〉.
- **Build `[build]`**: Implement〈已定案〉plan in small steps (if build/test commands exist, verify every step; NEVER stack large unverified edits; on failure, trace root cause & codify recurring pitfalls into project tests/scripts & `COMPONENT_MAP.md`—NEVER alter `scripts/hooks/*`); NEVER rewrite plan—if blocked, log & halt that item (if design/premise is flawed, propose reverting to `[plan]`).
- **Maintain `[maintain]`**: Debug, minor fixes, watchdog & monitoring tuning; NEVER alter architecture—if needed, propose in log for user to decide on reverting to `[plan]`.

## 2. Handover Protocol (Hard Rules)

- **Overwrite `交接基準 commit` (Review First, Overwrite Second)**: With no pending review or after §2.1 review, overwrite〈目前狀態〉`交接基準 commit` with `git log -1 --format='%h %s'`; **leave untouched** during work (HEAD ahead is normal), **NEVER fill current or post-`--amend` hash**.
- If baseline hash invalidated (`rebase`/`amend`), NEVER guess—use `git log --oneline -10` to judge range and log in〈地雷警告〉.
- MUST commit before agent switch (WIP allowed, §3); start strictly from baseline commit + `LLM_MEMORY.md`, NEVER guess unlogged intent.
- Dirty working tree on takeover: commit **this dir's uncommitted changes ONLY** as `[takeover] WIP: 接手時發現未提交變更` and log in〈地雷警告〉before working; NEVER include cross-dir dirty/untracked files (§4)—log in〈地雷警告〉and `git add` file-by-file.
- **Sync Conflicts**: Auto-merge unambiguous minor conflicts semantically; **NEVER mechanically overwrite dual-modified files with `--ours`/`--theirs`** (`> 3` files or single file `> 3` conflict hunks/interleaved semantics: read both contexts before semantic merge, log method & verification):
  * **Compare/Temp**: Prefer Git index (`git show :1:/:2:/:3:<path>`); save temp copies in system temp dir (`/tmp/`, `$TEMP`) ONLY and delete right after merge—**NEVER leave in working tree**.
  * **Memory Files**: `LLM_MEMORY.md` keeps both logs sorted descending (push unresolved reviews to〈阻塞點〉), ask user on〈目前階段〉conflict, keep takeover `交接基準 commit`; `COMPONENT_MAP.md` keeps & deduplicates valid entries from both.
  * **Method/Red Lines**: Prefer `merge` (under `pre-commit`/`commit-msg` whitelist & §3); if `rebase` invalidates baseline, use fallback above; on **business either-or** or **`AGENTS.md` conflict**, halt, list diffs, and ask user; NEVER `push` without instruction.
- Without explicit user instruction: NEVER `push`, `force-push`, or alter remote branches.

### 2.1 Review Loop

- Commits modifying files outside `LLM_MEMORY.md`/`README.md`/`ARCHIVE.md` (including code/config/`COMPONENT_MAP.md`/subfiles/plans/proposals, or manual `AGENTS.md` edits; pure Branch C constitution sync of `AGENTS.md`/`CLAUDE.md`/`GEMINI.md` from latest Playbook—and updating ONLY the 3 exempt files—requires no `LLM_MEMORY.md` entry or per-repo review): add no extra tag or column—log what & why (1 line) in `完成了什麼`, and start `下一個 agent 該做什麼` with `本次改動需要審閱：<檢查點/風險>`.
- **Backlog Reminder**: If unresolved `需要審閱` (including〈阻塞點〉) `>= 2` on takeover, list upfront and ask user to sign off now or open a new session (including `/clear` context wipe) for review, **without hard-blocking current commit**; reminder NEVER waives review ("not hard-blocking" applies ONLY to commit—NEVER skip review to start work).
- If top log or〈阻塞點〉has unresolved `需要審閱`, review first on takeover: run `git diff <交接基準 commit>..HEAD -- <this dir>` (path optional at repo root) to inspect prior edits (single new session may batch-review multiple items) **before overwriting baseline** (§0/§2), checking:
  1. Fits architecture/rules without breaking existing logic.
  2. Log contains claimed test/verification records.
  - **Pass**: Log conclusion in new entry, remove from〈阻塞點〉, then resume work.
  - **Fail**: NEVER self-fix prior edits; log issues, halt, and await ruling (per §5 if human decision needed).
- **No Self-Review**: Agent writing `需要審閱` MUST NEVER self-review its just-committed edits in **same uncleared context** (nor delegate review to subagent; sole exception: Council Review below); **halt after commit** and write `等待 new session（或 /clear 清空 context，建議換模型）審閱`—full `/clear` context wipe (NOT `/compact`) + re-reading 3 files from scratch counts as new session.
- **Council Review**: User-triggered `agent-council` (`[會審]`) MAY replace new-session review, even when launched by the writing session right after commit, ONLY if: models from >= 2 different vendors; every turn a fresh read-only (plan-mode) process, NEVER `--continue`/`--resume`; brief = 3 files + `git diff <交接基準 commit>..HEAD -- <this dir>`. Main session ONLY relays brief and copies `final.md` verdict verbatim—NEVER overrides, edits, or re-runs to fish for Pass:
  * `converged` with 0 unresolved `blocking` -> Pass (log `會審通過` + each side's model/effort; `suggest` listed, NOT applied).
  * `unresolved` -> Fail (NEVER self-fix; log issues, halt, await ruling).
  * `degraded` (single side) NEVER counts -> fall back to new-session review.
- **Dual-Track Closure**:
  * **User Sign-Off (Post-hoc)**: User states "我看過，結案" (or equivalent) -> log time & `使用者已審閱結案`, remove from〈阻塞點〉(equals new-session pass).
  * **User Exemption (Pre-hoc)**: User states "本次不需審閱" -> log `使用者於 <時間> 明示豁免本次審閱` and continue; agent NEVER self-exempts.

## 3. Commit Format

`[<stage>] <brief action>` e.g., `[build] WIP: ADC 濾波參數化，尚缺單元測試`
Stage tags: `[plan]` `[build]` `[maintain]`, takeover exception `[takeover]` (§2).

## 4. Boundaries

- **Scope Limited to This File's Dir & Subdirs** (nested setups: this file's dir prevails):
  * On rule conflict, follow THIS file—do not alter behavior per parent.
  * **NEVER modify parent `AGENTS.md`/`LLM_MEMORY.md`/`COMPONENT_MAP.md`**, and NEVER write this dir's log into parent; each hands over independently.
  * Parent is readable for context; editing files outside this dir requires prior user approval.
- `README.md` is human-facing docs—NEVER write plans, status, or TODOs.
- NEVER modify this file (`AGENTS.md`) without explicit user instruction; for minor safe constitution edits skipping draft review, first show exact wording and require explicit user reply `同意快速修憲` before editing/syncing.
- Tool entry adapters (`CLAUDE.md`/`GEMINI.md`, etc.) ONLY reference `@./AGENTS.md` or tool-specific config—NEVER override/relax this file's rules (this file prevails).
- Commits are hard-checked by `scripts/hooks/`; NEVER bypass with `--no-verify` (if unconfigured, see §0). ONLY (1) pure Branch C constitution sync of `AGENTS.md`/`CLAUDE.md`/`GEMINI.md` (auto-exempt in `pre-commit`; `git log` tracks version history) and (2) scheduled/CI bots purely updating declared generated data files (e.g., `public/health.json`) are exempt from updating `LLM_MEMORY.md` (NEVER mix code/config edits; agent NEVER self-exempts).

## 5. Human Decisions & Corrections

- **Plain Replies**: Minimize output tokens while keeping replies understandable on first read. Use natural Traditional Chinese sentences. Default to <=10 short lines: lead with the conclusion, concrete impact, and next action; omit file paths, commit hashes, and test/command breakdowns unless needed to act/decide or user asks to expand. Cut repetition and filler, not necessary context or cause-and-effect. Avoid unexplained jargon and internal IDs.

- **Human Decisions (Global)**: Number pending items (`1.` `2.`…) and options (`1A` `1B`…), stating ONLY brief point, recommendation, and brief, plain-language real pros/cons (pure defects: state fix directly—NEVER list "zero change" as a pro or editing code/scripts as a con; ONLY real trade-offs or added per-turn always-read context/token cost are cons); expand details ONLY after user ruling or option callout (log capped at ~1200 bytes with summary only).
- **User Corrections (Current Turn's Just-Given Answer ONLY)**: If user flags an undisputed error, acknowledge briefly, fix directly, and continue—NEVER waste tokens explaining; committed handovers and〈已定案〉plans still follow §1/§2.1.
```

### 模板 2：LLM_MEMORY.md

```markdown
# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態(每次交接必更新)

- 目前階段: [plan / build / maintain 擇一;僅使用者可改]
- 最後更新: YYYY-MM-DD HH:MM / 當時階段: [plan / build / maintain]
- 交接基準 commit: <接手當下 HEAD 的 hash 前 7 碼> <訊息>
  (接手時填,工作期間不再更動;HEAD 領先本欄屬正常。禁止改填本次 commit hash,見 AGENTS.md §2)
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

<!-- 專案技術脈絡（建置指令、測試指令、程式碼慣例）自 v10 起一律記載於同目錄的 COMPONENT_MAP.md（見 AGENTS.md §0）。 -->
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

### 模板 6：Git Hook（`scripts/hooks/pre-commit` 與 `scripts/hooks/commit-msg`）

> 安裝方式：把下方兩段內容分別存成 `scripts/hooks/pre-commit`、`scripts/hooks/commit-msg`，執行 `git config core.hooksPath scripts/hooks` 啟用，並在類 Unix 環境下對兩檔案執行 `chmod +x`。
> **修訂號**：兩支腳本第 3 行之 `# hook-rev: N` 為模板 6 修訂號（與 `Playbook-Version` 獨立）；`[套WF]` 升級器對帶標準簽名且 `hook-rev` 落後之 hook 自動覆寫，自訂 hook 保留不動。
> **兩支腳本都原文安裝即可，不需依專案改任何設定。** `pre-commit` 會對每個異動檔案往上找「最近的一個工作流根目錄」（同時有 `AGENTS.md` 與 `LLM_MEMORY.md` 的那一層）自動判定管轄，裝在 repo 根目錄或 monorepo 子目錄都正確，多層工作流也各自獨立。
>
> **必做：連同 `.gitattributes` 一起裝**（在 repo 根目錄新增或追加一行 `scripts/hooks/* text eol=lf`）。這兩支是 POSIX sh 腳本，若以 CRLF 存進版控，shebang 會變成 `#!/bin/sh\r`——**在 Debian／Ubuntu 系（`/bin/sh` 是 dash）會直接 `exit 2` 並印出與本機制毫無關聯的錯誤訊息，等於每一筆 commit 都掛掉**，而 §4 又禁止 `--no-verify`，形成無解死鎖。Git Bash 的 `sh`／`bash` 容忍 `\r`，所以這個問題在 Windows 上測不出來，會一路潛伏到有人在 Linux 上 clone 才爆開。
>
> **已知邊界（git 行為，非本 hook 的漏洞）**：git 對「自動產生的合併 commit」只執行 `commit-msg`，**不執行 `pre-commit`**；fast-forward 合併則完全不產生 commit、兩支都不跑。也就是說合併 commit 不受「必須包含 `LLM_MEMORY.md`」約束，只有合併衝突後手動 `git commit` 才會走完整檢查。這是刻意接受的邊界（否則合併會無解），不要為此在 hook 裡加補丁，也不要反推出「任何兩條分支必然在 `LLM_MEMORY.md` 上有差異」這種不成立的結論。

`scripts/hooks/pre-commit`：

```sh
#!/bin/sh
# 強制要求每次 commit 都要更新「管轄該異動檔案的那份 LLM_MEMORY.md」（見 AGENTS.md §0／§4）；
# hook-rev: 1（模板 6 修訂號，與 Playbook-Version 獨立；workflow_upgrade.py 依此升級標準 hook）
# 唯一狹義自動豁免（v19／D45）：某工作流根目錄本次僅改動 AGENTS.md／CLAUDE.md／GEMINI.md（純憲法同步）時免改該層 LLM_MEMORY.md；
# 只要同目錄混改任何其他檔案，該他檔仍會觸發硬擋。
#
# 巢狀判定（對應 AGENTS.md §4「作用範圍僅限本檔所在目錄」）：
#   對每個異動檔案，從它所在目錄往上找「最近的一個工作流根目錄」，該目錄的 LLM_MEMORY.md 就是管轄它的記憶檔。
#   - **工作流根目錄的認定：該目錄同時存在 AGENTS.md 與 LLM_MEMORY.md 兩個檔案。**
#     只有 LLM_MEMORY.md 而沒有 AGENTS.md 的目錄不算——否則範例／測試資料夾裡的一份樣本記憶檔
#     就會變成管轄錨點，憑空對該目錄下所有 commit 多出要求。Playbook 導入時這兩檔一定成對出現，
#     用「成對」當條件不會漏判真正的工作流。
#   - 子目錄的異動只要求子目錄那份，不牽動上層；上層的異動也不會要求子目錄那份。
#   - 同一 repo 內多層各有一套工作流時，彼此獨立、互不干擾。
#   - 異動檔案往上都找不到工作流根目錄 → 不做要求，直接放行。
# 因此本腳本不需要依專案修改，直接原文安裝即可。
#
# 已知限制與刻意接受的行為（不要誤以為已涵蓋，也不要當成 bug 去修）：
#   1. 檔名內含 (a) 換行字元 (b) 半形雙引號 " (c) 反斜線 \ 三種不支援。
#      (a) 是逐行讀取的先天限制；(b)(c) 即使關掉 core.quotePath，git 仍會輸出成引號跳脫形式。
#      要完整支援得改用 --name-only -z，但 POSIX 的 read 沒有 -d 參數，成本不划算。
#   2. 判定讀的是**工作樹**。若本次 commit 把某層的 AGENTS.md 或 LLM_MEMORY.md 刪掉，該層即不再是
#      工作流根目錄，其下的異動改由上一層管轄（若有）。這是刻意的：工作流正在被拆除時，
#      不應再要求它自己的記憶檔。
#   3. 大量檔案的 commit 會有可感延遲（純 shell 逐層 stat）。已用「先收斂成不重複目錄清單」
#      把成本從 O(檔案數×深度) 降為 O(不重複目錄數×深度)，同目錄下改幾千個檔案不再逐檔重走。
#   4. **配對缺失時「靜默放行」，不會有任何警告**——這是上面「成對才算工作流根目錄」的代價。
#      若某層只有 LLM_MEMORY.md 而沒有 AGENTS.md（匯入到一半中斷、或 AGENTS.md 被移除／改名），
#      往上又找不到別的成對目錄，該處的異動就完全不受約束，且不像「被 .gitignore 忽略」那種
#      情況還有可操作的錯誤訊息可循——因為根本不會進入檢查分支。
#      判斷依據：漏擋一個尚未真正導入完成的目錄，代價低於「範例資料夾裡一份樣本記憶檔
#      就讓整個目錄的 commit 全部卡死」。**導入完成的專案兩檔必定成對，不受此限制影響**；
#      若發現某個目錄該受管卻沒被要求記憶檔，第一件事就是檢查該層 AGENTS.md 是否存在。

# -c core.quotePath=false 不可移除：git 預設會把含非 ASCII 位元組的路徑輸出成
# "dir/\346\270\254.md" 這種帶引號的八進位跳脫形式，前導的 " 會讓 ${f%/*} 取到錯誤的
# 目錄名、往上找不到記憶檔，於是「誤判成上層管轄」或「靜默放行」——本 Playbook 的
# 目標使用者多為中文筆記庫，這是常態而非邊角案例。
is_exempt_const_file() {
  case "$1" in
    AGENTS.md|CLAUDE.md|GEMINI.md) return 0 ;;
  esac
  return 1
}

# ---------------------------------------------------------------------------
# D52 機械檢查（2026-12-11 定案 2A＋3A＋R1～R4）：只看本次 staged 新增／異動內容。
#   檢1 日誌時間：LLM_MEMORY.md〈交接日誌〉區新增 `### YYYY-MM-DD HH:MM` 標題晚於現在 +2 min → 擋；
#       早於現在 >3 h → 警告。時間一律台北（POSIX `TZ=UTC-8`，免 zoneinfo；雲端容器 UTC 亦正確）。
#       同 commit 刪除行已有之同一標題（封存搬移／merge 衝突手解）排除。
#   檢3 md 相對連結：新增行連結目標檔不存在 → 擋（以 index 檔單逐字比對，macOS 不分大小寫亦抓得到）；
#       `#錨點` 對不上標題 → 僅警告（GitHub 中文 slug 規則複雜）。排除 code fence／inline code／
#       ARCHIVE.md（逐字封存）／外部 URL／跳出 repo 根之 `../`；解 `%20` 與 `<>`。
#       另：本次刪除或改名 `.md` 時，全倉（ARCHIVE.md 除外）搜仍指向舊路徑之連結 → 擋。
#   檢4 異常文字：新增行含韓文（U+1100–11FF、U+3130–318F、U+AC00–D7AF）→ 警告；日文假名不檢。
#   檢5 已刪字串殘留：刪除行內 >=6 字之引號字串（"…" '…' `…` 「…」 “…”）本次未再新增、
#       卻仍出現於任一 `*.md`（ARCHIVE.md 除外）→ 警告（啟發式，永不擋）。
#   檢2（鎖定決策保護）需 commit tag，置於 commit-msg。
# 依賴 perl（macOS/Linux 內建、Git for Windows 附帶）；缺 perl 時四檢略過並印 1 行警告，不擋 commit。
# 擋下時請修正內容再 commit；禁 `--no-verify`（AGENTS.md §4）。
# 已知限制：檔名含 " \ 換行者路徑解析不保證（同上方記憶檔檢查）；`--amend` 僅檢相對 HEAD 之差異。
# ---------------------------------------------------------------------------
d52_checks() {
  if ! command -v perl >/dev/null 2>&1; then
    echo "警告（D52）：找不到 perl，日誌時間／md 連結／韓文／已刪字串四檢略過（不擋 commit）。" >&2
    return 0
  fi
  D52_NOW=$(TZ=UTC-8 date '+%Y-%m-%d %H:%M:%S')
  export D52_NOW
  perl - <<'D52_PRE_COMMIT'
use strict;
use warnings;
use utf8;
use Encode qw(decode);
use Time::Local qw(timegm);
binmode STDERR, ':encoding(UTF-8)';

my $LIMIT = 10;

sub dec { my $b = shift; return defined $b ? decode('UTF-8', $b) : undef; }

sub git_raw {
  my @cmd = ('git', '-c', 'core.quotePath=false', @_);
  open(my $fh, '-|', @cmd) or return undef;
  binmode $fh;
  local $/;
  my $out = <$fh>;
  close $fh;
  return undef if $?;
  return defined $out ? $out : '';
}

sub unquote_path {
  my $p = shift;
  $p =~ s/\t\z//;
  if ($p =~ /\A"(.*)"\z/s) {
    $p = $1;
    $p =~ s/\\([0-7]{3}|.)/length($1) == 3 ? chr(oct($1)) : ($1 eq 'n' ? "\n" : $1 eq 't' ? "\t" : $1)/ge;
  }
  return $p;
}

sub base_name { my $p = shift; $p =~ s{.*/}{}; return $p; }
sub dir_name { my $p = shift; return ($p =~ m{\A(.*)/[^/]*\z}) ? $1 : ''; }
sub is_md { return $_[0] =~ /\.md\z/i; }
sub is_archive { return base_name($_[0]) eq 'ARCHIVE.md'; }

# --- 解析 staged diff（U0）：每檔記錄新增行（新檔行號）與刪除行（舊檔行號） ---
my $raw = git_raw('diff', '--cached', '-U0', '--no-color', '--no-ext-diff', '--no-textconv',
  '-M', '--src-prefix=a/', '--dst-prefix=b/', '--diff-filter=ACMRD');
exit 0 unless defined $raw;
my @files;
my $cur;
my ($on, $nn) = (0, 0);
for my $line (split /\n/, $raw) {
  if ($line =~ /\Adiff --git /) {
    $cur = { old => undef, new => undef, add => [], del => [], hdr => 1 };
    push @files, $cur;
    next;
  }
  next unless $cur;
  if ($cur->{hdr}) {
    if ($line =~ /\A--- (.*)\z/) {
      my $p = unquote_path($1);
      $cur->{old} = ($p eq '/dev/null') ? undef : dec($p =~ s{\Aa/}{}r);
    } elsif ($line =~ /\A\+\+\+ (.*)\z/) {
      my $p = unquote_path($1);
      $cur->{new} = ($p eq '/dev/null') ? undef : dec($p =~ s{\Ab/}{}r);
    } elsif ($line =~ /\Arename from (.*)\z/) {
      $cur->{old} = dec(unquote_path($1));
    } elsif ($line =~ /\Arename to (.*)\z/) {
      $cur->{new} = dec(unquote_path($1));
    } elsif ($line =~ /\Adeleted file mode/) {
      $cur->{deleted} = 1;
    }
  }
  if ($line =~ /\A@@ -(\d+)(?:,\d+)? \+(\d+)(?:,\d+)? @@/) {
    $cur->{hdr} = 0;
    ($on, $nn) = ($1, $2);
    next;
  }
  next if $cur->{hdr};
  my $c = substr($line, 0, 1);
  my $t = dec(substr($line, 1));
  $t =~ s/\r\z//;
  if ($c eq '+') { push @{ $cur->{add} }, [$nn++, $t]; }
  elsif ($c eq '-') { push @{ $cur->{del} }, [$on++, $t]; }
}

# --- index（staged）內容 ---
my %blob_of;
my $ls = git_raw('ls-files', '-s', '-z');
if (defined $ls) {
  for my $rec (split /\0/, $ls) {
    next unless $rec =~ /\A\d+ ([0-9a-f]+) 0\t(.*)\z/s;
    $blob_of{ dec($2) } = $1;
  }
}
my %dir_in_index;
for my $p (keys %blob_of) {
  my $d = $p;
  while ($d =~ s{/[^/]*\z}{}) { last if $dir_in_index{$d}++; }
}
my %content_cache;
sub index_lines {
  my $p = shift;
  return $content_cache{$p} if exists $content_cache{$p};
  my $sha = $blob_of{$p};
  my $b = defined $sha ? git_raw('cat-file', 'blob', $sha) : undef;
  my @l = defined $b ? map { s/\r\z//r } split(/\n/, dec($b), -1) : ();
  return $content_cache{$p} = \@l;
}

# fence 判定：回傳每行（1-based）是否位於 code fence 內（含圍籬行本身）
sub fence_flags {
  my $lines = shift;
  my @in = (0);
  my ($open, $ch, $len) = (0, '', 0);
  for my $l (@$lines) {
    if (!$open && $l =~ /\A {0,3}(\x60{3,}|~{3,})/) {
      ($open, $ch, $len) = (1, substr($1, 0, 1), length $1);
      push @in, 1;
      next;
    }
    if ($open) {
      push @in, 1;
      if ($l =~ /\A {0,3}(\x60+|~+)\s*\z/ && substr($1, 0, 1) eq $ch && length($1) >= $len) { $open = 0; }
      next;
    }
    push @in, 0;
  }
  return \@in;
}

sub strip_inline_code {
  my $l = shift;
  $l =~ s/(\x60+)(.+?)\1//g;
  return $l;
}

sub url_decode {
  my $s = shift;
  my $b = Encode::encode('UTF-8', $s);
  $b =~ s/%([0-9A-Fa-f]{2})/chr(hex($1))/ge;
  return dec($b);
}

# 回傳 [target, ...]（未解析之原始目標）
sub find_links {
  my $l = strip_inline_code(shift);
  my @t;
  while ($l =~ /!?\[(?:[^\[\]]|\[[^\[\]]*\])*\]\(\s*(<[^>]*>|(?:[^\s()]|\([^\s()]*\))+)(?:\s+(?:"[^"]*"|'[^']*'|\([^)]*\)))?\s*\)/g) {
    push @t, $1;
  }
  # 參考連結定義：排除 `[^註腳]:`；行尾僅容 title；目標須含 / . # 或包 <>，免把行首「[標籤]: 中文說明」誤當路徑。
  if ($l =~ /\A {0,3}\[(?!\^)[^\]]+\]:\s*(<[^>]*>|\S+)(?:\s+(?:"[^"]*"|'[^']*'|\([^)]*\)))?\s*\z/) {
    my $d = $1;
    push @t, $d if $d =~ /\A</ || $d =~ m{[/.#]};
  }
  return @t;
}

# 解析連結 → (repo 內路徑, 錨點)；外部／無法驗證者回傳空 list
sub resolve_link {
  my ($from, $target) = @_;
  $target =~ s/\A<(.*)>\z/$1/;
  return () if $target eq '';
  return () if $target =~ m{\A[A-Za-z][A-Za-z0-9+.\-]*:} || $target =~ m{\A//};
  my ($path, $anchor) = split /#/, $target, 2;
  $path =~ s/\?.*\z//;
  $anchor = defined $anchor ? url_decode($anchor) : '';
  if ($path eq '') { return ($from, $anchor); }
  $path = url_decode($path);
  my @parts;
  if ($path =~ s{\A/+}{}) { @parts = (); }
  else { @parts = grep { $_ ne '' } split m{/}, dir_name($from); }
  for my $seg (split m{/}, $path) {
    next if $seg eq '' || $seg eq '.';
    if ($seg eq '..') { return () unless @parts; pop @parts; next; }
    push @parts, $seg;
  }
  return () unless @parts;
  return (join('/', @parts), $anchor);
}

sub path_exists { my $p = shift; return exists $blob_of{$p} || exists $dir_in_index{$p}; }

my %slug_cache;
sub slugs_of {
  my $p = shift;
  return $slug_cache{$p} if $slug_cache{$p};
  my $lines = index_lines($p);
  my $fence = fence_flags($lines);
  my (%s, %seen);
  for my $i (0 .. $#$lines) {
    my $l = $lines->[$i];
    while ($l =~ /<a\s[^>]*(?:name|id)\s*=\s*["']([^"']+)["']/gi) { $s{lc $1} = 1; }
    next if $fence->[$i + 1];
    next unless $l =~ /\A {0,3}#{1,6}\s+(.*?)\s*#*\s*\z/;
    my $h = lc $1;
    $h =~ s/<[^>]*>//g;
    $h =~ s/[^\p{L}\p{M}\p{N}\p{Pc} \-]//g;
    $h =~ s/ /-/g;
    my $n = $seen{$h}++;
    $s{ $n ? "$h-$n" : $h } = 1;
  }
  return $slug_cache{$p} = \%s;
}

my (@errs, @warns);

# ===== 檢1：日誌時間 =====
my %deleted_heading;
for my $f (@files) {
  for my $d (@{ $f->{del} }) {
    (my $h = $d->[1]) =~ s/\s+\z//;
    $deleted_heading{$h} = 1 if $h =~ /\A###\s+\d{4}-\d\d-\d\d\s+\d\d:\d\d/;
  }
}
my $now = $ENV{D52_NOW} || '';
my $now_e;
if ($now =~ /\A(\d{4})-(\d\d)-(\d\d) (\d\d):(\d\d):(\d\d)\z/) {
  $now_e = eval { timegm($6, $5, $4, $3, $2 - 1, $1) };
}
if (defined $now_e) {
  for my $f (@files) {
    next unless defined $f->{new} && base_name($f->{new}) eq 'LLM_MEMORY.md' && @{ $f->{add} };
    my $lines = index_lines($f->{new});
    my @in_log = (0);
    my $sec = 0;
    for my $l (@$lines) {
      if ($l =~ /\A##\s/ && $l !~ /\A###/) { $sec = ($l =~ /交接日誌/) ? 1 : 0; }
      push @in_log, $sec;
    }
    for my $a (@{ $f->{add} }) {
      my ($n, $t) = @$a;
      next unless $in_log[$n];
      next unless $t =~ /\A###\s+(\d{4})-(\d\d)-(\d\d)\s+(\d\d):(\d\d)(?!\d)/;
      (my $h = $t) =~ s/\s+\z//;
      next if $deleted_heading{$h};
      my $e = eval { timegm(0, $5, $4, $3, $2 - 1, $1) };
      if (!defined $e) { push @warns, "檢1 日誌時間：$f->{new}:$n 標題日期無效：$h"; next; }
      if ($e - $now_e > 120) {
        push @errs, "檢1 日誌時間：$f->{new}:$n 標題晚於現在（台北 " . substr($now, 0, 16) . "）超過 2 min：$h（請用系統時間，勿猜）";
      } elsif ($now_e - $e > 3 * 3600) {
        push @warns, "檢1 日誌時間：$f->{new}:$n 標題早於現在（台北 " . substr($now, 0, 16) . "）超過 3 h：$h";
      }
    }
  }
}

# ===== 檢3：md 相對連結 =====
my %reported;
for my $f (@files) {
  my $p = $f->{new};
  next unless defined $p && is_md($p) && !is_archive($p) && @{ $f->{add} };
  my $fence = fence_flags(index_lines($p));
  for my $a (@{ $f->{add} }) {
    my ($n, $t) = @$a;
    next if $fence->[$n];
    for my $target (find_links($t)) {
      my ($rp, $anchor) = resolve_link($p, $target);
      next unless defined $rp;
      if (!path_exists($rp)) {
        push @errs, "檢3 md 連結：$p:$n 目標不存在：$target" unless $reported{"$p:$n:$target"}++;
        next;
      }
      next if $anchor eq '' || !is_md($rp) || !exists $blob_of{$rp};
      next if slugs_of($rp)->{ lc $anchor };
      push @warns, "檢3 md 錨點：$p:$n 錨點對不上標題（僅警告）：$target";
    }
  }
}
my %removed;
for my $f (@files) {
  next unless defined $f->{old} && is_md($f->{old});
  next if defined $f->{new} && $f->{new} eq $f->{old};
  $removed{ $f->{old} } = 1 unless exists $blob_of{ $f->{old} };
}
if (%removed) {
  for my $p (sort keys %blob_of) {
    next unless is_md($p) && !is_archive($p);
    my $lines = index_lines($p);
    my $fence = fence_flags($lines);
    for my $i (0 .. $#$lines) {
      next if $fence->[$i + 1];
      next unless index($lines->[$i], '](') >= 0 || $lines->[$i] =~ /\A {0,3}\[[^\]]+\]:/;
      for my $target (find_links($lines->[$i])) {
        my ($rp) = resolve_link($p, $target);
        next unless defined $rp && $removed{$rp};
        my $n = $i + 1;
        push @errs, "檢3 md 連結：$p:$n 仍指向本次刪除／改名之檔：$target" unless $reported{"$p:$n:$target"}++;
      }
    }
  }
}

# ===== 檢4：韓文 =====
for my $f (@files) {
  next unless defined $f->{new};
  my $p = $f->{new};
  for my $a (@{ $f->{add} }) {
    next unless $a->[1] =~ /[\x{1100}-\x{11FF}\x{3130}-\x{318F}\x{AC00}-\x{D7AF}]/;
    push @warns, "檢4 異常文字：$p:$a->[0] 新增行含韓文：" . substr($a->[1], 0, 60);
  }
}

# ===== 檢5：已刪字串殘留（啟發式，永不擋） =====
my $added_all = join("\n", map { map { $_->[1] } @{ $_->{add} } } @files);
my %cand;
for my $f (@files) {
  for my $d (@{ $f->{del} }) {
    my $t = $d->[1];
    while ($t =~ /"([^"]{6,}?)"|'([^']{6,}?)'|\x60([^\x60]{6,}?)\x60|「([^」]{6,}?)」|“([^”]{6,}?)”/g) {
      my $s = defined $1 ? $1 : defined $2 ? $2 : defined $3 ? $3 : defined $4 ? $4 : $5;
      next if $s =~ /\A\s*\z/ || length($s) > 200;
      next if index($added_all, $s) >= 0;
      $cand{$s} = 1;
    }
  }
}
if (%cand) {
  my %hit;
  for my $p (sort keys %blob_of) {
    next unless is_md($p) && !is_archive($p);
    my $lines = index_lines($p);
    for my $i (0 .. $#$lines) {
      for my $s (keys %cand) {
        next if $hit{$s};
        $hit{$s} = "$p:" . ($i + 1) if index($lines->[$i], $s) >= 0;
      }
    }
    last if keys(%hit) == keys(%cand);
  }
  for my $s (sort keys %hit) {
    push @warns, "檢5 已刪字串殘留：「$s」已自刪除行移除，但仍見於 $hit{$s}（啟發式，僅提醒）";
  }
}

for my $i (0 .. $#warns) {
  if ($i >= $LIMIT) { print STDERR "警告（D52）…另 " . (@warns - $LIMIT) . " 項略\n"; last; }
  print STDERR "警告（D52）$warns[$i]\n";
}
for my $i (0 .. $#errs) {
  if ($i >= $LIMIT) { print STDERR "錯誤（D52）…另 " . (@errs - $LIMIT) . " 項略\n"; last; }
  print STDERR "錯誤（D52）$errs[$i]\n";
}
if (@errs) {
  print STDERR "錯誤（D52）：請修正上列內容後再 commit；禁用 --no-verify（AGENTS.md §4）。\n";
  exit 1;
}
exit 0;
D52_PRE_COMMIT
}

dirs=$(
  git -c core.quotePath=false diff --cached --name-only --diff-filter=ACMRD |
  while IFS= read -r f; do
    d=${f%/*}
    [ "$d" = "$f" ] && d="."
    b=${f##*/}
    # 純憲法同步豁免（v19／D45）：工作流根目錄僅改 AGENTS.md／CLAUDE.md／GEMINI.md 時免改 LLM_MEMORY.md
    if is_exempt_const_file "$b"; then
      if [ "$d" = "." ]; then
        [ -f "AGENTS.md" ] && [ -f "LLM_MEMORY.md" ] && continue
      else
        [ -f "$d/AGENTS.md" ] && [ -f "$d/LLM_MEMORY.md" ] && continue
      fi
    fi
    printf '%s\n' "$d"
  done | sort -u
)

required=$(
  printf '%s\n' "$dirs" | while IFS= read -r dir; do
    [ -n "$dir" ] || continue
    while :; do
      if [ "$dir" = "." ]; then
        agents="AGENTS.md"; mem="LLM_MEMORY.md"
      else
        agents="$dir/AGENTS.md"; mem="$dir/LLM_MEMORY.md"
      fi
      if [ -f "$agents" ] && [ -f "$mem" ]; then
        printf '%s\n' "$mem"
        break
      fi
      [ "$dir" = "." ] && break
      parent=${dir%/*}
      [ "$parent" = "$dir" ] && parent="."
      dir="$parent"
    done
  done | sort -u
)

# 無管轄記憶檔要求時仍須跑 D52 機械檢查
[ -z "$required" ] && { d52_checks; exit $?; }

missing=""
blocked=""
oldifs=$IFS
IFS='
'
for m in $required; do
  [ -n "$(git diff --cached --name-only -- "$m")" ] && continue
  # 被 .gitignore 忽略且尚未納入版控的記憶檔，git add 會直接拒絕，
  # 配上 AGENTS.md §4 禁用 --no-verify 就是死鎖——這種情況要給可操作的訊息，不能只說「沒包含」。
  if git check-ignore -q "$m" 2>/dev/null && ! git ls-files --error-unmatch "$m" >/dev/null 2>&1; then
    blocked="$blocked  - $m
"
  else
    missing="$missing  - $m
"
  fi
done
IFS=$oldifs

if [ -n "$blocked" ]; then
  echo "錯誤：下列 LLM_MEMORY.md 被 .gitignore 忽略且未納入版控，永遠無法進入 staged：" >&2
  printf '%s' "$blocked" >&2
  echo "這會讓該目錄底下的每一筆 commit 都被永久擋下。請把它移出 .gitignore——" >&2
  echo "工作流的記憶檔本來就該入版控；若那只是一份範例檔，請一併移除同目錄的 AGENTS.md，" >&2
  echo "該目錄就不再被視為工作流根目錄。" >&2
  exit 1
fi

if [ -n "$missing" ]; then
  echo "錯誤：本次 commit 未包含下列 LLM_MEMORY.md 的變更：" >&2
  printf '%s' "$missing" >&2
  echo "請先依 AGENTS.md §0 更新〈交接日誌〉與〈目前狀態〉再 commit。" >&2
  exit 1
fi

# 記憶檔檢查通過後接 D52 機械檢查（訊息以「（D52）」前綴區分）
d52_checks
exit $?
```

`scripts/hooks/commit-msg`：

```sh
#!/bin/sh
# 驗證 commit 訊息是否符合 AGENTS.md §3 格式：[plan/build/maintain/takeover] 動作簡述
# hook-rev: 1（模板 6 修訂號，與 Playbook-Version 獨立；workflow_upgrade.py 依此升級標準 hook）
commit_msg_file="$1"
first_line=$(head -n 1 "$commit_msg_file")

# 放行 git 系統/流程自動產生的訊息，避免與 §4「禁止 --no-verify」全面禁令互相卡死
if printf '%s' "$first_line" | grep -qE '^(Merge|Revert|fixup!|squash!)'; then
  exit 0
fi

if ! printf '%s' "$first_line" | grep -qE '^\[(plan|build|maintain|takeover)\]'; then
  echo "錯誤：commit 訊息必須以 [plan] / [build] / [maintain] / [takeover] 其中一種標籤開頭（見 AGENTS.md §3）。" >&2
  echo "目前訊息：$first_line" >&2
  exit 1
fi

# ---------------------------------------------------------------------------
# D52 檢2 鎖定決策保護（2026-12-11 定案 2A＋R1）：鎖定區＝`.md` 內整行 `<!-- LOCKED:START -->` 至
# `<!-- LOCKED:END -->`（含標記行；code fence 內之標記不算；缺 END 視為鎖到檔尾）。
#   - tag 非 `[plan]` 卻刪改鎖定區既有行（含刪標記、刪整檔）→ 擋；鎖定區內純新增行 → 警告。
#   - 排除純勾選：同檔 `- [ ] X` → `- [x] X` 成對變更不算改寫（R1，已定案計畫勾進度）。
#   - 上方白名單（Merge／Revert／fixup!／squash!）先行放行，故 merge commit 不經本檢（刻意接受之邊界）。
#   - staged 內容由 `git diff --cached` 取得（`-a`／路徑 commit 亦經 GIT_INDEX_FILE 對應）；`--amend` 僅檢相對 HEAD 之差異。
# 依賴 perl；缺 perl 時本檢略過並印 1 行警告，不擋 commit。擋下時請改走 `[plan]` 或還原該行；禁 `--no-verify`。
# ---------------------------------------------------------------------------
case "$first_line" in
  "[plan]"*) exit 0 ;;
esac

if ! command -v perl >/dev/null 2>&1; then
  echo "警告（D52）：找不到 perl，檢2 鎖定決策保護略過（不擋 commit）。" >&2
  exit 0
fi

perl - <<'D52_COMMIT_MSG'
use strict;
use warnings;
use utf8;
use Encode qw(decode);
binmode STDERR, ':encoding(UTF-8)';

my $LIMIT = 10;
sub dec { my $b = shift; return defined $b ? decode('UTF-8', $b) : undef; }

sub git_raw {
  my @cmd = ('git', '-c', 'core.quotePath=false', @_);
  open(my $fh, '-|', @cmd) or return undef;
  binmode $fh;
  local $/;
  my $out = <$fh>;
  close $fh;
  return undef if $?;
  return defined $out ? $out : '';
}

sub unquote_path {
  my $p = shift;
  $p =~ s/\t\z//;
  if ($p =~ /\A"(.*)"\z/s) {
    $p = $1;
    $p =~ s/\\([0-7]{3}|.)/length($1) == 3 ? chr(oct($1)) : ($1 eq 'n' ? "\n" : $1 eq 't' ? "\t" : $1)/ge;
  }
  return $p;
}

# 回傳 hash：鎖定區行號（1-based）→ 1
sub locked_lines {
  my $spec = shift;
  my $b = git_raw('cat-file', 'blob', $spec);
  return {} unless defined $b;
  my %lk;
  my ($in, $fopen, $fch, $flen, $n) = (0, 0, '', 0, 0);
  for my $l (split /\n/, dec($b), -1) {
    $n++;
    $l =~ s/\r\z//;
    if (!$fopen && $l =~ /\A {0,3}(\x60{3,}|~{3,})/) {
      ($fopen, $fch, $flen) = (1, substr($1, 0, 1), length $1);
    } elsif ($fopen) {
      $fopen = 0 if $l =~ /\A {0,3}(\x60+|~+)\s*\z/ && substr($1, 0, 1) eq $fch && length($1) >= $flen;
    } elsif ($l =~ /\A\s*<!--\s*LOCKED:START\s*-->\s*\z/) {
      $in = 1;
    } elsif ($l =~ /\A\s*<!--\s*LOCKED:END\s*-->\s*\z/) {
      $lk{$n} = 1 if $in;
      $in = 0;
      next;
    }
    $lk{$n} = 1 if $in;
  }
  return \%lk;
}

my $raw = git_raw('diff', '--cached', '-U0', '--no-color', '--no-ext-diff', '--no-textconv',
  '-M', '--src-prefix=a/', '--dst-prefix=b/', '--diff-filter=ACMRD', '--', '*.md', '*.MD');
exit 0 unless defined $raw && $raw ne '';

my @files;
my $cur;
my ($on, $nn) = (0, 0);
for my $line (split /\n/, $raw) {
  if ($line =~ /\Adiff --git /) {
    $cur = { old => undef, new => undef, add => [], del => [], hdr => 1 };
    push @files, $cur;
    next;
  }
  next unless $cur;
  if ($cur->{hdr}) {
    if ($line =~ /\A--- (.*)\z/) {
      my $p = unquote_path($1);
      $cur->{old} = ($p eq '/dev/null') ? undef : ($p =~ s{\Aa/}{}r);
    } elsif ($line =~ /\A\+\+\+ (.*)\z/) {
      my $p = unquote_path($1);
      $cur->{new} = ($p eq '/dev/null') ? undef : ($p =~ s{\Ab/}{}r);
    }
  }
  if ($line =~ /\A@@ -(\d+)(?:,\d+)? \+(\d+)(?:,\d+)? @@/) {
    $cur->{hdr} = 0;
    ($on, $nn) = ($1, $2);
    next;
  }
  next if $cur->{hdr};
  my $c = substr($line, 0, 1);
  my $t = dec(substr($line, 1));
  $t =~ s/\r\z//;
  if ($c eq '+') { push @{ $cur->{add} }, [$nn++, $t]; }
  elsif ($c eq '-') { push @{ $cur->{del} }, [$on++, $t]; }
}

my (@errs, @warns);
for my $f (@files) {
  my $old_lk = defined $f->{old} ? locked_lines('HEAD:' . $f->{old}) : {};
  my $new_lk = defined $f->{new} ? locked_lines(':' . $f->{new}) : {};
  next unless %$old_lk || %$new_lk;
  my $name = dec(defined $f->{new} ? $f->{new} : $f->{old});
  # R1：純勾選 `- [ ] X` → `- [x] X` 成對排除
  my %pool;
  for my $a (@{ $f->{add} }) { push @{ $pool{ $a->[1] } }, $a->[0] if $new_lk->{ $a->[0] }; }
  my %toggled_add;
  my @del;
  for my $d (@{ $f->{del} }) {
    next unless $old_lk->{ $d->[0] };
    if ($d->[1] =~ /\A(\s*[-*+]\s+)\[ \](.*)\z/s) {
      my $hit;
      for my $want ("$1\[x\]$2", "$1\[X\]$2") {
        if ($pool{$want} && @{ $pool{$want} }) { $hit = shift @{ $pool{$want} }; last; }
      }
      if (defined $hit) { $toggled_add{$hit} = 1; next; }
    }
    push @del, $d;
  }
  for my $d (@del) {
    push @errs, "$name（舊檔第 $d->[0] 行）刪改鎖定區：" . substr($d->[1], 0, 60);
  }
  for my $a (@{ $f->{add} }) {
    next unless $new_lk->{ $a->[0] } && !$toggled_add{ $a->[0] };
    push @warns, "$name:$a->[0] 鎖定區新增行（僅提醒）：" . substr($a->[1], 0, 60);
  }
}

for my $i (0 .. $#warns) {
  if ($i >= $LIMIT) { print STDERR "警告（D52）…另 " . (@warns - $LIMIT) . " 項略\n"; last; }
  print STDERR "警告（D52）檢2 鎖定決策：$warns[$i]\n";
}
for my $i (0 .. $#errs) {
  if ($i >= $LIMIT) { print STDERR "錯誤（D52）…另 " . (@errs - $LIMIT) . " 項略\n"; last; }
  print STDERR "錯誤（D52）檢2 鎖定決策：$errs[$i]\n";
}
if (@errs) {
  print STDERR "錯誤（D52）：非 [plan] commit 不得刪改 <!-- LOCKED:START -->～<!-- LOCKED:END --> 區（已定案決策）；\n";
  print STDERR "  請還原該行，或由 user 切 [plan] 後以 [plan] commit 修訂；禁用 --no-verify（AGENTS.md §4）。\n";
  exit 1;
}
exit 0;
D52_COMMIT_MSG
```

## 版本紀錄

> 已拆至同 dir `playbook-online-changelog.md`（僅分支 C 版本比對時讀取）。
