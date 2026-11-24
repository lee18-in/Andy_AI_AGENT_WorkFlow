> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.
> 幫忙依照下面playbook 安裝或更新到目前目錄下
> 做完後不要問我要不要繼續短期計畫 先幫我 自動 commit 和 push

# 導入指南：將多 agent 工作流套用到專案（通用版）

> Playbook 版本：**v15**（版本紀錄見文末〈版本紀錄〉小節）／變體：**online**（目標專案有在用 git）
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
  * **絕對不要拿版本號大小跨變體比較**：兩份變體各自維護獨立的整數序列（online 目前 v15、local 目前 v9），`local v9` 不是「比 online v15 舊」，兩者無可比性。
- 變體相符後，讀出 `Playbook-Version: N`，對照本檔目前版本（見文首與文末〈版本紀錄〉）。
* 若版本相同 → 回報「已是最新版本，不需升級」，結束，不做任何修改。

#### C-Step 2. 列出待套用的異動

- 若版本落後，對照〈版本紀錄〉，列出「N+1 到目前版本」之間新增/修改的規則條目（例如「vN+1 新增 §2.1 Review Loop」），逐條說明會異動哪個檔案的哪個段落。
* 其中凡是牽涉 `AGENTS.md` 的異動，合併為單一項目「AGENTS.md 整份覆蓋至最新版模板」——`AGENTS.md` 採覆蓋制（見 B-Step 2），不逐條挑選，使用者要嘛接受整份更新、要嘛整份跳過。
* 向使用者展示這份清單，讓使用者勾選要套用哪些，不強制全部套用；使用者可以跳過不想要的項目。

#### C-Step 3. 套用

- 若使用者選了「AGENTS.md 整份覆蓋至最新版模板」→ 比照 B-Step 2「已存在」的做法：以最新模板 1 原文整份覆蓋，無例外欄位；覆蓋前先完成 B-Step 2 的兩件搬遷，**細節一律以 B-Step 2 的敘述為準，不要只照這裡的摘要做**：(1) 舊 §5 或 `LLM_MEMORY.md` 舊 E 區已填值搬到目標專案 `COMPONENT_MAP.md`；(2) 被移除的模板外自訂規則摘錄到〈交接日誌〉留檔，**並同樣要確認覆蓋前的 `AGENTS.md` 已 commit 過、記下 `git log -1 --format='%h' -- AGENTS.md` 的 hash**。
* 其他選定項目，各自套用到目標專案對應檔案；若某項異動牽涉模板6（Git Hook），比照 B-Step 6 處理。
* 目標專案既有的 `LLM_MEMORY.md` 一律只在〈交接日誌〉追加，A 區「進行中任務」「阻塞點」等既有內容不得改寫成升級描述（同 B-Step 4「已存在」規則）。唯一例外是 v3 的欄位遷移：舊的「最新 commit」欄改名為「交接基準 commit」並填入當下 `git log -1 --format='%h %s'`（見 B-Step 4「已存在」的欄位遷移條）。
* 若本次升級套用了模板 6（Git Hook），務必以新版 `pre-commit` **整份覆蓋**舊檔——v2 以前的版本寫死只認 repo 根目錄的 `LLM_MEMORY.md`，工作流裝在子目錄的專案沿用舊檔會被每一筆 commit 擋下（見版本紀錄 v3）。
  **並且必須同時補上 `.gitattributes` 的 `scripts/hooks/* text eol=lf` 那一行**（v6 新增，做法見 B-Step 6）——`.gitattributes` 是模板 6 以外的**獨立檔案**，「覆蓋腳本」這個動作不會順帶做到，漏掉它的專案一旦有人在 Linux 上 clone，兩支 hook 會因 CRLF 而每一筆 commit 都掛掉。
* 全部套用完後檢查 `Playbook-Version` 標記：若有做 AGENTS.md 整份覆蓋，模板第一行已自帶最新版本號；若使用者跳過了 AGENTS.md 更新，**不要**更新標記、維持原版本號，讓下次升級時 C-Step 1 仍會偵測到落後並再次列出清單。

#### C-Step 4. 驗收回報

- 若使用者在 C-Step 2 有跳過未套用的項目，將跳過清單記錄到目標專案 `LLM_MEMORY.md` 的〈交接日誌〉——因為 C-Step 3 已把版本標記更新為最新，下次升級時 C-Step 1 會判「已是最新」，不會再列出這些被跳過的項目，此紀錄是唯一線索。
* 列出本次修改的檔案清單與具體變更內容，提醒使用者以 `[maintain] 升級 AI agent 工作流至 Playbook vX` 為訊息自行 commit（依 AGENTS.md §2，未經指示不得 push）。

---

## 附錄：六份模板全文

> 本附錄包含六份核心文件的模板全文，旨在讓本檔可作為單一入口單獨貼給任何 LLM Agent 進行導入。

### 模板 1：AGENTS.md

```markdown
<!-- Playbook-Version: 15 -->
<!-- Playbook-Variant: online -->
# AGENTS.md — AI agent 最高指令

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

> ⚠️ 本檔為模板：複製到實際專案並刪除此行後才生效；存於 Playbook 來源專案時僅為範本，規則不適用。

## 0. 強制第一步

動作前先讀**本檔 dir** `LLM_MEMORY.md`、`COMPONENT_MAP.md`（認 file 位置不認 CWD，禁寫 `./` 防指錯上層）。**純唯讀問答不改 file，讀畢三檔即答，免自檢/覆蓋基準/寫 log**；改 file、§2.1 review 或開工走序：**讀三檔 → 環境自檢 → 髒樹先保存(§2) → 有待審先審閱(§2.1) → 覆蓋 `交接基準 commit`(§2) → 開工**，完工更新同 `LLM_MEMORY.md`〈交接日誌〉、〈目前狀態〉。
- **環境自檢**：接手跑 `git config --get core.hooksPath`：空且 repo 根有 `scripts/hooks/`（含 `pre-commit`/`commit-msg`）則設 `git config core.hooksPath scripts/hooks` 並 `chmod +x scripts/hooks/*`，記〈地雷警告〉；**缺 dir/script 留空勿強設**，〈地雷警告〉註未裝 hook（獨立新條目須先走〈待審下壓保護〉）。已有他值（如 `agent-hooks`）勿覆寫；`chmod` 失敗不中斷，免每輪問 user。

### 三檔分工

- `AGENTS.md`（本檔）：不變憲法，各 repo 一致，不記專案差異。
- `LLM_MEMORY.md`（會衰減）：狀態、下一步、交接 log；隨時間封存，禁放長期技術實況。
- `COMPONENT_MAP.md`（不衰減）：開頭須有〈六十秒進入狀況〉（缺則補；無檔則本 dir 建空殼再讀），存結構/跨模組契約、build/test 指令與 code 慣例（隨實況更新）、決策/否決理由、環境條件、驗證台帳；**僅存已驗證事實與已定案決策，禁寫猜想與未定案討論**。
- **精省原則**：三檔與 log 採電報體省 context/token——去贅字、助詞、空泛動詞(進行/執行)與純語法量詞，專有/常見詞(單 token 原詞如 code/test/config/script/path/data/file/dir/log/review/user)直寫原文免強翻繁中；**禁省**物理單位、否定強制字、量化門檻與契約錨點。

### 防膨脹維護

- **〈交接日誌〉> 10 KB**(計 bytes)：先確認不衰減知識已入 `COMPONENT_MAP.md`（漏補萃取，禁丟棄），壓最舊條目入〈已封存結論〉至門檻下；〈已封存結論〉過長整段搬同 dir `ARCHIVE.md`（非必讀，按需查）。
- **`LLM_MEMORY.md` 整檔 > 16 KB**：清 A 區已解除舊紀錄、外移/封存過期 B 區至同 dir `ARCHIVE.md` 或按需子檔，去重與 `COMPONENT_MAP.md` 重疊項（禁刪未結待審與進行中紅線）。
- **`COMPONENT_MAP.md` > 16 KB**：分流至門檻下（核心紅線/契約不為湊字硬刪）：
  * **失效/被取代歷史**（舊架構、過期台帳）→ 同 dir `ARCHIVE.md`。
  * **有效冗長明細**（長表、大 spec、長驗證紀錄）→ 同 dir 按需子檔（如 `docs/`），**禁混 `ARCHIVE.md`**。
  * **主檔必留**：〈六十秒進入狀況〉、核心契約與紅線、外移子檔指路(path＋範圍)；禁刪模糊或拆碎。
- **不綁階段**：任一階段超標皆須順手處理。

### 交接日誌書寫規範

- **寫入分流（最優先）**：log 僅記事件（完成了什麼/驗證方式/下一步/地雷警告）；不衰減知識（決策理由/失敗方案/驗證方法/環境條件/跨次踩坑）**當場入 `COMPONENT_MAP.md`**，log「為何改」限 1 行指路。
- **必填 `驗證方式:`**：未驗證明寫「未驗證」；宣告機制或 `.gitignore` 生效須附實測輸出（如 `git check-ignore -v`）。
- **單筆上限約 1200 bytes**；標題 `### YYYY-MM-DD HH:MM [階段] <工具>`。
- **待審下壓保護**：追加前（含環境自檢或保存現場〈地雷警告〉獨立新條目），原首筆含未結「需要審閱」須先抄入 A 區〈阻塞點〉（含基準 commit 範圍）。
- **時序與防併發**：時間戳取本輪系統 metadata（須含本機時分，否則用指令；禁推算），晚於首筆並維持全份遞減；多 agent 併發、拉遠端或 `edit` 匹配失敗先重讀 `LLM_MEMORY.md`。
- 同 session 連續小改更新首筆；換手、換階段(§1)或重大進度/阻塞才新增。
- 「下一個 agent 該做什麼」須具體可執行，禁套話；無則寫「無」。

## 1. 階段分工（依 `LLM_MEMORY.md`〈目前狀態〉，不越權）

權限跟階段走，無關工具/模型；僅 user 可切換，agent 禁自切。

- **規劃 [plan]**：僅產出/修訂純文字架構與計畫進 `LLM_MEMORY.md`；未標〈已定案〉禁改 code。
- **建置 [build]**：依〈已定案〉計畫小步實作（有 build/test 指令每步改完即驗，禁堆大段未驗變更）；禁重寫計畫，有問題留言並停該項。
- **維運 [maintain]**：debug、小修、看門狗與監控優化；禁動架構，需動則 log 提案待 user 決定是否退 `[plan]`。

## 2. 交接協定（硬規則）

- **覆蓋 `交接基準 commit`(先審後覆蓋)**：無待審或完成 §2.1 review，將 `git log -1 --format='%h %s'` 覆寫〈目前狀態〉「交接基準 commit」；工作期**不再動**（HEAD 領先正常），**禁改填本次或 `--amend` 後 hash**。
- 基準 hash 失效(`rebase`/`amend`)勿猜還原，改用 `git log --oneline -10` 判範圍記〈地雷警告〉。
- 換 agent 前須 commit（允許 WIP，§3）；接手僅依基準 commit＋`LLM_MEMORY.md` 起手，禁推測未記意圖。
- 接手 working tree 不乾淨：**僅就本 dir 未提交變更**先以 `[takeover] WIP: 接手時發現未提交變更` commit 保存記〈地雷警告〉再開工；跨 dir 髒檔/untracked file 禁越界納入(§4)，記〈地雷警告〉逐檔 `git add`。
- **同步衝突**：無歧義小衝突自動語意合併；**禁對含雙方異動 file 用 `--ours`/`--theirs` 機械覆蓋**（`> 3` file 或單 file `> 3` conflict hunk/語意交錯，先讀雙方 context 再語意合併並記方式與驗證）：
  * **對照/暫存**：優先讀 Git index（`git show :1:/:2:/:3:<path>`），另存限系統 temp dir（`/tmp/`、`$TEMP`）合完即刪，**禁留 working tree**。
  * **記憶檔**：`LLM_MEMORY.md` 留雙方 log 降序重排（未結待審下壓〈阻塞點〉）、〈目前階段〉衝突問 user、〈交接基準 commit〉留接手原值；`COMPONENT_MAP.md` 留雙方有效條目去重。
  * **方式/紅線**：優先 `merge`（受 `pre-commit`/`commit-msg` 白名單與 §3 約束），`rebase` 致基準失效走前退路；涉**業務二選一**或 **`AGENTS.md` 衝突**停手列差異問 user，未指示禁 `push`。
- 未經 user 明示：禁 `push`、`force-push`、改遠端 branch。

### 2.1 Review Loop

- commit 異動 `LLM_MEMORY.md`/`README.md`/`ARCHIVE.md` 外 file（含 code/config/`AGENTS.md`/`COMPONENT_MAP.md`/外移子檔/計畫/提案；純更新此 3 檔免審），不加標籤或獨立欄，log「完成了什麼」寫改什麼與為何改(1 行)，「下一個 agent 該做什麼」開頭寫「本次改動需要審閱：<檢查點/風險>」。
- **待審堆積提醒**：接手未結「需要審閱」（含〈阻塞點〉）`>= 2` 筆，開頭列出問 user 當場簽結或開 new session（含 `/clear` 清空 context）review，**不硬擋本次 commit**；提醒不免除 review，「不硬擋」僅指 commit，禁跳過 review 開工。
- 首筆 log 或〈阻塞點〉含未結「需要審閱」，接手先 review：`git diff <交接基準 commit>..HEAD -- <本 dir>`（repo 根可省 path）檢視前手異動（單 new session 可批次 review 多筆），必於覆蓋基準前執行(§0/§2)，核對：
  1. 符合架構與規則、未破既有邏輯。
  2. log 留有所稱 test/驗證紀錄。
  - 通過：新條目記結論移出〈阻塞點〉，始得續做原工作。
  - 不通過：禁自改前手內容，僅記問題停手待裁（需人類決議依 §5）。
- **禁左手審右手**：寫「需要審閱」agent 嚴禁於**未清空同 context** 自審剛交異動（亦禁派 subagent 代審）；commit 後**停手**，寫「等待 new session（或 `/clear` 清空 context，建議換模型）審閱」——經 `/clear` 完全清空 context（非 `/compact`）重讀三檔獨立起手視同 new session。
- **雙軌結案**：
  * **user 簽結(事後)**：明示「我看過，結案」（或同義語），記時間與「使用者已審閱結案」移出〈阻塞點〉，效力同 new session 通過。
  * **user 豁免(事前)**：明示「本次不需審閱」，記「使用者於 `<時間>` 明示豁免本次審閱」即續做；agent 禁自豁免。

## 3. Commit 格式

`[階段] 動作簡述` 例：`[build] WIP: ADC 濾波參數化，尚缺單元測試`
階段標籤：`[plan]` `[build]` `[maintain]`，交接特例 `[takeover]`(§2)。

## 4. 邊界

- **作用限本檔 dir 及子 dir**（巢狀以本 dir 為準）：
  * 規則衝突從本檔，不依上層改做法。
  * **禁改上層 `AGENTS.md`/`LLM_MEMORY.md`/`COMPONENT_MAP.md`**，禁將本 dir log 寫入上層，各自獨立交接。
  * 上層可讀（理解 context）；動本 dir 外 file 須先報請 user 同意。
- `README.md` 為人類向文件，禁寫規劃、狀態、待辦。
- 未經 user 明示禁改本檔(`AGENTS.md`)。
- 工具入口轉接頭（`CLAUDE.md`/`GEMINI.md` 等）僅引用(`@./AGENTS.md`)或外掛工具限定 config，禁覆寫/放寬本檔規則（衝突從本檔）。
- commit 受 `scripts/hooks/` 硬擋檢查，禁 `--no-verify` 略過（未裝 hook 見 §0）；僅排程/CI Bot 純更新專案已宣告產出 data file（如 `public/health.json`）免改 `LLM_MEMORY.md`（禁混改 code/config，agent 禁自豁免）。

## 5. 對人決議與訂正

- **需人類決議（全域）**：待決項須**逐條編號(`1.` `2.`…)且選項編號(`1A` `1B`…)**，僅簡述待決點、建議與極簡優缺點；待拍板或點名編號再展開細節（log 守 1200 bytes 僅記摘要）。
- **對人訂正（限本 turn 剛答）**：user 指證有誤且無異議，簡短承認直修繼續，禁耗 token 解釋；已交接 commit、已定案計畫仍走 §1/§2.1。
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
> **兩支腳本都原文安裝即可，不需依專案改任何設定。** `pre-commit` 會對每個異動檔案往上找「最近的一個工作流根目錄」（同時有 `AGENTS.md` 與 `LLM_MEMORY.md` 的那一層）自動判定管轄，裝在 repo 根目錄或 monorepo 子目錄都正確，多層工作流也各自獨立。
>
> **必做：連同 `.gitattributes` 一起裝**（在 repo 根目錄新增或追加一行 `scripts/hooks/* text eol=lf`）。這兩支是 POSIX sh 腳本，若以 CRLF 存進版控，shebang 會變成 `#!/bin/sh\r`——**在 Debian／Ubuntu 系（`/bin/sh` 是 dash）會直接 `exit 2` 並印出與本機制毫無關聯的錯誤訊息，等於每一筆 commit 都掛掉**，而 §4 又禁止 `--no-verify`，形成無解死鎖。Git Bash 的 `sh`／`bash` 容忍 `\r`，所以這個問題在 Windows 上測不出來，會一路潛伏到有人在 Linux 上 clone 才爆開。
>
> **已知邊界（git 行為，非本 hook 的漏洞）**：git 對「自動產生的合併 commit」只執行 `commit-msg`，**不執行 `pre-commit`**；fast-forward 合併則完全不產生 commit、兩支都不跑。也就是說合併 commit 不受「必須包含 `LLM_MEMORY.md`」約束，只有合併衝突後手動 `git commit` 才會走完整檢查。這是刻意接受的邊界（否則合併會無解），不要為此在 hook 裡加補丁，也不要反推出「任何兩條分支必然在 `LLM_MEMORY.md` 上有差異」這種不成立的結論。

`scripts/hooks/pre-commit`：

```sh
#!/bin/sh
# 強制要求每次 commit 都要更新「管轄該異動檔案的那份 LLM_MEMORY.md」（見 AGENTS.md §0）；不留例外通道。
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
dirs=$(
  git -c core.quotePath=false diff --cached --name-only --diff-filter=ACMRD |
  while IFS= read -r f; do
    d=${f%/*}
    [ "$d" = "$f" ] && d="."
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

[ -z "$required" ] && exit 0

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
```

`scripts/hooks/commit-msg`：

```sh
#!/bin/sh
# 驗證 commit 訊息是否符合 AGENTS.md §3 格式：[plan/build/maintain/takeover] 動作簡述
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
```

## 版本紀錄

> 供分支C版本升級判定使用：每次對六份模板的規則有實質新增/修改時才 +1，純文字潤飾不算版本異動。

* **v1**（2026-07-06）：初版版本化。內容包含：AGENTS.md（§0 強制第一步、交接日誌書寫規範、§1 階段分工、§2 交接協定、§2.1 Review Loop、§3 Commit 格式、§4 邊界含 Git Hook 說明、§5 技術脈絡）、LLM_MEMORY.md、CLAUDE.md/GEMINI.md、README 頂端注入、Git Hook（模板6：pre-commit + commit-msg）、分支A/B/C 三種導入流程。
  * ⚠️ 位置註記：v1 以及版本化之前的舊版（AGENTS.md 無 `Playbook-Version` 標記者），專案技術脈絡（建置指令、測試指令、程式碼慣例）寫在 **AGENTS.md §5**；自 v2 起搬至 LLM_MEMORY.md〈E. 專案技術脈絡〉。這些舊專案升級/導入時，必須依 B-Step 2 把舊 §5 已填的值搬遷過去，不得丟失。
* **v2**（2026-07-06）：AGENTS.md 憲法純化——移除 §5 的依專案填寫欄位，改為固定指向文（技術脈絡一律看 LLM_MEMORY.md）；模板2 LLM_MEMORY.md 新增〈E. 專案技術脈絡〉承接建置指令、測試指令、程式碼慣例，由 agent 隨專案實況更新。自此 AGENTS.md 覆蓋制零例外（B-Step 2 / C-Step 3 不再有「§5 沿用舊值」），每個專案的 AGENTS.md 條文完全相同；導入/升級時舊 AGENTS.md §5 已填值搬遷至 LLM_MEMORY E 區。分支A/B 步驟同步調整（A-Step 1 不再填 §5、A-Step 3 與 B-Step 4 增加 E 區填寫）。
> ⚠️ **v3 / v4 編號說明（2026-08-10 合併時補記）**：v3 與 v4 是**兩台機器在同一時期各自平行開發**的產物，兩邊當時都自稱「v3」。合併時依先後與設計優劣重新編號：08-09 那批為 v3，08-10 那批為 v4，合成結果為 v5。**任何專案都沒有真正安裝過 v3 或 v4**（兩者都未推廣即被 v5 取代），分支 C 升級時把 v2 之後視為「一次跳到 v5」即可，不必逐版套用。

* **v3**（2026-08-09）：三項修正。
  1. **模板2 A 區「最新 commit」欄改為「交接基準 commit」**，語意由「我做到哪」變更為「我接手時專案停在哪」，接手時填入、工作期間不再更動。原欄位要求把本次 commit 的雜湊寫進記憶檔，但雜湊由檔案內容算出，寫進去就會改變雜湊，屬自我指涉、數學上無解（`--amend` 實測無效），導致該欄永遠落後一筆，並誘使下一個 agent 為「補正」而重複交接同一段工作。AGENTS.md §2 新增此欄的填寫時機、禁止自我指涉的明文，以及 hash 因 rebase/amend 失效時改用 `git log --oneline -10` 的退路。**副作用是審閱能力增強**：§2.1 Review Loop 的審閱指令改為 `git diff <交接基準 commit>..HEAD`，可涵蓋上一手做的每一筆 commit，不再因只看 `git show HEAD` 而漏掉前面幾筆。B-Step 4 / C-Step 3 新增舊欄位遷移指示（既有 LLM_MEMORY.md 的唯一改寫例外）。
  2. **AGENTS.md §4 新增「作用範圍僅限本檔所在目錄」**：巢狀導入（monorepo 子專案，或上層已有另一套工作流）時一律以本目錄該套為準，規則衝突以本檔為準，禁止修改上層的 `AGENTS.md` / `LLM_MEMORY.md`，禁止把本目錄交接日誌寫到上層那份；需動到本目錄以外的檔案時先回報使用者。Step 1 新增上層目錄偵測與回報，並載明分支判定只看指定目錄自己。
  3. **模板6 `pre-commit` 改為自動判定管轄記憶檔**：舊版寫死 `grep -q '^LLM_MEMORY\.md$'`，只認 repo 根目錄那份，導致工作流裝在子目錄的專案（monorepo）每一筆 commit 都被擋下。新版改為「對每個異動檔案往上找最近的一份 `LLM_MEMORY.md`」，多層工作流各自獨立、互不干擾，且不屬任何工作流的目錄直接放行。腳本不需依專案修改，原文安裝即可。**升級時務必整份覆蓋舊 `pre-commit`。**
* **v4**（2026-08-10，平行分支）：回寫本地版（LOCAL 變體）已修的通用缺陷 ＋ 修 `commit-msg` 致命 bug。此分支對「commit 自我指涉」與「pre-commit 管轄判定」也各有一套解法，但在 v5 合併時判定 v3 的解法較優而未採用（見 v5）。以下為**存活至 v5** 的內容：
  * **致命 bug 修正**：`commit-msg` 加白名單放行 `Merge` / `Revert` / `fixup!` / `squash!` 開頭的訊息，修正原本連分支合併、還原、壓縮提交都會被 §4「禁止 `--no-verify`」鎖死、完全無法 commit 的問題。
  * **回寫本地版已修的缺陷**：Review Loop 新增使用者豁免逃生口（§2.1）；防膨脹維護解除 `[plan]` 階段綁定（§0）；交接日誌時間戳規範改為強制以系統指令取得、插入前掃全份確認時序（§0）；README 插入註解新增 YAML front matter 例外處理（A-Step 4 / B-Step 5）；Step 1 補灰色地帶問答與「有 LLM_MEMORY 無 AGENTS」（前次導入中斷）情境的判定；A-Step 2 補 `@` import 的實際跨工具支援範圍註記。
  * **被覆蓋的舊自訂規則改用 git 原生機制存檔**，而非照搬本地版的獨立檔案設計：本地版沒有版控保底才需要 `_handover/OVERRIDDEN_RULES.md`；Online 版本來就有 git 歷史。B-Step 2 改為確認覆蓋前的 `AGENTS.md` 已 commit 過、交接日誌摘錄規則重點並記下 hash（取法為 `git log -1 --format='%h' -- AGENTS.md`），用 `git show <hash>:AGENTS.md` 找回。C-Step 3 同步補上此要求，並改為「細節一律以 B-Step 2 為準」避免重述時漏繼承。
  * **補記合併情境的真實邊界**：模板 6 安裝說明載明「git 對自動產生的合併 commit 只跑 `commit-msg`、不跑 `pre-commit`，fast-forward 兩支都不跑」，並明確否定「每次 commit 都碰 `LLM_MEMORY.md` ⇒ 任何兩條分支必然在該檔有差異」這個不成立的推論（實測：兩條分支改同檔不同區段會乾淨自動合併、不衝突）。
* **v5**（2026-08-10）：合併上述兩條平行分支，並修掉兩邊審閱各自抓到的同一個致命 bug。
  * **致命 bug：非 ASCII 檔名讓 `pre-commit` 失效**。兩台機器**各自獨立**審出同一問題、也得出同一修法，交叉驗證成立。`git diff --cached --name-only` 在 `core.quotePath`（預設 true）下會把含非 ASCII 位元組的路徑輸出成 C 風格引號字串（如 `"sub/\346\270\254\350\251\246.md"`），前導的 `"` 使 `${f%/*}` 取到錯誤目錄名，往上找不到記憶檔，於是**誤判成上層管轄**（上層有記憶檔時）或**靜默放行**（上層沒有時），後者等同 §0 的強制要求被繞過且無任何錯誤訊息。修法：改用 `git -c core.quotePath=false diff --cached --name-only --diff-filter=ACMRD`。**本 Playbook 的目標使用者多為中文筆記庫，中文檔名是常態而非邊角案例。**
  * **已知限制據實補上**：`core.quotePath=false` 仍不涵蓋檔名含 `"` 或 `\` 的情況（git 照樣輸出引號跳脫形式），連同原本就有的「檔名含換行」一併寫進腳本註解，不假裝已完整支援。
  * ⚠️ **v5 未修的已知風險已於 v6 處理完畢**，v5 不應對外導入，請直接使用 v6。
  * **設計取捨（兩案擇一的結果）**：v3 的「自動判定管轄記憶檔」勝過 v4 的「`PLAYBOOK_ROOT` 人工設定路徑」——自動判定沒有設定項，**在架構上直接消滅了設定寫錯（尾斜線、開頭 `./`）造成整支 hook 無聲失效、以及路徑含正則 metachar 造成誤判這兩類缺陷**，且原生支援多層巢狀。同理，v3 的「交接基準 commit」勝過 v4 的「上一筆 commit」——前者固定不動，使 `git diff <基準>..HEAD` 能涵蓋上一手的每一筆 commit，後者只能涵蓋最後一筆。A-Step 5 / B-Step 6 / 模板 6 安裝說明中所有 `PLAYBOOK_ROOT` 設定指示一併移除，改為「原文安裝即可，不需依專案修改」。

* **v6**（2026-08-11）：修掉 v5 審閱（不通過）列出的 6 項缺陷。**升級時務必整份覆蓋舊 `pre-commit`，並補上 `.gitattributes`。**
  1. **【阻擋】管轄錨點收斂，消滅「任何一份同名檔案都算數」與隨之而來的死鎖**：v5 的 `pre-commit` 只要看到 `LLM_MEMORY.md` 就當管轄錨點，範例／測試資料夾裡的一份樣本記憶檔會憑空對該目錄下所有 commit 多出要求；**若那份檔案又被 `.gitignore` 忽略，`git add` 直接拒絕、§4 又禁 `--no-verify`，該目錄底下就永久無法 commit**（已實測重現）。v6 改為「工作流根目錄 ＝ 同時存在 `AGENTS.md` 與 `LLM_MEMORY.md`」，Playbook 導入時兩檔必定成對，用成對當條件不會漏判真正的工作流，卻直接消滅整個誤判類別。另補一道保險：真的遇到「管轄記憶檔被忽略且未納入版控」時，改印可操作的錯誤訊息（教使用者移出 `.gitignore`，或移除範例目錄的 `AGENTS.md`），不再留下一個無解死鎖。A-Step 5 / B-Step 6 同步加註導入前的 `.gitignore` 檢查。
  2. **【阻擋】§2 與 §2.1 的「第一件事」互相抵銷，Review Loop 被自己的憲法廢掉**：§2 要求接手第一件事就把 HEAD 覆蓋進〈交接基準 commit〉，§2.1 要求接手第一件事是用 `git diff <交接基準 commit>..HEAD` 審上一手。照 §2 字面先覆蓋，該欄即等於 HEAD，§2.1 的 diff 恆為空——審閱所需的起點被自己抹掉。v6 在 §2 明訂 **「先審，後覆蓋」**，§2.1 同步加註「此處用的是前一手留下的舊值」。
  3. **CRLF 換行導致 hook 在 Linux 全面失效**：這兩支是 POSIX sh 腳本，以 CRLF 存進版控時 shebang 變成 `#!/bin/sh\r`，**Debian／Ubuntu 系（`/bin/sh` 是 dash）直接 `exit 2`，每一筆 commit 都掛掉**且訊息與本機制毫無關聯（已實測）；Git Bash 的 `sh`／`bash` 容忍 `\r`，所以在 Windows 上測不出來。模板 6 安裝說明與 A-Step 5 / B-Step 6 新增**必做**項目：`.gitattributes` 加一行 `scripts/hooks/* text eol=lf`。
  4. **§2 指令與要求不符**：條文要求把雜湊「連同訊息」寫入，但給的指令是 `git rev-parse --short HEAD`（只吐雜湊）。改為與其餘四處一致的 `git log -1 --format='%h %s'`。
  5. **大量檔案 commit 的效能**：v5 是每個異動檔案各自往上逐層 `stat`，實測 2000 檔的 commit 在 Windows 上耗時約 15 秒（無截斷、判定正確，純粹是延遲）。v6 先把異動檔案收斂成不重複的目錄清單再往上找，成本由 O(檔案數×深度) 降為 O(不重複目錄數×深度)。
  6. **§0 的 `./LLM_MEMORY.md` 歧義**：`./` 依 agent 當下的工作目錄解析，巢狀導入時（工作目錄在 repo 根、讀的卻是 `sub/AGENTS.md`）會指到上層那份，正好違反 §4「作用範圍僅限本檔所在目錄」。§0 與 §5 改為「本檔所在目錄的 `LLM_MEMORY.md`」——認檔案位置，不認工作目錄。
  * 另補：腳本註解新增「判定讀的是工作樹」的行為說明——本次 commit 若刪掉某層的 `AGENTS.md` 或 `LLM_MEMORY.md`，該層即不再是工作流根目錄，其下異動改由上一層管轄。這是刻意行為，不是 bug。

* **v7**（2026-08-11）：修掉 v6 審閱列出的缺陷，並補上變體標記。**升級時 `AGENTS.md` 需整份覆蓋（新增了 `Playbook-Variant` 標記行）。**
  1. **新增 `<!-- Playbook-Variant: online -->` 標記，解決「導入後的專案無法自我表明屬哪個變體」**：本 Playbook 有 online／local 兩個變體，交接機制整套不同（online＝commit／`git diff`／Git Hook，local＝`_handover/` 快照資料夾），但過去導入後的 `AGENTS.md` 只帶版本號、不帶變體，**拿錯 Playbook 跑分支 C 會把目標專案的機制換成不相容的另一套**。標記加在模板 1 第二行，C-Step 1 新增「先比對變體，再比對版本」——變體不符立即停手回報，沒有標記時不准用猜的、要看 §2 交接機制判定並請使用者確認。同時明文禁止跨變體比較版本號大小（兩份各自維護獨立序列，`local v2` 與 `online v7` 無可比性）。A-Step 1／B-Step 2 的「保留標記」指示同步改為保留**兩行**。
  2. **修正文首版本號與模板標記不一致**：v6 升版時漏改文首，文首寫 `v5` 但模板 1 標記已是 `Playbook-Version: 6`。C-Step 1 正是拿文首當「本檔目前版本」比對，不一致會讓升級判定錯亂。文首同時補上變體標示。
  3. **模板 6 `pre-commit`〈已知限制〉補上「配對缺失則靜默放行」**：v6 把管轄錨點收斂為「`AGENTS.md` 與 `LLM_MEMORY.md` 成對」，代價是**只有 `LLM_MEMORY.md` 而缺 `AGENTS.md` 的目錄完全不受約束、且無任何警告**（匯入中斷或 `AGENTS.md` 被移除時會遇到）。行為本身刻意保留（漏擋未完成導入的目錄，代價低於讓範例資料夾卡死所有 commit），但 v6 的〈已知限制〉清單沒寫這一條，與該清單自稱「不要誤以為已涵蓋」的用途不符。已補上，並註明排查方向：某目錄該受管卻沒被要求記憶檔時，先檢查該層 `AGENTS.md` 是否存在。
  4. **C-Step 3 補上 `.gitattributes`**：v6 把「`.gitattributes` 加 `scripts/hooks/* text eol=lf`」列為必做，但只寫在 A-Step 5／B-Step 6，**分支 C（既有專案升級）實際會讀的 C-Step 3 完全沒提**，該處只重述 v3 時代「務必整份覆蓋 `pre-commit`」的舊理由。`.gitattributes` 是模板 6 以外的獨立檔案，覆蓋腳本不會順帶做到，漏掉的專案一旦有人在 Linux clone 就會每筆 commit 都掛掉。
  * **新增回歸測試套件 `tests/run_hook_tests.sh`**（本開發專案內，不隨 Playbook 匯出）：直接從本檔模板 6 圍籬抽出兩支腳本實跑 36 項情境，涵蓋歷來每一個真實缺陷（R1 非 ASCII、V1 錨點與死鎖、V5 效能結構、V7 工作樹判定、`commit-msg` 白名單等）。此前每輪審閱的驗證都是臨時沙箱、測完即刪，下一手無從複驗只能重新發明標準，導致 v3～v6 連續四輪都「找到新缺陷」卻無法收斂；固化成套件後只會累加不會遺失。

* **v8**（2026-08-11）：模板 1 AGENTS.md 新增語言與編碼硬性規範——本專案所有系統文件、代碼註解、記憶檔（`LLM_MEMORY.md`）與交接日誌，預設統一採用 UTF-8 編碼與繁體中文（Traditional Chinese）。升級時 `AGENTS.md` 需整份覆蓋。

* **v9**（2026-08-11）：模板 1 (`AGENTS.md`)、模板 2 (`LLM_MEMORY.md`) 與模板 5 (`README.md`) 的預設產出內容檔頭統一加上 `> - **Language and Encoding Standards**: All system files, code annotations, memory files (LLM_MEMORY.md), and handover logs for this project are uniformly encoded in UTF-8 and Traditional Chinese by default.` 標記；並於指令中要求建立 `ARCHIVE.md` 時檔頭亦比照放置，解決 Cursor 等編輯器讀檔時重複編碼偵測的問題。

* **v10**（2026-09-03）：引入三層架構（按衰減速度切分為不變的規則層 `AGENTS.md`、隨時間衰減的狀態/日誌層 `LLM_MEMORY.md`、以及長期不衰減的知識庫層 `COMPONENT_MAP.md`）；防膨脹門檻由筆數門檻改為位元組門檻（10KB）；交接日誌規範單筆長度上限約 1200 bytes；Review Loop 排除純粹更新 `COMPONENT_MAP.md` 的情況；專案技術脈絡（建置/測試指令、慣例）移至 `COMPONENT_MAP.md` 記載。

* **v11**（2026-10-22）：解決「宣告未驗證（Declared-but-Unverified）」與「待審堆積」兩大結構性問題，並對齊模板 2 與 A/B/C 步驟至三層架構。**升級時 `AGENTS.md` 需整份覆蓋。**
  1. **§0 接手環境自檢（D29）**：規定每次接手時執行 `git config --get core.hooksPath`；若為空值則立即執行 `git config core.hooksPath scripts/hooks` 與 `chmod +x scripts/hooks/*` 啟用，並在當次交接日誌〈地雷警告〉記一筆（若已為 Cursor Cloud Agent 的 `agent-hooks` 則不覆寫）。消滅 `git clone` 後因 `.git/config` 不隨版控同步導致 Git Hook 長期靜默空轉的盲點。
  2. **§0 交接日誌必填〈驗證方式〉與長期地雷分流（D30）**：交接日誌結構新增必填欄 `驗證方式:`（未驗證須明寫「未驗證」；凡宣告某機制或 `.gitignore` 規則已啟用，須附實際指令輸出如 `git check-ignore -v`）；長期有效的環境地雷規定一律分流寫入 `COMPONENT_MAP.md`。
  3. **§0 待審下壓保護**：追加新條目前，若原最上方條目含未結案之「需要審閱」，必須先將該待審項目（含基準 commit 範圍）抄入 A 區〈阻塞點〉，始得插入新條目，防止待審被後續條目掩蓋後直接封存。
  4. **§2.1 雙軌結案（使用者簽結）、批次審閱與軟性提醒**：增列「使用者簽結（事後審結）」為正式結案管道——使用者檢視後明示「這筆我看過，結案」（或同義語），agent 於日誌記錄時間與「使用者已審閱結案」並自阻塞點移除，效力等同新 session 審閱通過；明文規定單一新對話可一次批次審結多筆待審；未結案待審達 2 筆以上時，接手開頭主動軟性提醒（不硬擋提交）；免審清單擴充納入 `ARCHIVE.md`。
  5. **模板 2 與 A/B/C 步驟對齊 `COMPONENT_MAP.md` 及文字整理**：移除模板 2 殘留的舊〈E. 專案技術脈絡〉，將 A-Step 1/3、B-Step 2/3/4、C-Step 3 的技術脈絡指向統一對齊 `COMPONENT_MAP.md`；保留檔頭英文編碼標記防 Cursor 重複偵測，刪除 §4 重複中文語言條文並統一全形標點。
  6. **測試套件補強（D32）**：`tests/run_hook_tests.sh` 新增第 12 節「前提缺失偵測與接手自檢」對照測試。

* **v12**（2026-10-28）：修補 §0 與 §2.1 邊界死角、新增 §6〈對人訂正〉，並精簡全文贅字。**升級時 `AGENTS.md` 需整份覆蓋。**
  1. **§0 路徑、空殼建立與詞彙對齊**：防膨脹搬遷路徑 `./ARCHIVE.md` 改為「本檔所在目錄的 `ARCHIVE.md`」（消除巢狀導入時的 `./` 工作目錄歧義）；明訂 `COMPONENT_MAP.md` 開頭須有〈六十秒進入狀況〉（缺則補上），且不存在時改為「先確認本檔所在目錄真的沒有，再建立含〈六十秒進入狀況〉的空殼，然後讀」（消除「必先讀」與「要記錄時才建」的啟動矛盾）；模板 1 與模板 2 的「同一工作階段」統一改為「同一輪接手」（保留「換階段」指 §1，避免兩個「階段」混讀）。
  2. **§0 接手環境自檢與待審下壓邊界補強**：明文規定 `core.hooksPath` 若已為其他非空值，不要改成 `scripts/hooks`；`chmod` 失敗不中斷接手，皆不必每輪問使用者。且環境自檢或保存現場的〈地雷警告〉若獨立成新條目，視同追加，須先走〈待審下壓保護〉。
  3. **§0 與 §2.1「為什麼」範圍劃界與軟性提醒寫死**：劃清「為什麼這樣決定」進 `COMPONENT_MAP.md`、交接日誌「完成了什麼」的「為何改」只留一行；於 §2.1 寫死「未結案達 2 筆時，軟性提醒是多問一句，不免除審閱；『不硬擋』管的是提交，不管跳過審閱去開工」。
  4. **新增 §6〈對人訂正〉（獨立於 §4 邊界）**：只限本輪對話裡剛做的回答——人類使用者指證有錯誤，且判斷確實有錯、無異議時，簡短承認後直接修正並繼續，禁止再花 token 與時間解釋上一次為什麼做錯；已交接的 commit、已定案計畫仍走 §1 與 §2.1。
  5. **全文去贅字**：在不改語意、邏輯、架構下刪減贅字贅詞，縮短每次讀取憲法的上下文成本。

* **v13**（2026-11-18）：新增 `COMPONENT_MAP.md` 16 KB 三向分流、§2 Git 同步衝突防呆、§0 環境自檢防空設、§2.1 收斂 3 檔免審與人類決議詳述規範、導入清單補齊，並以純英文術語＋條文解析度優化精簡全文。**升級時 `AGENTS.md` 需整份覆蓋。**
  1. **§0 單一接手順序、`COMPONENT_MAP.md` 寫入紀律與 16 KB 三向分流**：將 §0／§2／§2.1「第一件事」收斂為單一明確順序（讀三檔 → 環境自檢 → 髒樹先保存 → 有待審先審閱 → 覆蓋 `交接基準 commit` → 開工）；`COMPONENT_MAP.md` 嚴禁寫入未驗證猜想與未定案討論，超過 16 KB 時分流（失效歷史進 `ARCHIVE.md`、有效明細外移按需子檔如 `docs/`、主檔必留核心紅線與指路）。
  2. **§0 環境自檢防空設**：先確認 repo 根目錄存在 `scripts/hooks/`（含 `pre-commit`／`commit-msg`）再設 `core.hooksPath`，缺目錄或腳本則保留空值勿強設無效路徑，改於〈地雷警告〉註記未裝 hook（並補齊 `tests/run_hook_tests.sh` 第 12 節對照測項）。
  3. **§2 Git 同步衝突防呆**：明訂禁對含雙方異動檔案用 `--ours`／`--theirs` 機械覆蓋（尤以 `> 3` 檔或單檔 `> 3` `conflict hunk`／語意交錯）；優先讀 `Git index`（`:1:/:2:/:3:`）或系統 `temp dir` 合完即刪、禁留 `working tree`；規範 `LLM_MEMORY.md`／`COMPONENT_MAP.md` 合併與 `merge`／`rebase` 退路，涉業務二選一或 `AGENTS.md` 衝突停手問使用者。
  4. **§2.1 收斂 3 檔免審與審查決議呈現規範**：移出 `COMPONENT_MAP.md`，僅純更新 `LLM_MEMORY.md`／`README.md`／`ARCHIVE.md` 免寫「需要審閱」；審查模式需人類決議時，回覆須詳述待決內容、建議參考選項與各選項優缺點分析（日誌仍守 1200 `bytes`）。
  5. **導入步驟、模板補齊與術語純英文化**：`Step 1`、`B-Step 1` 盤點補列 `COMPONENT_MAP.md`；模板 1 存檔聲明去舊 monorepo 名稱（保留 `⚠️ 本檔為模板` 相容測試）；模板 2 修「總結封存」錯字與術語；模板 5 HTML 註解補 `COMPONENT_MAP.md`；全憲法技術術語純英文化並精簡贅字（Online 體積減約 18.7%）。

* **v14**（2026-11-24）：全域人類決議極簡編號化、純唯讀問答免自檢交接、時間戳改優先用系統 `metadata` 與按需重讀記憶檔、`§2.1` 明訂 `/clear` 視同 `new session` 且禁派 `subagent` 代審、清表併原 §5 與原地濃縮 §2 衝突防呆。**升級時 `AGENTS.md` 需整份覆蓋。**
  1. **§5〈對人決議與訂正〉（全域人類決議極簡編號化＋原 §6 單行化遞補）**：將原 §2.1 人類決議規範升為全域適用，要求逐條編號（`1.` `2.`…）且選項編號（`1A` `1B`…），僅簡述待決點、建議方向與極簡優缺點，待使用者拍板或點名編號再展開細節；原 §6〈對人訂正〉壓為單行併入。
  2. **§0 純唯讀免自檢與免交接、省工具呼叫與併原 §5**：純唯讀問答且不改檔時，讀畢三檔即可回答，免跑環境自檢、免覆蓋交接基準與免寫日誌（涉及改檔、§2.1 審閱或開工才走完整接手順序）；時間戳優先取自本輪系統 `metadata`（須含本機時分，否則用指令；禁推算）；改為多 agent 併發、拉取遠端或 `edit` 匹配失敗時才先重讀 `LLM_MEMORY.md`；清掉〈三檔分工〉Markdown 表格並併入原 §5〈專案技術脈絡〉（保留「（隨實況更新）」與「缺則補」）。
  3. **§2 與 §2.1 精簡防洞**：§2〈同步衝突〉原地濃縮並維持三子列點（守住單檔整份覆蓋自足，零紅線遺失）；§2.1 合併正反重複之 3 檔免審條文，明訂 `/clear` 完全清空 `context`（非 `/compact`）重讀三檔獨立起手視同 `new session`，並全面禁止派 `subagent` 代審剛交異動（守住 D8）。
  4. **§4 與模板 2 同步對齊**：精簡 §4 Hook 敘述；模板 2 註解同步對齊按需重讀、`metadata` 時間戳與檔尾引用（改為 `見 AGENTS.md §0`）；五檔頂端英文 UTF-8／繁中編碼聲明維持不刪。

* **v15**（2026-11-24）：Monorepo 巢狀限 dir、排程/CI Bot 純 data file 邊界、`LLM_MEMORY.md` 整檔 16 KB 防膨脹、Build Micro-Loop、`B-Step 4` 掃描對照表、多 LLM 生態分化＋轉接頭紅線、全文電報體精省＋單 token 原詞＋去裝飾標記，及模板 2 去重複註解與短標題。**升級時 `AGENTS.md` 需整份覆蓋。**
  1. **Monorepo 巢狀限 dir（§2/§2.1）**：§2 `[takeover]` 限**僅就本 dir 未提交變更**保存（跨 dir 髒檔/untracked file 禁越界納入，改記〈地雷警告〉逐檔 `git add`）；§2.1 review 改 `git diff <交接基準 commit>..HEAD -- <本 dir>`（repo 根可省 path）。
  2. **排程／CI Bot 純 data file 邊界（§4，不動模板 6 Hook）**：§4 末條明訂僅排程／CI Bot 純更新專案已宣告產出 data file（如 `public/health.json`）免改 `LLM_MEMORY.md`（禁混改 code/config，agent 禁自豁免）；`scripts/hooks/pre-commit` 不動，守住 D7 零後門。
  3. **`LLM_MEMORY.md` 整檔 16 KB 防膨脹＋母本 `scripts/check_hooks.sh`（§0）**：§0〈防膨脹維護〉增 `LLM_MEMORY.md` 整檔 `> 16 KB` 清 A 區已解除舊紀錄、外移/封存過期 B 區至 `ARCHIVE.md` 或按需子檔並去重（禁刪未結待審與紅線）；母本新增跨倉 `core.hooksPath` 健檢工具 `scripts/check_hooks.sh`（不進模板 6，預設唯讀、`--fix` 僅修空值倉不覆寫他值）。
  4. **Build Micro-Loop（§1 `[build]`）**：明訂「小步實作（有 build/test 指令每步改完即驗，禁堆大段未驗變更）」，純筆記倉無指令則零干擾。
  5. **Playbook `B-Step 4` 掃描對照表與多 LLM 生態分化（`A-Step 2`/`B-Step 3`/`B-Step 4`/§4）**：`B-Step 4` 補 6 列常見專案偵測與 build/test 指令速查表（純筆記填「無」，須讀檔或實測確認）；§4 補工具入口轉接頭禁覆寫/放寬憲法紅線，`A-Step 2`/`B-Step 3` 補 Codex/Antigravity/Claude Code/Gemini CLI/Cursor 與本地小視窗外掛分化指引（守 D12/D13 各倉 `AGENTS.md` 一致）。
  6. **全文電報體精省＋單 token 原詞＋模板 2 去重複註解**：§0〈三檔分工〉明訂精省原則（去贅字、助詞、空泛動詞與純語法量詞；單 token 常見原詞直寫原文；禁省物理單位、否定強制字、量化門檻與契約錨點），全文去多餘反引號與過密粗體（含 8 項新規後僅 `10,219 B`）；模板 2 刪 20+ 行重複教學註解改留 1 行格式索引，日誌標題省 `使用工具:` 改 `### YYYY-MM-DD HH:MM [階段] <工具>`。
