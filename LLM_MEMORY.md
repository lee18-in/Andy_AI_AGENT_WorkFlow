# LLM_MEMORY.md — 工作記憶（本倉用；規則見 AGENTS.md）

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態

- 目前階段: plan（user 於 2026-12-11 15:04 宣告「切到 plan」）
- 最後更新: 2026-12-11 15:08 / 當時階段: plan
- 交接基準 commit: 7c3b085 [build] 使用者簽結主倉待審：f9f744e..e46be56
- 進行中任務: 〈C〉D52 hook 五檢規劃（草稿）待 user 換機器會審後定案。
- 阻塞點: 無
- 已解除: 2026-12-11 11:49 user 簽結 `f9f744e..e46be56`(D15 單審同步)；10:58 會審通過 `5a1435c..c297263`(changelog 拆檔)；2026-12-10 20:03 會審通過 `97917d9..12264bd`(Grok headless 修復)；19:33 會審通過 `77d8056..57764e0`(D11～D14＋B1～B4)；2026-12-09 21:01 會審通過 `12529c7..827c094`(D50)；歷次見〈G〉及 `ARCHIVE.md`。

## B. 專案架構（已定案）

- **B1 核心決策(D1～D51)**與 **B4 建置/測試指令**：不重複存放，詳見同 dir `COMPONENT_MAP.md` §0 與 §2。
- **B2 結構**：外層獨立 repo（`.gitattributes`、`scripts/hooks/{pre-commit,commit-msg}`、`scripts/{check_hooks,sync_skills,install_local_skills}.sh`、`skills/{agent-workflow,agent-git-sync,agent-council}/`、`docs/`、`AGENTS.md` v21、`CLAUDE.md`/`GEMINI.md`、`LLM_MEMORY.md`、`COMPONENT_MAP.md`、`ARCHIVE.md`、`修憲提案.md`、`LLM_Skills/PLAYBOOK.md`、`tests/`）；交付物 `src/AI_AGENT_Playbook_{Online(v21),LOCAL(v14)}.md`。
- **B3 契約摘要**：
  - **P1 Review Loop**：異動 `LLM_MEMORY.md`/`README.md`/`ARCHIVE.md` 外 file 觸發（純 Branch C 憲法同步 `AGENTS.md`/`CLAUDE.md`/`GEMINI.md` 免寫記憶與免逐倉重審，D45）；`git diff <交接基準 commit>..HEAD -- <本 dir>` review；禁未清空同 context 自審與派 subagent 代審(D8)；`/clear`(非 `/compact`)重讀三檔獨立起手視同 new session；支援事後簽結與事前豁免(D34)；待決採 §5 白話優缺點編號呈現（純缺陷禁假優缺點，D41/D44）。
  - **P2 Git Hooks**：`commit-msg` 驗 `[plan|build|maintain|takeover]`(白名單 `Merge/Revert/fixup!/squash!`)；`pre-commit` 強制帶管轄 `LLM_MEMORY.md`（僅放行同層純憲法同步 `AGENTS.md`/`CLAUDE.md`/`GEMINI.md`，D45），配 §0 自檢防空設與母本 `scripts/check_hooks.sh`。
  - **P3 版本化(分支 C)**：整數版號（Online v20／LOCAL v13），`AGENTS.md` 整份覆蓋、`LLM_MEMORY.md` 只追加不改寫（純同步不碰記憶）。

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
- [ ] **D52 審閱 B 類轉 hook 五檢（狀態: 草稿，2026-12-11 15:04）**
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
  - 待裁：
    - 2A 鎖定區標記 `<!-- LOCKED:START -->`／`<!-- LOCKED:END -->`（建議：零歧義、渲染不可見；缺點：現有已定案區須逐一補標）；2B 沿用標題「狀態: 已定案」（免改現檔；各倉寫法不一致易誤判）。
    - 3A 時間比對固定 `TZ=Asia/Taipei`（建議：雲端 UTC／Mac／Win 一致；缺點：出國工作不準）；3B 用執行機器系統時區（雲端 UTC 大量誤報）。
  - 不涵蓋：B 類其餘 4 項（文件/`.ino` 參數不一致、PPT 溢出、stub bootstrap、IR 碼未同步）專案綁定，不做通用 hook；A 類 7 項屬各倉補 test，另案。
  - 步驟：①定案 → build 實作 5 檢＋每檢正/負向 test（既有 hooks 51 項須全過）②`run_tests.py` 5/5 PASS ③new session／會審 ④同步 8 倉（各倉記 log）⑤試行 2 週後統計誤報，必要時調門檻或降為警告。
  - 驗收：每檢至少 1 正向擋/警告＋1 負向放行 test；9 倉 hook md5 一致；誤報致無法 commit 時有不違 §4（禁 `--no-verify`）之解法：修內容或走 `[plan]`。
- [ ] 待議(未裁)：test 後 `git status` 髒檢查；會審試 Zen/PAL MCP consensus；ko-cli 對比 Claude Squad 等；減輕交接日誌負擔；規則遵守統計 script(3B)。

## D. 中期目標

- （目前無）

## E. 長期目標

- （目前無）

## F. 交接日誌

### 2026-12-11 15:04 [plan] Claude Code (Opus 5.5)

- 完成了什麼: 依 user「切到 plan 寫提案」切 `plan`，將 15:02 提案寫成〈C〉D52 完整草稿（動機、39 項分類依據、五檢規則與擋/警告分界、perl 依賴、2A/2B 與 3A/3B 待裁、不涵蓋項、步驟與驗收）。僅改本檔。
- 驗證方式: `workflow_check.py .`；`git diff --check`；未驗證草案技術可行性（待會審）。
- 下一個 agent 該做什麼: 本次改動需要審閱：user 換機器 `[會審]` D52 草稿，brief＝三檔＋`git diff 7c3b085..HEAD -- LLM_MEMORY.md`。逐項核：①五檢各自誤報情境（含 merge commit、封存搬移日誌、改寫舊標題）②擋/警告分界是否合理③`commit-msg` 能否取得 staged diff 判鎖定區④perl 在 Win Git Bash／macOS 可用性⑤是否與既有 `pre-commit` 記憶檔強制衝突⑥39 項分類抽 3 項回查原文。結論後由 user 裁 2A/2B、3A/3B 並定案；定案前禁動 `scripts/hooks/`。
- 地雷警告: 階段 `plan`，build 前須 user 再宣告；15:08 依 user 指示快轉併入 `main` 並推送（user 工作流單一 main）。

### 2026-12-11 15:02 [build] Claude Code (Opus 5.5)

- 完成了什麼: 唯讀盤點 9 倉 §2.1／會審不通過紀錄 39 項：C 語意/事實/實機 22、B 機械檢查可擋 10、A 補 test 可擋 7；審閱層非疊床架屋，但約 44% 放錯層。提案 hook 五檢（草案）：①日誌標題時間（未來擋、早 >3h 警告）②非 `[plan]` commit 改〈已定案〉區擋（配 `commit-msg`）③md 相對連結死檔擋、錨點警告④新增行含韓文警告⑤已刪 code 字串殘留 docs 警告；Unicode 處理建議依賴 perl；預估覆蓋 B 類 6/10。
- 驗證方式: 未驗證（純分析未改 code）；分類報告僅存 session scratchpad 未入庫。
- 下一個 agent 該做什麼: 待 user 裁示：1 是否切 `[plan]` 寫入 B 區草案；2〈已定案〉標記 2A `<!-- LOCKED:START/END -->`／2B 沿用「狀態: 已定案」；3 時區 3A 固定 `Asia/Taipei`／3B 本機時區。注意 §1 build 禁改 `scripts/hooks/*`，實作須 plan 定案明示授權後再補 `tests/run_hook_tests.sh` 並同步 8 倉。
- 地雷警告: 接手時 `core.hooksPath` 為空，已設 `scripts/hooks`＋`chmod +x`；雲端容器時區 UTC，本筆時間以 `TZ=Asia/Taipei date` 取得。

### 2026-12-11 11:49 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 使用者於 2026-12-11 11:49 明示「簽結」— **使用者已審閱結案** `f9f744e..e46be56`（`skills/agent-council` D15 單審同步，經 `MC cah` 實打跑通且單審 0 blocking），清〈阻塞點〉並覆寫交接基準為 `e46be56`。
- 驗證方式: `git diff --name-only` 僅異動本檔（純簽結免再審）；`workflow_check.py .` 0 FAIL；`git diff --check`。
- 下一個 agent 該做什麼: 無（本倉與 `Model_Council` 均無待審；下次寫 `COMPONENT_MAP.md` 前須先分流，現 15,634 B ≈95%）。
- 地雷警告: 僅本地提交未 `push`。

### 2026-12-11 11:44 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 執行 D15 單審 `solo-review-20261211-pending`（`MC cah`，單審 `C=opus/high`；`status=unresolved`、`degraded=claude`、0 輪 1 呼，非跨模型共識；原改動為 Opus 撰寫屬同模型複查）併審 `f9f744e..HEAD`：**0 blocking，建議 user 可簽結**（`SKILL.md` 單審說明與實作一致、`lib/council.py`/`council.sh`/`prompts`/`schemas` 副本零漂移、兩處記憶基準與門檻合規）。未套用 suggest：`SKILL.md` 補「1 call 失敗重試 1 次」與 `[會審 <code>]`／裸代號觸發說明、單審降級文案優化、未實跑 `run_tests.py`。已下壓 `11:24` 待審入〈阻塞點〉、封存 12-10 已結案 7 筆入 `ARCHIVE.md` 減重，基準守 `f9f744e`。
- 驗證方式: `council.sh run --spec cah`（exit 0，`final.md` 原樣摘錄）；`workflow_check.py .` 0 FAIL；`git diff --check`。
- 下一個 agent 該做什麼: 單審不算 §2.1 審結；待 user 簽結（「我看過，結案」）或改跑跨模型會審後再覆寫基準。
- 地雷警告: 僅改記憶與封存檔（免再審）並刪 `/tmp` 暫存；未 `push`；單審禁當 §2.1 通過。

### 2026-12-11 11:24 [build] Claude Code (Opus 5.5)

- 完成了什麼: 同步 `Model_Council` D15 單審至 `skills/agent-council/`：`SKILL.md` 步驟 3 加 Solo review `[MC <code>]`(恰 1 代號、1 呼、沿用降級輸出、不算會審/§2.1)；`sync_skills.sh` 同步 `lib/council.py`。為何：user 要 C 內一鍵叫 A 單審當參考(詳 `Model_Council` B1 D15)。
- 驗證方式: `scripts/run_tests.py` 5/5 PASS（sync 13/13、skills 56、council 58、hooks 51、e2e 9）。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff f9f744e..HEAD -- skills/agent-council`（SKILL.md 單審敘述與實作一致、副本零漂移）。與 `Model_Council` 併審。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 僅本地提交未 `push`；symlink 安裝即時生效。

### 2026-12-11 10:58 [build] Claude Code (Opus 5.5)

- 完成了什麼: 依 §2.1 `Council Review`（抽 A=`gemini-4-neon-medium`/C=`opus/medium`、審 A=`gemini-4-neon-medium`/C=`opus/medium`、合 C=`opus/medium`，`converged` 1 輪 5 呼、`degraded=None`）審 `5a1435c..c297263`（排除 `Model_Council`）→ **會審通過（PASS，0 blocking）**。拆檔逐 byte 還原 src/、`--check` 13/13、src/ 與 AGENTS.md 零變動皆過。覆寫基準 `c297263`。suggest 未套用：`--check` 加反向驗證(src 缺尾端換行盲點)、`mktemp` 補 trap、補 split_playbook 負向測試、COMPONENT_MAP 第 13 行 skills 55→56。
- 驗證方式: `agent-council` `changelog-split-review-20261211-1054`（`final.md`）；純記憶更新未改 code；已刪 `/tmp/council/` 與暫存 brief。
- 下一個 agent 該做什麼: 無（無待審；下次寫 `COMPONENT_MAP.md` 前須先分流，現 15,634 B ≈95%）。
- 地雷警告: 僅本地提交未 `push`；copy 安裝機器須重跑 `install_local_skills.sh`。

### 2026-12-11 10:11 [build] Claude Code (Opus 5.5)

- 完成了什麼: 依 user 授權瘦身 skill 內 Playbook 副本：sync_skills.sh 改拆檔同步，文末〈版本紀錄〉移至 references/playbook-{online,local}-changelog.md，主檔只留指引（online 81→48 KB、local 53→37 KB）；SKILL.md 手動分支 C 加讀 changelog；src/ 與模板零變動、不升版。為何：平時導入／稽核少讀歷史，詳 docs/skills-runtime.md。
- 驗證方式: run_tests.py 5/5 PASS（sync 13/13、skills 56、council 57、hooks 51、e2e 9）；主檔去指引＋changelog 與 src/ cmp 逐 byte 一致（online/local 皆無損）。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 5a1435c..HEAD -- . ':!Model_Council'`（git diff 5a1435c..HEAD（sync_skills.sh 拆檔邏輯與 --check、SKILL.md 分支 C 指引、changelog 指引文字）。等待 new session（或 /clear 清空 context，建議換模型）審閱。）。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 僅本地提交未 push；symlink 安裝即時生效，copy 安裝機器須重跑 install_local_skills.sh。

## G. 已封存結論（唯讀）

> 2026-07-05～12-10 舊日誌、A 區已解除歷史與 D1～D39 詳細決策皆存同 dir `ARCHIVE.md`（請先讀檔頭 `## 0. 索引總表`）。
> - 12-10 15:57～20:03：D11～D14 多方盲抽／選單／代號同步與首輪 FAIL→修正→複審 PASS、Grok headless 修復同步與會審 PASS 全數審結（2026-12-11 搬入 `ARCHIVE.md`）。
> - 12-09 15:30～21:01：Online v21/LOCAL v14（D51）全 9 倉同步與 D50 P1～P4 實作／會審通過全數審結（詳 `ARCHIVE.md`）。
> - 12-03～12-09 15:25：D49 `config/models.json`＋三級強度＋標記檔反推對照檔＋D50 定案計畫全數審結（詳 `COMPONENT_MAP.md` D49/D50、`ARCHIVE.md`）。
> - 11-27～12-02：D40～D48（3 支標準 Skills、Online v17～v20／LOCAL v11～v13、MIT 授權）全數審結（詳 `COMPONENT_MAP.md`、`ARCHIVE.md`）。

<!-- 專案技術脈絡見同 dir COMPONENT_MAP.md（AGENTS.md §0）。 -->
