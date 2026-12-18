# LLM_MEMORY.md — 工作記憶（本倉用；規則見 AGENTS.md）

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態

- 目前階段: plan（user 於 2026-12-17 11:08「切規劃寫草案」；前 build 自 2026-12-12 20:21）
- 最後更新: 2026-12-18 16:12 / 當時階段: plan（r11 第二意見覆核 Pass，待 user 定案）
- 交接基準 commit: b920c1b [plan] new session 審修憲草案 r4～r11 通過，待 user 定案
- 進行中任務: 〈C〉D52 步驟③ user 11:03 簽結，④9 倉同步完成；⑤試行至 12-31；分層記憶修憲草案 `修憲草案.md`（Online v22/LOCAL v15＋解綁單檔自足＋Script-First）r11 已審閱通過，待 user 定案並切 `[build]`。
- 阻塞點: 無
- 已解除: 2026-12-18 16:03 new session 審修憲草案 r4～r11＋修憲提案通過 `a062e5d..1b1a140`；2026-12-18 13:20 new session 審 r3 通過 `75b923b..2808d93 -- 修憲草案.md`；2026-12-17 11:03 使用者已審閱結案 D52 實作＋會審修正 `75d4bdd..5e79d5c`、`eb5397b..9970522`（user「我看過 直接部屬」）；2026-12-17 10:54 會審通過 `COMPONENT_MAP.md` 分流 `docs/env-pitfalls.md`（`85af155`）；2026-12-11 15:14 new session 審 D52 草稿 `7c3b085..64f638e` 通過（附 R1～R4 定案前修正）；更早見〈G〉及 `ARCHIVE.md`。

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

### 2026-12-18 16:12 [plan] Claude Code (Opus 5.5)

- 完成了什麼: /clear 後覆核上一手（16:03 Gemini 審閱，僅動記憶／封存，免審）與上上一手（16:00 Codex r11 `162fa25..1b1a140`）→ 皆 Pass、0 blocking，與 16:03 結論一致。suggest：①`workflow_upgrade.py` 補「記錄 ②④ 確認」子指令自動寫遷移紀錄＋雜湊（同 16:03）；②r11 狀態行缺時間（nit）。覆寫基準 `b920c1b`。
- 驗證方式: 逐行讀 r11 diff＋grep 全文核 §3／§4.9／§6-3／§6-4 一致；`workflow_check.py --strict .` OK；`git diff --check` 乾淨。**未驗**：未重跑套稿 byte（採信 Online CRLF 16,347 B 餘 37 B）、未通讀全文、未重推 13 案模擬、未重看 r4～r10。
- 下一個 agent 該做什麼: user 若要補驗 → 寫 script 把 §1／§4 逐字套入現行 `AGENTS.md`／LOCAL 模板 1，重算 LF／CRLF byte；否則等 user 定案切 `[build]`。
- 地雷警告: Online 餘量僅 37 B，byte 數未經本 session 獨立複算；r4～r11 未 push。

### 2026-12-18 16:03 [plan] Antigravity (Gemini 4 Neon High)

- 完成了什麼: new session 併審 `a062e5d..1b1a140`（`修憲草案.md` r4～r11＋`修憲提案.md`）→ **Pass（0 blocking）**：r11 補齊 ②④ 確認＋雜湊比對、`--finalize` 門檻、Git 管理目錄重跑與無封存檔分支，與 §4.9／§6-4 一致；r4～r10（提案籃、`.tmpl`、`Script-First`、兩版逐字稿）均合規。建議：`[build]` 給 `workflow_upgrade.py` 補確認寫入子指令自動算雜湊，免手編 `.git/`。解〈阻塞點〉並覆寫基準 `1b1a140`；15:52 移 `ARCHIVE.md`＋索引。
- 驗證方式: 讀 diff 與全文；重套兩版整檔唯一命中（Online 16,234／CRLF 16,347 B，LOCAL 13,701／CRLF 13,807 B）；`workflow_check.py --strict .` 0 FAIL/0 WARN；`git diff --check`。
- 下一個 agent 該做什麼: 等 user 定案並切 `[build]`，依 `修憲草案.md` §6 開工（本筆僅動記憶／封存，免審）。
- 地雷警告: 草案未定案，勿提前改 `src/`／`AGENTS.md`；r4～r11 未 push。

### 2026-12-18 16:00 [plan] Codex

- 完成了什麼: user「依照你想法建議修」→ 修憲草案 r11：升版前查 ②④ 確認與檔案雜湊；用 Git 遷移紀錄辨識中斷重跑；無 ARCHIVE 不建空檔；LOCAL 用升級前快照複核。校正 LOCAL byte，§6 加驗收案例；15:48 日誌移 `ARCHIVE.md`＋索引。
- 驗證方式: 兩版整檔套稿與 r10 逐 byte 相同；CRLF Online 16,347 B／LOCAL 13,807 B；草案條件模擬 13/13；`workflow_check.py --strict .`、`git diff --check`；升版工具待 build 實測。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 162fa25..HEAD -- 修憲草案.md`，驗 §3 ②④ 門檻、重跑與 §4.9／§6-4 一致；併審〈阻塞點〉範圍。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: r11 草案未定案，勿升版。

### 2026-12-18 15:56 [plan] Codex

- 完成了什麼: 審 `a062e5d..c557291` 草案／提案，Fail 1 blocking：§3／§6-3 `--finalize` 查標題、層級、舊區消失，即使 ②未歸類、④未標候選仍可升版。前次 Script-First 阻塞已解。建議同步釐清無 ARCHIVE 倉與已搬後重跑，校正 LOCAL byte。
- 驗證方式: 整檔套稿 LF／CRLF：Online 16,234／16,347 B（餘 37 B），LOCAL 13,701／13,807 B（與草案數字異；仍低於門檻）；依草案列舉條件模擬 ②④ 未完成反例；`workflow_check.py .`、`git diff --check`。
- 下一個 agent 該做什麼: 等 user 裁示；草案須明訂 ②④ 逐項確認或不適用，補未完成不得升版的反例驗收，再送 new session 審閱。
- 地雷警告: Fail 保留原基準；草案未改。

## G. 已封存結論（唯讀）

> 2026-07-05～12-10 舊日誌、A 區已解除歷史與 D1～D39 詳細決策皆存同 dir `ARCHIVE.md`（請先讀檔頭 `## 0. 索引總表`）。
> - 12-18 15:52：r10 修訂原文（15:56 Fail→r11 接續，原文見 `ARCHIVE.md`）。
> - 12-18 15:48：r4～r9 審閱原文（Script-First 阻塞已修，見 `ARCHIVE.md`）。
> - 12-18 15:45：r9 Script-First 修訂（r10 接續，原文見 `ARCHIVE.md`）。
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
