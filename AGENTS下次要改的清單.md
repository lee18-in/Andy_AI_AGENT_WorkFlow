> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

# AGENTS 下次要改的清單（Online v13 ／ LOCAL v7 草案）

> **狀態**：草案（2026-11-18 依使用者討論拍板撰擬）。**尚未套用**至 `AGENTS.md`、`src/AI_AGENT_Playbook_Online.md` 與 `src/AI_AGENT_Playbook_LOCAL.md`。
>
> **用法**：核對下方「條文逐字草案」無誤並獲使用者通知開工後，再依本檔實際改寫憲法與兩份 Playbook；改完後清空或標記為已落地。`憲法候選議題-宣告未驗證.md` 是已結案事證，非本清單；2026-10-28 九條已於 Online v12／LOCAL v6 落地清空。

---

## 一、本輪擬改動摘要（哪一節｜改成什麼｜為什麼）

### 要修正

- §0〈接手環境自檢〉（僅 Online）｜`core.hooksPath` 為空值時，先確認 repo 根目錄存在 `scripts/hooks/` 再啟用；若目錄不存在**勿設空路徑**，改於〈地雷警告〉註明尚未安裝 hook｜防止無 hook 倉庫被寫入無效路徑造成「假啟用」（2A）
- §2.1〈Review Loop〉（Online／LOCAL 同步）｜將 `COMPONENT_MAP.md` 移出免審清單，免審收斂為 3 檔（`LLM_MEMORY.md`、`README.md`、`ARCHIVE.md`）；動到 `AGENTS.md`、`COMPONENT_MAP.md`、外移知識子檔、議案清單與程式碼／交付物一律觸發審閱｜堵住純聊天聊錯直接沉澱長期記憶無複核之漏洞，並為 `COMPONENT_MAP.md` 瘦身提供把關（4＝M1）
- `Step 1`、`B-Step 1` 與模板 5（Online／LOCAL 同步）｜掃描回報清單與 `README.md` 頂端註解補列 `COMPONENT_MAP.md`｜補齊三層架構必備檔案，對齊本倉 `README.md`（5A）
- 模板 1 存檔聲明（Online／LOCAL 同步）與 Online 模板 2〈D. 已封存結論〉｜模板 1 移除舊 monorepo 名稱 `Development_Learning_Notes` 改為泛用描述（保留 `⚠️ 本檔為模板` 相容測試）；Online 模板 2 L356「總結封存」改為「交接日誌」壓縮搬入｜清除拆倉殘留與古早錯字（5A）

### 要新增

- §0〈三份檔案的分工〉＋〈防膨脹維護〉（Online／LOCAL 同步）｜補寫入紀律（`COMPONENT_MAP.md` 僅存已驗證事實與已定案決策，未定案討論不得寫成定論），並為 `COMPONENT_MAP.md` 設 **16 KB** 容量門檻與三向分流（失效歷史進 `ARCHIVE.md`、有效長明細外移按需子檔、主檔留核心紅線與一句精確指路）｜解決「永不封存」致長命專案爆窗／限流，並從源頭擋住未定案猜想冒充定論（1A＋4 寫入紀律）
- §2〈交接協定〉（僅 Online）｜新增「Git 同步衝突處理」完整防呆精簡版（小衝突自動解、大量衝突 >3 檔或單檔 >3 處禁機械覆蓋、優先 `:1:/:2:/:3:` 或 `/tmp/` 用完刪、記憶檔合併保序、優先 `merge`、業務二選一或 `AGENTS.md` 衝突停手問使用者）｜避免機械覆蓋、暫存檔污染工作樹或記憶時序毀損（3A）

### 要刪除

- （無）

---

## 二、憲法與模板條文逐字草案

### 草案 1（1A ＋ 4 寫入紀律）：§0〈三份檔案的分工〉＋〈防膨脹維護〉（Online／LOCAL 同步）

**1. 〈三份檔案的分工〉表格末列與其後說明段，擬改為**：

```markdown
| 檔案 | 存什麼 | 特性 |
|---|---|---|
| `AGENTS.md`（本檔） | 規則 | 不變 |
| `LLM_MEMORY.md` | **會衰減的**：目前狀態、下一步、交接事件流水帳 | 隨時間失效，日誌會被封存 |
| `COMPONENT_MAP.md` | **不衰減的**：專案結構與跨模組契約、決策與否決理由、環境隱性條件、驗證台帳 | 長期有效，超標須精煉外移 |

`COMPONENT_MAP.md` 與 `LLM_MEMORY.md` 皆以**本檔所在目錄**為準（同 §4）。每次接手時三份都要讀；`COMPONENT_MAP.md` 開頭須有〈六十秒進入狀況〉（缺則補上），且**僅存已驗證事實與已定案決策，未定案討論不得寫成定論**。若該檔不存在，先確認是**本檔所在目錄**真的沒有，再建立含〈六十秒進入狀況〉的空殼，然後讀。
```

**2. 〈防膨脹維護〉擬改為**（新增第四點，其餘條文維持原樣）：

```markdown
### 防膨脹維護

- **〈交接日誌〉區塊超過 10 KB 時**，將最舊條目壓縮成摘要移入〈已封存結論〉，直到低於門檻。以**位元組**為準而非筆數：膨脹來自單筆字數，少數長條目即可超過十幾筆短條目總和。
- **封存任何條目前**，先確認其不衰減知識已寫入 `COMPONENT_MAP.md`。依下方分流規則，寫入時即應分流；若前人未分流，封存者須補萃取後再封存，不得直接丟棄。
- 〈已封存結論〉過長時，整段搬至**本檔所在目錄的** `ARCHIVE.md`（不在強制閱讀清單，需要才查）。
- **`COMPONENT_MAP.md` 超過 16 KB 時**，須進行精煉維護，將過長內容分流至門檻以下（核心紅線不可硬刪）：
  * **已失效／被取代之歷史**（已拆除架構、過期台帳）→ 移入本檔所在目錄的 `ARCHIVE.md`。
  * **仍有效但冗長之明細**（完整欄位表、大型規格契約、長驗證紀錄）→ 外移至本檔所在目錄的按需子檔（如 `docs/`），**嚴禁混入專存失效歷史的 `ARCHIVE.md`**。
  * **主檔必留**：〈六十秒進入狀況〉、核心契約與環境紅線，以及外移子檔的一句精確指路（路徑＋範圍）；禁止為湊字數刪成模糊結論，亦禁止過度拆碎害日常任務反覆翻找。
- **此項不綁定階段**：任何 agent 在任何階段發現超標皆須順手處理，不得推託。
```

---

### 草案 2（2A）：§0〈接手環境自檢〉（僅 Online）

**擬替換 Online §0 原「接手環境自檢」條文**：

```markdown
- **接手環境自檢**：每次接手時執行 `git config --get core.hooksPath`；若為空值，先確認 repo 根目錄存在 `scripts/hooks/` 再執行 `git config core.hooksPath scripts/hooks` 與 `chmod +x scripts/hooks/*` 啟用，並在當次交接日誌〈地雷警告〉記一筆（若該目錄不存在，**勿設空路徑**，改於〈地雷警告〉註明尚未安裝 hook；凡獨立成新條目皆視同追加，須先走〈待審下壓保護〉）。若已為其他非空值（如 Cursor Cloud Agent 的 `agent-hooks`），不要改成 `scripts/hooks`；`chmod` 失敗不中斷接手，皆不必每輪問使用者。
```

---

### 草案 3（3A）：§2〈交接協定〉Git 同步衝突處理（僅 Online）

**擬插於 Online §2 末條「未經使用者明確指示：禁止 push…」之前**：

```markdown
- **同步衝突處理**：同步遠端／分支遇衝突時，小規模且無語意歧義的衝突可自動解決；**大量衝突**（衝突檔 > 3 個，或單檔衝突區塊 > 3 處／語意交錯）禁止以 `--ours`／`--theirs` 機械整檔覆蓋，須先完整讀過雙方脈絡再語意合併，並於〈交接日誌〉記錄合併方式與驗證：
  * **檢視與暫存**：優先以 Git stage 索引（`git show :1:`/`:2:`/`:3:<路徑>`）對照；若須另存檔案比對，一律寫入工作樹外的系統暫存目錄（如 `/tmp/`）並於合完刪除，**禁止留在工作樹**（防 `[takeover]` 誤提交或外洩）。
  * **工作流記憶檔合併**：`LLM_MEMORY.md` 保留雙方〈交接日誌〉條目並依時間戳降序重排（未結案待審依下壓保護抄入〈阻塞點〉）；`COMPONENT_MAP.md` 保留雙方有效條目並去重。
  * **方式與紅線**：同步優先用 `merge`（解衝突後手動 commit 仍受 `pre-commit` 與 §3 約束）；若採 `rebase` 致交接基準 hash 失效，依前述「hash 不存在」規則處理。凡涉**業務邏輯二選一**或 **`AGENTS.md` 衝突**，禁止擅自裁決，須列出差異停手請使用者決定；合併後未經指示仍禁止 push。
```

---

### 草案 4（4＝M1）：§2.1〈Review Loop〉免審範圍收斂為 3 檔（Online／LOCAL 同步）

**Online 版 §2.1 前兩點擬改為**（其餘條文維持原樣）：

```markdown
- 若本次 commit 異動到 `LLM_MEMORY.md`、`README.md`、`ARCHIVE.md` 以外的檔案（含程式碼、設定、`AGENTS.md`、`COMPONENT_MAP.md`、外移知識子檔與議案清單等），不加 commit 標籤、不設獨立欄位，直接在〈交接日誌〉本筆條目寫清楚：「完成了什麼」具體描述改了什麼、為何改（僅留一行，「為什麼這樣決定」進 `COMPONENT_MAP.md`）；「下一個 agent 該做什麼」開頭明確寫「本次改動需要審閱：<具體要檢查什麼／風險點>」。§0 已強制先讀交接日誌，不必疊加標記。
- 純粹更新 `LLM_MEMORY.md`／`README.md`／`ARCHIVE.md` 不必寫「需要審閱」。
```

**LOCAL 版 §2.1 前兩點擬改為**（其餘條文維持原樣）：

```markdown
- 若本次交接異動到 `LLM_MEMORY.md`、`README.md`、`ARCHIVE.md` 以外的檔案（含程式碼、設定、`AGENTS.md`、`COMPONENT_MAP.md`、外移知識子檔與議案清單等），直接在〈交接日誌〉本筆條目寫清楚：「完成了什麼」具體描述改了什麼、為何改（僅留一行，「為什麼這樣決定」進 `COMPONENT_MAP.md`）；「下一個 agent 該做什麼」開頭明確寫「本次改動需要審閱：<具體要檢查什麼／風險點>」。
- 純粹更新 `LLM_MEMORY.md`／`README.md`／`ARCHIVE.md` 不必寫「需要審閱」。
```

---

### 草案 5（5A）：Playbook 導入步驟與模板 4 處錯漏修補（Online／LOCAL 同步）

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
5. **（正式升版同步檢查點）**：屆時動手升版時須同步更新文首版號、`Playbook-Version`（Online `13`／LOCAL `7`）、`C-Step 1` 內文版號範例（Online L153／LOCAL L168）、文末〈版本紀錄〉、本倉 `AGENTS.md` 與 `README.md`。

---

## 三、延後討論與擱置項目（尚未定案，不入本輪升版）

### 延後討論之舊議案（2026-11-18 裁示：6 暫緩）

- **D 區：引入建置微迴圈（Micro-Loop）規範** — 暫保留原狀，日後再議（待確認是否不入通用憲法或僅作程式碼倉可選原則）。
- **D 區：補充 Playbook B-Step 2 掃描對照表** — 暫保留原狀，日後再議（實況掃描屬 `B-Step 4`；待確認是否需再補技術棧對照表）。
- **E 區：支援多 LLM 生態的分化規則** — 暫保留原狀，日後再議（待確認是否僅放轉接頭／啟動器而非寫進憲法本體）。
- **新增第 4 份文件紀錄專案建議上下文窗口** — 暫緩不處理，日後有需求再議（本輪先由草案 1 控制 `COMPONENT_MAP.md` 16 KB 上限）。

### 擱置／暫不開工項目（2026-11-18 裁示：7 先不開工）

- **正式落實 Online v13／LOCAL v7 升版**：待使用者檢視本草案並通知開工後再修改 `AGENTS.md` 與 `src/`。
- **本獨立倉工程整備**：
  1. 補裝本倉 `scripts/hooks/pre-commit`、`scripts/hooks/commit-msg` 與 `.gitattributes`（`scripts/hooks/* text eol=lf`）並啟用 `core.hooksPath`。
  2. 修復 `tests/run_e2e_playbook_tests.sh` 拆倉遺留路徑（L11–15／L39 寫死 `AI_AGENT_WorkFlow/src/...`）與 `python`／`python3` 相容問題，以及更新 `COMPONENT_MAP.md` §0／§1 舊 monorepo 目錄說明。
