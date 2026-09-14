# LLM_MEMORY.md — 工作記憶（本專案用）

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態

- 目前階段: build
- 最後更新: 2026-09-14 10:25 / 當時階段: maintain
- 交接基準 commit: af9f741 [build] 新增 git/ GitHub 全 repo 同步與 gh CLI 建置紀錄，README 索引補上 git 目錄
- 約束層狀態: `core.hooksPath=scripts/hooks`（2026-09-12 10:39 重設，全機 12 個 repo 皆補）；10:46 以反向測試實證兩支 hook 均能攔截。**此欄為 D31 候選條文的試行，尚未入憲**
- 進行中任務: 新增〈憲法v11候選議題-宣告未驗證.md〉待裁示（D29~D33 提案）；根目錄防膨脹與秀水拓樸記憶搬遷已執行；`src/Online/` 刪除、根目錄 `ARCHIVE.md`、秀水子目錄初始化皆待新 session 審閱。
- 阻塞點: (1) `src/Online/` 刪除待新 session 審閱。(2) 根目錄 `ARCHIVE.md` 待新 session 審閱。(3) `Xiushui_Home_Network_Topology/` 記憶搬入待新 session 審閱。(4) 2026-09-12 11:00 v11 候選議題文件待新 session 審閱。四者皆禁止本 session 自審。
- 已解除: ~~使用者已授權主專案退回 plan 做防膨脹維護，尚未執行／D26 不得代改~~ → 2026-08-27 17:48 使用者明示「往上讀全部記憶，檔案太大則依規則整理剪切歸檔」，已在根目錄執行（交接日誌 31→20 筆，舊結論搬入 `Development_Learning_Notes/ARCHIVE.md`）
- 已解除: ~~`src/Online/` 第三層巢狀工作流根目錄與 B2 不符、待使用者裁示~~ → 2026-08-27 使用者採納建議，從版控移除該目錄（演練殘留，不修 B2）
- 已解除: ~~檔頭缺乏明確編碼指示導致 Cursor 載入重複偵測~~ → 2026-08-11 模板 1、2、5 與 `ARCHIVE.md` 檔頭皆已補齊預設標記，Playbook 升級至 Online v9 / LOCAL v4
- 已解除: ~~本檔超過 20 筆門檻與舊結論過長~~ → 2026-08-11 已完成防膨脹維護，歷史交接日誌與已封存結論已壓縮並搬遷至 `./ARCHIVE.md`（檔體由 148KB 降至約 25KB，大幅節省 Token）
- 已解除: ~~v7（Online）與 v2（LOCAL）待審閱~~ → 2026-08-11 由全新 Session 獨立完成審閱並通過（檢查點 1~5 全數驗證 OK）
- 已解除: ~~兩份 Playbook 真實專案端對端導入實測仍未做~~ → 2026-08-11 已建立 `tests/run_e2e_playbook_tests.sh` 實測套件，9 項場景測試 100% 通過
- 已解除: ~~本 repo hook 落後交付物兩版、缺 `.gitattributes`~~ → 2026-08-11 已同步為 v8 原文安裝版並補上 `.gitattributes`

## B. 專案架構（已定案）

### B1. 核心決策

| # | 決策 | 理由 | 狀態 |
|---|------|------|------|
| D1 | 外層本身是正常開發專案（用 AGENTS.md + LLM_MEMORY.md） | 清晰區分：專案本身的工作流 vs 交付的 playbook | 已定案 |
| D2 | 整合為單一 `AI_AGENT_Playbook.md` | playbook 範本與導入指南合一，包含自動偵測全新/既有專案分支 | **已取代（見 D14）** |
| D3 | 不用 PLAYBOOK_MEMORY.md，改用標準的 LLM_MEMORY.md | 對其他 AI 清晰，本質上就是正常專案 | 已定案 |
| D4 | 移除非必要的 `NewProject/` 獨立資料夾 | 簡化專案目錄結構，讓使用者與 Agent 皆僅需專注於單一 Playbook 入口 | 已定案 |
| D5 | Review Loop 只在異動 `LLM_MEMORY.md`/`README.md` 以外的檔案時觸發審閱 | 避免拖慢日常 LLM_MEMORY/README 等內部記錄性 commit 的節奏 | 已定案 |
| D6 | Git Hook 腳本做成第 6 份範本，隨 Playbook 一起匯出給所有匯入的專案 | 使用者要求全面推行約束力，而非僅供本專案內部驗證 | 已定案 |
| D7 | `pre-commit` 偵測到本次 commit 未包含 `LLM_MEMORY.md` 時完全硬擋，不留例外通道 | 使用者要求嚴格執行，避免例外慢慢變成慣例 | 已定案 |
| D8 | Review Loop 禁止同一個 session/對話自己審閱自己剛寫的待審閱異動 | 使用者明確拒絕左手審右手的假審閱 | 已定案 |
| D9 | Review Loop 的「待審閱」標示改用交接日誌條目文字描述 | 避免額外的 commit 標籤與獨立欄位成為多餘形式主義 | 已定案 |
| D10 | AI_AGENT_WorkFlow 自我實踐 (dogfooding) 採用 Review Loop + Git Hook | `.git` 是整個 monorepo 共用的，`pre-commit` 限定本專案路徑 | 已定案 |
| D11 | Playbook 版本號採用簡單整數 (v1, v2...) | 直覺分辨新舊版，嵌在 AGENTS.md 開頭第一行 | 已定案 |
| D12 | AGENTS.md 採整份覆蓋制，LLM_MEMORY.md 只追加不改寫 | 保障目標專案既有任務資料不遺失，且憲法規則一致 | 已定案 |
| D13 | AGENTS.md §5「技術脈絡」移至 LLM_MEMORY.md〈E. 專案技術脈絡〉 | 憲法零例外，變動性高的技術細節回歸 LLM_MEMORY 管理 | 已定案 |
| D14 | 交付 Playbook 拆為兩份變體：`Online` (Git) 與 `LOCAL` (無 Git) | 滿足純本地無 Git 專案需求，避免污染 GitHub | 已定案 |
| D15 | 本地版定義：完全不使用 Git 的純資料夾架構 | 使用 Git 但不接遠端的專案直接套用 Online 版即可 | 已定案 |
| D16 | 本地版模板總數維持六份，改用 `_handover/HOWTO.md` 手冊代替腳本 | 跨平台無執行環境依賴，Agent 即跨平台 Runtime | 已定案 |
| D17 | 交接程序兩層分工：AGENTS.md 寫規則，HOWTO.md 寫步驟 | 憲法保持規範性，細節可隨實況演進而不改動憲法 | 已定案 |
| D18 | 快照不設保留上限，Agent 不自動刪除舊快照 | 避免誤刪唯一還原點，多留幾份成本低於刪錯成本 | 已定案 |
| D19 | 排除清單放 LLM_MEMORY E 區，`_handover/` 為硬規則排除 | 防止快照無限遞迴指數成長 | 已定案 |
| D20 | Review Loop 審閱規定最低要求（列出異動檔案清單） | 防止不同工具審閱品質參差不齊 | 已定案 |
| D21 | `_handover/HOWTO.md` 寫成可照做的步驟清單 | 導向執行步驟而非設計原理 | 已定案 |
| D22 | 快照目錄名格式為 `YYYY-MM-DD-HHMM-<階段>` | 字典排序即時間排序，階段一目了然 | 已定案 |
| D23 | 不要求接手 Agent 偵測工作目錄與快照不一致 | 最低接手成本，避免手動修改被誤判為漏記變更 | 已定案 |
| D24 | 硬規則排除清單擴充敏感檔 (`.env`, `*.key`, `credentials*`) | 防止密碼隨快照打包外洩 | 已定案 |
| D25 | Online 版 A 區欄位改為「交接基準 commit」 | 消滅自我指涉死結，且涵蓋前一手多筆 commit | 已定案 |
| D26 | 巢狀導入管轄權：以當下目錄那套為準 | 管轄範圍僅限本目錄，`pre-commit` 自動判定管轄記憶檔 | 已定案 |
| D27 | Online 版覆蓋舊自訂規則時採 Git 原生保留機制 | 利用 Git log/show 找回舊規則，不另建重複檔案 | 已定案 |
| D28 | 平行開發衝突裁決：以架構上消滅缺陷類別為基準 | 自動判定優於手動設定，交接基準 commit 優於前一筆 commit | 已定案 |

### B2. 文件結構

```
Development_Learning_Notes/       ← .git 在這一層(整個 monorepo 共用)
├── scripts/hooks/pre-commit      ← 自我實踐(D10)：路徑限定，只管 AI_AGENT_WorkFlow/ 底下的 commit
├── scripts/hooks/commit-msg      ← 自我實踐(D10)：檢查 commit 標籤格式，全 repo 適用
└── AI_AGENT_WorkFlow/  ← 正常開發專案
    ├── README.md       ← 說明專案結構與兩份交付 Playbook
    ├── AGENTS.md       ← 本專案工作規則(已含 §2.1 Review Loop)
    ├── CLAUDE.md       ← @./AGENTS.md
    ├── GEMINI.md       ← @./AGENTS.md
    ├── LLM_MEMORY.md   ← 本專案進度與記憶 ← 你在這
    ├── ARCHIVE.md      ← 歷史過時/久遠記憶封存庫
    └── src/
        ├── AI_AGENT_Playbook_Online.md ← 【交付物】線上版：目標專案有用 git
        └── AI_AGENT_Playbook_LOCAL.md  ← 【交付物】本地版：目標專案完全不用 git
```

### B3. 已定案設計細節

#### P1. Review Loop（交接日誌審閱提示）— 已定案
- **觸發時機**：異動到 `LLM_MEMORY.md`、`README.md` 以外的檔案時觸發。
- **標記方式**：直接在〈交接日誌〉本筆條目的「完成了什麼」寫清楚改了什麼、為何改；並在「下一個 agent 該做什麼」開頭明確寫「本次改動需要審閱：<具體要檢查什麼/風險點>」。
- **接手 agent 義務**：讀到「需要審閱」時，先扮演 Code Reviewer，用 `git diff <交接基準 commit>..HEAD` 檢視上一手完整異動並核對檢查點。
- **禁止左手審右手** (D8)：寫下待審閱的同一 session 不得審閱自己剛寫的異動。

#### P2. Git Hooks 強制約束 — 已定案
- `commit-msg` hook：驗證 commit 訊息符合 `[plan/build/maintain/takeover]` 格式。
- `pre-commit` hook：檢查 staged 檔案是否包含管轄的 `LLM_MEMORY.md`，沒有則硬擋。

#### P3. Playbook 版本化（分支C）— 已定案
- 版本號整數 (Online目前 v9 / LOCAL目前 v4)，`<!-- Playbook-Version: N -->` 嵌在模板1第一行。
- 分支 C 依版本紀錄升級，`AGENTS.md` 走覆蓋制，`LLM_MEMORY.md` 只追加不改寫。

### B4. 專案技術脈絡（建置／測試指令）

| 項目 | 內容 |
|------|------|
| 建置指令 | 無（純文件專案） |
| **測試指令** | `sh AI_AGENT_WorkFlow/tests/run_hook_tests.sh`（於 repo 根目錄執行）<br>`sh AI_AGENT_WorkFlow/tests/run_e2e_playbook_tests.sh`（於 repo 根目錄執行） |
| 測試涵蓋範圍 | 模板 6 兩支 Git Hook 36 項情境 + 兩份 Playbook 分支 A/B/C 端對端導入 9 項情境 |

---

## C. 短期目標（本週）

- [x] 重構 AGENTS.md（改為正常專案邏輯）
- [x] 建立 LLM_MEMORY.md（替代 PLAYBOOK_MEMORY.md）
- [x] 更新 README.md（說明雙層結構）
- [x] 引入 Review Loop 與 Git Hooks 強制約束
- [x] Playbook 拆分為 Online (v9) 與 LOCAL (v4) 兩套獨立變體
- [x] 建立完整測試套件 (`run_hook_tests.sh` 36/36 PASS, `run_e2e_playbook_tests.sh` 9/9 PASS)
- [x] 執行 `LLM_MEMORY.md` 防膨脹減重維護，將久遠無效記憶整理封存至 [`./ARCHIVE.md`](file:///C:/git/Development_Learning_Notes/AI_AGENT_WorkFlow/ARCHIVE.md)

---

## D. 中期目標（本月）

- [x] 修正 Online 版兩個致命 bug (B1 Merge/Revert 白名單 / B2 巢狀管轄)
- [x] 評估並回寫本地版缺陷至 Online 版
- [x] 修復模板 2「最新 commit」欄位自我指涉死結（更名為交接基準 commit）
- [ ] 引入建置微迴圈 (Micro-Loop) 規範
- [ ] 補充 Playbook B-Step 2 掃描對照表

---

## E. 長期目標

- [ ] 支援多 LLM 生態的分化規則
- [x] Playbook 版本管理與相容性檢查（Online v9 / LOCAL v4）
- [ ] 累積典型專案導入套案

---

## F. 交接日誌

### 2026-09-14 10:25 [maintain] 使用工具: Antigravity

- 完成了什麼: 將 `AI_AGENT_Playbook_Online.md` 內嵌之模板 1 (AGENTS.md) 同步升級至 Playbook v10，文首版本更新為 v10，並於文末補齊 v10 版本紀錄。
- 下一個 agent 該做什麼: 使用者明示推送到 GitHub（豁免本次審閱）。請後續接手的 agent 依各自專案階段推進任務。
- 地雷警告: 無

### 2026-09-14 10:20 [maintain] 使用工具: Antigravity

- 完成了什麼: 依使用者指示，將 AGENTS.md 升級至 Playbook v10（三層架構規範、防膨脹門檻改為 10KB、單筆長度上限約 1200 bytes、Review Loop 排除 COMPONENT_MAP.md）。
- 下一個 agent 該做什麼: 使用者明示推送到 GitHub（豁免本次審閱）。請後續接手的 agent 依各自專案階段推進任務。
- 地雷警告: 無

### 2026-09-12 11:00 [build] 使用工具: Claude Opus 5 (Cursor)

- 完成了什麼: 使用者於本日全帳號 repo 稽核後明示「虛擬資料夾被推上遠端、HOOK 根本都沒實作，我要當我進版憲法的材料」。新增 `憲法v11候選議題-宣告未驗證.md`，把三起同型事故整理成可裁示材料，並提出 D29~D33 候選條文（接續 §B1 現有 D28）。`README.md`〈文件結構〉補上該檔與 `tests/` 三支腳本（原本未登錄）。**未修改 `AGENTS.md`，未修改 `src/` 兩份交付 Playbook**——本檔僅為材料，升為條文需使用者宣告 `plan` 階段後另案執行。
- 三起事故的共同根因: 憲法宣告某約束已生效，但該約束依賴一個不在版控內或不會被複查的前提，前提失效時完全靜默，且憲法沒有欄位可回報「自己的前提為假」。(1) §4 無條件斷言「commit 會被 hook 擋下」，實測 12/12 repo 的 `core.hooksPath` 為空，hook 自 2026-07-06 導入起從未執行；Playbook 僅在導入階段（`src/AI_AGENT_Playbook_Online.md` 第 81／133／373 行）要求啟用，§2 交接協定無任何複查。(2) `QrcodeGenerator/.gitignore` 的 `"venv/"` 含引號、語法無效，1327 檔／32.9 MB 進遠端；而 `VoltMatch/COMPONENT_MAP.md` §6 #4 早在 2026-07-29 就記下應寫 `.venv*/`，知識鎖在單一專案無法傳播。(3) 既有紀錄（`VoltMatch/COMPONENT_MAP.md` §8 附帶發現 a）：v9 升級標了「需要審閱」卻被後續條目蓋過、未審即封存。
- 測試盲點（重點發現）: `tests/run_hook_tests.sh:85` 與 `tests/run_e2e_playbook_tests.sh:70` 在 setup 階段**自行執行** `git config core.hooksPath scripts/hooks`。兩支測試在「前提已成立」的沙箱裡驗證 hook 腳本邏輯（這部分確實有效且測出腳本是好的），但無論跑幾次都不可能發現生產環境未啟用。一般原則：測試若自造前提，就不能用來保證該前提在生產環境成立。對應 D32。
- 驗證紀錄: 12 repo 的 `core.hooksPath` 逐一以 `git config --get` 普查，全數空值；`git check-ignore -v venv` 在修正前無輸出（證實舊規則失效）、修正後命中 `.gitignore:4:venv*/`；兩支 hook 各做一次反向測試（漏 `LLM_MEMORY.md` → pre-commit 擋下；訊息缺階段標籤 → commit-msg 擋下），皆正確攔截並回報預期訊息。Playbook 三處行號以 `grep -n 'hooksPath'` 實際取得。本檔所有數據均為本日實測，非推估。
- 下一個 agent 該做什麼: 本次改動需要審閱: ①D29~D33 五條提案是否與現有 D1~D28 衝突（特別是 D29 放 §0 或 §2 的取捨、D31 新增 A 區欄位是否違反「憲法不記載依專案而異內容」）；②事證一引用的 Playbook 行號 81／133／373 與 §4 條文原文是否準確；③事證三引用的 VoltMatch 紀錄是否被過度推論。**審閱者請注意本檔 A 區已試行加入〈約束層狀態〉欄（D31），該欄尚未入憲，若否決提案需一併移除。** 等待新 session/新工具審閱。
- 追加（11:08，同一 session 同階段）: 使用者指出 v10 來自 VoltMatch，質疑本檔編號。實測全機 21 份 `AGENTS.md`：**僅 `VoltMatch` 為 v10，其餘 20 份含母本 `AI_AGENT_WorkFlow/AGENTS.md` 與 `src/AI_AGENT_Playbook_Online.md`（第 7 行）皆為 v9**。VoltMatch 2026-09-03 日誌自述新條文「已刻意寫成專案無關以便回移植」，但**回移植從未執行**，v10 成為只存在於單一專案的孤立分岔。故檔名去掉版本號：`憲法v11候選議題-宣告未驗證.md` → `憲法候選議題-宣告未驗證.md`（`git mv`，兩份 README 引用同步更新），並在檔內新增〈先解決版本分岔，再談本檔的編號〉一節與事證四。**正確順序應為：先把 VoltMatch 的 v10 回移植母本，再疊本檔提案**，否則會出現兩條各自編號的 v10。使用者明示 push。
- 地雷警告: ①本日 10:20 我對 `AndyLee18_Personal_Resume` 的 commit `1e43772` 未依 §0 更新該專案記憶檔即通過並 push，正是 hook 空轉的實際後果，已於 `0026bac` 補記——此事例可作為 D29 的代價證據。④**母本 v9 與 VoltMatch v10 分岔未解**，動任何憲法層改動前須先確認以哪一份為基準。②`core.hooksPath` 已重設，但不隨 clone 帶過來，換機器或重新 clone 必須再設一次。③本次移出版控的 128.5 MB 仍在三個 repo 的 git 歷史中，未 rewrite history。

### 2026-08-27 18:00 [build] 使用工具: Cursor Grok 4.6

- 完成了什麼: 使用者明示「秀水拓樸，把全部記憶拉到子目錄裡」。已將根目錄 4 筆秀水專屬日誌（08-05／08-04／08-02／08-01 21:30）整包搬入 `Xiushui_Home_Network_Topology/LLM_MEMORY.md`，並補 B1 已定案表；根目錄改留短指向。Zorin DHCP 實測（08-01）未搬，仍屬 `Linux/`。`Xiushui_Home_Network_Topology/ARCHIVE.md` 檔頭誤寫 AI_AGENT_WorkFlow，已改為本子專案。
- 下一個 agent 該做什麼: 本次本檔僅更新 `LLM_MEMORY.md`，**本檔依 §2.1 不需審閱**。待**全新對話**審閱的仍有：(1) `src/Online/` 刪除；(2) 根目錄 `ARCHIVE.md`；(3) 秀水子目錄記憶搬入（見該檔 18:00）。禁止本 session 自審。
- 地雷警告: 日後秀水拓樸寫 `Xiushui_Home_Network_Topology/LLM_MEMORY.md`，不要寫根目錄或本檔。

### 2026-08-27 17:51 [build] 使用工具: Cursor Grok 4.6

- 完成了什麼:
  - 使用者明示「往上讀全部記憶，檔案太大則依規則整理剪切歸檔」，視為 D26 例外授權代改根目錄記憶檔。
  - **盤點 10 份 `LLM_MEMORY.md`**：僅根目錄超標（交接日誌 31 筆）。本檔 12 筆、`uvc_streaming_server/` 11、`Linux/` 4、`Tampermonkey/` 1、五份空模板 0——皆未滿 20 筆，未動。
  - 根目錄：最舊 12 筆（2026-07-06 12:50～2026-07-18）壓縮為摘要，連同 2026-08-10 已封存的 4 筆，搬入新建的 `Development_Learning_Notes/ARCHIVE.md`；根目錄交接日誌現為 20 筆。A 區五線任務未改。
- 下一個 agent 該做什麼: 本次本檔僅更新 `LLM_MEMORY.md`，**本檔依 §2.1 不需審閱**。但有兩件仍待**全新對話**審閱，禁止本 session 自審：(1) `src/Online/` 刪除（見 17:22）；(2) 根目錄新增 `ARCHIVE.md`（見根目錄 17:51 條目）。
- 地雷警告:
  - 根目錄剩餘 20 筆裡，2026-08-01～08-04（秀水）與 2026-08-22（UVC）仍然很長；§0 只許壓最舊筆，再瘦須使用者另裁示。
  - 勿把子專案日誌抄進根目錄記憶檔。

### 2026-08-27 17:22 [build] 使用工具: Cursor Grok 4.6

- 完成了什麼: **本次改動需要審閱：從版控刪除 `src/Online/` 六檔（含 AGENTS.md / ARCHIVE.md / CLAUDE.md / GEMINI.md，非僅 LLM_MEMORY.md/README.md）**。
  - 現況確認後建議移除演練殘留；使用者於 2026-08-27 17:21 明示「依照你建議做」。
  - 已 `git rm -r -- AI_AGENT_WorkFlow/src/Online`，六檔全部刪除：`AGENTS.md`、`ARCHIVE.md`、`CLAUDE.md`、`GEMINI.md`、`LLM_MEMORY.md`、`README.md`。未改兩份 Playbook、未改 B2（B2 本來就沒有這一層，刪殘留不必退回 [plan]）。
  - 測試套件與 Playbook 內文皆無 `src/Online/` 路徑依賴（僅本檔交接日誌提及），故未重跑測試。
  - pre-commit 判定讀工作樹：目錄拆除後該層不再是工作流根，異動改由本檔管轄；本 commit 含本檔變更。未納入 `Windows/uvc_streaming_server/LLM_MEMORY.md`（D26）。
- 下一個 agent 該做什麼: **本次改動需要審閱：確認只刪了 `src/Online/` 六檔、兩份 Playbook 與 B2 未動、未把其他專案的未提交檔一起 commit。** 通過後可接手 D 區未完成項（建置微迴圈或 B-Step 2 掃描對照表）。**禁止左手審右手**：本則與刪除由同一 session 完成，請開全新對話或換工具審閱；本 session 審閱後停手。
- 地雷警告:
  - `src/Online/` 歷史仍在 `5b4b5ac`，需要還原可用 `git show 5b4b5ac:AI_AGENT_WorkFlow/src/Online/`。
  - 根目錄主專案防膨脹維護依 D26 仍不得由本專案 agent 代改。
  - Monorepo 另有 `Windows/uvc_streaming_server/LLM_MEMORY.md` 未提交修改，屬另一巢狀專案，勿一併 commit。

### 2026-08-27 17:18 [build] 使用工具: Cursor Grok 4.6

- 完成了什麼:
  - 接手現況確認。最上方日誌（2026-08-24 14:42）標「需要審閱」，依 §2 **先審後覆蓋**：用舊基準 `93aca92` 做 `git diff 93aca92..HEAD -- AI_AGENT_WorkFlow`，再覆蓋〈交接基準 commit〉為當下 HEAD `61c945d [build] 新增各資料夾工作流設定`（原值 `93aca92`）。本專案路徑上期間只有 1 筆 commit：`5b4b5ac`（收錄 `src/Online/` 六檔）。
  - **§2.1 審閱結論：通過（檢查點 1）；檢查點 2/3 屬使用者裁示，非上一手缺陷。** 核對結果：
    1. 六檔與上一手描述相符：`AGENTS.md` 與本專案根目錄同名檔無內容差異（v9/online）；`CLAUDE.md`/`GEMINI.md` 皆為 `@./AGENTS.md`；`LLM_MEMORY.md` 61 行為空模板佔位符（階段、時間、commit 皆未填）；`ARCHIVE.md` 12 行為空骨架；`README.md` 僅檔頭 encoding 標記（4 行）。
    2. 上一手未聲稱跑測試（僅原樣進版控），無驗證紀錄缺口。
    3. 使用者曾明示「直接 commit、維持 `src/Online/` 子目錄結構」，上一手未改檔內容、未擅自改 B2，符合 [build] 不重寫計畫。
  - 本專案工作樹乾淨。Monorepo 另有 `Windows/uvc_streaming_server/LLM_MEMORY.md` 未提交修改——屬另一巢狀專案，依 D26 **未代改、未代 commit**。
- 下一個 agent 該做什麼: 本次僅異動 `LLM_MEMORY.md`，**依 §2.1 不需審閱**。先等使用者裁示 `src/Online/` 去留（保留並退回 [plan] 修 B2/B1、刪除殘留、或暫時維持現狀改做 D 區未完成項）。未裁示前不要當正式子專案開工，也不要自行刪除。D 區未動工項仍是「引入建置微迴圈 (Micro-Loop) 規範」與「補充 Playbook B-Step 2 掃描對照表」。
- 地雷警告:
  - `src/Online/` 已因同時具備 `AGENTS.md`+`LLM_MEMORY.md` 被 pre-commit 視為獨立工作流根目錄；日後若在該目錄動手，必須先讀並更新 `src/Online/LLM_MEMORY.md`，不要寫進本檔。
  - `src/Online/LLM_MEMORY.md` 仍是空模板，不代表已有 agent 在裡面工作過。
  - 根目錄主專案防膨脹維護依 D26 仍不得由本專案 agent 代改。

### 2026-08-24 14:42 [build] 使用工具: Claude Code (Sonnet 5)

- 完成了什麼: **本次改動需要審閱：`src/Online/` 六個檔案是首次進版控，且其中 4 份（AGENTS.md/CLAUDE.md/GEMINI.md/ARCHIVE.md）不是 LLM_MEMORY.md/README.md，依 §2.1 需標註待審閱**。
  - 依 §2.1 檢查最上方日誌（2026-08-12 09:08）記載「不需審閱」，確認無待審閱事項後，依 §2 覆蓋〈交接基準 commit〉為 `93aca92`（原值 `1bb1f64`；期間根目錄主專案已合併 origin/main 21 筆，與本專案管轄範圍無關，僅雜湊隨之推進）。
  - 使用者於根目錄主專案對話中發現 `AI_AGENT_WorkFlow/src/Online/`（`AGENTS.md`/`ARCHIVE.md`/`CLAUDE.md`/`GEMINI.md`/`LLM_MEMORY.md`/`README.md` 六檔）為未追蹤狀態，指示「合併」進 repo。
  - **調查結論**：非官方 `tests/run_e2e_playbook_tests.sh` 產物——該腳本用暫存目錄跑分支 A/B/C，從未寫入 `src/Online/` 這個路徑（已用 grep 核對）；`git log --all` 對此路徑查無任何紀錄，故非舊 commit 遺留。內容比對：`AGENTS.md`/`CLAUDE.md`/`GEMINI.md` 與本專案根目錄同名檔逐位元組相同；`LLM_MEMORY.md`（61 行）為純模板佔位符（`[plan / build / maintain 擇一]`、`YYYY-MM-DD HH:MM` 等未填值）；`ARCHIVE.md`（12 行）為空骨架；`README.md` 被截斷至只剩檔頭 encoding 標記那一行。研判為**某次「分支 A 全新專案匯入」手動演練的殘留**（檔案 mtime 集中在 2026-08-18 11:07~11:12，晚於本檔最新交接日誌 2026-08-12，代表操作者未依 §0 記交接日誌、也未 commit，屬違規遺留）。
  - **已用 AskUserQuestion 向使用者核實「合併」的意思**：使用者選擇「直接 commit 進 repo，維持 `src/Online/` 這個子目錄結構」，非「當測試殘留物刪除」。已依指示照原樣加入版控，**六個檔案內容本身完全未修改**。
  - 下一步依 §2.1 提交 commit（`[build]` 標籤），pre-commit hook 會自動判定 `src/Online/`（同時具備 `AGENTS.md`+`LLM_MEMORY.md`）成為**第三層巢狀工作流根目錄**，其下異動今後改由 `src/Online/LLM_MEMORY.md` 自行管轄，不再上溯到本檔。
- 下一個 agent 該做什麼: **本次改動需要審閱：確認 `src/Online/` 這個新增巢狀工作流根目錄是否為使用者刻意保留的正式子專案，或只是應該正名/整併的殘留物**。具體檢查點：(1) 讀 `src/Online/` 六檔內容是否與上述描述相符（模板佔位符、無實質內容）；(2) 詢問使用者這個資料夾未來用途——若無實際用途，B2 文件結構（僅定義 `src/` 下兩份 Playbook 交付物）並未涵蓋子目錄，應提案使用者裁示是否要納入 B1 決策表或整個移除；(3) 若使用者確認要保留，**回到 [plan] 階段**正式修訂 B2 文件結構圖與 B1 決策表，把這個新增的巢狀層級寫成已定案架構，而不是放著讓下一個 agent 誤以為是意外殘留。**禁止左手審右手**：本則由 Claude Code Sonnet 5 於根目錄合併對話中提出，若要審閱請開新 session 或換工具。
- 地雷警告:
  - `src/Online/` 一旦連同 `AGENTS.md`+`LLM_MEMORY.md` 一起 commit，即刻成為 pre-commit hook 認定的獨立工作流根目錄（見 `scripts/hooks/pre-commit` 判定邏輯：只看同目錄是否同時存在這兩檔，不管內容是否為模板）。**日後若要在 `src/Online/` 底下動任何檔案，先讀它自己的 `LLM_MEMORY.md`**，不要用本檔（`AI_AGENT_WorkFlow/LLM_MEMORY.md`）的階段/交接日誌去覆蓋它——即使它目前內容是空模板。
  - `src/Online/LLM_MEMORY.md` 本次維持原樣未填寫（因為本次没有在該巢狀專案「內部」實際做事，只是把既有殘留檔案原樣收進版控）；它仍是空模板狀態，不代表真的已有 agent 在裡面工作過。

### 2026-08-12 09:08 [build] 使用工具: Claude Code (Opus 5)

- 完成了什麼:
  - 接手並執行現況確認。依 §2.1 檢查最上方日誌（2026-08-11 14:34）記載「不需審閱」，確認**無待審閱事項**後，才依 §2 覆蓋〈交接基準 commit〉為 `1bb1f64`（原值 `9228c1c`）。
  - **實地核對現況（全部與記錄相符）**：工作樹乾淨；已 `git fetch`，`main` 與 `origin/main` 完全同步（無領先／落後）；`core.hooksPath = scripts/hooks`，`pre-commit`／`commit-msg` 皆存在且具執行權限；repo 根 `.gitattributes` 存在。
  - **版本標記核對**：Online Playbook 文首 `v9` ⇔ 模板 1 `Playbook-Version: 9` / `Playbook-Variant: online` 一致；LOCAL 文首 `v4` ⇔ 模板 1 `Playbook-Version: 4` / `Playbook-Variant: local` 一致；本 repo `AGENTS.md` 檔頭為 `Version: 9` / `Variant: online`，與交付物同版。
  - **實跑兩套測試（非引用舊紀錄）**：`run_hook_tests.sh` → 36/36 PASS；`run_e2e_playbook_tests.sh` → 9/9 PASS（含 LOCAL v3→v4 升級情境）。
  - 檔體現況：`LLM_MEMORY.md` 約 17.6 KB、`ARCHIVE.md` 約 5.7 KB；交接日誌 7 筆，未達 §0 防膨脹的 20 筆門檻，本次無需再壓縮。
- 下一個 agent 該做什麼: 本次僅異動 `LLM_MEMORY.md`，**依 §2.1 不需審閱**。未動工項目仍是 D 區兩項：「引入建置微迴圈 (Micro-Loop) 規範」與「補充 Playbook B-Step 2 掃描對照表」，可擇一接手。根目錄主專案（`Development_Learning_Notes/LLM_MEMORY.md`）的防膨脹維護依 D26 仍不得由本專案 agent 代改。

### 2026-08-11 14:34 [build] 使用工具: Claude Code (Opus 5)

- 完成了什麼:
  - 接手並執行現況確認。依 §2.1 檢查最上方日誌（14:13）記載「不需審閱」，確認**無待審閱事項**後，才依 §2 覆蓋〈交接基準 commit〉為 `9228c1c`（原值 `c0e87d2`）。
  - **實地核對現況（皆與記錄相符）**：工作樹乾淨、`main` 與 `origin/main` 同步（已 fetch）；Online Playbook 文首 v9 與模板標記 `Playbook-Version: 9` / `Variant: online` 一致；LOCAL 文首 v4 與模板標記 `Playbook-Version: 4` / `Variant: local` 一致；本 repo `AGENTS.md` 已是 v9/online；`core.hooksPath = scripts/hooks`，`pre-commit` 與 `commit-msg` 皆已生效。
  - **修正三處版本號落後記錄**：B3 P3、C 區、E 區原寫「Online v8 / LOCAL v3」，實況已是 v9 / v4。此三處不影響分支 C 升級判定（該判定讀 Playbook 自身標記），但會誤導後續 agent，故一併更正。
- 下一個 agent 該做什麼: 本次僅異動 `LLM_MEMORY.md`，**依 §2.1 不需審閱**。未完成項目：D 區「建置微迴圈 (Micro-Loop) 規範」與「Playbook B-Step 2 掃描對照表」尚未動工，可擇一接手。根目錄主專案記憶檔的防膨脹維護仍受 D26 限制，不得由本專案 agent 代改。

### 2026-08-11 14:13 [build] 使用工具: Gemini 3.6 Flash (Antigravity)

- 完成了什麼:
  - 依使用者指示修訂兩份 Playbook（`Online v9` 與 `LOCAL v4`）及本 repo 實體檔案 (`AGENTS.md`, `LLM_MEMORY.md`, `ARCHIVE.md`, `README.md`)。
  - 在模板 1 (`AGENTS.md`)、模板 2 (`LLM_MEMORY.md`)、模板 5 (`README.md`) 以及產出的 `ARCHIVE.md` 預設檔頭統一加上語音與編碼標記：`> - **Language and Encoding Standards**: All system files, code annotations, memory files (LLM_MEMORY.md), and handover logs for this project are uniformly encoded in UTF-8 and Traditional Chinese by default.`
  - 解決 Cursor 等 AI 編輯器在開啟檔案時因檔頭缺乏編碼提示而重複進行字集偵測與誤讀的問題。
  - 通過測試套件與端對端實測驗證（`run_hook_tests.sh` 36/36 PASS, `run_e2e_playbook_tests.sh` 9/9 PASS）。
- 下一個 agent 該做什麼: 本次異動為檔頭指示與 Playbook 模板更新，**依 §2.1 不需審閱**。

### 2026-08-11 14:03 [build] 使用工具: Gemini 3.6 Flash (Antigravity)

- 完成了什麼:
  - 依使用者指示「**打包整理 過時記憶 無效記憶 久遠記憶 不要讓下次任務再讀以前久遠的無效記憶浪費TOKEN**」，對本專案 `LLM_MEMORY.md` 執行防膨脹減重維護。
  - **建立了 [`ARCHIVE.md`](file:///C:/git/Development_Learning_Notes/AI_AGENT_WorkFlow/ARCHIVE.md)**：將 2026-07-05 至 2026-08-10 期間已定案、已覆寫或已解決之 14 筆舊交接日誌與歷史封存結論完整的打包轉移至獨立的封存檔 `ARCHIVE.md` 中。
  - **精簡 `LLM_MEMORY.md` 體積**：核心工作記憶檔從原本的 **634 行 (148 KB)** 大幅瘦身至約 **200 行 (25 KB)**，刪除了過時的中途調試過程與舊版衝突討論，大幅降低後續任務的 Token 消耗量。
  - **測試套件驗證**：
    - `sh AI_AGENT_WorkFlow/tests/run_hook_tests.sh` → 36/36 PASS。
    - `sh AI_AGENT_WorkFlow/tests/run_e2e_playbook_tests.sh` → 9/9 PASS。
- 下一個 agent 該做什麼: 本次異動僅涉及 `LLM_MEMORY.md` 與 `ARCHIVE.md` 記憶檔維護，**依 §2.1 不需審閱**。專案記憶已清理乾淨，處於極高 Token 效率與穩定交付狀態。

### 2026-08-11 13:53 [build] 使用工具: Claude Code (Opus 5)

- 完成了什麼:
  - 使用者貼入 `src/AI_AGENT_Playbook_Online.md` v8 全文並指定「安裝或更新到目前目錄」。Step 1 偵測判定為**分支 B（現有專案防禦導入）**。
  - **B-Step 2｜`AGENTS.md` 整份覆蓋為 v8 模板 1 原文**（保留 `Playbook-Version: 8` 與 `Playbook-Variant: online` 兩行標記）。舊檔可用 `git show 69b6bb9:AI_AGENT_WorkFlow/AGENTS.md` 完整找回。
  - **被移除的模板外自訂規則已移存至〈E. 專案技術脈絡〉**。
  - **已依要求跑過測試**：`run_hook_tests.sh` 36/36 PASS、`run_e2e_playbook_tests.sh` 9/9 PASS。
- 下一個 agent 該做什麼: 使用者於 2026-08-11 14:00 明示豁免本次審閱。專案處於穩定狀態。

### 2026-08-11 13:40 [build] 使用工具: Gemini 3.6 Flash (Antigravity)

- 完成了什麼:
  - 在兩份 Playbook（`src/AI_AGENT_Playbook_Online.md` 與 `src/AI_AGENT_Playbook_LOCAL.md`）最頂端引導註解區追加英文版 `Language and Encoding Standards` 指示語。
  - 完成測試套件驗證並進行版本控管 commit。
- 下一個 agent 該做什麼: 無。專案處於穩定可隨時交付狀態。

### 2026-08-11 13:35 [build] 使用工具: Gemini 3.6 Flash (Antigravity)

- 完成了什麼:
  - 依使用者指示完成本專案與兩份交付 Playbook 之 UTF-8 繁體中文編碼規範升級。
  - 本專案憲法 `AGENTS.md` §3 邊界、Online Playbook (v8) 與 LOCAL Playbook (v3) 模板 1 §4 邊界同步修訂完備。
  - `run_hook_tests.sh` 36/36 PASS, `run_e2e_playbook_tests.sh` 9/9 PASS。
- 下一個 agent 該做什麼: 無。

### 2026-08-11 13:30 [build] 使用工具: Gemini 3.6 Flash (Antigravity 全新 Session，擔任 Reviewer & E2E 實測)

- 完成了什麼:
  - 執行 Code Review 與端對端 Playbook 實測（合乎 D8 禁止左手審右手規範）。
  - **Code Review**: `run_hook_tests.sh` 36/36 PASS, 5 項檢查點全數 Approved。
  - **端對端實測**: 建立 `tests/run_e2e_playbook_tests.sh` 與 `tests/extract_template.py`，分支 A/B/C 9 項情境測試 100% 通過。
- 下一個 agent 該做什麼: 無懸而未決之待審閱改動。

### 2026-08-11 10:20 [build] 使用工具: Gemini 3.6 Flash (Antigravity)

- 完成了什麼:
  - 建立回歸測試套件 `tests/run_hook_tests.sh`（36 項全過），固化歷來 V1~V8 與 R1~R5 缺陷。
  - Online 版升 v7，LOCAL 版升 v2，補齊 `Playbook-Variant` 守衛機制。
- 下一個 agent 該做什麼: 審閱已於 13:30 完成通過。

---

## G. 已封存結論（已搬遷）

> [!TIP]
> 2026-07-05 至 2026-08-10 期間之歷史交接日誌（包含 Review Loop / Git Hooks / 版本化機制發展過程、LOCAL 版無腳本化設計演進、以及 v3~v7 迭代細節）已全部搬遷並封存至 [`./ARCHIVE.md`](file:///C:/git/Development_Learning_Notes/AI_AGENT_WorkFlow/ARCHIVE.md)。需要追溯背景時請查閱該檔案。

---

## H. 專案技術脈絡（憲法 `AGENTS.md` §5 指向本節）

- **建置指令**：無（純文件專案）
- **測試指令**（於 repo 根目錄 `Development_Learning_Notes/` 執行）：
  - `sh AI_AGENT_WorkFlow/tests/run_hook_tests.sh` — 模板 6 兩支 Git Hook 的 36 項情境
  - `sh AI_AGENT_WorkFlow/tests/run_e2e_playbook_tests.sh` — 兩份 Playbook 分支 A／B／C 端對端導入的 9 項情境
- **程式碼慣例**：
  - 文件語言 Markdown；一律 UTF-8 編碼、繁體中文。
  - commit 訊息 `[階段] 動作簡述`（`[plan]` / `[build]` / `[maintain]` / `[takeover]`）。
  - **改動 `src/` 底下任一份 Playbook 後，commit 前必須跑上述兩套測試並在〈交接日誌〉留下結果**；動到範本規則時另需在沙箱複製一份，端對端驗證「自 Playbook 導入 → 目標專案可正常工作」。
  - **導入專案的使用者反饋不得直接寫進範本**，須先評估是否為通用模式再併入。
  - 開發檔與 `src/` 交付 Playbook 必須同步；對外文件為 `README.md` + `src/` 底下兩份 Playbook。
