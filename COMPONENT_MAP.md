# COMPONENT_MAP.md — AI_AGENT_WorkFlow 不衰減知識庫

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## 0. 六十秒進入狀況

- **專案定位**：開發並維護多 AI Agent 交接工作流（Playbook），本身亦以自我實踐（dogfooding）方式運行。
- **核心交付物**（位於 `src/`）：
  - `src/AI_AGENT_Playbook_Online.md`：適用於使用 Git 的專案（目前 **v14**）。
  - `src/AI_AGENT_Playbook_LOCAL.md`：適用於完全不用 Git 的純資料夾專案（目前 **v8**）。
- **建置指令**：無（純文件與測試腳本專案）。
- **測試指令**（於 repo 根目錄 `Andy_AI_AGENT_WorkFlow/` 執行）：
  - `sh tests/run_hook_tests.sh`（模板 6 兩支 Git Hook、前提缺失自檢與防空設共 44 項情境）
  - `sh tests/run_e2e_playbook_tests.sh`（兩份 Playbook 分支 A／B／C 端對端導入 9 項情境）
- **黃金鐵律**：
  1. 改動 `src/` 任一份 Playbook 後，commit 前必跑上述兩套測試並將結果寫入交接日誌；`AGENTS.md` 為憲法，未經使用者明示或宣告 `plan` 定案前禁止修改。
  2. **精省寫作鐵律**：撰寫或修訂憲法（`AGENTS.md`）、記憶（`LLM_MEMORY.md`／`COMPONENT_MAP.md`）與交接日誌一切以省 `context`／`token` 為主——不影響語意、邏輯與紅線之贅字、助詞、客套皆不寫；專有／常見技術與流程名詞（單 token 原詞如 `code`/`test`/`config`/`script`/`path`/`data`/`file`/`dir`/`commit`/`diff`/`review`/`hook` 等）直接寫原文，不強制翻繁中，禁因本流程製造冗餘 `context`。

---

## 1. 專案結構與跨模組契約

```
Andy_AI_AGENT_WorkFlow/             ← 獨立 git 倉庫（自 Development_Learning_Notes 拆出）
├── .gitattributes                  ← 鎖定 scripts/hooks/* text eol=lf 防 Linux dash CRLF 死鎖
├── scripts/hooks/pre-commit        ← 依模板 6 原文安裝：自動往上找成對 AGENTS.md + LLM_MEMORY.md
├── scripts/hooks/commit-msg        ← 依模板 6 原文安裝：檢查 [plan|build|maintain|takeover] 與白名單
├── AGENTS.md                       ← 規則層（不變，目前 Online v14）
├── CLAUDE.md / GEMINI.md           ← @./AGENTS.md 轉接頭
├── LLM_MEMORY.md                   ← 狀態與交接流水帳（會衰減）
├── COMPONENT_MAP.md                ← 長期知識庫（不衰減，本檔）
├── ARCHIVE.md                      ← 歷史封存庫（不在強制閱讀清單）
├── 修憲提案.md                     ← 常駐：憲法與 Playbook 未拍板點子／待裁提案收集籃
├── UserPersonalizedMemory/         ← 使用者個人化記憶（獨立子工作流；正本 UPM.md）
├── LLM_Skills/PLAYBOOK.md          ← 外部 LLM 工具／技能／記憶架構參考目錄（pstack、TencentDB 等）
├── 憲法候選議題-宣告未驗證.md      ← 2026-09-12 全機稽核事證材料（D29～D33 原始提案）
├── src/
│   ├── AI_AGENT_Playbook_Online.md
│   └── AI_AGENT_Playbook_LOCAL.md
└── tests/
    ├── extract_template.py
    ├── run_hook_tests.sh
    └── run_e2e_playbook_tests.sh
```

---

## 2. 核心決策與否決理由（D1～D37 已定案）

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
- **D36（Online v13／LOCAL v7：16 KB 三向分流、免審收緊 3 檔、審查人類決議規範、環境防空設、Git 同步衝突防呆與純英文術語精簡）**：(1) §0 定死單一接手順序（讀三檔 → 環境自檢 → 髒樹先保存 → 有待審先審閱 → 覆蓋 `交接基準 commit` → 開工），並於 `COMPONENT_MAP.md` 設寫入紀律（僅存已驗證事實與已定案決策）與 **16 KB** 三向分流（失效歷史進 `ARCHIVE.md`、有效明細外移按需子檔如 `docs/`、主檔留核心紅線＋指路；背景：`buswatch` 實測達 `74.3 KB`）；(2) Online §0 環境自檢先驗 repo 根目錄存在 `scripts/hooks/`（含兩支腳本）再設 `core.hooksPath`，缺目錄／腳本則保留空值勿強設；(3) Online §2 新增 Git 同步衝突防呆（禁對含雙方異動檔案 `--ours`/`--theirs` 機械覆蓋；讀 `Git index` 或系統 `temp dir` 合完即刪禁留 `working tree`；記憶檔合併順序；業務二選一或 `AGENTS.md` 衝突停手問使用者）；(4) §2.1 移出 `COMPONENT_MAP.md` 改為僅 3 檔免審，且需人類決議時回覆須詳述待決內容、建議參考選項與優缺點分析（日誌守 `1200 bytes`）；(5) 補齊 `Step 1`/`B-Step 1`/模板 1、2、5 錯漏，全憲法技術術語純英文化與去贅字（Online 體積 12906B→10487B），`tests/run_hook_tests.sh` 第 12 節補防空設測項。
- **D37（Online v14／LOCAL v8：全域決議極簡編號化、純唯讀免交接、省工具回合、`§2.1` `/clear`＋禁 `subagent` 代審與併原 §5）**：(1) 原 §2.1 人類決議規範升為全域新 **§5〈對人決議與訂正〉**（原 §6 單行化併入），強制逐條編號（`1.` `2.`…）與選項編號（`1A` `1B`…）、僅簡述待決點／建議／極簡優缺點，待點名再展開細節；(2) §0 明訂純唯讀問答且不改檔時讀畢三檔即答，免自檢／免覆蓋基準／免寫日誌（LOCAL 免快照／日誌），涉及改檔、§2.1 審閱或開工才走完整順序；(3) 時間戳改優先取自本輪系統 `metadata`（須含本機時分，否則用指令；禁推算），`LLM_MEMORY.md` 改為多 agent 併發、拉取遠端或 `edit` 匹配失敗時才先重讀，清掉〈三檔分工〉表並併原 §5（保留「（隨實況更新）」與「缺則補」；修 LOCAL 標題錯字 `三份`→`三檔`）；(4) Online §2〈同步衝突〉原地濃縮留三子列點（不外移子檔，守 D12 單檔自足）；§2.1 合併重複 3 檔免審條文，明訂 `/clear` 完全清空 `context`（非 `/compact`）重讀三檔獨立起手視同 `new session`，並全面禁止派 `subagent` 代審（守 D8）；(5) 否決刪除五檔頂端英文 UTF-8／繁中編碼標記（防 Cursor 重複偵測退化）；同步精簡 §4、模板 2／6 與 C-Step 1。
- **暫緩待議（2026-11-18 裁示，未入 v13／v7、勿視為已否決）**：D 區 `build micro-loop`／`B-Step 2` 掃描對照表、E 區多 LLM 分化規則、及第 4 份 `context window` 估算檔。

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
8. **獨立倉拆分環境整備（2026-11-18 已完成）**：自 `Development_Learning_Notes` 拆出為獨立 repo 後，已於 2026-11-18 補齊 `scripts/hooks/`（自模板 6 抽出）、`.gitattributes`（`scripts/hooks/* text eol=lf`）、啟用 `core.hooksPath=scripts/hooks`，並將 `tests/run_e2e_playbook_tests.sh` 改為 `SELF_DIR` 相對路徑與 `python3` 相容（無 GNU `sed -i` 依賴）。

---

## 4. 驗證台帳

| 日期 | 驗證項目 | 環境與方法 | 結果 |
|------|----------|------------|------|
| 2026-08-11 | 回歸測試與 E2E 導入測試初建 | `run_hook_tests.sh` + `run_e2e_playbook_tests.sh` | 36/36 PASS、9/9 PASS |
| 2026-09-12 | 本機 Hook 攔截反向實測 | `core.hooksPath=scripts/hooks` 下故意漏 `LLM_MEMORY.md` 與故意缺階段標籤 | 兩支 hook 均正確攔截並印出預期錯誤 |
| 2026-10-22 | 全新 Session 批次審閱（6 項阻塞點）與雙套件實測 | Windows 10 + Git Bash `sh.exe` 實跑兩套測試，並以 `git diff` 逐一核對阻塞點 (1)～(6) | 36/36 PASS、9/9 PASS；阻塞點 (1)～(6) 全數通過結案 |
| 2026-10-22 | Online v11／LOCAL v5 正式寫入與端對端驗收 | 產出第 11 版 `AGENTS.md`，同步更新 `AI_AGENT_Playbook_Online.md`（v11）、`AI_AGENT_Playbook_LOCAL.md`（v5）與 `tests/run_hook_tests.sh`（新增第 12 節），實跑雙套件 | 40/40 PASS、9/9 PASS |
| 2026-10-28 | Online v12／LOCAL v6 升版與目錄全文件同步驗收 | 審結 `AGENTS下次要改的清單.md` 九條後，依使用者指示升版為 `AGENTS.md`（v12）、`AI_AGENT_Playbook_Online.md`（v12）、`AI_AGENT_Playbook_LOCAL.md`（v6），同步更新本目錄 `README.md`、`COMPONENT_MAP.md`、`LLM_MEMORY.md`、清空清單並實跑雙測試套件 | `run_hook_tests.sh` 40/40 PASS、`run_e2e_playbook_tests.sh` 9/9 PASS（Online v11→v12、LOCAL v5→v6 升級與守衛全數通過） |
| 2026-11-18 | Online v13／LOCAL v7 升版、D32 防空設測試與獨立倉整備驗收 | macOS arm64 實跑 `sh tests/run_hook_tests.sh` 與 `sh tests/run_e2e_playbook_tests.sh`，並啟用本倉 `core.hooksPath=scripts/hooks` 與 `.gitattributes` | `run_hook_tests.sh` 44/44 PASS、`run_e2e_playbook_tests.sh` 9/9 PASS（Online v12→v13、LOCAL v6→v7 升級與變體守衛全數通過） |
| 2026-11-24 | Online v14／LOCAL v8 升版、模板同步與雙套件驗收 | macOS arm64 實跑 `sh tests/run_hook_tests.sh` 與 `sh tests/run_e2e_playbook_tests.sh`，並以 `python3` 核對雙版模板 1 與 `AGENTS.md` 逐位元組一致 | `run_hook_tests.sh` 44/44 PASS、`run_e2e_playbook_tests.sh` 9/9 PASS（Online 10,191 B／89 行、LOCAL 8,057 B／82 行，v13→v14 與 v7→v8 全數通過） |
