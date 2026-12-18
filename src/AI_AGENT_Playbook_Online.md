> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.
> 幫忙依照下面playbook 安裝或更新到目前目錄下
> 做完後不要問我要不要繼續短期計畫 先幫我 自動 commit 和 push

# 導入指南：將多 agent 工作流套用到專案（通用版）

> Playbook 版本：**v22**／變體：**online**（目標專案用 git）；版本紀錄見同 dir `CHANGELOG_Online.md`（僅分支 C 版差比對時讀）。
> 變體版號各自獨立，禁與 LOCAL 比大小。
> 用法：本檔＋模板 dir 交 LLM agent（Claude Code／Codex／Gemini CLI／Antigravity），指定目標專案根目錄執行。

## 模板對照（實體檔，直接指令複製；禁 LLM 重吐全文或 regex 擷取）

> 路徑以 Playbook 來源倉為準；skill 安裝副本改 `<SKILL_DIR>/templates/...`。`.tmpl` 副檔名防誤判為工作流（不成對錨點、IDE 不載入）；檔案本身即逐 byte 生效全文，無警語行。

| 用途 | 來源 | 目標 |
|-|-|-|
| 憲法 | `src/templates/online/AGENTS.md.tmpl` | `AGENTS.md`（整份覆蓋） |
| 轉接頭 | `src/templates/online/CLAUDE.md.tmpl`、`src/templates/online/GEMINI.md.tmpl` | `CLAUDE.md`、`GEMINI.md` |
| L3 工作記憶 | `src/templates/online/LLM_MEMORY.md.tmpl` | `LLM_MEMORY.md`（僅不存在時） |
| L1+L2 骨架 | `src/templates/online/COMPONENT_MAP.md.tmpl` | `COMPONENT_MAP.md`（僅不存在時） |
| README 頂端區塊 | `src/templates/online/README_HEADER.md.tmpl` | `README.md` 頂端插入 |
| Git Hooks | `scripts/hooks/pre-commit`、`scripts/hooks/commit-msg` | 同路徑（skill：`<SKILL_DIR>/templates/online/hooks/*`） |

## 給 agent 的任務說明

1. **先偵測後動手**：列根目錄檔案，查 `AGENTS.md` 有無 `Playbook-Version`，判分支 A／B／C。
2. **`AGENTS.md` 整份覆蓋、`LLM_MEMORY.md` 只追加、其餘防禦性合併**（合併前展示變更取得同意）。
3. **狀態禁虛構**：`LLM_MEMORY.md` 初始狀態只來自真實 git 紀錄與 user 口述；時間取本輪系統 metadata（須含 HH:MM，否則跑指令）。
4. **階段必問**：plan／build／maintain 由 user 宣告。

---

## 執行步驟

### Step 1. 偵測與判定

- 列根目錄全部檔案（含隱藏：`.git`、`AGENTS.md`、`README.md`、`LLM_MEMORY.md`、`COMPONENT_MAP.md`）存在與大小；`AGENTS.md` 存在則讀 `<!-- Playbook-Version: N -->`。
- **巢狀判定**：往上層查 `AGENTS.md`／`LLM_MEMORY.md`。有 → 回報層級與版本；聲明只作用於指定目錄、不讀上層規則替代、不改上層；分支判定只看指定目錄；完成後依 §4 各自交接。
- 判定：
  * **A 全新**：空目錄或僅 Git 初始化檔（`.git/`、`.gitignore`、空 `README.md`）。
  * **B 現有**：有實質 code／依賴檔／結構，且 `AGENTS.md`（若有）無 `Playbook-Version`。
  * **C 升級**：`AGENTS.md` 帶 `Playbook-Version`。
- 判不出（僅寫滿的 README、僅 `docs/`）→ 問 user。`AGENTS.md` 缺但 `LLM_MEMORY.md` 在＝前次導入中斷 → 回報並依 B 續做，保留既有 `LLM_MEMORY.md`。

---

### 【分支 A：全新專案】

- **A-Step 1 憲法**：複製 `AGENTS.md.tmpl` → `AGENTS.md`（逐 byte，含 `Playbook-Version`／`Playbook-Variant` 兩行標記；禁填寫增刪，專案脈絡寫 `COMPONENT_MAP.md`）。
- **A-Step 2 轉接頭**：複製 `CLAUDE.md.tmpl`／`GEMINI.md.tmpl`（單行 `@./AGENTS.md`）。工具入口：Codex／Antigravity 原生讀 `AGENTS.md`；Claude Code／Gemini CLI 走轉接頭；Cursor 依需放 `.cursor/rules/`；不支援 `@` import 者全文同步並記 `COMPONENT_MAP.md`；本地小視窗／CLI 外掛限制放啟動 script 或轉接頭外掛，**禁改各倉 `AGENTS.md`**，轉接頭禁覆寫／放寬憲法紅線（§4）。
- **A-Step 3 記憶**：
  * 複製 `LLM_MEMORY.md.tmpl`；A 區填：目前階段 `plan`；交接基準 commit＝`git log -1 --format='%h %s'` 實際輸出（無 commit 填 `無 commit 紀錄`；導入 commit 後**禁**回改）；進行中任務 `初始化專案與 AI Agent 工作流`；最後更新＝現在時間。
  * 複製 `COMPONENT_MAP.md.tmpl`：填〈六十秒進入狀況〉；〈專案環境〉build／test／code 慣例填「無（新專案，待後續規劃）」；〈專案根本法〉待 user 定案再填（`[plan]`）。
- **A-Step 4 README**：無 → 以 `README_HEADER.md.tmpl`＋專案名建立；有 → 僅頂端插入該區塊。**例外**：開頭為 YAML front matter（`---`）→ 插在 front matter 結束 `---` 之後。
- **A-Step 5 Hooks**：未 `git init` 先初始化；複製 `scripts/hooks/{pre-commit,commit-msg}`，`git config core.hooksPath scripts/hooks`；類 Unix `chmod +x`；**必做** `.gitattributes` 追加 `scripts/hooks/* text eol=lf`（CRLF 使 Debian／Ubuntu dash `exit 2`，每筆 commit 皆掛且 §4 禁 `--no-verify` → 死鎖；Git Bash 容忍 `\r`，Windows 測不出）。hook 原文安裝免改：對每個異動檔往上找最近「同時有 `AGENTS.md`＋`LLM_MEMORY.md`」之目錄判管轄，monorepo 子目錄亦正確。
- **A-Step 6 驗收**：列建立檔案；提醒 user 以 `[plan] 初始化 AI agent 工作流` commit（§2 未經指示禁 push）。

---

### 【分支 B：現有專案防禦導入】

- **B-Step 1 盤點**：回報六檔存在與大小，說明處理方式（覆蓋／追加／合併或建立）。
- **B-Step 2 憲法**：
  * 不存在 → 同 A-Step 1。
  * 已存在 → **整份覆蓋，無合併、無改寫、無例外欄位**。覆蓋前先搬遷（完成才覆蓋）：①舊 `AGENTS.md` §5「專案技術脈絡」已填值（v2 前）→ `COMPONENT_MAP.md`〈專案環境〉；②模板外自訂規則 → 於〈交接日誌〉本次條目摘錄重點，記 `git log -1 --format='%h' -- AGENTS.md`（最後動到 `AGENTS.md` 之 hash，非 HEAD），日後 `git show <hash>:AGENTS.md` 可取回；舊檔未曾 commit（指令無輸出）→ 先請 user commit 再續。驗收時提醒 user 檢視；不因此改為合併。
- **B-Step 3 轉接頭**：不存在 → 建立；已有實質內容 → 先搬入 `COMPONENT_MAP.md`（或 user 指定段落），經確認再改單行 import。工具入口分化同 A-Step 2。
- **B-Step 4 記憶**：
  * `LLM_MEMORY.md` 不存在 → 複製模板；交接基準 commit 填 `git log -1 --format='%h %s'`（導入後禁回改）；進行中任務／阻塞點／目前階段問 user；既有散落 TODO／規劃文件 → 問 user 是否摘要入 B 區（短期 → B2；中／長期 → `COMPONENT_MAP.md` L1，須 user 定案）。
  * 已存在 → **全保留，禁依模板重建或改寫**：A 區原值不動（禁把進行中任務改成「導入 Playbook」）；**唯一例外**欄位遷移：舊「最新 commit」欄改名「交接基準 commit」並填當下 `git log -1 --format='%h %s'`；只在〈交接日誌〉最上方追加 1 筆記本次導入（含 B-Step 2 摘錄）。
  * `COMPONENT_MAP.md` 不存在 → 複製模板骨架；已存在 → 保留已填值，依 v22 分層補 `層級: L1+L2` 與缺節（同分支 C 遷移 ②③，L1 重組須 `[plan]`）。優先填 B-Step 2 搬來之舊 §5／舊 E 區值；空缺之 build／test／code 慣例依下表**讀檔或實測確認**後填（純筆記／文件專案填「無」）：

| 偵測檔 | 常見 build / test 指令 |
|-|-|
| `package.json` | 讀 `scripts`（`npm run build`／`npm test`） |
| `pyproject.toml`／`requirements.txt` | `pytest`／`ruff`／`python -m unittest` |
| `Makefile`／`CMakeLists.txt` | 讀 target（`make`／`make test`／`ctest`） |
| `Cargo.toml` | `cargo build`／`cargo test` |
| `go.mod` | `go build ./...`／`go test ./...` |
| `.github/workflows/*.yml` | 讀 CI steps |

  * `ARCHIVE.md` 已存在 → 編碼聲明下補 `層級: L4 冷封存`（無則不建空檔）；`> 16 KB` 須維護檔頭 `## 0. 索引總表`（置於編碼聲明及 `[!NOTE]` 區塊後、首個封存章節前，最新在上；任何來源搬入皆於表頂補 1 行）：格式 `<!-- 格式：- YYYY-MM-DD[～MM-DD]｜#標籤1 #標籤2｜錨點：`標題或首句原文`｜極簡摘要(<=40字) -->`——事件日（補舊檔缺年份）、2～5 個跨版本同義 `#標籤`、錨點取 15～25 字獨特原文（禁死行號）、摘要 `<= 40` 字。**既有大檔一次性補建**：派輕量小模型唯讀整檔、**只輸出索引文字塊、禁重寫原檔** → 插於前述位置 → `git diff -- ARCHIVE.md` 驗**刪減行數 `0`**。
- **B-Step 5 README**：僅頂端插入 `README_HEADER.md.tmpl`（front matter 例外同 A-Step 4）；README 混有規劃／狀態／待辦 → 搬入 `LLM_MEMORY.md` 對應區並回報。
- **B-Step 6 Hooks**：同 A-Step 5（既有 `.gitattributes` 只追加該行）。既有自訂 `core.hooksPath` 或 `.git/hooks/` 腳本 → 回報衝突由 user 裁決，禁自行覆蓋。`.gitignore` 忽略 `LLM_MEMORY.md`（如 `*_MEMORY.md`）→ 先移出忽略清單再裝 hook，否則該目錄 commit 永久被擋。
- **B-Step 7 驗收**：列建立／修改檔與內容；提醒 user 以 `[plan] 導入 AI agent 工作流` commit（禁 push）。

---

### 【分支 C：版本升級】

> 可用 skill `agent-workflow` 之 `workflow_upgrade.py`（預設 dry-run，`--apply` 寫入，`--finalize` 收尾）確定性執行；手動流程如下，**細節衝突以本節為準**。

#### C-Step 1. 版本比對

- **先比變體**：讀 `<!-- Playbook-Variant: -->`。`local` → **立即停手回報**（機制整套不同，改用 LOCAL Playbook）。無標記（v6 前）→ 依 §2 交接機制（commit vs 快照資料夾）判定並回報依據，user 確認再續。**禁跨變體比版號**（online 目前 v22、local 目前 v15，無可比性）。
- 再讀 `Playbook-Version: N` 對照本檔；相同 → 回報已最新，結束不改。

#### C-Step 2. 列待套用異動

- 依 `CHANGELOG_Online.md` 列 N+1～最新之異動，逐條說明影響檔案段落。
- 牽涉 `AGENTS.md` 者合為單一項「`AGENTS.md` 整份覆蓋至最新」（整份接受或跳過）。**跨 v21→v22 時**，該項與「記憶遷移 ①～④」綁為**單一不可拆選項**（整組同選或同跳過）。
- 展示清單讓 user 勾選，可跳過。

#### C-Step 3. 套用

- **v21→v22 記憶遷移（非純憲法同步，D45 免寫記憶不適用）**：
  1. **階段預檢**：執行與收尾皆須 `[plan]`（L1／LOCKED 重組會刪改鎖定行，非 `[plan]` 由 hook 檢2 擋，禁 `--no-verify`）。非 `plan` → 請 user 切 `plan`（script 回 `HOLD:NEED_PLAN`），停手。① 以「中期目標」「長期目標」標題認區（不依 B3／B4 編號）；缺漏、多重符合或合併標題（如「短／中／長期目標」，須先拆）→ `HOLD:L1_MIGRATE`，保留原檔與版號；只有佔位（`無`／`（目前無）`）視為空內容。
  2. **四步**：①搬 `LLM_MEMORY.md` 中／長期目標 → `COMPONENT_MAP.md`〈專案根本法〉；②`COMPONENT_MAP.md` 各條歸 L1（目標／架構／定案決策／例外條款／職人主題，LOCKED 包覆）或 L2（工具／指令／契約／地雷／台帳／子檔指路表）；③標 `層級:`（`COMPONENT_MAP.md` L1+L2、`LLM_MEMORY.md` L3；`ARCHIVE.md` 存在才標 L4，無則不建空檔）；④跨倉通用坑標 `#職人候選`。
  3. **②④ 語意確認**：對照遷移前條目範圍逐項記結果及依據，寫入本次交接日誌「驗證方式」（結果＋證據錨點摘要）。②回填原條目／範圍 → L1／L2 目的錨點（原區無條目可填不適用並註範圍）；④記已核查範圍與加 `#職人候選` 之錨點（查無才填不適用並註範圍）。未處理、無法判定或證據不足 → 暫停升版。
  4. **收尾**：以升級前 Git 版本與當前檔案比對，逐項確認 ①～④（①目的完整唯一、來源已移除；③層級與 L1／L2 骨架齊）全部符合，才複製 `AGENTS.md.tmpl` 更新版號。HOLD、失敗或取消皆維持原版號。script 版：遷移紀錄存目標 worktree Git 管理目錄，可中斷重跑；②④ 以 `--confirm` 寫入紀錄（含檔案雜湊），`--finalize` 驗畢才原子替換 `AGENTS.md`；確認後檔案變動須重做確認。
  5. 改 `COMPONENT_MAP.md` 觸發 §2.1 審閱。
- **覆蓋 `AGENTS.md`**：同 B-Step 2「已存在」（含兩件搬遷、確認已 commit、記 `git log -1 --format='%h' -- AGENTS.md`）；細節以 B-Step 2 為準。**跨 v21→v22 時只能在上列遷移第 4 步收尾驗畢後做**（script＝`--finalize --apply`）；先覆蓋＝版號提前升，禁。
- **其他選定項**各自套用；涉 hooks 比照 B-Step 6，以新版**整份覆蓋**舊 hook（v2 前舊版只認根目錄 `LLM_MEMORY.md`，子目錄工作流每筆 commit 被擋），**並同時補 `.gitattributes` 那一行**（獨立檔案，覆蓋腳本不會順帶做到）。hooks 依第 3 行 `# hook-rev: N` 獨立升級，與 Playbook 版號無關；帶標準簽名且 rev 落後者自動覆寫，自訂 hook 保留。
- **純憲法同步免寫記憶（D45）**：僅覆蓋 `AGENTS.md`（或補單行轉接頭）且未動 hooks／`.gitattributes`／其他檔 → 免改 `LLM_MEMORY.md`、免下壓待審、免逐倉重審（`git log -- AGENTS.md` 留歷程；目標倉 hook 尚舊版者首次同步新 hook 仍須寫記憶）。**v21→v22 不適用**。其餘情況只在〈交接日誌〉追加，A 區既有內容禁改寫（唯一例外：舊「最新 commit」欄遷移）。
- 既有 `ARCHIVE.md > 16 KB` 缺索引 → 依 B-Step 4 一次性補建（驗刪減 `0`）。
- **版號**：做了 `AGENTS.md` 覆蓋即自帶最新版號；user 跳過則**禁**改標記，下次 C-Step 1 仍偵測落後。

#### C-Step 4. 驗收

- 跳過項目記入〈交接日誌〉（版號已更新者下次不再列出，此紀錄為唯一線索）。
- 列修改檔與內容；沿用目標 `目前階段` 以 `[<stage>] 升級 AI agent 工作流至 Playbook vX` commit（v21→v22 為 `[plan]`）；禁升級器自切階段；禁 push。
