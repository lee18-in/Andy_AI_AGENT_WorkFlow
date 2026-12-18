> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.
> 幫忙依照下面playbook 安裝或更新到目前目錄下
> 做完後不要問我要不要繼續短期計畫 先幫我自動建立交接快照

# 導入指南：將多 agent 工作流套用到專案

> Playbook 版本：**v15**／變體：**local**（目標專案完全不用 git）；版本紀錄見同 dir `CHANGELOG_LOCAL.md`（僅分支 C 版差比對時讀）。
> 變體版號各自獨立，禁與 Online 比大小。
> 用法：本檔＋模板 dir 交 LLM agent（Claude Code／Codex／Gemini CLI／Antigravity），指定目標專案根目錄執行。

## 這份 Playbook 在做什麼

- 多 LLM agent 輪流工作時正確交接：知道做到哪、上一手改了什麼、哪裡有坑。
- 只靠**專案目錄內檔案**，免裝工具：交接歷程存 `_handover/snapshots/<時間戳>-<階段>/`，一次交接一份；接手者比對前後快照看實際異動；建／比快照由 agent 檔案讀寫完成，Windows／macOS／Linux 一致；回退＝自快照複製回來。
- **整個目錄壓縮即完整交接**（含歷程），免帳號、免網路。

### 適用範圍與先天限制

1. **適合小專案**：快照整包複製，專案愈大愈慢；明顯拖慢即該改用版本控制工具。
2. **無強制攔截力**：規則靠 `AGENTS.md` 自律＋審閱，無機制硬擋（含〈專案根本法〉LOCKED）。
3. **二進位檔無有意義比對**：只看得出檔名／大小，靠交接日誌說明。
4. **快照不含敏感檔**：`.env`、金鑰固定排除（見 `HOWTO.md.tmpl`），回滾時須另行保管。

## 模板對照（實體檔，直接複製；禁 LLM 重吐全文）

> 路徑以 Playbook 來源倉為準；skill 副本改 `<SKILL_DIR>/templates/local/...`。`.tmpl` 檔即逐 byte 生效全文，無警語行。

| 用途 | 來源 | 目標 |
|-|-|-|
| 憲法 | `src/templates/local/AGENTS.md.tmpl` | `AGENTS.md`（整份覆蓋） |
| 轉接頭 | `src/templates/local/CLAUDE.md.tmpl`、`src/templates/local/GEMINI.md.tmpl` | `CLAUDE.md`、`GEMINI.md` |
| L3 工作記憶 | `src/templates/local/LLM_MEMORY.md.tmpl` | `LLM_MEMORY.md`（僅不存在時） |
| L1+L2 骨架 | `src/templates/local/COMPONENT_MAP.md.tmpl` | `COMPONENT_MAP.md`（僅不存在時） |
| README 頂端區塊 | `src/templates/local/README_HEADER.md.tmpl` | `README.md` 頂端插入 |
| 交接手冊 | `src/templates/local/HOWTO.md.tmpl` | `_handover/HOWTO.md`＋空目錄 `_handover/snapshots/` |

## 給 agent 的任務說明

1. **先偵測後動手**：列根目錄檔案，查 `AGENTS.md` 有無 `Playbook-Version`，判分支 A／B／C。
2. **`AGENTS.md` 整份覆蓋、`LLM_MEMORY.md` 只追加、其餘防禦性合併**（合併前展示變更取得同意）。
3. **狀態禁虛構**：只來自真實檔案與 user 口述；時間取本輪系統 metadata（須含 HH:MM，否則跑指令），禁推算。
4. **階段必問**：plan／build／maintain 由 user 宣告。

---

## 執行步驟

### Step 1. 偵測與判定

- 列根目錄全部檔案（含隱藏，`AGENTS.md`、`README.md`、`LLM_MEMORY.md`、`COMPONENT_MAP.md`、`_handover/`）存在與大小；`AGENTS.md` 存在則讀 `Playbook-Version`。
- **偵測到其他版本控制或交接機制在運作 → 停手回報**（兩套平行互不知情），user 裁決前不改。
- 判定：**A 全新**（空目錄或僅無實質內容檔）；**B 現有**（有實質 code／依賴檔／結構，`AGENTS.md` 若有無版號）；**C 升級**（帶 `Playbook-Version`）。判不出 → 問 user。`AGENTS.md` 缺但 `LLM_MEMORY.md` 在＝中斷 → 回報並依 B 續做，保留既有 `LLM_MEMORY.md`。

---

### 【分支 A：全新專案】

- **A-Step 1 憲法**：複製 `AGENTS.md.tmpl` → `AGENTS.md`（逐 byte，含 `Playbook-Version`／`Playbook-Variant: local` 兩行；禁填寫增刪，專案脈絡與快照額外排除寫 `COMPONENT_MAP.md`）。
- **A-Step 2 轉接頭**：複製 `CLAUDE.md.tmpl`／`GEMINI.md.tmpl`。工具入口：Codex／Antigravity 原生讀 `AGENTS.md`；Claude Code／Gemini CLI 走轉接頭；Cursor 放 `.cursor/rules/`；不支援 `@` import 者全文同步並記 `COMPONENT_MAP.md`；本地小視窗／CLI 外掛限制放啟動 script 或轉接頭外掛，**禁改各倉 `AGENTS.md`**，轉接頭禁覆寫／放寬紅線（§4）。
- **A-Step 3 記憶**：複製 `LLM_MEMORY.md.tmpl`，A 區：目前階段 `plan`；上一次交接快照 `無（尚未建立第一份快照）`；進行中任務 `初始化專案與 AI Agent 工作流`；最後更新＝系統時間實際輸出。複製 `COMPONENT_MAP.md.tmpl`：填〈六十秒〉；〈專案環境〉build／test／code 慣例填「無（新專案，待後續規劃）」，快照額外排除填「無」。
- **A-Step 4 README**：無 → 以 `README_HEADER.md.tmpl`＋專案名建立；有 → 僅頂端插入。YAML front matter（`---`）開頭 → 插在其結束 `---` 之後。
- **A-Step 5 交接機制**：複製 `HOWTO.md.tmpl` → `_handover/HOWTO.md`，建空 `_handover/snapshots/`；依 HOWTO〈一、建立交接快照〉**實跑一次**（階段 `plan`、描述「初始化 AI agent 工作流」），確認 `_handover/` 自身未被複製進去。
- **A-Step 6 驗收**：列建立檔案＋首份快照目錄名。

---

### 【分支 B：現有專案防禦導入】

- **B-Step 1 盤點**：回報六檔＋`_handover/` 存在與大小，說明處理方式。
- **B-Step 2 憲法**：不存在 → 同 A-Step 1。已存在 → **整份覆蓋，無合併／改寫／例外欄位**；覆蓋前先搬遷：①舊檔依專案而異之 build／test／code 慣例（常見 §5）→ `COMPONENT_MAP.md`〈專案環境〉；②模板外自訂規則**原文完整存 `_handover/OVERRIDDEN_RULES.md`**（日誌會被封存壓縮，不可只寫日誌），〈交接日誌〉註明已存，驗收提醒 user 檢視；不因此改為合併。
- **B-Step 3 轉接頭**：不存在 → 建立；已有實質內容 → 先搬入 `COMPONENT_MAP.md`（或 user 指定段落），確認後改單行 import。
- **B-Step 4 記憶**：
  * `LLM_MEMORY.md` 不存在 → 複製模板；上一次交接快照填 `無（尚未建立第一份快照）`；進行中任務／阻塞點／目前階段問 user；散落 TODO／規劃 → 問 user 是否摘要（短期 → B2；中／長期 → `COMPONENT_MAP.md` L1，須 user 定案）。
  * 已存在 → **全保留，禁依模板重建或改寫**；A 區原值不動（禁把進行中任務改成「導入 Playbook」）；只在〈交接日誌〉最上方追加 1 筆。
  * `COMPONENT_MAP.md` 不存在 → 複製骨架；已存在 → 保留已填值，補 `層級: L1+L2` 與缺節（L1 重組須 `plan`）。優先填 B-Step 2 搬來值；空缺 build／test／code 慣例**讀檔或實測確認**後填（純筆記填「無」）：

| 偵測檔 | 常見 build / test 指令 |
|-|-|
| `package.json` | 讀 `scripts`（`npm run build`／`npm test`） |
| `pyproject.toml`／`requirements.txt` | `pytest`／`ruff`／`python -m unittest` |
| `Makefile`／`CMakeLists.txt` | 讀 target（`make`／`make test`／`ctest`） |
| `Cargo.toml` | `cargo build`／`cargo test` |
| `go.mod` | `go build ./...`／`go test ./...` |
| `.github/workflows/*.yml` | 讀 CI steps |

  * **快照額外排除項目**：列體積大且可重建之產物（`node_modules/`、`target/`、`Library/`、`build/`、`dist/`、`.venv/`、`__pycache__/`），無填「無」。
  * `ARCHIVE.md` 已存在 → 補 `層級: L4 冷封存`（無則不建空檔）；`> 16 KB` 維護檔頭 `## 0. 索引總表`（置編碼聲明及 `[!NOTE]` 後、首章節前，最新在上，任何來源搬入皆表頂補 1 行）：`<!-- 格式：- YYYY-MM-DD[～MM-DD]｜#標籤1 #標籤2｜錨點：`標題或首句原文`｜極簡摘要(<=40字) -->`（事件日、2～5 個同義 `#標籤`、15～25 字獨特原文錨點禁死行號、`<= 40` 字摘要）。**既有大檔一次性補建**：輕量小模型唯讀整檔、只輸出索引塊禁重寫 → 插入 → 與最新快照比對驗**刪減行數 `0`**。
- **B-Step 5 README**：僅頂端插入（front matter 例外同 A-Step 4）；混有規劃／狀態／待辦 → 搬入 `LLM_MEMORY.md` 並回報。
- **B-Step 6 交接機制**：同 A-Step 5；已有 `_handover/` → 先回報由 user 裁決，禁覆蓋。實跑一次（階段填 user 宣告、描述「導入 AI agent 工作流」）：首份快照＝導入前基準點（預期行為）；檢查 `_handover/`、額外排除項目、敏感檔皆未被複製。
- **B-Step 7 驗收**：列建立／修改檔與內容、基準快照目錄名；有 `_handover/OVERRIDDEN_RULES.md` 須明確提醒 user 檢視。

---

### 【分支 C：版本升級】

#### C-Step 1. 版本比對

- **先比變體**：`online` → **立即停手回報**（機制整套不同，改用 Online Playbook）；無標記（v1）→ 依 §2 交接機制（快照資料夾 vs commit）判定並回報依據，user 確認再續。**禁跨變體比版號**（local 目前 v15、online 目前 v22）。
- 帶版號但條文明顯非本 Playbook（交接機制非 `_handover/` 快照）→ **停手回報**，未確認不改。
- 版本相同 → 回報已最新，結束不改。

#### C-Step 2. 列待套用異動

- 依 `CHANGELOG_LOCAL.md` 列 N+1～最新異動，逐條說明影響。牽涉 `AGENTS.md` 者合為單一項「整份覆蓋至最新」；**跨 v14→v15 時**，該項與「記憶遷移 ①～④」綁為**單一不可拆選項**。展示清單讓 user 勾選，可跳過。

#### C-Step 3. 套用

- **升級前快照**：依 HOWTO〈一〉建立（一般升級階段填 `maintain`；v14→v15 填 `plan`），描述「升級 Playbook 前的基準點」——唯一還原點。
- **v14→v15 記憶遷移（非純憲法同步，D45 免寫記憶不適用）**：
  1. 先確認目前階段為 `plan`（非 → 請 user 切換，停手）；① 以「中期目標」「長期目標」標題認區，缺漏、多重符合或合併標題（如「短／中／長期目標」，須先拆）→ 暫停並維持原版號；只有佔位（`無`／`（目前無）`）視為空內容。
  2. 四步：①搬 `LLM_MEMORY.md` 中／長期目標 → `COMPONENT_MAP.md`〈專案根本法〉；②`COMPONENT_MAP.md` 各條歸 L1／L2（L2 含快照額外排除）；③標 `層級:`（`ARCHIVE.md` 存在才標 L4；無則只核對另兩檔，不建空檔）；④跨專案通用坑標 `#職人候選`。
  3. **②④ 語意確認**：對照升級前快照逐項記結果及依據於交接日誌「驗證方式」：②原條目／範圍 → L1／L2 目的錨點（無可填不適用並註範圍）；④已核查範圍與 `#職人候選` 錨點（查無才填不適用並註範圍）。未處理／無法判定／證據不足 → 暫停。
  4. 以升級前快照比對逐項核對 ①～④；重跑沿用同一快照確認已搬與待搬（禁重複搬移）。全部完成才複製 `AGENTS.md.tmpl` 更新至 v15；比對不明、未完成、失敗或取消皆暫停並維持原版號。改 `COMPONENT_MAP.md` 觸發 §2.1 審閱。
- **覆蓋 `AGENTS.md`**：同 B-Step 2「已存在」（含兩件搬遷）。**跨 v14→v15 時只能在上列遷移第 4 步收尾驗畢後做**；未切 `plan` 或 ②④ 未確認即覆蓋＝版號提前升，禁。
- **其他選定項**各自套用；涉 `HOWTO.md` 比照 B-Step 6。
- **純憲法同步免寫記憶（D45）**：僅覆蓋 `AGENTS.md`（或補單行轉接頭）→ 保留升級前快照即可，免改 `LLM_MEMORY.md`、免標待審。**v14→v15 不適用**。其餘只在〈交接日誌〉追加，A 區禁改寫。
- 既有 `ARCHIVE.md > 16 KB` 缺索引 → 依 B-Step 4 補建（驗刪減 `0`）。
- **版號**：覆蓋即自帶最新；user 跳過 → **禁**改標記。

#### C-Step 4. 驗收

- 跳過項目記入〈交接日誌〉；列修改檔與內容；回報升級前快照目錄名（回退用）。
