
幫我執行這份 Playbook 升級

# 導入指南：將多 agent 工作流套用到「現有專案」

> 用法：把本檔 playbook 全文貼給任何 LLM agent（Claude Code / Codex / Gemini CLI / Antigravity），
> 或讓 agent 直接讀本檔，並在目標專案的根目錄下執行。
> 新專案不需要本檔：直接整包複製 `NewProject/` 五個檔案即可。

## 給 agent 的任務說明

你要把下方〈附錄〉的五份模板導入使用者的現有專案。核心原則：

1. **先盤點，後動手**。動任何檔案前，先列出專案根目錄已存在哪些同名檔案，回報給使用者。
2. **不覆蓋**。已存在的檔案只能「合併」，合併前先展示變更內容取得同意。
3. **狀態不得虛構**。LLM_MEMORY.md 的初始狀態只能來自 git 紀錄與使用者口述，禁止自行推測填空。
4. **階段必問**。目前專案處於 plan / build / maintain 哪個階段，必須由使用者宣告，不得自行判斷。

## 執行步驟

### Step 1. 盤點

列出專案根目錄下 `AGENTS.md`、`CLAUDE.md`、`GEMINI.md`、`LLM_MEMORY.md`、`README.md` 的存在狀況與大小，回報後再繼續。

### Step 2. AGENTS.md（憲法層）

- 不存在 → 依附錄模板建立，並做兩件事：
  - 刪除開頭「⚠️ 本檔為模板」那一行（導入後即為正式生效版）。
  - 掃描專案實況（package.json / Makefile / pyproject.toml / CI 設定等），填寫 §5 的建置指令、測試指令、程式碼慣例。
- 已存在 → 逐條比對：既有規則與模板不衝突的併入，衝突的列表讓使用者裁決，不要自行取捨。

### Step 3. CLAUDE.md 與 GEMINI.md（轉接頭）

- 不存在 → 建立，內容僅一行：`@./AGENTS.md`
- 已存在且有實質內容 → 先把內容搬進 AGENTS.md §5（或使用者指定的段落），經使用者確認後再改成單行 import。

### Step 4. LLM_MEMORY.md（狀態層）

依附錄模板建立，A 區用真實資料初始化：

- 「最新 commit」填 `git log -1 --format='%h %s'` 的實際輸出。
- 「進行中任務」「阻塞點」「目前階段」向使用者提問後填入。
- 若專案已有散落的 TODO / 規劃文件，詢問使用者是否要摘要進 B 區目標清單。

### Step 5. README.md（人類向文件）

- 只在檔案最頂端插入下方模板的 HTML 註解引導，其餘既有內容一律不動。
- 若發現 README 裡混有規劃過程、狀態、待辦事項，將其搬到 LLM_MEMORY.md 對應區塊，並回報搬了哪些。

### Step 6. 驗收回報

列出本次建立與修改的檔案清單、各檔變更摘要，提醒使用者以
`[plan] 導入 AI agent 工作流` 為訊息自行 commit（依 AGENTS.md §2，未經指示不得 push）。

---

## 附錄：五份模板全文

> 權威版是 `NewProject/` 資料夾內的原檔；本附錄是為了讓本檔可單獨貼給任何 LLM 的內嵌副本。
> 改模板時先改 `NewProject/`，再同步回這裡；兩者不一致時以 `NewProject/` 為準。

### 模板 1：AGENTS.md

````markdown
# AGENTS.md — 所有 AI agent 的最高指令

> ⚠️ 本檔為模板：複製到實際專案後才生效。在 Development_Learning_Notes 筆記庫中僅為存檔，規則不適用於本庫。

## 0. 強制第一步

任何動作前，先讀 `./LLM_MEMORY.md` 取得目前狀態與交接日誌。
完成任何工作段落後，必須更新 `./LLM_MEMORY.md` 的〈交接日誌〉與〈目前狀態〉。

### 防膨脹維護（規劃階段 [plan] 負責）

- 〈交接日誌〉超過 20 筆時，將最舊條目壓縮成摘要移入〈已封存結論〉。
- 〈已封存結論〉過長時，整段搬至 `./ARCHIVE.md`（不在強制閱讀清單，需要才查）。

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
  先以 `[takeover] WIP: 接手時發現未提交變更` commit 保存現場,
  並在〈交接日誌〉記一筆地雷警告,再開工。
- 未經使用者明確指示:禁止 push、禁止 force-push、禁止改動遠端分支。

## 3. Commit 格式

`[階段] 動作簡述` 例:`[build] WIP: ADC 濾波參數化,尚缺單元測試`
階段標籤:`[plan]` `[build]` `[maintain]`,交接特例 `[takeover]`(見 §2)。

## 4. 邊界

- README.md 是人類向文件,禁止把規劃過程、狀態、待辦寫進去。
- 禁止修改本檔(AGENTS.md)除非使用者明確指示。

## 5. 專案技術脈絡(依專案填寫,保持精簡)

- 建置指令:
- 測試指令:
- 程式碼慣例:
````

### 模板 2：LLM_MEMORY.md

````markdown
# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

## A. 目前狀態(每次交接必更新)

- 目前階段: [plan / build / maintain 擇一;僅使用者可改]
- 最後更新: YYYY-MM-DD HH:MM / 當時階段: [plan / build / maintain]
- 最新 commit: <hash 前 7 碼> <訊息>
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

<!-- 範例格式,新條目複製此結構插入在本註解下方:

### YYYY-MM-DD HH:MM [plan / build / maintain 擇一] 使用工具: <agent 名稱>

- 完成了什麼:
- 下一個 agent 該做什麼:
- 地雷警告: 無
-->

## D. 已封存結論(自〈總結封存〉搬入,唯讀)
````

### 模板 3：CLAUDE.md（整檔一行）

````markdown
@./AGENTS.md
````

### 模板 4：GEMINI.md（整檔一行）

````markdown
@./AGENTS.md
````

### 模板 5：README.md 頂端插入區塊

````markdown
<!-- AI AGENTS: Read ./AGENTS.md first, then ./LLM_MEMORY.md.
     Do NOT write planning content into this file. -->
````

### Git Commit  此段可免除憲法級的 [未經指示我不會執行 push] 直接幫我 push

git add AGENTS.md CLAUDE.md GEMINI.md LLM_MEMORY.md README.md
git commit -m "[plan] 導入 AI agent 工作流"