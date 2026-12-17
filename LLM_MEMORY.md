# LLM_MEMORY.md — 工作記憶（本倉用；規則見 AGENTS.md）

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態

- 目前階段: build（user 於 2026-12-12 20:21 語音宣告「開始 build」）
- 最後更新: 2026-12-17 10:59 / 當時階段: build
- 交接基準 commit: 75d4bdd [plan] 依 user 全照推薦定案 D52（2A＋3A＋R1～R4）
- 進行中任務: 〈C〉D52 步驟③會審 Fail，待 user 裁修法後修正→複審→④同步 9 倉；分層記憶修憲草案 `修憲草案.md`（Online v22/LOCAL v15）會審 Fail，修條文須 user 切 `[plan]`。
- 阻塞點: 12-17 10:54 `[會審]` 判 Fail，待 user 裁示（禁自修）：①D52 實作 `75d4bdd..5e79d5c` 2 blocking（檢3 誤擋 GFM 註腳／行首 `[標籤]:`；模板 6 含 D52 仍標 v21＋`workflow_upgrade.py` 不升既有雙 hook）→ 12-17 10:59 依 user 裁 1A 修畢，待複審 `eb5397b..HEAD`②分層記憶修憲草案 `修憲草案.md`／`修憲提案.md`（`75d4bdd..HEAD`）5 blocking（升版後 `AGENTS.md` ≈16,508 B 超 16,384；L1/LOCKED 範圍矛盾；常設免審未列永不免審清單；ARCHIVE 格式託付機檢不存在；分支 C 機械搬遷假設失準＋v22 綁 D52 ④⑤須 user 裁）；全文見 `ARCHIVE.md`〈2026-12-17 會審報告：review-blockers-1217〉。
- 已解除: 2026-12-17 10:54 會審通過 `COMPONENT_MAP.md` 分流 `docs/env-pitfalls.md`（`85af155`）；2026-12-11 15:14 new session 審 D52 草稿 `7c3b085..64f638e` 通過（附 R1～R4 定案前修正）；11:49 user 簽結 `f9f744e..e46be56`(D15 單審同步)；10:58 會審通過 `5a1435c..c297263`(changelog 拆檔)；2026-12-10 20:03 會審通過 `97917d9..12264bd`(Grok headless 修復)；歷次見〈G〉及 `ARCHIVE.md`。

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

### 2026-12-17 10:59 [build] Claude Code (Opus 5.5)

- 完成了什麼: user 裁 1A 修 D52 兩 blocking：①檢3 參考連結定義排除 `[^註腳]:`、行尾僅容 title、目標須含 `/ . #` 或 `<>`（`[標籤]: 說明` 不再誤擋）②兩 hook 加 `# hook-rev: 1`（模板 6 修訂號，獨立 Playbook-Version），`workflow_upgrade.py` 改依標準簽名＋rev 落後覆寫雙 hook（取代僅升 pre-v19 pre-commit）；模板 6 加修訂號說明；`sync_skills.sh`。未升 v22（屬修憲）。
- 驗證方式: `run_tests.py` 5/5 PASS（skills 57、hooks 87：新增註腳／標籤放行、參考定義死連結仍擋、無 rev 標準雙 hook 自動升級）；perl `-c` 抽出段 OK；`sync --check` 13/13。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff eb5397b..HEAD`（regex 漏抓／誤擋、hook-rev 升級是否誤覆自訂 hook）。等待 new session（或 /clear 清空 context，建議換模型）審閱；②修憲草案待 user 切 `[plan]`。
- 地雷警告: 往後改 hook 必 `hook-rev` +1，否則既有倉不升級。

### 2026-12-17 10:54 [build] Claude Code (Opus 5.5)

- 完成了什麼: user `[MC aax cam. aah cam . cam]` 會審〈阻塞點〉3 項（抽 A=gemini-4-neon-xhigh C=opus/medium｜審 A=gemini-4-neon-high C=opus/medium｜合 C=opus/medium；converged，2 輪 7 呼叫，A 首抽 10 min timeout 重試成功）。結論照抄：①D52 實作 Fail（2 blocking、12 suggest）②修憲草案 Fail（5 blocking、10 suggest）③`COMPONENT_MAP.md` 分流 `會審通過`（0 blocking，suggest：v22 推行時反引號路徑改 md 相對連結）。§0 防膨脹：F 區 09:44/09:45 兩筆移 `ARCHIVE.md`＋索引。基準未覆寫（①②待裁）。
- 驗證方式: 會審 `final.md`（原文封存 `ARCHIVE.md`；模型讀碼＋唯讀 perl/python 複驗註腳誤擋與 16,508 B 實算）；未實跑 `run_tests.py`。
- 下一個 agent 該做什麼: 等 user 裁示①②之 blocking 修法（含 1.2 是否「模板 6 暫留 v21、併 v22」降為已知待辦）；裁後依階段修正，再 new session／會審複審。禁自修。
- 地雷警告: 階段 build，②修法屬草案條文須 user 切 `[plan]`。

### 2026-12-17 09:48 [build] Claude Code (Opus 5.5)

- 完成了什麼: 依 user「跑簡易測試→都寫進草案」：`run_tests.py` 5/5 PASS；`修憲草案.md` 補 D52 對齊（L1 包 LOCKED 由檢2 保護、指路用 md 連結由檢3 擋死鏈、模板 6 五檢併 v22、D52 ④與 v22 同輪同步）、試行起點 `docs/env-pitfalls.md`、Duet 批次＋跟進、§7 驗證紀錄；`修憲提案.md` `CR-AGENT-001` 補架構（本機 CLI→Remote Control→Duet 驅動；app/web 入口；權限沿用本機）；12-17 09:21 日誌移 `ARCHIVE.md`。
- 驗證方式: `run_tests.py` 5/5 PASS（hooks 85）；`workflow_check.py .`；草案條文未驗證。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 952af99..HEAD -- 修憲草案.md 修憲提案.md`（D52 對齊是否與已定案 D52 一致、v22 併模板 6 範圍）；併〈阻塞點〉同 `[會審]`。
- 地雷警告: 無。

### 2026-12-17 09:29 [plan] Claude Code (Opus 5.5)

- 完成了什麼: 依 user「寫草案」建 `修憲草案.md`（Online v22/LOCAL v15）：模板 1 逐字異動（層級表、L2 指路、例外白名單、Crafts 節、§1 plan 微調）、模板 2 移 B3/B4 至 L1、分支 C 非純同步、LOCAL 待補、開工清單；`修憲提案.md` 狀態改指草案；同 session 依 user 裁 T2＝2A（各倉自列子檔指路表）、T3＝`agent-crafts`、T4＝本倉、T1＝1A、T5＝5B 更新草案＋例外格式＋電報體極限壓縮，無待裁。
- 驗證方式: `workflow_check.py .`；`git diff --check`；草案未驗證（未改 `src/`、未跑 test）。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 7c3b085..HEAD -- 修憲草案.md 修憲提案.md`，核 ①層級表與現行 §0/§2.1/§4 無矛盾 ②例外白名單不放寬紅線 ③分支 C 搬遷可機械化範圍 ④+2.2 KB 常駐成本是否可接受；⑤常設免審與縮減未放寬紅線。等待 new session（或 /clear 清空 context，建議換模型）審閱；可與〈阻塞點〉D52 併同 `[會審]`。
- 地雷警告: 階段 `plan`；未 push；定案前禁動 `src/`/`AGENTS.md`。

### 2026-12-12 20:31 [build] Claude Code (Opus 5.5)

- 完成了什麼: user 20:21 語音宣告「開始 build」切 build；D52 步驟①：hooks 加 5 檢（含 R1～R4），模板 6 同步＋`sync_skills.sh`；`run_hook_tests.sh` 補 §14～19 共 34 項；2A 本檔〈B〉〈C〉D52 與 `COMPONENT_MAP.md` §2 補 LOCKED；F 區 2 筆移 `ARCHIVE.md`。為何：見 `COMPONENT_MAP.md` D52。
- 驗證方式: `run_hook_tests.sh` 83 PASS／1 SKIP(ksh)；`run_tests.py` 4/5（council 舊失敗，改動前即同）；sh/bash/dash `-n`；`wc -c`。
- 下一個 agent 該做什麼: 本次改動需要審閱：等待 new session（或 /clear 清空 context，建議換模型）審閱 `75d4bdd..HEAD`：①五檢誤報②perl 於 Win Git Bash／macOS 實跑③模板 6 改動是否升 v22（屬修憲，未做）④`workflow_upgrade.py` 不會升級新 hook，步驟④須另補。
- 地雷警告: clone 後 `core.hooksPath` 空，已設＋`chmod +x`；`COMPONENT_MAP.md` 16,311 B 近門檻須先分流；未併 main。

## G. 已封存結論（唯讀）

> 2026-07-05～12-10 舊日誌、A 區已解除歷史與 D1～D39 詳細決策皆存同 dir `ARCHIVE.md`（請先讀檔頭 `## 0. 索引總表`）。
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
