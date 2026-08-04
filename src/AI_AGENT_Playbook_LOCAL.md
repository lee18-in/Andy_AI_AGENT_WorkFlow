> 幫忙依照下面playbook 安裝或更新到目前目錄下
> 做完後不要問我要不要繼續短期計畫 先幫我自動建立交接快照

# 導入指南：將多 agent 工作流套用到專案

> Playbook 版本：**v1**（版本紀錄見文末〈版本紀錄〉小節）
>
> 用法：把本檔 playbook 全文貼給任何 LLM agent（Claude Code / Codex / Gemini CLI / Antigravity），並將目標專案的根目錄交給 agent，讓 llm 幫我執行這份 Playbook 導入工作流。

## 這份 Playbook 在做什麼

讓多個 LLM agent 在同一個專案上輪流工作時，能正確交接：接手的人知道現在做到哪、上一手改了什麼、哪些地方有坑。

整套機制只用**專案目錄裡的檔案**構成：

- 交接歷程存成 `_handover/snapshots/<時間戳>/` 快照資料夾，一次交接一份。
- 接手的 agent 用 `diff -ru` 比對前後兩份快照，直接看到上一手的實際異動，不必只相信自述。
- 交接由 `_handover/handover.sh` 執行，它會先檢查記憶檔有沒有更新、階段標籤對不對，通過才建立快照。
- 要回到先前狀態，從對應快照把檔案複製回來即可。

**整個專案目錄壓縮起來就是完整交接**（含全部歷程），對方解壓縮即可接手。不需要帳號、不需要網路、不需要安裝任何服務。

### 適用範圍與先天限制（導入前請知悉）

1. **適合小專案。** 快照是整包複製，專案愈大愈慢、愈佔空間。若快照已明顯拖慢工作，代表這個專案的規模需要更專業的版本控制工具了。
2. **沒有強制攔截力。** 規則靠 `AGENTS.md` 規範自律，加上把 `handover.sh` 做得夠省事——agent 不執行它就是不執行，沒有任何機制能硬擋。這點不假裝已解決。
3. **二進位檔沒有有意義的 diff。** `diff -ru` 只會回報「Binary files differ」，看不出改了什麼。審閱這類檔案只能靠檔名與大小變化，加上上一手在交接日誌裡的說明。

---

## 給 agent 的任務說明

你要把下方〈附錄〉的六份模板導入使用者的專案。核心原則：

1. **先偵測，後動手**。動任何檔案前，先列出專案根目錄已存在哪些檔案，並檢查既有 `AGENTS.md` 是否帶有 `Playbook-Version` 標記，以此判定目前是「全新專案」「現有非本 Playbook 專案」還是「既有 Playbook 專案要升級版本」。
2. **全新專案直接初始化；現有專案：AGENTS.md 整份覆蓋、LLM_MEMORY.md 只追加、其餘檔案防禦性合併**。`AGENTS.md` 一律以附錄模板 1 原文直接覆蓋，不做改寫或合併（見 B-Step 2）；既有 `LLM_MEMORY.md` 的內容一律保留、只能追加，禁止依模板重建（見 B-Step 4）；其他既有同名檔案只能「合併」，且合併前先展示變更內容取得同意。舊版 Playbook 專案升級時，`AGENTS.md` 同樣整份覆蓋至新版，其餘異動列清單讓使用者挑選要不要套用。
3. **狀態不得虛構**。`LLM_MEMORY.md` 的初始狀態只能來自真實檔案內容與使用者口述，禁止自行推測填空。所有時間一律以 `date` 指令實際取得，禁止憑印象填寫。
4. **階段必問**。目前專案處於 plan / build / maintain 哪個階段，必須由使用者宣告，不得自行判斷。

---

## 執行步驟

### Step 1. 偵測與判定專案類型

列出專案根目錄下所有檔案（包含隱藏檔案與資料夾，例如 `AGENTS.md`、`README.md`、`LLM_MEMORY.md`、`_handover/` 等）的存在狀況與大小。若 `AGENTS.md` 存在，額外檢查檔案開頭是否有 `<!-- Playbook-Version: N -->` 標記。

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
  * 刪除開頭「⚠️ 本檔為模板」那一行（導入後即為正式生效版），但**保留** `<!-- Playbook-Version: N -->` 那一行，未來版本升級判定要靠它。
  * 除上述外原文逐字寫入，不填寫、不增刪任何內容——AGENTS.md 是憲法，每個專案的條文必須一模一樣；專案技術脈絡改填在 LLM_MEMORY.md E 區（見 A-Step 3）。

#### A-Step 2. 建立 CLAUDE.md 與 GEMINI.md（轉接頭）

- 建立這兩個檔案，內容僅一行：`@./AGENTS.md`
* 註：`@` import 語法目前確認在 Claude Code 有效；Codex 原生就會讀 `AGENTS.md`，這兩個轉接頭對它是多餘但無害。其他工具若不支援 `@` import，請改為把 `AGENTS.md` 全文複製進對應檔案，並在 LLM_MEMORY E 區記一筆。

#### A-Step 3. 建立 LLM_MEMORY.md（狀態層）

- 依附錄模板 2 建立 `LLM_MEMORY.md`，A 區進行基礎初始化：
  * 「目前階段」填入：`plan`
  * 「上一次交接快照」填入 `無（尚未建立第一份快照）`。
  * 「進行中任務」填入 `初始化專案與 AI Agent 工作流`。
  * 「最後更新」填入 `date +'%Y-%m-%d %H:%M'` 的實際輸出。
* E 區〈專案技術脈絡〉填入：
  * 建置指令：無（新專案，待後續規劃）
  * 測試指令：無（新專案，待後續規劃）
  * 程式碼慣例：無（新專案，待後續規劃）

#### A-Step 4. 建立 README.md（人類向文件）

- 若專案完全沒有 `README.md`，依模板 5 與專案名稱建立一個基礎的 `README.md`，並在頂部加入 HTML 註解引導。
* 若已有基礎的 `README.md`，僅在檔案最頂端插入模板 5 的 HTML 註解，其餘既有內容一律不動。
* **例外**：若 README 開頭是 YAML front matter（`---` 起始，Jekyll / Hugo / GitHub Pages 用），front matter 必須維持在第一行，請把註解插在 front matter 結束的 `---` 之後，不可插在最頂端。

#### A-Step 5. 建立 _handover/ 交接機制（約束層）

- 依附錄模板 6 建立 `_handover/handover.sh`，並在類 Unix 環境下執行 `chmod +x _handover/handover.sh`。
* 建立空的 `_handover/snapshots/` 目錄。
* Windows 使用者：本工作流需要 `sh`、`tar`、`diff` 三個標準指令，請在 WSL 或任何提供 POSIX shell 的環境下執行。
* 安裝後**實際跑一次驗證**：`./_handover/handover.sh plan "初始化 AI agent 工作流"`，確認快照建立成功。

#### A-Step 6. 驗收回報

- 列出本次建立的檔案清單，並回報 A-Step 5 那次驗證性交接的快照路徑。

---

### 【分支 B：現有專案防禦導入步驟】

#### B-Step 1. 盤點

- 回報 `AGENTS.md`、`CLAUDE.md`、`GEMINI.md`、`LLM_MEMORY.md`、`README.md`、`_handover/` 在此專案中的存在狀況與大小，並依核心原則 2 說明各檔將採取的處理方式（AGENTS.md 覆蓋 / LLM_MEMORY.md 追加 / 其餘合併或建立）。

#### B-Step 2. AGENTS.md（憲法層）

- 不存在 → 依附錄模板 1 建立：刪除開頭「⚠️ 本檔為模板」那一行，但**保留** `Playbook-Version` 那一行；除此之外原文逐字寫入，不填寫、不增刪任何內容（專案技術脈絡改填在 LLM_MEMORY.md E 區，見 B-Step 4）。
* 已存在 → **整份直接覆蓋，不做合併、不做改寫、無任何例外欄位**：以附錄模板 1 原文逐字寫入，規則條文必須與模板一模一樣，禁止「參考既有內容改寫」。
* 覆蓋前先做兩件搬遷（搬遷完成才覆蓋）：
  * 舊 `AGENTS.md` 若有記載建置指令、測試指令、程式碼慣例等依專案而異的內容（常見於 §5「專案技術脈絡」），原值照搬到 `LLM_MEMORY.md`〈E. 專案技術脈絡〉（作法見 B-Step 4）。
  * 若含有模板以外的自訂規則，把這些即將被移除的內容**原文完整存進 `_handover/OVERRIDDEN_RULES.md`**（不是只寫進交接日誌——日誌會被防膨脹規則逐步壓縮封存，最終沒人讀得到），並在〈交接日誌〉本次條目註明「舊自訂規則已存至 `_handover/OVERRIDDEN_RULES.md`」，驗收回報時提醒使用者檢視。但不因此改為合併，覆蓋照做。

#### B-Step 3. CLAUDE.md 與 GEMINI.md（轉接頭）

- 不存在 → 建立，內容僅一行：`@./AGENTS.md`
* 已存在且有實質內容 → 先把內容搬進 `LLM_MEMORY.md`〈E. 專案技術脈絡〉（或使用者指定的段落），經使用者確認後再改成單行 import。

#### B-Step 4. LLM_MEMORY.md（狀態層）

- 不存在 → 依附錄模板 2 建立，A 區用真實資料初始化：
  * 「上一次交接快照」填 `無（尚未建立第一份快照）`。
  * 「進行中任務」「阻塞點」「目前階段」向使用者提問後填入。
  * 若專案已有散落的 TODO / 規劃文件，詢問使用者是否要摘要進 B 區目標清單。
* 已存在 → **既有內容全部保留，禁止依模板重建或改寫**：
  * A 區「進行中任務」「阻塞點」「目前階段」等欄位維持原值——導入 Playbook 是一次性作業，不是專案的進行中任務，**不得把「進行中任務」改寫成「導入 Playbook」之類的描述而蓋掉原本記載的工作**。
  * 只在〈交接日誌〉最上方追加一筆條目記錄本次導入做了什麼。
* 兩種情況都要填寫〈E. 專案技術脈絡〉（既有檔案若無此小節，在檔案末尾補上；補新小節屬「追加」，不算改寫既有內容）：
  * 優先填入 B-Step 2 自舊 `AGENTS.md` §5 搬遷來的原值（若有）。
  * 仍空缺的欄位，掃描專案實況補填建置指令、測試指令、程式碼慣例。對照參考：`package.json` 有 `scripts.test` → `npm test`；`Makefile` 有 `test:` target → `make test`；`pyproject.toml` 用 pytest → `pytest`。
  * 既有 E 區已填的值保留不動。

#### B-Step 5. README.md（人類向文件）

- 只在檔案最頂端插入下方模板 5 的 HTML 註解引導，其餘既有內容一律不動。若開頭是 YAML front matter，插在 front matter 之後（同 A-Step 4 例外）。
* 若發現 README 裡混有規劃過程、狀態、待辦事項，將其搬到 LLM_MEMORY.md 對應區塊，並回報搬了哪些。

#### B-Step 6. 建立 _handover/ 交接機制（約束層）

- 依附錄模板 6 建立 `_handover/handover.sh` 與空的 `_handover/snapshots/`，並執行 `chmod +x`。
* 若專案已有 `_handover/` 目錄，先回報既有內容讓使用者裁決，不要自行覆蓋。
* 安裝後實際跑一次驗證：`./_handover/handover.sh <使用者宣告的階段> "導入 AI agent 工作流"`。
* **注意**：第一次執行時 `snapshots/` 是空的，該次快照會把導入前的既有專案內容整包存下來，等於是「導入前基準點」。這是預期行為。

#### B-Step 7. 驗收回報

- 列出本次建立與修改的檔案清單、各檔變更內容，並回報 B-Step 6 那次驗證性交接的快照路徑。若有產生 `_handover/OVERRIDDEN_RULES.md`，明確提醒使用者檢視。

---

### 【分支 C：既有 Playbook 專案版本升級步驟】

#### C-Step 1. 版本比對

- 讀出目標專案 `AGENTS.md` 裡的 `Playbook-Version: N`，對照本檔目前版本（見文首與文末〈版本紀錄〉）。
* 若該專案的 `AGENTS.md` 帶有版本標記、但條文明顯不是本 Playbook 的內容（例如交接機制不是 `_handover/` 快照），代表它是另一套 Playbook 建立的。**停手回報使用者**，說明套用本版會把原有交接機制整套換掉；未取得確認前不做任何修改。
* 若版本相同 → 回報「已是最新版本，不需升級」，結束，不做任何修改。

#### C-Step 2. 列出待套用的異動

- 若版本落後，對照〈版本紀錄〉，列出「N+1 到目前版本」之間新增/修改的規則條目，逐條說明會異動哪個檔案的哪個段落。
* 其中凡是牽涉 `AGENTS.md` 的異動，合併為單一項目「AGENTS.md 整份覆蓋至最新版模板」——`AGENTS.md` 採覆蓋制（見 B-Step 2），不逐條挑選，使用者要嘛接受整份更新、要嘛整份跳過。
* 向使用者展示這份清單，讓使用者勾選要套用哪些，不強制全部套用。

#### C-Step 3. 套用

- **升級前先建立一份快照**：`./_handover/handover.sh maintain "升級 Playbook 前的基準點"`。若升級後發現新版不合用，直接從這份快照把檔案複製回來即可回退——本版沒有其他降級機制，這份快照就是唯一的還原點。
* 若使用者選了「AGENTS.md 整份覆蓋至最新版模板」→ 比照 B-Step 2「已存在」的做法：以最新模板 1 原文整份覆蓋，無例外欄位；覆蓋前先完成 B-Step 2 的兩件搬遷。
* 其他選定項目，各自套用到目標專案對應檔案；若某項異動牽涉模板 6（`handover.sh`），比照 B-Step 6 處理。
* 目標專案既有的 `LLM_MEMORY.md` 一律只在〈交接日誌〉追加，A 區既有內容不得改寫成升級描述（同 B-Step 4「已存在」規則）。
* 全部套用完後檢查 `Playbook-Version` 標記：若有做 AGENTS.md 整份覆蓋，模板第一行已自帶最新版本號；若使用者跳過了 AGENTS.md 更新，**不要**更新標記、維持原版本號，讓下次升級時 C-Step 1 仍會偵測到落後並再次列出清單。

#### C-Step 4. 驗收回報

- 若使用者在 C-Step 2 有跳過未套用的項目，將跳過清單記錄到目標專案 `LLM_MEMORY.md` 的〈交接日誌〉。
* 列出本次修改的檔案清單與具體變更內容，並回報 C-Step 3 那份升級前基準快照的路徑（回退時要用）。

---

## 附錄：六份模板全文

> 本附錄包含六份核心文件的模板全文，旨在讓本檔可作為單一入口單獨貼給任何 LLM Agent 進行導入。

### 模板 1：AGENTS.md

```markdown
<!-- Playbook-Version: 1 -->
# AGENTS.md — 所有 AI agent 的最高指令

> ⚠️ 本檔為模板：複製到實際專案後才生效。在 Development_Learning_Notes 筆記庫中僅為存檔，規則不適用於本庫。

## 0. 強制第一步

任何動作前，先讀 `./LLM_MEMORY.md` 取得目前狀態與交接日誌。
完成任何工作段落後，必須更新 `./LLM_MEMORY.md` 的〈交接日誌〉與〈目前狀態〉。

交接歷程一律記錄在 `_handover/` 底下,由 `_handover/handover.sh` 產生。

### 防膨脹維護

- 〈交接日誌〉超過 20 筆時，將最舊條目壓縮成摘要移入〈已封存結論〉。
- 〈已封存結論〉過長時，整段搬至 `./ARCHIVE.md`（不在強制閱讀清單，需要才查）。
- **此項不綁定階段**：任何 agent 在任何階段發現超標，都要順手處理，不得以「這不是我這階段的事」推託。

### 交接日誌書寫規範

- 追加新條目前務必重新讀取 `LLM_MEMORY.md` 最新內容；新條目時間戳需晚於目前最上方那筆，若最上方時間反而更新，代表讀到舊版，先重讀再插入。
- **時間戳必須以 `date +'%Y-%m-%d %H:%M'` 實際取得**，禁止憑印象或推算填寫。插入前先掃過整份日誌確認時序沒有錯亂，不是只比對最上面那一筆。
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

- 結束一個工作段落、或要換手給另一個 agent 前,必須執行:
  `./_handover/handover.sh <階段> "<這次做了什麼>"`
  該腳本會檢查 LLM_MEMORY.md 是否已更新、階段標籤是否合法,通過才建立快照。
- 接手的 agent 從「最新快照 + LLM_MEMORY.md〈交接日誌〉」起手,
  禁止推測前一個 agent 的未記錄意圖。
- 接手時若發現工作目錄內容與最新快照不一致(前一個 agent 違規未交接):
  先執行 `./_handover/handover.sh takeover "接手時發現未記錄的變更"` 保存現場,
  並在〈交接日誌〉記一筆地雷警告,再開工。
- 禁止手動建立、刪除或修改 `_handover/snapshots/` 底下任何快照資料夾;
  快照只能由 `handover.sh` 產生。
- 禁止修改 `_handover/handover.sh` 來放寬它的檢查——那等同於自己拆掉自己的約束。
  腳本有問題時在〈交接日誌〉提案,由使用者決定。

### 2.1 Review Loop(交接日誌審閱提示)

- 若本次交接異動到 `LLM_MEMORY.md`、`README.md` 以外的檔案(也就是實際程式碼/功能性內容的變更),直接在〈交接日誌〉本筆條目寫清楚:「完成了什麼」具體描述改了什麼、為何改;「下一個 agent 該做什麼」開頭明確寫「本次改動需要審閱:<具體要檢查什麼/風險點>」。
- 純粹更新 `LLM_MEMORY.md` / `README.md` 不必寫「需要審閱」。
- 接手的 agent 讀到最上方交接日誌條目寫著「需要審閱」時,交接後第一件事是先扮演 Code Reviewer,用
  `diff -ru _handover/snapshots/<上一份>/ _handover/snapshots/<最新>/`
  檢視上一手的異動,逐項核對該條目列出的檢查點,確認:
  1. 是否符合既有架構與規則,沒有破壞既有邏輯。
  2. 若上一手聲稱做過測試/驗證,〈交接日誌〉是否有留下驗證紀錄。
  - 通過:在新條目記錄審閱結論,才能繼續原定工作。
  - 不通過:不得自行修正上一手的東西,只在〈交接日誌〉具體記錄問題,停止推進新工作,等待使用者裁示。
- **禁止左手審右手**:寫下「需要審閱」該筆日誌與對應快照的那個 agent,不得在同一個對話/session 裡緊接著扮演上面的 Code Reviewer 審閱自己剛寫的東西——同一 session 仍帶著寫程式當下的推理脈絡,審不出自己的盲點,等於假審閱。該 agent 必須在交接完成後**停手**,在〈交接日誌〉寫「等待新 session/新工具審閱」,並提醒使用者開一個全新對話或換一個工具來做審閱。
- **使用者豁免(唯一逃生口)**:若使用者明確表示「本次不需審閱」,agent 在〈交接日誌〉記錄「使用者於<時間>明示豁免本次審閱」後,可直接繼續工作。
  agent 不得自行認定豁免,也不得以「找不到其他工具」為由自我豁免——**只有使用者說了才算**。

## 3. 交接標記格式

`./_handover/handover.sh <階段> "<動作簡述>"`
例:`./_handover/handover.sh build "ADC 濾波參數化,尚缺單元測試"`
階段標籤:`plan` `build` `maintain`,交接特例 `takeover`(見 §2)。

## 4. 邊界

- README.md 是人類向文件,禁止把規劃過程、狀態、待辦寫進去。
- 禁止修改本檔(AGENTS.md)除非使用者明確指示。
  **例外**:執行 Playbook 升級流程(分支 C)時,使用者啟動升級即視為明確指示,此時 AGENTS.md 由 Playbook 整份覆蓋。
- 本工作流沒有機制層的強制攔截力。§2 的規則靠 agent 自律遵守;
  刻意繞過不會被系統擋下,但會讓交接歷程失真,下一個 agent 將無法審閱、無法回退。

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
- 上一次交接快照: <_handover/snapshots/ 底下最新那份的資料夾名>
- 進行中任務: <一句話>
- 阻塞點: <無 / 描述>

<!-- 「上一次交接快照」填寫說明:
     填的是「執行 handover.sh 之前」目錄裡已存在的最新快照,語意為「這次交接之前的狀態」。
     不要試圖填入本次即將產生的那份快照名稱——本欄位寫進 LLM_MEMORY.md 的時間點
     必然早於快照建立,填了也會是錯的。查法: ls -1 _handover/snapshots | tail -n 1 -->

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
1. 先重新讀取本檔最新內容,確認插入位置在目前最上方那筆之上。
2. 時間戳用 date +'%Y-%m-%d %H:%M' 實際取得,不要憑印象填。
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

### 模板 6：交接腳本（`_handover/handover.sh`）

> 安裝方式：存成 `_handover/handover.sh`，執行 `chmod +x _handover/handover.sh`，
> 並建立空目錄 `_handover/snapshots/`。
> 需要 `sh`、`tar`、`date`、`diff` 四個標準指令；Windows 請在 WSL 或任何提供 POSIX shell 的環境下執行。

```sh
#!/bin/sh
# _handover/handover.sh — 交接腳本
# 用法：./_handover/handover.sh <階段> "<這次做了什麼>"
#   例：./_handover/handover.sh build "重寫設定檔解析"
#
# 交接前的兩道檢查（見 AGENTS.md §0、§3）：
#   檢查 1：階段標籤是否合法
#   檢查 2：LLM_MEMORY.md 是否比上一份快照新
# 兩項皆通過才建立快照。

set -eu

STAGE="${1:-}"
DESC="${2:-}"

# --- 檢查 1：階段標籤 ---
case "$STAGE" in
  plan|build|maintain|takeover) ;;
  *)
    echo "錯誤：第一個參數必須是 plan / build / maintain / takeover 其中一種（見 AGENTS.md §3）。" >&2
    echo "用法：$0 <階段> \"<這次做了什麼>\"" >&2
    exit 1 ;;
esac

if [ -z "$DESC" ]; then
  echo "錯誤：第二個參數（這次做了什麼）不可空白。" >&2
  exit 1
fi

# --- 定位專案根目錄（本腳本位於 _handover/ 底下）---
ROOT=$(cd "$(dirname "$0")/.." && pwd)
cd "$ROOT"

SNAPDIR="_handover/snapshots"
mkdir -p "$SNAPDIR"

if [ ! -f LLM_MEMORY.md ]; then
  echo "錯誤：專案根目錄找不到 LLM_MEMORY.md。" >&2
  exit 1
fi

# --- 檢查 2：LLM_MEMORY.md 必須比上一份快照新 ---
LAST=$(ls -1 "$SNAPDIR" 2>/dev/null | sort | tail -n 1)
if [ -n "$LAST" ] && [ ! LLM_MEMORY.md -nt "$SNAPDIR/$LAST/_META.txt" ]; then
  echo "錯誤：LLM_MEMORY.md 自上一次交接（$LAST）之後沒有更新。" >&2
  echo "請先依 AGENTS.md §0 更新〈交接日誌〉與〈目前狀態〉再交接。" >&2
  exit 1
fi

# --- 建立快照 ---
TS=$(date +'%Y-%m-%d-%H%M')
DEST="$SNAPDIR/$TS"
[ -e "$DEST" ] && DEST="$DEST-$(date +%S)"
mkdir -p "$DEST"

# 整包複製，排除 _handover 自己與常見垃圾
tar -cf - \
  --exclude='./_handover' \
  --exclude='./node_modules' \
  --exclude='./__pycache__' \
  --exclude='./.venv' \
  --exclude='*.pyc' \
  . | ( cd "$DEST" && tar -xf - )

cat > "$DEST/_META.txt" <<EOF
階段: $STAGE
描述: $DESC
時間: $(date +'%Y-%m-%d %H:%M:%S')
工具: ${HANDOVER_AGENT:-未指定}
上一份快照: ${LAST:-無}
EOF

# --- 保留上限：留最近 20 份 ---
KEEP=20
COUNT=$(ls -1 "$SNAPDIR" | wc -l)
if [ "$COUNT" -gt "$KEEP" ]; then
  ls -1 "$SNAPDIR" | sort | head -n $((COUNT - KEEP)) | while read -r old; do
    rm -rf "$SNAPDIR/$old"
    echo ">> 已清除逾期快照：$old"
  done
fi

echo ">> 交接快照已建立：$DEST"
if [ -n "$LAST" ]; then
  echo ">> 下一個 agent 用這行看本次改了什麼："
  echo "   diff -ru $SNAPDIR/$LAST $DEST"
else
  echo ">> （這是第一份快照，無前一份可比對）"
fi
```

## 版本紀錄

> 供分支 C 版本升級判定使用：每次對六份模板的規則有實質新增/修改時才 +1，純文字潤飾不算版本異動。

* **v1**（2026-08-04）：初版。內容包含：
  * **模板 1 AGENTS.md**：§0 強制第一步（含防膨脹維護、交接日誌書寫規範）、§1 階段分工（plan / build / maintain）、§2 交接協定（快照制，含禁止手動改快照、禁止放寬 `handover.sh` 檢查）、§2.1 Review Loop（含禁止左手審右手，以及「使用者豁免」逃生口）、§3 交接標記格式、§4 邊界（含誠實載明本工作流無機制層強制攔截力）、§5 技術脈絡指向 LLM_MEMORY E 區。
  * **模板 2 LLM_MEMORY.md**：A 區目前狀態、B 區規劃、C 區交接日誌、D 區已封存結論、E 區專案技術脈絡。A 區「上一次交接快照」欄位刻意記錄「這次交接之前的狀態」而非本次快照——本欄位寫進檔案的時間點必然早於快照建立，若要求填本次快照名，寫下去就是錯的。
  * **模板 3／4 CLAUDE.md、GEMINI.md**：單行 `@./AGENTS.md` 轉接頭。
  * **模板 5**：README.md 頂端 HTML 註解引導。
  * **模板 6 `_handover/handover.sh`**：交接腳本，含階段標籤檢查、LLM_MEMORY 更新檢查、快照建立、`_META.txt` 寫入、保留上限清理。
  * **導入流程**：分支 A（全新專案初始化）／分支 B（現有專案防禦導入）／分支 C（既有 Playbook 專案版本升級）三種，Step 1 自動判定走哪一支。
