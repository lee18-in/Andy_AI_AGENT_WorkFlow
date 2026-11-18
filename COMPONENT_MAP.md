# COMPONENT_MAP.md — AI_AGENT_WorkFlow 不衰減知識庫

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## 0. 六十秒進入狀況

- **專案定位**：開發並維護多 AI Agent 交接工作流（Playbook），本身亦以自我實踐（dogfooding）方式運行。
- **核心交付物**（位於 `src/`）：
  - `src/AI_AGENT_Playbook_Online.md`：適用於使用 Git 的專案（目前 **v12**）。
  - `src/AI_AGENT_Playbook_LOCAL.md`：適用於完全不用 Git 的純資料夾專案（目前 **v6**）。
- **建置指令**：無（純文件與測試腳本專案）。
- **測試指令**（於 repo 根目錄 `Development_Learning_Notes/` 執行）：
  - `sh AI_AGENT_WorkFlow/tests/run_hook_tests.sh`（模板 6 兩支 Git Hook 與前提缺失自檢共 40 項情境）
  - `sh AI_AGENT_WorkFlow/tests/run_e2e_playbook_tests.sh`（兩份 Playbook 分支 A／B／C 端對端導入 9 項情境）
- **黃金鐵律**：改動 `src/` 任一份 Playbook 後，commit 前必跑上述兩套測試並將結果寫入交接日誌；`AGENTS.md` 為憲法，未經使用者明示或宣告 `plan` 定案前禁止修改。

---

## 1. 專案結構與跨模組契約

```
Development_Learning_Notes/       ← .git 位於此層（monorepo 共用）
├── .gitattributes                ← 鎖定 scripts/hooks/* text eol=lf 防 Linux dash CRLF 死鎖
├── scripts/hooks/pre-commit      ← 自動往上尋找成對 AGENTS.md + LLM_MEMORY.md 判定管轄記憶檔
├── scripts/hooks/commit-msg      ← 檢查 [plan|build|maintain|takeover] 標籤與 Merge/Revert 白名單
└── AI_AGENT_WorkFlow/            ← 本專案根目錄
    ├── AGENTS.md                 ← 規則層（不變，目前 Online v12）
    ├── CLAUDE.md / GEMINI.md     ← @./AGENTS.md 轉接頭
    ├── LLM_MEMORY.md             ← 狀態與交接流水帳（會衰減）
    ├── COMPONENT_MAP.md          ← 長期知識庫（不衰減，本檔）
    ├── ARCHIVE.md                ← 歷史封存庫（不在強制閱讀清單）
    ├── AGENTS下次要改的清單.md   ← 下次憲法與 Playbook 改動收集籃
    ├── UserPersonalizedMemory/   ← 使用者個人化記憶（2026-10-28 自 AndyLee18_Personal_Resume 搬入；正本 UPM.md）
    ├── LLM_Skills/PLAYBOOK.md    ← 外部 LLM 工具／技能／記憶架構參考目錄（pstack、TencentDB 等）
    ├── 憲法候選議題-宣告未驗證.md ← 2026-09-12 全機稽核事證材料（D29～D33 原始提案）
    ├── src/
    │   ├── AI_AGENT_Playbook_Online.md
    │   └── AI_AGENT_Playbook_LOCAL.md
    └── tests/
        ├── extract_template.py
        ├── run_hook_tests.sh
        └── run_e2e_playbook_tests.sh
```

---

## 2. 核心決策與否決理由（D1～D35 已定案）

- **D1～D4（專案結構）**：外層本身採用標準 `AGENTS.md` + `LLM_MEMORY.md` 正常開發專案結構，移除獨立 `NewProject/`，單一 Playbook 入口涵蓋分支 A（全新）／B（既有防禦導入）／C（版本升級）。
- **D5～D10（Review Loop 與 Git Hooks）**：
  - 異動記憶檔／說明檔以外的檔案時觸發 Review Loop，於交接日誌文字標記「本次改動需要審閱」，不設額外 commit 標籤。
  - 嚴禁同一 session 左手審右手（D8）。
  - `pre-commit` 未包含管轄之 `LLM_MEMORY.md` 時完全硬擋，不留例外通道（D7）。
- **D11～D13（版本化與憲法純化）**：`AGENTS.md` 採整份覆蓋制零例外；`LLM_MEMORY.md` 只追加不改寫；依專案而異的技術脈絡移出 `AGENTS.md` §5（v10 起歸入 `COMPONENT_MAP.md`）。
- **D14～D24（Online 與 LOCAL 雙變體）**：
  - 拆為 `online`（Git）與 `local`（無 Git，採 `_handover/snapshots/YYYY-MM-DD-HHMM-<階段>/` 快照制與 `_handover/HOWTO.md` 操作手冊）。
  - 兩變體版本號各自獨立，藉由 `<!-- Playbook-Variant: online|local -->` 守衛防止跨變體誤升。
  - 快照固定排除 `_handover/`（防指數膨脹）與敏感檔（`.env`、`*.key`、`*.pem`、`credentials*`）。
- **D25（消滅自我指涉）**：Online 版 A 區欄位定名為「交接基準 commit」（記接手當下 HEAD，工作期間不再更動），解決「把本次 commit hash 寫進記憶檔會改變 hash」之數學無解問題，並使 `git diff <基準>..HEAD` 能涵蓋前一手多筆 commit。且明訂 **「先審，後覆蓋」**。
- **D26（巢狀管轄與錨點收斂）**：作用範圍僅限本目錄；`pre-commit` 以「同目錄同時存在 `AGENTS.md` 與 `LLM_MEMORY.md`」作為工作流根目錄錨點，消滅範例資料夾單獨一份記憶檔造成的誤擋死鎖。
- **D27～D28（覆蓋保留與架構裁決）**：Online 版覆蓋舊 `AGENTS.md` 前記下 `git log -1 --format='%h' -- AGENTS.md` 供 `git show` 找回；平行設計衝突一律以「在架構上消滅缺陷類別（自動判定優於人工設定）」為裁決基準。
- **D29～D34（v11／LOCAL v5 接手自檢、必填驗證與雙軌結案）**：§0 接手自檢 `core.hooksPath`（D29，取代否決之 D31 狀態欄）；交接日誌必填 `驗證方式:` 與長期地雷分流 `COMPONENT_MAP.md`（D30）；`run_hook_tests.sh` 補前提缺失對照測試（D32，測試若自造前提即無法保證生產環境前提成立）；否決跨專案通用陷阱清單（D33）；§2.1 增列使用者簽結、批次審閱、待審達 2 筆軟性提醒、待審下壓保護與 `ARCHIVE.md` 免審（D34）。
- **D35（v12／LOCAL v6 語意邊界精煉、對人訂正與去贅字）**：(1) §0 `ARCHIVE.md` 改為「本檔所在目錄的 `ARCHIVE.md`」；`COMPONENT_MAP.md` 缺檔時先確認本檔目錄再建含〈六十秒進入狀況〉空殼後讀；「同一工作階段」改為「同一輪接手」（保留「換階段」指 §1）；(2) Online §0 明訂其他非空 `hooksPath` 不改成 `scripts/hooks`、`chmod` 失敗不中斷接手且不必每輪問使用者；環境自檢／保存現場地雷若獨立成新條目須先走待審下壓；(3) 劃清「為什麼這樣決定」進 `COMPONENT_MAP.md`、日誌「為何改」只留一行；§2.1 寫死待審達 2 筆軟性提醒不免除審閱，「不硬擋」管的是提交（LOCAL 為交接）而非跳過審閱開工；(4) 新增 §6〈對人訂正〉（只限本輪對話剛做的回答，已交接 commit／快照與已定案計畫仍走 §1 與 §2.1）；(5) 全文去贅字縮短上下文。
- **2026-11-18 實測驅動之下一輪修憲審計結論與否決方案（未正式入憲，供下輪討論基準）**：
  - **為何否決「新增第 4 份文件紀錄專案建議上下文＋進場讀檔提醒」**：①實測 `buswatch` `COMPONENT_MAP.md` 已達 `74.3 KB（29,175 Qwen tok）`、必讀三檔共 `42,010 tok`（搭 Claude Code `~21K` 底噪即達 `63K` 撞破 `64K`），等 AI 讀完檔才提醒已觸發 `PromptTooLongError` 來不及；②再加第 4 份必查文件違背 D13 三層分工、增加固定必讀稅且手寫估計很快過期；③本地 32GB 硬體限制屬運行環境差異，應放在本機啟動腳本（啟動前零 Token 掃描）而非綁死雲端開發通用憲法。
  - **五項 TODO 修憲防呆邊界**：①**`COMPONENT_MAP.md` 防膨脹**：現行「永不封存」非禁壓縮，只因未寫上限與整理機制致 AI 只敢追加；改版需區分「失效歷史進 `ARCHIVE.md`」與「有效明細外移按需子檔如 `docs/`」、主檔保留核心紅線＋一句精確指路防多輪翻找反耗 Token，並同步檢視 §2.1 免審清單（僅豁免四檔時外移 `docs/` 會觸發待審阻塞）；②**Git 同步衝突（§2）**：禁於工作樹另存 `*.ours`/`*.theirs` 防 `[takeover]` 誤提交或外洩（改讀 Git `:1:`/`:2:`/`:3:` 或暫存 `/tmp/` 用完即刪），須明定 `LLM_MEMORY`/`COMPONENT_MAP` 合併保序、`pull --rebase` 改寫基準 hash 處理、`merge` 受 `pre-commit` 約束、量化門檻與禁擅自裁決業務/憲法衝突；③**`Micro-Loop`（D 區）**：純筆記倉佔多數且無建置迴圈，硬入 `AGENTS.md` 違 D13 並倍增工具呼叫 Token，宜作程式碼倉可選原則；④**`B-Step 2` 掃描對照表（D 區）**：掃描實況屬 `B-Step 4` 非 `B-Step 2`，且 `Playbook_Online.md` 已 `63.7 KB`（2 萬+ tok）不宜塞大表，真缺漏為 `B-Step 1`（L96）漏列檢查 `COMPONENT_MAP.md`；⑤**多 LLM 分化規則（E 區）**：工具專屬約束留外層轉接頭／啟動器，維持全域憲法本體極簡。

---

## 3. 環境隱性條件與跨專案地雷

1. **檔頭英文編碼標記不可刪（v9 修正）**：`AGENTS.md`、`LLM_MEMORY.md`、`COMPONENT_MAP.md`、`README.md`、`ARCHIVE.md` 頂端的 `> - **Language and Encoding Standards**: ...` 是為防止 Cursor 等編輯器載入時重複編碼偵測，刪掉會退化回舊 bug。
2. **`core.hooksPath` 屬本機 `.git/config` 設定**：不隨 `git clone` 同步，換機或新 clone 後若未設定 `scripts/hooks`，Git Hook 會完全靜默空轉（已由 §0 強制接手自檢根除）。
3. **POSIX sh 腳本 LF 換行強制要求**：`scripts/hooks/*` 必須維持 LF（由根目錄 `.gitattributes` 的 `scripts/hooks/* text eol=lf` 保證），否則在 Debian/Ubuntu（`/bin/sh` 為 `dash`）會因 `#!/bin/sh\r` 直接 `exit 2` 導致所有 commit 死鎖。
4. **Windows PowerShell 執行測試注意**：PowerShell 預設無 `sh` 別名，執行測試需透過 Git Bash（例如 `& "C:\Users\AndyLee\AppData\Local\Programs\Git\bin\sh.exe" AI_AGENT_WorkFlow/tests/run_hook_tests.sh`）。
5. **升級版號同步陷阱**：修改 `src/AI_AGENT_Playbook_Online.md` 或 `LOCAL.md` 升版時，必須同時更新：
   - 文首 `> Playbook 版本：**vN**`
   - 模板 1 的 `<!-- Playbook-Version: N -->`
   - 文末〈版本紀錄〉
   - **C-Step 1 內文範例的版本號敘述**（歷史上 v10 升級時曾漏改 C-Step 1 第 154 行的「online 目前 v7」文字）。
6. **`Playbook_LOCAL.md` 升級模板 2 同步陷阱**：LOCAL 版升 v5+ 導入 `COMPONENT_MAP.md` 三層架構與「同一輪接手」詞彙時，除了更新模板 1（`AGENTS.md`），模板 2（`LLM_MEMORY.md`）的書寫說明也必須同步對齊。
7. **Git Bash (MSYS2) 路徑轉換與測項比對陷阱**：在 Windows Git Bash 下傳遞 `/tmp/...` 給 `git config` 會被 MSYS2 自動轉為 `C:/Users/.../AppData/Local/Temp/...`。撰寫 `run_hook_tests.sh` 第 12 節測試 `agent-hooks` 不覆寫時，應以 `*agent-hooks*` 萬用字元或相對路徑斷言，不可寫死 `/tmp/cursor-agent-hooks` 字串相等比對。

---

## 4. 驗證台帳

| 日期 | 驗證項目 | 環境與方法 | 結果 |
|------|----------|------------|------|
| 2026-08-11 | 回歸測試與 E2E 導入測試初建 | `run_hook_tests.sh` + `run_e2e_playbook_tests.sh` | 36/36 PASS、9/9 PASS |
| 2026-09-12 | 本機 Hook 攔截反向實測 | `core.hooksPath=scripts/hooks` 下故意漏 `LLM_MEMORY.md` 與故意缺階段標籤 | 兩支 hook 均正確攔截並印出預期錯誤 |
| 2026-10-22 | 全新 Session 批次審閱（6 項阻塞點）與雙套件實測 | Windows 10 + Git Bash `sh.exe` 實跑兩套測試，並以 `git diff` 逐一核對阻塞點 (1)～(6) | 36/36 PASS、9/9 PASS；阻塞點 (1)～(6) 全數通過結案 |
| 2026-10-22 | Online v11／LOCAL v5 正式寫入與端對端驗收 | 產出第 11 版 `AGENTS.md`，同步更新 `AI_AGENT_Playbook_Online.md`（v11）、`AI_AGENT_Playbook_LOCAL.md`（v5）與 `tests/run_hook_tests.sh`（新增第 12 節），實跑雙套件 | 40/40 PASS、9/9 PASS |
| 2026-10-28 | Online v12／LOCAL v6 升版與目錄全文件同步驗收 | 審結 `AGENTS下次要改的清單.md` 九條後，依使用者指示升版為 `AGENTS.md`（v12）、`AI_AGENT_Playbook_Online.md`（v12）、`AI_AGENT_Playbook_LOCAL.md`（v6），同步更新本目錄 `README.md`、`COMPONENT_MAP.md`、`LLM_MEMORY.md`、清空清單並實跑雙測試套件 | `run_hook_tests.sh` 40/40 PASS、`run_e2e_playbook_tests.sh` 9/9 PASS（Online v11→v12、LOCAL v5→v6 升級與守衛全數通過） |
