# COMPONENT_MAP.md — AI_AGENT_WorkFlow 不衰減知識庫

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## 0. 六十秒進入狀況

- **專案定位**：開發並維護多 AI Agent 交接工作流（Playbook），本身亦以自我實踐（dogfooding）方式運行。
- **核心交付物**（位於 `src/`）：
  - `src/AI_AGENT_Playbook_Online.md`：適用於使用 Git 的專案（目前 **v11**）。
  - `src/AI_AGENT_Playbook_LOCAL.md`：適用於完全不用 Git 的純資料夾專案（目前 **v5**）。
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
    ├── AGENTS.md                 ← 規則層（不變）
    ├── CLAUDE.md / GEMINI.md     ← @./AGENTS.md 轉接頭
    ├── LLM_MEMORY.md             ← 狀態與交接流水帳（會衰減）
    ├── COMPONENT_MAP.md          ← 長期知識庫（不衰減，本檔）
    ├── ARCHIVE.md                ← 歷史封存庫（不在強制閱讀清單）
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

## 2. 核心決策與否決理由（D1～D34 已定案）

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

---

## 3. 環境隱性條件與跨專案地雷

1. **檔頭英文編碼標記不可刪（v9 修正）**：`AGENTS.md`、`LLM_MEMORY.md`、`COMPONENT_MAP.md`、`README.md`、`ARCHIVE.md` 頂端的 `> - **Language and Encoding Standards**: ...` 是為防止 Cursor 等編輯器載入時重複編碼偵測，刪掉會退化回舊 bug。
2. **`core.hooksPath` 屬本機 `.git/config` 設定**：不隨 `git clone` 同步，換機或新 clone 後若未設定 `scripts/hooks`，Git Hook 會完全靜默空轉（v11 候選 #1 擬於 §0 強制接手自檢）。
3. **POSIX sh 腳本 LF 換行強制要求**：`scripts/hooks/*` 必須維持 LF（由根目錄 `.gitattributes` 的 `scripts/hooks/* text eol=lf` 保證），否則在 Debian/Ubuntu（`/bin/sh` 為 `dash`）會因 `#!/bin/sh\r` 直接 `exit 2` 導致所有 commit 死鎖。
4. **Windows PowerShell 執行測試注意**：PowerShell 預設無 `sh` 別名，執行測試需透過 Git Bash（例如 `& "C:\Users\AndyLee\AppData\Local\Programs\Git\bin\sh.exe" AI_AGENT_WorkFlow/tests/run_hook_tests.sh`）。
5. **升級版號同步陷阱**：修改 `src/AI_AGENT_Playbook_Online.md` 或 `LOCAL.md` 升版時，必須同時更新：
   - 文首 `> Playbook 版本：**vN**`
   - 模板 1 的 `<!-- Playbook-Version: N -->`
   - 文末〈版本紀錄〉
   - **C-Step 1 內文範例的版本號敘述**（歷史上 v10 升級時曾漏改 C-Step 1 第 154 行的「online 目前 v7」文字）。
6. **`Playbook_LOCAL.md` 升級模板 2 同步陷阱**：LOCAL 版升 v5 導入 `COMPONENT_MAP.md` 三層架構時，除了更新模板 1（`AGENTS.md`），模板 2（`LLM_MEMORY.md`）的 E 區與 A-Step 3／B-Step 2／B-Step 4 的搬遷目標也必須同步對齊 `COMPONENT_MAP.md`（其中「快照額外排除項目」需明確規範存放位置）。
7. **Git Bash (MSYS2) 路徑轉換與測項比對陷阱**：在 Windows Git Bash 下傳遞 `/tmp/...` 給 `git config` 會被 MSYS2 自動轉為 `C:/Users/.../AppData/Local/Temp/...`。撰寫 `run_hook_tests.sh` 第 12 節測試 `agent-hooks` 不覆寫時，應以 `*agent-hooks*` 萬用字元或相對路徑斷言，不可寫死 `/tmp/cursor-agent-hooks` 字串相等比對。

---

## 4. 驗證台帳

| 日期 | 驗證項目 | 環境與方法 | 結果 |
|------|----------|------------|------|
| 2026-08-11 | 回歸測試與 E2E 導入測試初建 | `run_hook_tests.sh` + `run_e2e_playbook_tests.sh` | 36/36 PASS、9/9 PASS |
| 2026-09-12 | 本機 Hook 攔截反向實測 | `core.hooksPath=scripts/hooks` 下故意漏 `LLM_MEMORY.md` 與故意缺階段標籤 | 兩支 hook 均正確攔截並印出預期錯誤 |
| 2026-10-22 | 全新 Session 批次審閱（6 項阻塞點）與雙套件實測 | Windows 10 + Git Bash `sh.exe` 實跑兩套測試，並以 `git diff` 逐一核對：(1) `ebe69d6` 僅刪 `src/Online/` 六檔殘留；(2) `0662379` 根目錄 `ARCHIVE.md` 壓縮 07-06～07-18 且保留有效長期地雷；(3) 秀水 4 筆完整搬入子目錄；(4) `c788509..fedaf45` 候選議題引述之行號 81/133/373 與 §4 原文完全準確；(5) `d849b12..ddd17a3` `LLM_Skills/PLAYBOOK.md` 收 pstack 56 技能/23 劇本與 TencentDB，據實標註 `opencode` 未列於七客戶端表與 `sdk/memory-core` 無獨立說明，無誇大；(6) 本檔〈B5〉v11 初審修正版通過，額外抓出模板 2 E 區未對齊 `COMPONENT_MAP.md` 與 C-Step 1 版號寫死 v7/v2 兩處實作補正點 | 36/36 PASS、9/9 PASS；阻塞點 (1)～(6) 全數通過結案 |
| 2026-10-22 | Online v11／LOCAL v5 隔離沙箱模擬測試 | 於 `$env:TEMP` 建立獨立沙箱套用〈B5〉全部改動（不動 repo 正式檔），實跑 `run_e2e_playbook_tests.sh`（Online v10→v11、LOCAL v4→v5）與新增第 12 節前提缺失／自檢測試（12a～12h） | E2E 9/9 PASS；第 12 節 8 項情境驗證通過（並抓出 MSYS2 `/tmp` 路徑轉換細節，見 §3 #7） |
| 2026-10-22 | Online v11／LOCAL v5 正式寫入與端對端驗收 | 依使用者明示產出第 11 版 `AGENTS.md`，並同步更新 `src/AI_AGENT_Playbook_Online.md`（v11）、`src/AI_AGENT_Playbook_LOCAL.md`（v5）與 `tests/run_hook_tests.sh`（新增第 12 節），實跑 `run_e2e_playbook_tests.sh` | 9/9 PASS（Online v10→v11、LOCAL v4→v5 升級與守衛全數通過） |
