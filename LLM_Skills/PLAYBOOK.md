# LLM 工具 PLAYBOOK

本檔記錄 skills、腳本、playbook，以及各種 LLM 工具。每個上游專案一節。之後新專案往下追加，欄位不要改。

擷取日：2026-10-20。簡述依上游 README 與目錄整理，不是原文照抄。

| 欄 | 寫什麼 |
|---|---|
| 套件名稱 | 呼叫名、目錄名或資產名 |
| 分類 | 這筆在該專案裡的角色 |
| 功能 | 它做什麼 |
| 簡述 | 什麼時候用，一句話 |

## 目錄

| 專案 | 來源 | 這份目錄涵蓋 |
|---|---|---|
| pstack | https://github.com/cursor/plugins/tree/main/pstack | 套件 1、技能 32、劇本 23、原則 24、子代理 2、自動化 1 |
| TencentDB Agent Memory | https://github.com/TencentCloud/TencentDB-Agent-Memory | 服務 4、記憶資產 4、記憶層 4、適配器 8、技能 1、腳本 2 |

---

## pstack

- 來源：<https://github.com/cursor/plugins/tree/main/pstack>
- 版本：`plugin.json` 0.15.29（作者 Lauren Tan，授權 MIT）
- 一句話：先想深再做快。用可驗證的工程流程少寫、寫好，才能放心平行開多個 agent。
- 安裝：Cursor 用 `/add-plugin pstack`。Claude Code 用 `/plugin marketplace add cursor/plugins`，再 `/plugin install pstack@cursor-plugins`。Claude Code 會加前綴，例如 `/pstack:poteto-mode`。
- 用法：先 `/setup-pstack` 選模型，再以 `/poteto-mode` 當非瑣碎工作的入口。它對上劇本、照步驟呼叫其他技能。預設程式委派走 Grok，最難的改動、散文與判斷走 Opus 5.5，可用 setup 改。
- 目錄核對（2026-10-20，`main`）：`skills/` 56 個目錄（32 技能 + 24 原則），`skills/poteto-mode/playbooks/` 23 個檔，與 README 表一致。

### 套件

| 套件名稱 | 分類 | 功能 | 簡述 |
|---|---|---|---|
| pstack | 套件 | 把 Cursor 收成一套可平行的工程流程 | 目標是少寫但可驗證，而不是把產出行數拉高。 |

### 技能

`/poteto-mode` 會在步驟需要時自己呼叫多數技能。下表是想直接點名時用的。

| 套件名稱 | 分類 | 功能 | 簡述 |
|---|---|---|---|
| `/poteto-mode` | 技能／入口 | 對上劇本並驅動後續技能 | 非瑣碎工作的預設入口。從 `/` 選單挑它再打任務，才會掛上這則訊息。 |
| `/poteto-help` | 技能／入口 | 依你要做的事推薦技能、劇本或原則 | 剛接觸 pstack，或不確定該用哪一個時才打。它不代做任務。 |
| `/setup-pstack` | 技能／入口 | 偵測可用模型並寫成角色對照 | 決定程式、判斷、審查各用哪個模型。沒有這份規則時，各技能用內建預設。 |
| `/in-your-own-words` | 技能／入口 | 開工前複述目標與問題 | 要 agent 先用自己的話講回你要什麼，才打這則。 |
| `/sharpen` | 技能／入口 | 把提示寫深，而不是寫長 | 補上專業做法、原料、方法與外部檢查，交回改寫後的提示，不執行任務。 |
| `/how` | 技能／理解 | 走讀子系統怎麼運作 | 例如取消流程、查詢是否 N+1。 |
| `/why` | 技能／理解 | 追查為什麼做成這樣 | 執行時找出可用的 MCP，平行查版控、議題、長文、即時聊天、可觀測性、錯誤追蹤、分析倉。 |
| `/recall` | 技能／理解 | 從自己的對話與共用紀錄重建現況 | 開工或續作時，要一份短的現況簡報。 |
| `/ketchup` | 技能／理解 | 摘要這則對話自上一則訊息以來的變化 | 用白話與小圖列出還等你決定的項目，答覆可以偏長，但要能單獨做決定。 |
| `/teach` | 技能／理解 | 串起 how 與 why，做成一層層的說明 | 要真的懂一個改動或子系統，而不是只看摘要。 |
| `/blast-radius` | 技能／理解 | 估計一個小改動還會打到哪 | 用跑起來的程式證明「安全是因為某件事實」，不用口頭保證。 |
| `/architect` | 技能／設計 | 先定呼叫端用法、型別與模組形狀 | 程式即將跨過函式邊界時，先把介面定下來再寫。 |
| `/figure-it-out` | 技能／設計 | 現有劇本都不合時，現做一份可稽核劇本 | 沒有現成 playbook 能套，又仍要嚴謹、事後查得到。 |
| `/automate-me` | 技能／設計 | 依你實際做過的事起草自己的 mode 技能 | 底下仍走 pstack，旁邊多一個 `<你的名字>-mode`。 |
| `/make-bot-ui` | 技能／設計 | 做一頁會用 webhook 叫醒 Grok Bot 的介面 | 含發送金鑰交接與 Tailscale。 |
| `/show-me-your-work` | 技能／設計 | 把決定記成可提交的 TSV | 人離開時仍要能事後審決策軌跡。 |
| `/arena` | 技能／並行 | 同一題開 N 次嘗試，再挑好的部分 | 要比較多個做法，而不是只看一個答案。 |
| `/swarm` | 技能／並行 | 不同切片或競速各派一個 worker，再彙總一份報告 | 例如每個套件各跑自己的檢查腳本。 |
| `/interrogate` | 技能／並行 | 用不同模型試著打破一份 diff | 含嚴格的程式品質角度。 |
| `/tdd` | 技能／驗證 | 先寫會失敗的測試，再寫修正 | 修 bug，而且本地有便宜的測試路徑時用。 |
| `/benchmark-checklist` | 技能／驗證 | 檢查測到的數字能不能信 | 看瓶頸、調參、誤差、重複跑、以及是否真的量到端到端。通過前不要拿去報告或決策。 |
| `/create-verification-skill` | 技能／驗證 | 為專案生成本地驗證技能與功能地圖 | 專案還沒有腳本可以證明應用行為時用，不限語言或平台。 |
| `/maintain-verification-skill` | 技能／驗證 | 把漂掉的功能地圖對回應用 | 一輪對原始碼加一輪實機，最多一個 PR 的已證實修正。 |
| `/create-formal-verification-skill` | 技能／驗證 | 為單一個性質選工具並生成本地複查技能 | 測試碰不到的競態、重試、狀態機、剖析器或不安全程式。 |
| `/maintain-formal-verification-skill` | 技能／驗證 | 程式改了之後更新形式化模型並重跑 | 分得出是驗證側漂移，還是程式本身的 bug。 |
| `/no-comments` | 技能／寫作 | 審查前先清註解 | 派出 Comment Sicko，修接受的發現，並為聲稱的約束提供寫法。 |
| `/typescript-best-practices` | 技能／寫作 | 把型別紀律落到 TypeScript 語法 | 正在讀或改 TypeScript 時用。 |
| `/unslop` | 技能／寫作 | 去掉 AI 腔 | 在收拾文字時用。 |
| `/bro` | 技能／寫作 | 把上一則訊息改成白話 | 不要術語。 |
| `/technical-writing` | 技能／寫作 | 依分層文件標準寫技術文字 | 對齊 Diátaxis、Google developer style、STE、Global English。用於文件、RFC、README、PR、commit。 |
| `/reflect` | 技能／改進 | 把剛做完的長任務收成技能修改 | 避免下一輪重踩同一段。 |
| `/correct` | 技能／改進 | 從歷史裡挖重複被糾正的錯誤類別 | 由架構、型別、lint、CI、測試往下修，文件放最後，並留「規則靠什麼強制」的表。 |

### 劇本

`/poteto-mode` 內建 23 份，檔案在 `skills/poteto-mode/playbooks/`。每個劇本收尾都會再走 `opening-a-pr`。

| 套件名稱 | 分類 | 功能 | 簡述 |
|---|---|---|---|
| investigation | 劇本 | 只讀回答問題 | 某某怎麼運作、為什麼這樣做、我們確定嗎。 |
| bug-fix | 劇本 | 重現、找根因、用執行期證據修 | 缺陷要先重現再改。 |
| perf-issue | 劇本 | 沿著量到的變慢去改，並對基線 | 有數字的效能問題。 |
| hillclimb | 劇本 | 對單一指標持續做有對照的改進 | 假設、前後測量、每個被接受的贏面一筆 commit，直到靠近目標。 |
| runtime-forensics | 劇本 | 從裝好的觀測診斷活體症狀 | 洩漏、閒置時 CPU 空轉、抽動。 |
| trace-forensics | 劇本 | 診斷已擷取的剖析檔 | cpuprofile、trace、spindump、heap snapshot。 |
| feature | 劇本 | 從一個講得出名字的資料形狀做出行為 | 新功能或行為變更。 |
| refactoring | 劇本 | 改結構但不改行為 | 形狀或結構的重排。 |
| prototype | 劇本 | 用可丟掉的草稿換一個便宜的決定 | 設計取捨，或用觀察結束一個經驗上的分岔。 |
| visual-parity | 劇本 | 把兩個實作修到像素級一致 | UI 必須看起來相同。 |
| authoring-a-skill | 劇本 | 撰寫或修改 SKILL.md | 在做技能檔本身。 |
| eval | 劇本 | 盲測技能或提示改動對 agent 行為的影響 | 要知道改完是變好還是只是感覺變好。 |
| babysit | 劇本 | 把 PR 或一疊 PR 推到可合併 | 衝突、審查討論串、CI。 |
| shipping | 劇本 | 獨立確認綠燈的一疊，再由下往上落地 | 預設走 GitHub，有 origin 時改走 origin。 |
| autonomous-run | 劇本 | 把長任務做到完，中間不停下來問 | 人暫時不在。 |
| orchestrate | 劇本 | 一個協調對話看管多天、多疊 PR 與子 agent | 常設專案交給一個聊天室。 |
| autopilot-full | 劇本 | 各自獨立的 PR 推到合併，一 PR 一負責人 | 一群人驗證每個可合併的 head；補丁再改就重新檢查。 |
| autopilot-stack | 劇本 | 在一條基底分支上疊出線性的一串並驗證 | 留給操作者自己審與落地。 |
| session-pickup | 劇本 | 接手或續上一個 agent 做到一半的工作 | 換人、換對話時用。 |
| pause-safely | 劇本 | 把進行中的工作收乾淨以便以後續 | 先暫停，不是放棄。 |
| multi-phase-plan | 劇本 | 跨階段或跨疊 PR 的工作 | 一件事拆成多段交付。 |
| worktree-cleanup | 劇本 | 清掉已合併或放棄的 worktree，以及過期的 iOS 模擬器 | 有安全閘，避免誤刪。 |
| opening-a-pr | 劇本 | 用小而有序的 commit 開一個準備好的 PR | 標題走 conventional commits，內文像簡報。其他劇本結束時會呼叫它。 |

### 原則

24 條短技能，各一條原則。`poteto-mode` 開頭會讀內嵌索引；獨立檔給其他技能按名引用。

| 套件名稱 | 分類 | 功能 | 簡述 |
|---|---|---|---|
| laziness-protocol | 原則／核心 | 偏向刪除與最小改動 | 能解決問題的最小變化就夠。 |
| foundational-thinking | 原則／核心 | 先定核心型別、資料結構與共用狀態 | 寫邏輯前先把地基定對，後面的程式才會變明顯。 |
| redesign-from-first-principles | 原則／核心 | 把新需求當成第一天就有的假設來重設計 | 不要外掛上去。 |
| attack-the-premise | 原則／核心 | 兩個以上共用前提的修法都沒過同一道門時，先檢驗前提 | 先寫下前提並直接測試，再寫下一個仍假設它為真的修法。 |
| subtract-before-you-add | 原則／核心 | 先拿掉死重、重複檢查與空殼引用 | 在更簡單的底上再蓋。 |
| minimize-reader-load | 原則／核心 | 縮短問題到答案的層數，並縮小讀者要記住的可變狀態 | 折掉只有一個呼叫者的包裝。 |
| outcome-oriented-execution | 原則／核心 | 計畫中的重寫與遷移收斂到目標架構 | 不要為了中間態好看而留下用過即丟的相容層。 |
| experience-first | 原則／核心 | 使用者感受優先於實作方便 | 少幾個打磨好的功能，好過多幾個粗糙的。 |
| exhaust-the-design-space | 原則／核心 | 先做 2 到 3 個對照原型再承諾 | 並排比較後再選。 |
| build-the-lever | 原則／核心 | 做能重跑的工具，而不是用手做完 | codemod、腳本、產生器，或子 agent 跟著走的技能。工具本身就是審閱者能重跑的產物。 |
| model-the-domain | 原則／架構 | 用結構表達領域 | 不要散落一堆條件。 |
| boundary-discipline | 原則／架構 | 守衛集中在系統邊界 | CLI、設定、網路、外部 API 做檢查；內部信任型別，商業邏輯放純函式。 |
| type-system-discipline | 原則／架構 | 讓不合法狀態無法被表示 | 語意原語加品牌、邊界剖析、窮盡變體、從權威 schema 推導。 |
| make-operations-idempotent | 原則／架構 | 不管先前跑到一半，最後都收到同一狀態 | 操作可重跑。 |
| migrate-callers-then-delete-legacy-apis | 原則／架構 | 同一波遷呼叫端並刪舊 API | 不留相容層。 |
| separate-before-serializing-shared-state | 原則／架構 | 先消滅共享，真有單一寫者不變條件才做結構上的序列化 | 不要先加鎖再找理由。 |
| prove-it-works | 原則／驗證 | 完成後對真實產物驗證 | 跑功能、讀實際值、看 diff。編譯過了不算完成。 |
| fix-root-causes | 原則／驗證 | 追到系統第一次走錯的地方再修 | 守衛只有在它處理的狀態本來就合法時才算修。 |
| sequence-verifiable-units | 原則／驗證 | 把工作切成每步都能驗證的小單位 | 掃改、遷移、類似編輯，以及 commit／PR 的堆疊順序。 |
| test-behavior-not-implementation | 原則／驗證 | 斷言使用者觀察得到的行為 | 內部換了測試仍過；行為壞了測試要失敗。 |
| explain-the-number | 原則／驗證 | 相信、報告或依數字行動之前，先解釋這個數字 | 找出限制因素，排除量到別的東西。 |
| guard-the-context-window | 原則／委派 | 大量工作丟給子 agent，主線只留摘要 | 原始負載不要堆在主對話。 |
| never-block-on-the-human | 原則／委派 | 先做完並呈上結果，讓人事後改方向 | 只有不可逆動作才先確認。 |
| encode-lessons-in-structure | 原則／後設 | 把教訓做成 lint、中繼旗標、執行期檢查或腳本 | 不要再加一段文字規定。 |

### 子代理、自動化、未隨包附帶

| 套件名稱 | 分類 | 功能 | 簡述 |
|---|---|---|---|
| poteto-agent | 子代理 | 包裹 `/poteto-mode` 派出的代表 | 開工前會讀完整的 poteto-mode。不要改派 `generalPurpose`，也不要用它來跑劇本本身。 |
| comment-sicko | 子代理 | 唯讀審查註解 | 通常經 `/no-comments` 呼叫，不直接點。 |
| benny | 自動化 | 分類 Slack 問題、重現並用真實 UI 證據修已確認的 bug | 檔案在 `automations/benny/`，沒有註冊成 slash skill。設定時把 Cursor 指到 `FOR_AGENTS.md`。只在 Cursor Automations 跑。 |
| deslop | 外部依賴 | 另一套去 AI 腔的技能 | 在 `cursor-team-kit`，pstack 沒有附。 |
| control-cli | 外部依賴 | 操作 CLI 與 TUI | 在 `cursor-team-kit`。 |
| control-ui | 外部依賴 | 操作瀏覽器、Electron、網頁 | 在 `cursor-team-kit`。 |
| `/create-skill` | 外部依賴 | Cursor 內建的技能建立命令 | 不是 pstack 的檔案。 |
| `/autopilot` | 外部依賴 | Cursor 內建、盯著一個 PR | 在 poteto-mode 裡，問 PR 狀態改走 babysit 劇本。 |

---

## TencentDB Agent Memory

- 來源：<https://github.com/TencentCloud/TencentDB-Agent-Memory>
- 預設分支：`feat/server_team`（GitHub 頁面與此分支一致；2026-10-19 有推送）
- 語言：TypeScript。README 寫目前版本 v2.0.0；文末標 MIT，GitHub 的 license 欄位是 Other，沒有對到 SPDX。
- 一句話：團隊級 agent 記憶中樞。把對話、文件、程式變成四種可治理、可共享、可裝備的記憶資產。
- 啟動：`deploy/global-images` 複製 `.env.example`，填記憶組與 proxy 組兩套 LLM 參數，跑 `./start-all.sh`。面板預設 <http://localhost:8125>。完整步驟在 `INSTALL.md`／`INSTALL_CN.md`。
- MongoDB 儲存後端是實驗功能，預設關。Wiki 與 CodeGraph 非同步建好才會到 `ready`。CodeGraph 目前優先公開 HTTPS 倉庫。

### 服務

README 一次拉起 memory-core、memory-hub、proxy。下表用倉庫目錄名對上 README 列出的四組 API。

| 套件名稱 | 分類 | 功能 | 簡述 |
|---|---|---|---|
| MemoryCore | 服務 | 對話記憶的分層存放與檢索 | 對應 Memory Core v3 API。先存原文，再蒸餾成可召回的層級。 |
| MemoryKnowledge | 服務 | 文件與程式碼知識 | 對應 Memory Knowledge v3 API。Wiki 與 CodeGraph 走這條，需要時才叫進上下文。 |
| MemoryPanel | 服務 | 人控的團隊記憶面板 | 對應 Memory Panel API，也就是 README 的 memory-hub。建團隊、審核、分享、裝備資產。 |
| MemoryProxy | 服務 | 不改客戶端協定，把記憶注入各 agent | 對應 Memory Proxy v3 API。把 agent 的 base URL 指過來即可，不必先裝外掛、hook 或 MCP。 |

### 記憶資產

| 套件名稱 | 分類 | 功能 | 簡述 |
|---|---|---|---|
| Chat Memory | 記憶資產 | 留下偏好、事實、決定與互動史 | 每個 agent 建立時就有自己的一份，不用每次重新自我介紹。預設私人。 |
| Skill | 記憶資產 | 把做過的流程收成可版本化的技能 | 含資源檔、觸發邊界、步驟與驗證。審過才能分享給團隊並裝到其他 agent。實作借用 Hermes Agent 的 Skill 程式再延伸。 |
| Wiki | 記憶資產 | 把產品文件、設計與維運手冊收成有連結圖的頁 | 受 Karpathy LLM Wiki 影響。避免每個 agent 都從檔案清單重讀。 |
| CodeGraph | 記憶資產 | 索引符號、檔案、呼叫關係與影響路徑 | 改程式前可查呼叫者與被呼叫者。圖的預先索引做法來自上游 CodeGraph 專案。 |

### 對話記憶分層

平常先用 L2／L3 把上下文抬起來；要精確事實時再用 BM25、向量與 RRF 回到 L1／L0。筆數、字數與逾時都有上限，避免記憶塞滿上下文。

| 套件名稱 | 分類 | 功能 | 簡述 |
|---|---|---|---|
| L0 Conversation | 記憶層 | 保存帶完整上下文的原始對話 | 用來核對原話、時間與出處。 |
| L1 Atom | 記憶層 | 抽出事實、偏好、約束與事件 | 精確召回可執行的資訊。 |
| L2 Scenario | 記憶層 | 依專案或場景組成知識塊 | 快速恢復一個工作上下文。 |
| L3 Core / Persona | 記憶層 | 長期輪廓、穩定模式與高層認知 | 讓 agent 很快進入這個人與這個團隊的上下文。 |

### 可見性與面板玩法

| 套件名稱 | 分類 | 功能 | 簡述 |
|---|---|---|---|
| private | 可見性 | 只有 Owner 能讀 | 團隊管理員也讀不到。新的 Chat Memory 與 Skill 預設是這個。 |
| team | 可見性 | 團隊成員可讀 | Owner 或 Admin 可管理。 |
| restricted | 可見性 | 用 User／Role／Agent 的 ACL 精準授權 | 不是整隊可見時用。 |
| agent | 可見性 | 在同一團隊裡指定裝備給哪些 agent | 例如發布技能只給發布 agent，CodeGraph 給寫碼與審查。 |
| Team Up | 面板玩法 | 建團隊、加人與 agent、畫共享邊界 | 在 Memory Hub 裡組隊。 |
| Asset Library | 面板玩法 | 瀏覽、搜尋、審核、管理四種資產 | 資產庫。 |
| Agent Loadout | 面板玩法 | 把不同資產綁到不同 agent，並調優先順序與使用方式 | 裝備，不是把全部記憶灌進一個提示。 |
| Knowledge Workshop | 面板玩法 | 建 Wiki 與 CodeGraph，看處理狀態與中繼資料 | 知識工場。冷啟動可匯入倉庫、文件與舊對話。 |
| Access Control | 面板玩法 | 在 private、team、ACL 之間切換，需要時收回共享 | 存取控制。 |

角色分兩層：全系統的 System Admin 管使用者與團隊；團隊內是 Admin 與 Member。資產另有 Owner，Owner 對自己的資產有管理權。

### 適配器

`agents/` 官方對照表是 7 個客戶端。另有 `agents/opencode` 與 `adapters/opencode` 目錄，對照表沒有列 OpenCode。接入用 `agents/setup-proxy.sh`，或 `agents/skills/setup-proxy`。本地 skill、記憶、歷史對話用 `agents/asset-import.ts --source <客戶端>` 匯入。

| 套件名稱 | 分類 | 功能 | 簡述 |
|---|---|---|---|
| claude-code | 適配器 | 走 Anthropic Messages，互動表單選 team／agent | 設定在 `~/.claude/settings.json` 或 `ANTHROPIC_BASE_URL`。工作階段標頭主要是 `x-claude-code-session-id`。 |
| codebuddy | 適配器 | 走 OpenAI Chat Completions | 設定在 `~/.codebuddy/models.json`。工作階段標頭主要是 `x-conversation-id`。 |
| codex | 適配器 | 走 OpenAI Responses API，含預設閘 | 設定在 `~/.codex/config.toml`。IDE Plan mode 的支援寫在下一版 v2.0.1 計畫裡。 |
| workbuddy | 適配器 | 桌面走 Responses、網頁走 Chat | 設定在 `~/.workbuddy/models.json`。可靜默透傳。 |
| dsh | 適配器 | DeepSeek Harness，走 OpenAI Chat Completions | 設定在 `~/.dsh/settings.yaml`。沒有工具時可 headless 略過表單。新客戶端的參考實作。 |
| hermes | 適配器 | 走 OpenAI Chat Completions，用標頭預選、沒有表單 | 設定在 `~/.hermes/config.yaml`。標頭缺了就略過。 |
| openclaw | 適配器 | 與 Hermes 相同，標頭預選 | 設定在 `~/.openclaw/openclaw.json`。倉庫主題含 openclaw-plugin。 |
| opencode | 適配器 | 倉庫裡有 `agents/opencode` 與 `adapters/opencode` | 七客戶端對照表未描述它的協定。接之前先讀該目錄，不要沿用上表。 |
| setup-proxy | 技能 | 逐步探測環境、驗證連線、寫入某個 agent 的 Proxy 設定 | 檔案在 `agents/skills/setup-proxy/SKILL.md`。給 Claude Code、CodeBuddy 等讀了再操作。 |
| setup-proxy.sh | 腳本 | 互動式把一個 agent 接到 Memory Proxy | `bash agents/setup-proxy.sh`。會備份原設定為 `.bak`。技能最後以非互動模式呼叫它。 |
| asset-import.ts | 腳本 | 把各客戶端磁碟上的 skill、記憶、歷史工作階段掃進 Memory Hub | `tsx agents/asset-import.ts --source <客戶端> --agent-id --team-id`。加 `-y` 為非互動全量。 |
| sdk/memory-core | SDK | 程式側呼叫 Memory Core 的目錄 | 路徑存在。這次沒有讀到獨立的套件說明，呼叫方式以該目錄為準。 |

任何相容 OpenAI API 的客戶端都可把 base URL 指到 `http://<proxy>:<port>/<agent-source>/<spaceId>`。本地實例的 spaceId 固定 `default`。標頭齊（Bearer、team、agent、task、conversation）就直接註冊工作階段並注入資產，不再彈表單。

### 基準與限制

| 套件名稱 | 分類 | 功能 | 簡述 |
|---|---|---|---|
| PersonaMem | 基準 | 測長互動後還會不會正確用使用者資訊 | README 載明未啟用 48%，啟用後 76%。 |
