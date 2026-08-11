# AGENTS.md — AI_AGENT_WorkFlow 工作規則

> 本專案本身是正常的開發專案，內部資料夾才是供他人導入的 playbook 工具包。
> 讀 LLM_MEMORY.md 取得目前階段與進度。

## 0. 強制第一步

任何動作前，先讀 `./LLM_MEMORY.md` 取得目前狀態與交接日誌。
完成任何工作段落後，必須更新 `./LLM_MEMORY.md` 的〈交接日誌〉與〈目前狀態〉。

## 1. 專案定位

**AI_AGENT_WorkFlow** — 多 agent 協作工作流的標準化工具開發專案

- 開發內容：Playbook 規則設計、導入指南、範本檔案、文件與工具
- 服務對象：Development_Learning_Notes 內其他子專案，以及外部需要多 agent 工作流的專案
- 交付物位置：
  - `src/AI_AGENT_Playbook_Online.md` — 線上版導入指南，適用**有在用 git** 的目標專案（歷程=commit、審閱=`git diff`、約束=Git Hook）
  - `src/AI_AGENT_Playbook_LOCAL.md` — 本地版導入指南，適用**完全不用 git** 的目標專案（歷程=`_handover/snapshots/` 快照、審閱=`diff -ru`、約束=`handover.sh`）
  - 註：「本地版」指的是不使用 git 的純本地檔案架構，不是「不接遠端的 git」。

## 2. 階段分工（依 LLM_MEMORY.md 之階段）

- **[plan]**: 評估 playbook 設計、蒐集導入反饋、規劃新機制
- **[build]**: 實裝新範本、修正 bug、更新導入文件、驗證完整流程
- **[maintain]**: 回應使用者問題、小幅改進、監控內部工具狀態

### 2.1 Review Loop（交接日誌審閱提示）

- 若本次 commit 異動到 `LLM_MEMORY.md`、`README.md` 以外的檔案（即實際程式碼/功能性內容，例如 `src/` 底下的兩份 Playbook），不加 commit 標籤、不設獨立欄位，直接在 `LLM_MEMORY.md`〈交接日誌〉本筆條目寫清楚：「完成了什麼」具體描述改了什麼、為何改；「下一個 agent 該做什麼」開頭明確寫「本次改動需要審閱：<具體要檢查什麼/風險點>」。
- 純粹更新 `LLM_MEMORY.md`/`README.md` 不必寫「需要審閱」。
- 接手的 agent 讀到最上方交接日誌條目寫著「需要審閱」時，交接後第一件事是先扮演 Code Reviewer，用 `git show`/`git diff` 檢視上一手異動，逐項核對該條目列出的檢查點，通過才能繼續原定工作；不通過不得自行修正，只記錄問題、停止推進新工作、等待使用者裁示。
- **禁止左手審右手**：寫下「需要審閱」該筆日誌與對應 commit 的那個 agent，不得在同一個對話/session 裡緊接著審閱自己剛寫的東西。若當下沒有其他工具或全新對話可以承接審閱，該 agent 必須在 commit 完成後**停手**，在交接日誌寫「等待新 session/新工具審閱」，提醒使用者開一個全新對話或換工具再審閱，不得為了省事直接自己審。

## 3. 邊界與禁區

- **禁止**：修改本檔 (AGENTS.md) 除非使用者明確指示
- **禁止**：未經測試直接改 `src/` 底下任一份 Playbook 內的文件與範本
  - 改動前先在外層沙箱目錄複製一份測試「導入流程」完整可用
- **禁止**：把導入專案的客戶反饋直接寫進範本，應先評估是否為通用模式再併入
- **禁止**：push 除非使用者明確指示
- **編碼與語言**：本專案所有系統文件、代碼註解、記憶檔（`LLM_MEMORY.md`）與交接日誌，預設統一採用 **UTF-8 編碼**與**繁體中文（Traditional Chinese）**。
- **Git Hook**：本 repo（`Development_Learning_Notes`）根目錄裝有 `scripts/hooks/pre-commit`、`scripts/hooks/commit-msg`（透過 `core.hooksPath` 啟用）。`commit-msg` 對整個 repo 生效，檢查 commit 訊息是否符合 §5 的 `[plan/build/maintain/takeover]` 標籤格式；`pre-commit` 只在這次 commit 有異動到 `AI_AGENT_WorkFlow/` 底下檔案時，才強制要求同時包含 `AI_AGENT_WorkFlow/LLM_MEMORY.md`（不影響 repo 內其他無關筆記的 commit）。未通過會被直接擋下，不得用 `--no-verify` 略過。

## 4. 技術脈絡

- **工具語言**：Markdown，簡單的文本配置（`@./AGENTS.md` import 語句）
- **版本管制**：git，開發檔與交付 Playbook 必須同步
- **測試/驗證**：改範本時需端對端測試「自通用 Playbook 導入 → 目標專案可以正常工作」
- **文件**：
  - 本專案規則 → AGENTS.md
  - 本專案進度 → LLM_MEMORY.md
  - 對外文件 → README.md + `src/` 底下的兩份 Playbook
 
## 5. Commit 格式

`[階段] 動作簡述`，例：
- `[plan] 評估多 LLM 支援的可行性`
- `[build] 更新 AI_AGENT_Playbook_Online.md 以支援全新專案自動判定 + 驗證導入流程`
- `[maintain] 修正通用專案導入指南的表述歧義`
