# LLM_MEMORY.md — 工作記憶（本倉用；規則見 AGENTS.md）

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態

- 目前階段: plan（user 於 2026-12-17 11:08「切規劃寫草案」；前 build 自 2026-12-12 20:21）
- 最後更新: 2026-12-18 15:52 / 當時階段: plan（修憲草案 r10 依 15:48 審閱全建議修訂，待審）
- 交接基準 commit: 2808d93 [plan] 清 A 已解除舊項（已封存），LLM_MEMORY.md 降至 16 KB 下
- 進行中任務: 〈C〉D52 步驟③ user 11:03 簽結，④9 倉同步完成；⑤試行至 12-31；分層記憶修憲草案 `修憲草案.md`（Online v22/LOCAL v15＋解綁單檔自足＋Script-First）r10 待審（plan）。
- 阻塞點: 修憲草案 r4～r10 待審 `a062e5d..HEAD -- 修憲草案.md`（r4～r9 於 12-18 15:48 new session 審 Fail 1 blocking；r10 依 user「依照你全建議修」修訂，詳〈F〉15:52）。
- 已解除: 2026-12-18 13:20 new session 審 r3 通過 `75b923b..2808d93 -- 修憲草案.md`；2026-12-17 11:03 使用者已審閱結案 D52 實作＋會審修正 `75d4bdd..5e79d5c`、`eb5397b..9970522`（user「我看過 直接部屬」）；2026-12-17 10:54 會審通過 `COMPONENT_MAP.md` 分流 `docs/env-pitfalls.md`（`85af155`）；2026-12-11 15:14 new session 審 D52 草稿 `7c3b085..64f638e` 通過（附 R1～R4 定案前修正）；更早見〈G〉及 `ARCHIVE.md`。

## B. 專案架構（已定案）

<!-- LOCKED:START -->
- **B1 核心決策(D1～D51)**與 **B4 建置/測試指令**：不重複存放，詳見同 dir `COMPONENT_MAP.md` §0 與 §2。
- **B2 結構**：外層獨立 repo（`.gitattributes`、`scripts/hooks/{pre-commit,commit-msg}`、`scripts/{check_hooks,sync_skills,install_local_skills}.sh`、`skills/{agent-workflow,agent-git-sync,agent-council}/`、`docs/`、`AGENTS.md` v21、`CLAUDE.md`/`GEMINI.md`、`LLM_MEMORY.md`、`COMPONENT_MAP.md`、`ARCHIVE.md`、`修憲提案.md`、`LLM_Skills/PLAYBOOK.md`、`tests/`）；交付物 `src/AI_AGENT_Playbook_{Online(v21),LOCAL(v14)}.md`。
- **B3 契約摘要**：
  - **P1 Review Loop**：異動 `LLM_MEMORY.md`/`README.md`/`ARCHIVE.md` 外 file 觸發（純 Branch C 憲法同步 `AGENTS.md`/`CLAUDE.md`/`GEMINI.md` 免寫記憶與免逐倉重審，D45）；`git diff <交接基準 commit>..HEAD -- <本 dir>` review；禁未清空同 context 自審與派 subagent 代審(D8)；`/clear`(非 `/compact`)重讀三檔獨立起手視同 new session；支援事後簽結與事前豁免(D34)；待決採 §5 白話優缺點編號呈現（純缺陷禁假優缺點，D41/D44）。
  - **P2 Git Hooks**：`commit-msg` 驗 `[plan|build|maintain|takeover]`(白名單 `Merge/Revert/fixup!/squash!`)；`pre-commit` 強制帶管轄 `LLM_MEMORY.md`（僅放行同層純憲法同步 `AGENTS.md`/`CLAUDE.md`/`GEMINI.md`，D45），配 §0 自檢防空設與母本 `scripts/check_hooks.sh`。
  - **P3 版本化(分支 C)**：整數版號（Online v20／LOCAL v13），`AGENTS.md` 整份覆蓋、`LLM_MEMORY.md` 只追加不改寫（純同步不碰記憶）。
<!-- LOCKED:END -->

## C. 短期目標

- [x] Online v18/LOCAL v12 正式升版、Skills 修補、`README.md` 重構與全 8 倉升級（2026-11-27 14:41 user 簽結）
- [x] Online v19/LOCAL v13（D45 純憲法同步免寫記憶）、新版 `pre-commit`、`workflow_upgrade.py` 與全 8 倉同步＋清理 v10～v18 洗版日誌並推送（2026-11-27，本倉 v19 審結通過）
- [x] **省 token harness 化(已定案 D50，2026-12-09 Step 0→5 實作＋B1/B2 修正均已會審通過結案)**：
  - P1 交接 script `skills/agent-workflow/scripts/handover.py`：自動取本機時間、`git log -1` 填基準、產日誌骨架(4 欄＋標題格式)、檢大小門檻並提示封存；輸出精簡。
  - P2 檢查 script(同 dir)：驗日誌標題 regex、4 欄必填、單筆 ≤~1200 B、〈交接日誌〉>10 KB、三檔/`ARCHIVE.md` >16 KB、`ARCHIVE.md` 索引存在；由 `agent-workflow` 稽核呼叫；**禁**改 `scripts/hooks/`。
  - P3 統一 test runner(如 `scripts/run_tests.py`)：跑 `test_skills.py`＋`Model_Council` unittest(＋hooks/E2E)，成功每套 1 行、失敗只印失敗項，`--verbose` 看全文。
  - P4 會審紀錄：`Model_Council/lib/council.py` 每次 `run` 結束附 1 行 JSONL 至本機(如 `~/.config/agent-council/runs.jsonl`：日期/id/兩側模型＋強度/呼叫數/status)，`sync_skills.sh` 同步；ko-cli 同款紀錄另於該倉做。
  - 完成後：`SKILL.md`/`README.md`/`COMPONENT_MAP.md` 同步指令用法。
- [ ] 暫緩(user 15:14 更正：非否決，大綱看來暫覺不安全)：①`AGENTS.md` 細節移 skill——agent 建議 P2 上線後只縮「已有 script 機檢」之條文，語意紅線(禁自審等)留原文；②`COMPONENT_MAP.md` 只必讀〈六十秒〉——風險較高，須先把全部紅線濃縮入〈六十秒〉並試用；皆於 P1～P4 跑數週後再評估，屬修憲。
<!-- LOCKED:START -->
- [ ] **D52 審閱 B 類轉 hook 五檢（狀態: 已定案，2026-12-11 15:24 user「全照推薦」：2A＋3A＋納入 R1～R4）**
  - 動機：便宜模型盲抽＋交接靠審閱補可靠度；能寫成 code 判斷者不耗 token、不靠 LLM 自律。
  - 依據（9 倉含巢狀 `LLM_MEMORY.md`/`ARCHIVE.md` 不通過紀錄逐條分類，39 項，件數為下限）：C 語意/事實/實機 22、B 機械檢查可擋 10、A 補 test 可擋 7。B 類實例：日誌猜測時間×2、內部錨點死連結、混入韓文、W12 計畫殘留已刪字串、build 改寫鎖定決策（ko-cli 8→4 項）。
  - 範圍：`scripts/hooks/{pre-commit,commit-msg}`＋`tests/run_hook_tests.sh`；定案即視為 user 明示授權 build 改 `scripts/hooks/*`（§1）。
  - 五檢（僅檢 staged 新增/異動內容）：
    1. 日誌時間：新增 `### YYYY-MM-DD HH:MM` 標題晚於現在 +2 min → 擋；早於現在 >3 h → 警告。
    2. 鎖定決策保護（`commit-msg`）：commit tag 非 `[plan]` 卻刪改鎖定區行 → 擋；純新增行 → 警告。
    3. md 相對連結：目標檔不存在 → 擋；`#錨點` 對不上標題 → 警告（GitHub 中文 slug 規則複雜，不擋）。
    4. 異常文字：新增行含韓文（U+1100–11FF、U+AC00–D7AF）→ 警告；日文假名不檢（PSE／遊戲筆記合法）。
    5. 已刪字串殘留：diff 刪除行中 ≥6 字引號字串仍出現於 `*.md` → 警告（啟發式，永不擋）。
  - 依賴：Unicode／md 解析用 perl（macOS/Linux 內建、Git for Windows 附帶）；python3 Windows 不保證，不採。缺 perl → 該檢略過並印 1 行警告，不擋 commit。
  - 裁示（2026-12-11 15:24）：2A 鎖定區標記 `<!-- LOCKED:START -->`／`<!-- LOCKED:END -->`（現有已定案區須逐一補標）；3A 固定台北時間，實作用 POSIX `TZ=UTC-8`（見 R2）。
  - 不涵蓋：B 類其餘 4 項（文件/`.ino` 參數不一致、PPT 溢出、stub bootstrap、IR 碼未同步）專案綁定，不做通用 hook；A 類 7 項屬各倉補 test，另案。
  - 步驟：①定案 → build 實作 5 檢＋每檢正/負向 test（既有 hooks 51 項須全過）②`run_tests.py` 5/5 PASS ③new session／會審 ④同步 9 倉（各倉記 log）⑤試行 2 週後統計誤報，必要時調門檻或降為警告。
  - 驗收：每檢至少 1 正向擋/警告＋1 負向放行 test；9 倉 hook md5 一致；誤報致無法 commit 時有不違 §4（禁 `--no-verify`）之解法：修內容或走 `[plan]`。
  - **定案修正 R1～R4（2026-12-11 15:14 new session 審閱提出，15:24 user 裁示全數納入，實作須照辦）**：
    - R1 檢2：build 勾選已定案計畫 `- [ ]`→`- [x]`（如 buswatch B2）會被硬擋 → 排除純勾選行，或規定勾選清單不放 LOCKED 區；merge commit 走白名單即繞過檢2，須寫明。
    - R2 檢1：日誌皆台北時間、雲端容器 UTC → 3B 是 +8 h **硬擋**非誤報；建議 3A 並用 POSIX `TZ=UTC-8`（免 zoneinfo，Git Bash 可用）；僅檢 `LLM_MEMORY.md` 日誌區，排除同 commit 刪除行已有之標題（封存搬移／merge）。
    - R3 檢3：12-11 實例 RT-AX86U_Pro 死連結由「搬移目標檔」之 commit 造成，只檢新增行抓不到 → 加 `.md` D/R 時全倉搜舊路徑連結；排除 code fence／inline code／`ARCHIVE.md` 逐字封存；解 `%20`／`<>`；以 `git ls-files` 比對（macOS 不分大小寫）。
    - R4 雜項：步驟④「8 倉」vs 驗收「9 倉」不一致；檢4 補 U+3130–318F；hooks 基線以 `run_tests.py` 實數為準（本容器 root 49 PASS／1 SKIP）。
    - 已答：③ `commit-msg` 內 `git diff --cached` 可取 staged（`-a`／路徑 commit 亦由 `GIT_INDEX_FILE` 對應）；④ perl Git for Windows 內附、macOS 現仍內建，須 `-CSD`／`use utf8`；⑤ 與記憶檔強制無邏輯衝突，新檢置其後並以前綴區分訊息；⑥ 抽 3 項（14s200a 韓文、心率握把猜測時間、ko-cli B1 8→4）回查皆屬 B 類。
<!-- LOCKED:END -->
- [ ] 待議(未裁)：test 後 `git status` 髒檢查；會審試 Zen/PAL MCP consensus；ko-cli 對比 Claude Squad 等；減輕交接日誌負擔；規則遵守統計 script(3B)。

## D. 中期目標

- （目前無）

## E. 長期目標

- （目前無）

## F. 交接日誌

### 2026-12-18 15:52 [plan] Claude Code (Opus 5.5)

- 完成了什麼: 依 user 15:50「依照你全建議修」修 `修憲草案.md` r10：B1 `Script-First` 補 `Within §1`＋`NEVER replaces §2.1 review`；S1 §4B／§5 舊 Playbook 大小更正；S2 `workflow_upgrade.py` 冪等重跑＋末步 `--finalize` 複驗 ①～④ 才覆蓋 `AGENTS.md`；S3 Env self-check 改 `if empty:` 分支補 `chmod +x scripts/hooks/*`、COMPONENT_MAP 句補 `in this dir`；等量縮 Layer Map／表格分隔線／L0 列／`LLM_MEMORY.md` 句抵銷。
- 驗證方式: r9 實算＋r10 異動字串 byte 差（非整檔重模擬）：Online 16,234 B（CRLF 16,347，餘 37 B）、LOCAL 13,635 B（CRLF 13,739）；每處替換 assert 命中數；`git diff --check`；`workflow_check.py .`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff a062e5d..HEAD -- 修憲草案.md`（r4～r10；重點驗 r10 `Script-First` 範圍措辭、`--finalize` 契約、等量縮是否保紅線；建議整檔重跑模擬套稿驗 byte）。等待 new session（或 /clear，建議換模型）或 `[會審]` 審閱。
- 地雷警告: 本 session 寫 r10，禁自審；基準維持 `2808d93`；未 push。

### 2026-12-18 15:48 [plan] Claude Code (Opus 5.5)

- 完成了什麼: new session 審 `a062e5d..875ae70 -- 修憲草案.md 修憲提案.md`（r4～r9）→ **Fail 1 blocking**：r9 `Script-First (High Priority…)` 未限 §1 階段權限、「LLM ONLY where code cannot decide」可讀成 test 過免 §2.1 審閱；須補範圍（如 `within §1; NEVER replaces §2.1 review`）並等量縮（CRLF 餘 44 B）。suggest：①§4B 舊 Playbook 大小誤（實測 Online 101,875 B／LOCAL 53,361 B，非 ~45／~20 KB）②`workflow_upgrade.py` 末步覆蓋者未定、重跑須冪等③r9 壓縮 Env self-check `else` 語意變寬、COMPONENT_MAP 句丟 `in this dir`。r7／r8／提案籃 why 通過。§0：15:33／15:41 兩筆移 `ARCHIVE.md`＋索引。
- 驗證方式: 讀 diff 全文；HEAD `AGENTS.md` 14,602 B（工作樹 CRLF 14,701）與草案基準一致；`pre-commit` L287 `base_name eq 'LLM_MEMORY.md'` 判檢1，`.tmpl` 免疫屬實；未重跑模擬套稿。
- 下一個 agent 該做什麼: 等 user 裁 blocking 修法（補範圍＋等量縮或其他）；修後 r10 仍須 new session／會審。
- 地雷警告: 審閱 Fail 未覆蓋基準，維持 `2808d93`。

### 2026-12-18 15:45 [plan] Antigravity (Gemini 4 Neon High)

- 完成了什麼: 依 user 15:42～15:43 指示（重複調用功能／測試優先規劃跑程式指令、一次性不寫程式、一切省 token）修 `修憲草案.md` r9：Online §1.0 與 LOCAL §4.0 於 `## 0. Mandatory First Step` 頂端加高優先權 `Script-First (High Priority, Minimize Tokens)`；同步於本草案 §1.1/1.2/1.5/1.6 與 §4.1/4.2/4.5 等量精簡措辭（零刪紅線與門檻），反增 CRLF 餘量至 44 B。§0：15:22 Codex 審閱紀錄移 `ARCHIVE.md`＋索引。
- 驗證方式: 模擬套稿 16 block 逐處唯一命中＋實算：Online 16,227 B（CRLF 16,340，餘 44 B）、LOCAL 13,646 B（CRLF 13,750）；`workflow_check.py .` 0 FAIL/0 WARN；`git diff --check`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff a062e5d..HEAD -- 修憲草案.md`（r4～r9；驗 r9 `Script-First` 條文與精簡是否保紅線、r8 §4B `.tmpl` 契約、r7 兩阻塞）。等待 new session（或 /clear，建議換模型）或 `[會審]` 審閱。
- 地雷警告: 保留原基準 `2808d93`；r7～r9 皆未 push。

## G. 已封存結論（唯讀）

> 2026-07-05～12-10 舊日誌、A 區已解除歷史與 D1～D39 詳細決策皆存同 dir `ARCHIVE.md`（請先讀檔頭 `## 0. 索引總表`）。
> - 12-18 15:33～15:41：r7／r8 修訂 2 筆（r9 接續、15:48 審閱；2026-12-18 搬入 `ARCHIVE.md`）。
> - 12-18 15:22：Codex 審 r4～r6 Fail 2 blocking 1 筆（r7 已修；2026-12-18 搬入 `ARCHIVE.md`）。
> - 12-18 14:20：r6 修 LOCAL 2 blocking＋8 suggest 1 筆（r7/r8 已接續；2026-12-18 搬入 `ARCHIVE.md`）。
> - 12-18 13:55～14:10：r5 補 LOCAL 逐字稿與 r4＋r5 會審 Fail 2 筆（r6 已修；2026-12-18 搬入 `ARCHIVE.md`）。
> - 12-18 13:31～13:50：r4 修訂與 r4 會審 Fail 2 筆（r5／r6 已修，待審併〈阻塞點〉；2026-12-18 搬入 `ARCHIVE.md`）。
> - 12-17 11:58～12-18 13:20：r3 會審 degraded 與 new session 審 r3 通過 2 筆（2026-12-18 搬入 `ARCHIVE.md`）。
> - 12-17 11:06～11:54：D52 步驟④9 倉同步、修憲草案 r2→r3 修訂與 r2 會審 Fail 共 5 筆（r3 已於 12-18 審過；2026-12-18 搬入 `ARCHIVE.md`）。
> - 12-17 10:54～10:59：阻塞點會審（①②Fail／③通過）與 D52 會審修正（11:03 user 簽結）2 筆（2026-12-17 搬入 `ARCHIVE.md`）。
> - 12-17 09:29／09:48：分層記憶修憲草案擬定與 D52 對齊（待審點併〈阻塞點〉，2026-12-17 搬入 `ARCHIVE.md`）。
> - 12-12 20:31：D52 步驟①實作日誌（審閱點已併〈阻塞點〉①；2026-12-17 搬入 `ARCHIVE.md`）。
> - 12-17 09:44～09:45：遠端合併（階段取 build）與 `COMPONENT_MAP.md` 分流（10:54 會審通過）2 筆（2026-12-17 搬入 `ARCHIVE.md`）。
> - 12-17 09:21：分層記憶提案寫入 `修憲提案.md`（plan，免審；2026-12-17 搬入 `ARCHIVE.md`）。
> - 12-11 15:02～15:24：D52 盤點→草稿→new session 審過（R1～R4）→user 定案 4 筆（2026-12-17 搬入 `ARCHIVE.md`）。
> - 12-11 11:44～11:49：D15 單審（0 blocking）與 user 簽結 `f9f744e..e46be56` 兩筆（2026-12-12 搬入 `ARCHIVE.md`）。
> - 12-11 10:11～11:24：skill Playbook 副本拆檔（主檔＋changelog）會審通過 `5a1435c..c297263`、D15 單審同步 `skills/agent-council/`（11:49 user 簽結 `f9f744e..e46be56`）審結（2026-12-11 搬入 `ARCHIVE.md`）。
> - 12-10 15:57～20:03：D11～D14 多方盲抽／選單／代號同步與首輪 FAIL→修正→複審 PASS、Grok headless 修復同步與會審 PASS 全數審結（2026-12-11 搬入 `ARCHIVE.md`）。
> - 12-09 15:30～21:01：Online v21/LOCAL v14（D51）全 9 倉同步與 D50 P1～P4 實作／會審通過全數審結（詳 `ARCHIVE.md`）。
> - 12-03～12-09 15:25：D49 `config/models.json`＋三級強度＋標記檔反推對照檔＋D50 定案計畫全數審結（詳 `COMPONENT_MAP.md` D49/D50、`ARCHIVE.md`）。
> - 11-27～12-02：D40～D48（3 支標準 Skills、Online v17～v20／LOCAL v11～v13、MIT 授權）全數審結（詳 `COMPONENT_MAP.md`、`ARCHIVE.md`）。

<!-- 專案技術脈絡見同 dir COMPONENT_MAP.md（AGENTS.md §0）。 -->
