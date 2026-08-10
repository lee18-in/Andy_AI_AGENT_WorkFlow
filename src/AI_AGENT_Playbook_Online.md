> 幫忙依照下面playbook 安裝或更新到目前目錄下
> 做完後不要問我要不要繼續短期計畫 先幫我 自動 commit 和 push

# 導入指南：將多 agent 工作流套用到專案（通用版）

> Playbook 版本：**v4**（版本紀錄見文末〈版本紀錄〉小節）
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

列出專案根目錄下所有檔案（包含隱藏檔案與資料夾，例如 `.git`、`AGENTS.md`、`README.md`、`LLM_MEMORY.md` 等）的存在狀況與大小。若 `AGENTS.md` 存在，額外檢查檔案開頭是否有 `<!-- Playbook-Version: N -->` 標記。

請根據掃描結果進行判定，並將判定結果回報給使用者，說明您將走哪一個分支：

* **【分支 A：全新專案初始化】**：目錄完全為空，或者僅包含 Git 基礎初始化檔案（例如 `.git/`, `.gitignore`、不包含實質開發代碼的空 `README.md`）。
* **【分支 B：現有專案防禦導入】**：目錄下已包含實質開發程式碼、依賴說明檔（如 `package.json`, `requirements.txt`）、或已有的檔案結構，且 `AGENTS.md`(若存在)沒有 `Playbook-Version` 標記(代表不是本 Playbook 建立的，或是早於版本化之前建立的)。
* **【分支 C：既有 Playbook 專案版本升級】**：`AGENTS.md` 已存在且帶有 `Playbook-Version` 標記，代表這個專案先前就是用本 Playbook 建立的，現在要檢查是否有新版本可以套用。

判定不出來時（例如只有一份寫滿內容的 README、或只有 `docs/`），**直接問使用者**，不要自行猜測。另有一種情況需特別處理：`AGENTS.md` 不存在但 `LLM_MEMORY.md` 存在，代表前一次導入做到一半中斷，請回報使用者並依分支 B 續做，既有 `LLM_MEMORY.md` 一律保留。

---

### 【分支 A：全新專案初始化步驟】

#### A-Step 1. 建立 AGENTS.md（憲法層）

- 依附錄模板 1 建立 `AGENTS.md`：
  * 刪除開頭「⚠️ 本檔為模板」那一行（導入後即為正式生效版），但**保留** `<!-- Playbook-Version: N -->` 那一行，未來版本升級判定要靠它。
  * 除上述外原文逐字寫入，不填寫、不增刪任何內容——AGENTS.md 是憲法，每個專案的條文必須一模一樣；專案技術脈絡改填在 LLM_MEMORY.md E 區（見 A-Step 3）。

#### A-Step 2. 建立 CLAUDE.md 與 GEMINI.md（轉接頭）

- 建立這兩個檔案，內容僅一行：`@./AGENTS.md`
* 註：`@` import 語法目前確認在 Claude Code 有效；Codex 原生就會讀 `AGENTS.md`，這兩個轉接頭對它是多餘但無害。其他工具若不支援 `@` import，請改為把 `AGENTS.md` 全文複製進對應檔案，並在 LLM_MEMORY E 區記一筆。

#### A-Step 3. 建立 LLM_MEMORY.md（狀態層）

- 依附錄模板 2 建立 `LLM_MEMORY.md`，A 區進行基礎初始化：
  * 「目前階段」填入：`plan`
  * 「上一筆 commit」填入 `git log -1 --format='%h %s'` 的實際輸出。如果尚未有 commit，填入 `無 commit 紀錄`。
  * 「進行中任務」填入 `初始化專案與 AI Agent 工作流`。
  * 「最後更新」填入目前時間。
* E 區〈專案技術脈絡〉填入：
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
* 若本工作流不是裝在 `.git` 所在的 repo 根目錄（例如這個專案本身是某個 monorepo 底下的子目錄），把 `pre-commit` 裡的 `PLAYBOOK_ROOT` 改成該子目錄相對於 repo 根目錄的路徑（不加開頭 `./`、不加結尾 `/`）；裝在根目錄則保持預設空字串。

#### A-Step 6. 驗收回報

- 列出本次建立的檔案清單，提醒使用者以 `[plan] 初始化 AI agent 工作流` 為訊息自行 commit（依 AGENTS.md §2，未經指示不得 push；commit 會被 A-Step 5 安裝的 Git Hook 檢查訊息格式與 LLM_MEMORY.md 是否已包含在內）。

---

### 【分支 B：現有專案防禦導入步驟】

#### B-Step 1. 盤點

- 回報 `AGENTS.md`、`CLAUDE.md`、`GEMINI.md`、`LLM_MEMORY.md`、`README.md` 在此專案中的存在狀況與大小，並依核心原則 2 說明各檔將採取的處理方式（AGENTS.md 覆蓋 / LLM_MEMORY.md 追加 / 其餘合併或建立）。

#### B-Step 2. AGENTS.md（憲法層）

- 不存在 → 依附錄模板 1 建立：刪除開頭「⚠️ 本檔為模板」那一行（導入後即為正式生效版），但**保留** `<!-- Playbook-Version: N -->` 那一行，未來版本升級判定要靠它；除此之外原文逐字寫入，不填寫、不增刪任何內容（專案技術脈絡改填在 LLM_MEMORY.md E 區，見 B-Step 4）。
* 已存在 → **整份直接覆蓋，不做合併、不做改寫、無任何例外欄位**：以附錄模板 1 原文逐字寫入（保留第一行 `Playbook-Version` 標記、刪除「⚠️ 本檔為模板」那一行），規則條文必須與模板一模一樣，禁止「參考既有內容改寫」。
* 覆蓋前先做兩件搬遷（搬遷完成才覆蓋）：
  * 舊 `AGENTS.md` 若有 §5「專案技術脈絡」已填寫的值（v2 之前的版本寫在這裡），原值照搬到 `LLM_MEMORY.md`〈E. 專案技術脈絡〉（作法見 B-Step 4）。
  * 若含有模板以外的自訂規則：git 版的安全網是版本歷史本身——只要覆蓋前的 `AGENTS.md` 已經 commit 過（既有專案通常本來就是），舊內容永遠可以用 `git show <hash>:AGENTS.md` 找回，不需要另外複製一份存檔。仍要在 `LLM_MEMORY.md`〈交接日誌〉本次條目摘錄這些即將被移除的規則重點，並記下 hash 方便日後查找——**hash 取 `git log -1 --format='%h' -- AGENTS.md`（最後一次動到 `AGENTS.md` 的那筆），不是隨手抓 HEAD**，這樣日後 `git show <hash>:AGENTS.md` 一定拿得到被覆蓋前的版本。若覆蓋前的 `AGENTS.md` 剛建立、尚未 commit 過（此指令會沒有輸出），先提醒使用者 commit 一次再繼續，避免舊內容連 git 歷史都沒有。驗收回報時提醒使用者檢視。但不因此改為合併，覆蓋照做。

#### B-Step 3. CLAUDE.md 與 GEMINI.md（轉接頭）

- 不存在 → 建立，內容僅一行：`@./AGENTS.md`
* 已存在且有實質內容 → 先把內容搬進 `LLM_MEMORY.md`〈E. 專案技術脈絡〉（或使用者指定的段落），經使用者確認後再改成單行 import。

#### B-Step 4. LLM_MEMORY.md（狀態層）

- 不存在 → 依附錄模板 2 建立，A 區用真實資料初始化：
  * 「上一筆 commit」填 `git log -1 --format='%h %s'` 的實際輸出。
  * 「進行中任務」「阻塞點」「目前階段」向使用者提問後填入。
  * 若專案已有散落的 TODO / 規劃文件，詢問使用者是否要摘要進 B 區目標清單。
* 已存在 → **既有內容全部保留，禁止依模板重建或改寫**：
  * A 區「進行中任務」「阻塞點」「目前階段」等欄位維持原值——導入 Playbook 是一次性作業，不是專案的進行中任務，**不得把「進行中任務」改寫成「導入 Playbook」之類的描述而蓋掉原本記載的工作**。
  * 只在〈交接日誌〉最上方追加一筆條目記錄本次導入做了什麼（含 B-Step 2 覆蓋 `AGENTS.md` 時摘錄的舊自訂規則，若有）。
* 兩種情況都要填寫〈E. 專案技術脈絡〉（既有檔案若無此小節，在檔案末尾補上；補新小節屬「追加」，不算改寫既有內容）：
  * 優先填入 B-Step 2 自舊 `AGENTS.md` §5 搬遷來的原值（若有）。
  * 仍空缺的欄位，掃描專案實況（如 `package.json` / `Makefile` / `pyproject.toml` / CI 設定等）補填建置指令、測試指令、程式碼慣例。
  * 既有 E 區已填的值保留不動。

#### B-Step 5. README.md（人類向文件）

- 只在檔案最頂端插入下方模板 5 的 HTML 註解引導，其餘既有內容一律不動。若開頭是 YAML front matter，插在 front matter 之後（同 A-Step 4 例外）。
* 若發現 README 裡混有規劃過程、狀態、待辦事項，將其搬到 LLM_MEMORY.md 對應區塊，並回報搬了哪些。

#### B-Step 6. 安裝 Git Hook（強制約束層）

- 依附錄模板 6 建立 `scripts/hooks/pre-commit` 與 `scripts/hooks/commit-msg`，並執行 `git config core.hooksPath scripts/hooks` 啟用。
* 在類 Unix 環境下對兩支腳本執行 `chmod +x`；Windows 上使用 Git Bash 執行 git 指令時可直接生效，不需額外設定。
* 若專案已有自訂的 `core.hooksPath` 或既有 `.git/hooks/` 腳本，先回報衝突內容讓使用者裁決，不要自行覆蓋。
* 若本工作流不是裝在 `.git` 所在的 repo 根目錄，把 `pre-commit` 裡的 `PLAYBOOK_ROOT` 改成該子目錄相對於 repo 根目錄的路徑（不加開頭 `./`、不加結尾 `/`）；裝在根目錄則保持預設空字串。

#### B-Step 7. 驗收回報

- 列出本次建立與修改的檔案清單、各檔變更內容，提醒使用者以 `[plan] 導入 AI agent 工作流` 為訊息自行 commit（依 AGENTS.md §2，未經指示不得 push；commit 會被 B-Step 6 安裝的 Git Hook 檢查訊息格式與 LLM_MEMORY.md 是否已包含在內）。

---

### 【分支 C：既有 Playbook 專案版本升級步驟】

#### C-Step 1. 版本比對

- 讀出目標專案 `AGENTS.md` 裡的 `Playbook-Version: N`，對照本檔目前版本（見文首與文末〈版本紀錄〉）。
* 若版本相同 → 回報「已是最新版本，不需升級」，結束，不做任何修改。

#### C-Step 2. 列出待套用的異動

- 若版本落後，對照〈版本紀錄〉，列出「N+1 到目前版本」之間新增/修改的規則條目（例如「vN+1 新增 §2.1 Review Loop」），逐條說明會異動哪個檔案的哪個段落。
* 其中凡是牽涉 `AGENTS.md` 的異動，合併為單一項目「AGENTS.md 整份覆蓋至最新版模板」——`AGENTS.md` 採覆蓋制（見 B-Step 2），不逐條挑選，使用者要嘛接受整份更新、要嘛整份跳過。
* 向使用者展示這份清單，讓使用者勾選要套用哪些，不強制全部套用；使用者可以跳過不想要的項目。

#### C-Step 3. 套用

- 若使用者選了「AGENTS.md 整份覆蓋至最新版模板」→ 比照 B-Step 2「已存在」的做法：以最新模板 1 原文整份覆蓋，無例外欄位；覆蓋前先完成 B-Step 2 的兩件搬遷，**細節一律以 B-Step 2 的敘述為準，不要只照這裡的摘要做**：(1) 舊 §5 已填值搬到目標專案 `LLM_MEMORY.md`〈E. 專案技術脈絡〉；(2) 被移除的模板外自訂規則摘錄到〈交接日誌〉留檔，**並同樣要確認覆蓋前的 `AGENTS.md` 已 commit 過、記下 `git log -1 --format='%h' -- AGENTS.md` 的 hash**。
* 其他選定項目，各自套用到目標專案對應檔案；若某項異動牽涉模板6（Git Hook），比照 B-Step 6 處理。
* 目標專案既有的 `LLM_MEMORY.md` 一律只在〈交接日誌〉追加，A 區「進行中任務」「阻塞點」等既有內容不得改寫成升級描述（同 B-Step 4「已存在」規則）。
* 全部套用完後檢查 `Playbook-Version` 標記：若有做 AGENTS.md 整份覆蓋，模板第一行已自帶最新版本號；若使用者跳過了 AGENTS.md 更新，**不要**更新標記、維持原版本號，讓下次升級時 C-Step 1 仍會偵測到落後並再次列出清單。

#### C-Step 4. 驗收回報

- 若使用者在 C-Step 2 有跳過未套用的項目，將跳過清單記錄到目標專案 `LLM_MEMORY.md` 的〈交接日誌〉——因為 C-Step 3 已把版本標記更新為最新，下次升級時 C-Step 1 會判「已是最新」，不會再列出這些被跳過的項目，此紀錄是唯一線索。
* 列出本次修改的檔案清單與具體變更內容，提醒使用者以 `[maintain] 升級 AI agent 工作流至 Playbook vX` 為訊息自行 commit（依 AGENTS.md §2，未經指示不得 push）。

---

## 附錄：六份模板全文

> 本附錄包含六份核心文件的模板全文，旨在讓本檔可作為單一入口單獨貼給任何 LLM Agent 進行導入。

### 模板 1：AGENTS.md

```markdown
<!-- Playbook-Version: 4 -->
# AGENTS.md — 所有 AI agent 的最高指令

> ⚠️ 本檔為模板：複製到實際專案後才生效。在 Development_Learning_Notes 筆記庫中僅為存檔，規則不適用於本庫。

## 0. 強制第一步

任何動作前，先讀 `./LLM_MEMORY.md` 取得目前狀態與交接日誌。
完成任何工作段落後，必須更新 `./LLM_MEMORY.md` 的〈交接日誌〉與〈目前狀態〉。

### 防膨脹維護

- 〈交接日誌〉超過 20 筆時，將最舊條目壓縮成摘要移入〈已封存結論〉。
- 〈已封存結論〉過長時，整段搬至 `./ARCHIVE.md`（不在強制閱讀清單，需要才查）。
- **此項不綁定階段**：任何 agent 在任何階段發現超標，都要順手處理，不得以「這不是我這階段的事」推託。

### 交接日誌書寫規範

- 追加新條目前務必重新讀取 `LLM_MEMORY.md` 最新內容；新條目時間戳需晚於目前最上方那筆，若最上方時間反而更新，代表讀到舊版，先重讀再插入——避免同工具多分頁併發編輯造成日誌錯位。
- **時間戳必須以系統指令實際取得**，禁止憑印象或推算填寫。插入前先掃過整份日誌確認時序沒有錯亂，不是只比對最上面那一筆。
- 同一 agent、同一工作階段內的連續小修改，更新既有最上方那筆即可，不必逐次新增；只有真正換手、換階段，或出現重大進度/阻塞時才新增新條目。
- 「下一個 agent 該做什麼」欄禁止套話，必須寫可執行的具體下一步；沒有具體下一步就寫「無」。

## 1. 階段分工(依 LLM_MEMORY.md〈目前狀態〉記載的階段執行,不越權)

權限跟著「專案階段」走,與使用哪個 LLM/工具無關。
階段只能由使用者宣告切換,agent 不得自行切換。

- **規劃階段 [plan]**: 只產出/修訂純文字架構與計畫,寫入 LLM_MEMORY.md。
  規劃未標記〈已定案〉前,禁止改動程式碼。
- **建置階段 [build]**: 依 LLM_MEMORY.md〈已定案〉的計畫實作基礎骨架與功能代碼。
  不重寫計畫;計畫有問題時在〈交接日誌〉留言,停止該項。
- **維運階段 [maintain]**: 長時間運行下的 debug、小幅修補、看門狗與監控優化。
  禁止架構級變更;需要動架構時在〈交接日誌〉提案,由使用者決定是否退回規劃階段。

## 2. 交接協定(硬規則)

- 切換 agent 前,必須 commit(允許 WIP commit,格式見 §3)。
- 接手的 agent 從最新 commit + LLM_MEMORY.md〈交接日誌〉起手,
  禁止推測前一個 agent 的未記錄意圖。
- 接手時若工作樹不乾淨(前一個 agent 違規未 commit):
  先以 `[takeover] WIP: 接手時發現未提交變更` commit保存現場,
  並在〈交接日誌〉記一筆地雷警告,再開工。
- 未經使用者明確指示:禁止 push、禁止 force-push、禁止改動遠端分支。

### 2.1 Review Loop(交接日誌審閱提示)

- 若本次 commit 異動到 `LLM_MEMORY.md`、`README.md` 以外的檔案(也就是實際程式碼/功能性內容的變更),不加 commit 標籤、不設獨立欄位,直接在〈交接日誌〉本筆條目寫清楚:「完成了什麼」具體描述改了什麼、為何改;「下一個 agent 該做什麼」開頭明確寫「本次改動需要審閱:<具體要檢查什麼/風險點>」。§0 本來就強制下一個 agent 先讀交接日誌,不必再疊加額外標記。
- 純粹更新 `LLM_MEMORY.md` / `README.md` 不必寫「需要審閱」。
- 接手的 agent 讀到最上方交接日誌條目寫著「需要審閱」時,交接後第一件事是先扮演 Code Reviewer,用 `git show` / `git diff` 檢視上一手的異動,逐項核對該條目列出的檢查點,確認:
  1. 是否符合既有架構與規則,沒有破壞既有邏輯。
  2. 若上一手聲稱做過測試/驗證,〈交接日誌〉是否有留下驗證紀錄。
  - 通過:在新條目記錄審閱結論,才能繼續原定工作。
  - 不通過:不得自行修正上一手的東西,只在〈交接日誌〉具體記錄問題,停止推進新工作,等待使用者裁示。
- **禁止左手審右手**:寫下「需要審閱」該筆日誌與對應 commit 的那個 agent,不得在同一個對話/session 裡緊接著扮演上面的 Code Reviewer 審閱自己剛寫的東西——同一 session 仍帶著寫程式當下的推理脈絡,審不出自己的盲點,等於假審閱。若當下沒有其他工具或全新對話可以承接審閱,該 agent 必須在 commit 完成後**停手**,在〈交接日誌〉寫「等待新 session/新工具審閱」,並提醒使用者開一個全新對話(可同工具,但必須是重新起手、不沿用原對話推理過程的新 session)或換一個工具來做審閱,不得為了省事直接自己審。
- **使用者豁免(唯一逃生口)**:若使用者明確表示「本次不需審閱」,agent 在〈交接日誌〉記錄「使用者於<時間>明示豁免本次審閱」後,可直接繼續工作。agent 不得自行認定豁免,也不得以「找不到其他工具」為由自我豁免——**只有使用者說了才算**。

## 3. Commit 格式

`[階段] 動作簡述` 例:`[build] WIP: ADC 濾波參數化,尚缺單元測試`
階段標籤:`[plan]` `[build]` `[maintain]`,交接特例 `[takeover]`(見 §2)。

## 4. 邊界

- README.md 是人類向文件,禁止把規劃過程、狀態、待辦寫進去。
- 禁止修改本檔(AGENTS.md)除非使用者明確指示。
- 本專案的 commit 會被 `scripts/hooks/` 內的 Git Hook 檢查(commit 訊息格式是否符合 §3、是否已包含 `LLM_MEMORY.md` 的變更),未通過會被直接擋下;不得用 `--no-verify` 等方式略過檢查。

## 5. 專案技術脈絡

- 建置指令、測試指令、程式碼慣例等依專案而異的實況,一律記載於 `./LLM_MEMORY.md`〈E. 專案技術脈絡〉,由 agent 隨專案實況更新。
- 本檔是憲法,不記載任何依專案而異的內容;每個專案的 AGENTS.md 條文一模一樣。
```

### 模板 2：LLM_MEMORY.md

```markdown
# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

## A. 目前狀態(每次交接必更新)

- 目前階段: [plan / build / maintain 擇一;僅使用者可改]
- 最後更新: YYYY-MM-DD HH:MM / 當時階段: [plan / build / maintain]
- 上一筆 commit: <hash 前 7 碼> <訊息>
- 進行中任務: <一句話>
- 阻塞點: <無 / 描述>

<!-- 「上一筆 commit」填寫說明:
     填的是「這次 commit 之前」git log 最上面那筆,語意為「這次交接之前的狀態」。
     不要試圖填入本次即將產生的 commit hash——本欄位寫進 LLM_MEMORY.md 的時間點
     必然早於本次 commit 產生(hash 由完整內容算出,含這個欄位本身),
     要求填本次 hash 在數學上不可能正確;下次交接時再由下一個 agent 更新成那時的「上一筆」。 -->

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

<!-- 新條目寫法(規則見 AGENTS.md〈交接日誌書寫規範〉):
1. 先重新讀取本檔最新內容,確認插入位置在目前最上方那筆之上,時間戳需晚於它。
2. 時間戳用系統指令實際取得,不要憑印象填。
3. 同一工作階段的連續小修改,更新最上方那筆即可,不必新增。
4. 複製下方結構,插入在本註解下方:

### YYYY-MM-DD HH:MM [plan / build / maintain 擇一] 使用工具: <agent 名稱>

- 完成了什麼:
- 下一個 agent 該做什麼: (具體可執行,禁止套話;無則寫「無」;若本次改動符合 AGENTS.md §2.1 Review Loop 觸發條件,開頭先寫「本次改動需要審閱:<檢查點>」)
- 地雷警告: 無
-->

## D. 已封存結論(自〈總結封存〉搬入,唯讀)

## E. 專案技術脈絡(依專案填寫,agent 得隨專案實況更新,保持精簡)

- 建置指令:
- 測試指令:
- 程式碼慣例:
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
<!-- AI AGENTS: Read ./AGENTS.md first, then ./LLM_MEMORY.md.
     Do NOT write planning content into this file. -->
```

### 模板 6：Git Hook（`scripts/hooks/pre-commit` 與 `scripts/hooks/commit-msg`）

> 安裝方式：把下方兩段內容分別存成 `scripts/hooks/pre-commit`、`scripts/hooks/commit-msg`，執行 `git config core.hooksPath scripts/hooks` 啟用，並在類 Unix 環境下對兩檔案執行 `chmod +x`。
> 若本工作流是裝在 monorepo 的子目錄（而非 repo 根目錄），需把 `pre-commit` 裡的 `PLAYBOOK_ROOT` 改成該子目錄的相對路徑（例如 `PLAYBOOK_ROOT="AI_AGENT_WorkFlow"`），否則會誤判成裝在根目錄。**路徑寫相對 repo 根目錄的形式即可，不加開頭 `./`、不加結尾 `/`**；填成不存在的目錄時 hook 會直接報錯擋下 commit，不會靜靜放行。
>
> **已知邊界（git 行為，非本 hook 的漏洞）**：git 對「自動產生的合併 commit」只執行 `commit-msg`，**不執行 `pre-commit`**；fast-forward 合併則完全不產生 commit、兩支都不跑。也就是說合併 commit 不受「必須包含 `LLM_MEMORY.md`」約束，只有合併衝突後手動 `git commit` 才會走完整檢查。這是刻意接受的邊界（否則合併會無解），不要為此在 hook 裡加補丁，也不要反推出「任何兩條分支必然在 `LLM_MEMORY.md` 上有差異」這種不成立的結論。

`scripts/hooks/pre-commit`：

```sh
#!/bin/sh
# 強制要求本工作流管轄範圍內的 commit 都要更新 LLM_MEMORY.md（見 AGENTS.md §0）；不留例外通道。
#
# PLAYBOOK_ROOT：本工作流安裝在 repo 裡的相對路徑（例如 monorepo 裡裝在子目錄）。
# 裝在 repo 根目錄就留空字串——這是多數專案的預設情況。
# 格式：相對 repo 根目錄，不加開頭 ./、不加結尾 /（寫錯會在下面被擋下並報錯，不會靜靜放行）。
PLAYBOOK_ROOT=""

# 正規化：容忍多打的 ./ 與結尾斜線。
PLAYBOOK_ROOT="${PLAYBOOK_ROOT#./}"
while [ "${PLAYBOOK_ROOT%/}" != "$PLAYBOOK_ROOT" ]; do
  PLAYBOOK_ROOT="${PLAYBOOK_ROOT%/}"
done

# 設了卻指不到實際目錄時大聲失敗：路徑寫錯若靜靜放行，等於整支 hook 失效卻無人察覺。
if [ -n "$PLAYBOOK_ROOT" ] && [ ! -d "$PLAYBOOK_ROOT" ]; then
  echo "錯誤：pre-commit 的 PLAYBOOK_ROOT 設為 '$PLAYBOOK_ROOT'，但這個目錄不存在。" >&2
  echo "請改成本工作流相對於 repo 根目錄的正確路徑；裝在根目錄則設為空字串。" >&2
  exit 1
fi

if [ -n "$PLAYBOOK_ROOT" ]; then
  PREFIX="$PLAYBOOK_ROOT/"
else
  PREFIX=""
fi

# -c core.quotePath=false 不可移除：git 預設會把非 ASCII 檔名輸出成
# "dir/\346\270\254.md" 這種帶引號的八進位跳脫形式，導致下面的比對全部落空、變成無聲放行。
STAGED=$(git -c core.quotePath=false diff --cached --name-only)

# 是否動到管轄範圍內的檔案。用 case 做字面比對而非正則——路徑含 . [ * 等字元才不會誤判。
IN_SCOPE=$(printf '%s\n' "$STAGED" | while IFS= read -r path; do
  case "$path" in "$PREFIX"?*) echo yes; break ;; esac
done)

# 裝在子目錄時，這次 commit 若完全沒動到管轄範圍內的檔案，放行不檢查
# （避免鎖死同一個 repo 裡其他與本工作流無關的內容）。
if [ -n "$PREFIX" ] && [ -z "$IN_SCOPE" ]; then
  exit 0
fi

# -F 字面比對、-x 整行相等：同樣避開正則誤判。
if ! printf '%s\n' "$STAGED" | grep -Fxq "${PREFIX}LLM_MEMORY.md"; then
  echo "錯誤：本次 commit 未包含 ${PREFIX}LLM_MEMORY.md 的變更。" >&2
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
* **v3**（2026-08-10）：修 2 個致命 bug ＋ 回寫本地版（LOCAL 變體）已修的 7 項通用缺陷 ＋ 修正 commit 自我指涉死結。
  * **致命 bug 修正**：(1) `commit-msg` 加白名單放行 `Merge` / `Revert` / `fixup!` / `squash!` 開頭的訊息，修正原本連分支合併、還原、壓縮提交都會被 §4「禁止 `--no-verify`」鎖死、完全無法 commit 的問題；(2) `pre-commit` 改為 `PLAYBOOK_ROOT` 可設定的路徑限定版，本工作流裝在 monorepo 子目錄時不再誤擋整個 repo 其他無關內容的 commit（A-Step 5 / B-Step 6 新增設定提醒，模板 6 安裝說明同步補充）。
  * **回寫本地版已修的缺陷**（本地版 v1 已有，本次搬到 Online）：Review Loop 新增使用者豁免逃生口（§2.1）；防膨脹維護解除 `[plan]` 階段綁定（§0）；交接日誌時間戳規範改為強制以系統指令取得、插入前掃全份確認時序（§0）；README 插入註解新增 YAML front matter 例外處理（A-Step 4 / B-Step 5）；Step 1 補灰色地帶問答與「有 LLM_MEMORY 無 AGENTS」（前次導入中斷）情境的判定；A-Step 2 補 `@` import 的實際跨工具支援範圍註記。
  * **第 7 項缺陷用等效機制達成，而非照搬檔案**：本地版因為沒有版控保底，把即將被覆蓋的舊自訂規則存成獨立檔案 `_handover/OVERRIDDEN_RULES.md`；Online 版本來就有 git 歷史當保底，沒必要疊加一份重複檔案。B-Step 2 改為：確認覆蓋前的 `AGENTS.md` 已 commit 過（沒 commit 過就先提醒使用者 commit 一次），交接日誌摘錄規則重點並記下那筆 commit hash，用 `git show <hash>:AGENTS.md` 即可完整找回。
  * **修正模板 2 自我指涉死結**：「最新 commit」欄位改名「上一筆 commit」，語意固定為「這次 commit 之前」的狀態，不再要求填入本次尚未產生的 hash（hash 由完整內容算出，寫入本次 hash 在數學上不可能正確）。A-Step 3 / B-Step 4 同步改稱，模板內加註解說明。
* **v4**（2026-08-10）：v3 的 Review Loop 審閱不通過，修掉審閱實測出的 5 項缺陷。全部集中在模板 6 `pre-commit` 與兩處文件敘述，不影響其他模板。
  * **修無聲繞過（致命）**：`git diff --cached --name-only` 預設 `core.quotePath=true`，會把非 ASCII 檔名輸出成 `"dir/\346\270\254.md"` 這種帶引號的八進位跳脫形式，導致 `PLAYBOOK_ROOT` 非空時「只動到中文（或任何非 ASCII）檔名」的 commit 比對全部落空，被當成「不在管轄範圍」直接放行，形同繞過 §0 的強制要求。改用 `git -c core.quotePath=false diff --cached --name-only`。
  * **修設定錯誤時的無聲失效**：`PLAYBOOK_ROOT` 若多打結尾斜線（`"Sub/"` → 前綴變成 `Sub//`）或開頭 `./`，比對永遠落空，整支 hook 靜靜失效且無任何警告。改為先正規化（去掉開頭 `./` 與所有結尾 `/`），並在設了值卻指不到實際目錄時**直接報錯擋下 commit**，把「無聲失效」轉成「大聲失敗」。
  * **修正則誤判**：原本把 `PLAYBOOK_ROOT` 直接當正則前綴用，路徑含 `.` `[` `*` 等 metachar 會誤判（例如 `my.app` 會連帶把 `myXapp/` 視為管轄範圍，誤擋範圍外的 commit）。範圍判定改用 `case` 字面比對，`LLM_MEMORY.md` 判定改用 `grep -Fxq` 字面整行相等，全程不再有正則。
  * **補記合併情境的真實邊界**：模板 6 安裝說明載明「git 對自動產生的合併 commit 只跑 `commit-msg`、不跑 `pre-commit`，fast-forward 兩支都不跑」，並明確否定「每次 commit 都碰 `LLM_MEMORY.md` ⇒ 任何兩條分支必然在該檔有差異」這個不成立的推論（實測：兩條分支改同檔不同區段會乾淨自動合併、不衝突）。避免後續 agent 拿假前提推導新設計。
  * **補 C-Step 3 漏繼承的搬遷要求**：C-Step 3 原本用 v3 之前的舊文字重述「兩件搬遷」，漏掉 v3 新增的「確認覆蓋前 `AGENTS.md` 已 commit 過 ＋ 記下 hash」，只讀 C-Step 3 的 agent 會照舊版做。改為明寫細節以 B-Step 2 為準並補上該要求。同時把 B-Step 2 與 C-Step 3 的 hash 取法明確化為 `git log -1 --format='%h' -- AGENTS.md`（最後一次動到 `AGENTS.md` 的那筆），不再只寫「覆蓋前那筆 commit」造成 HEAD／該檔最後異動兩種解讀。