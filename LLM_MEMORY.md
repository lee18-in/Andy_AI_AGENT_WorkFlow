# LLM_MEMORY.md — 工作記憶（本倉用；規則見 AGENTS.md）

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態

- 目前階段: build
- 最後更新: 2026-12-10 17:11 / 當時階段: build
- 交接基準 commit: 77d8056 [build] 記錄主倉 D50 重審會審通過結案
- 進行中任務: `agent-council` 同步 `Model_Council` D11～D14(選單、快速代號、句點分組、`[MC]`)，待併審。
- 阻塞點: 15:57/16:07 D11＋D12 `SKILL.md` 待審 `77d8056..`(user 令與 D13/D14 一起審，併入 17:11 日誌)
- 已解除: 2026-12-09 21:01 會審通過 `12529c7..827c094`(D50 P1～P4＋B1/B2，`Model_Council` 20:45 過)；16:50 user 簽結 `c3e4d58..12529c7`(Online v21/LOCAL v14)；15:25 跨模型審 `1a82732..13cf835` 過；14:16 user 簽結 D49；歷次見〈G〉及 `ARCHIVE.md`。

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
- [ ] 待議(未裁)：test 後 `git status` 髒檢查；會審試 Zen/PAL MCP consensus；ko-cli 對比 Claude Squad 等；減輕交接日誌負擔；規則遵守統計 script(3B)。

## D. 中期目標

- （目前無）

## E. 長期目標

- （目前無）

## F. 交接日誌

### 2026-12-10 17:11 [build] Claude Code (Opus 5.5)

- 完成了什麼: 依 user 逐項裁定同步 `Model_Council` D13/D14 至 `skills/agent-council/SKILL.md`：`[會審]`/別名 `[MC]` 對話框簡化選單＋終端機 `pick` 游標選單；快速代號 `…抽 …審 …合` 或句點 `抽 . 審 . 合`，`n抽m審` 選填；角色 n≥2 抽、m≥1 審(a/c)、合任一側；加〈Smoke Test〉固定題「1=1 只論純算術」；`README.md` 會審列同步；`sync_skills.sh` 同步執行檔。
- 驗證方式: `scripts/run_tests.py` 5 套 PASS(council 53)；`sync_skills.sh --check` 11/11 OK；實模型 V16 見 `Model_Council`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 77d8056..HEAD -- skills/agent-council README.md`(D11～D14 併審)，查 SKILL 選單/代號/預設表與 `Model_Council` B0.12 一致、副本零漂移。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 全域 skill 為 symlink 即時生效；待審中依 user「全同步」推送(D42-2：push≠審結)。

### 2026-12-10 15:57 [build] Claude Code (Opus 5.5)

- 完成了什麼: user 令「切 plan & 直接實作測試」→ `Model_Council` D11 多方盲抽(A/C＋O=codex、G=grok 盲抽，C 合併、A/C 互審)；母倉 `sync_skills.sh` 同步執行檔，`skills/agent-council/SKILL.md` 補 `[會審 ACOG]`、`盲抽=BL 審=AL` 快捷詞與呼叫量 7～11；覆寫基準 `77d8056`(無待審)。
- 驗證方式: `scripts/run_tests.py` 5 套全 PASS(council 46)；`sync_skills.sh --check` 11/11 OK；實模型 ACOG converged 8 呼(詳 `Model_Council` V14)。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 77d8056..HEAD -- skills/agent-council`，查 `SKILL.md` 快捷詞對應參數正確、副本與 SSOT 一致。(16:07 追加 D12：`SKILL.md` 改唯一代號 `[會審 abl cbl obl gbl抽 aam cam審]`→`--spec`，舊快捷詞全廢；run_tests 5 套 PASS、council 47)等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 未 `push`；全域 skill 為 symlink，即時生效。

### 2026-12-09 21:01 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 §2.1 `Council Review`（`C=opus/medium`、`A=gemini-4-neon-high`，`converged`、1 輪 5 呼、`degraded=None`）複審 `12529c7..HEAD -- . ':!Model_Council'` → **會審通過（PASS，0 blocking）**。B1（`push_down_pending_review` 保留縮排與章節空行、`workflow_upgrade.py` 共用）、B2（`detect_pending_review` 排除縮排原文行）、回歸測試、hooks 零改動、0 `__pycache__`、SSOT 逐 byte 一致與日誌驗證紀錄全過。清〈阻塞點〉、覆寫基準 `827c094`。suggest（`top_base..HEAD` 去重、手寫縮排邊界、`workflow_upgrade` `changed`、`COMPONENT_MAP` 55→56、端對端補測、`(?:\n[ \t]*)+\Z`）未套用。
- 驗證方式: `agent-council` `d50-rereview-20261209-2055`（`final.md`）；純記憶更新未改 code；已刪 `/tmp/council/` 與暫存 brief。
- 下一個 agent 該做什麼: 無（主倉與 `Model_Council` 均無待審；下次寫 `COMPONENT_MAP.md` 前須先封存/分流，現 15,555 B >93%）。
- 地雷警告: 僅本地提交未 `push`；無 symlink 機器 `git pull` 後須重跑 `install_local_skills.sh`。

### 2026-12-09 20:51 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user 裁決修正會審 blocking 缺陷 B1/B2：①`_workflow_lib.py` `push_down_pending_review()` 保留 `group(2)` 前導換行／縮排與尾端章節空行（`trailing_sep`），並讓 `workflow_upgrade.py` 改用同函式消滅重複缺陷；②`detect_pending_review()` `blk_items` 排除 `>=4` 格空白／tab 縮排原文行（`blk_rev` 維持寬鬆）根除單筆誤報 `BACKLOG>=2`；③`tests/test_skills.py` 補末欄空行、既有／二次下壓、同筆冪等與無 `<hash>..HEAD` 單筆計數回歸測（55→56）。
- 驗證方式: `python3 scripts/run_tests.py` 5/5 PASS（sync 11/11、skills 56 OK、council 41 OK、hooks 51/51、e2e 9/9）；`workflow_check.py .` 0 FAIL；0 `__pycache__`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 12529c7..HEAD -- . ':!Model_Council'`，重點複核 B1/B2 修法與回歸測試。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 基準維持 `12529c7` 不覆寫；僅本地提交未 `push`。

### 2026-12-09 20:45 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 §2.1 `Council Review`（`C=opus/medium`、`A=gemini-4-neon-xhigh`，`converged`、2 輪 6 呼、`degraded=None`）會審 `12529c7..HEAD -- . ':!Model_Council'` → **不通過（FAIL）**。2 項 blocking 皆於 `_workflow_lib.py`：(B1) `push_down_pending_review()`（L309/L320–333）於末欄首次下壓吃章節空行，二次／多行阻塞點因 `strip()` 壞格式（`workflow_upgrade.py` L448/L450 同型；`test_log_push_down_idempotent_and_guards` 僅呼 1 次缺冪等／二次測）；(B2) `detect_pending_review()`（L256–279）`strip()` 丟縮排致摘要與原文重複計數，單筆誤報 `BACKLOG>=2`。其餘過；suggest 未套用。
- 驗證方式: `agent-council` `d50-review-20261209-2025`（`final.md`，兩側唯讀重現 B1/B2）；純記憶更新未改 code；已刪 `/tmp/council/` 與暫存 brief。
- 下一個 agent 該做什麼: 等候 user 裁決後修 B1/B2（含 `workflow_upgrade.py` 共用與回歸測），再送審 `12529c7..HEAD`；基準維持 `12529c7`。
- 地雷警告: 依 §2.1 審敗禁自修已停手；`COMPONENT_MAP.md` 已 15,555 B（>93%），下次寫前須封存/分流；未 `push`。

### 2026-12-09 16:59 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依會審定案完成 D50 Step 1～5：①抽 `_workflow_lib.py`（門檻 `>`、共用 regex／待審、防 `__pycache__`）重構 scan/upgrade；②P1 `handover.py`（`start`/`log` 隔離基準、巢狀排除、原子寫）；③P2 `workflow_check.py`（合規閘門、不動 hooks）；④P3 `scripts/run_tests.py`（5 套 6 行、Win `sh` 偵測與 SKIP exit 4）；⑤P4 同步 `skills/agent-council/lib/council.py`；同步文件與 `test_skills.py`（42→55）。
- 驗證方式: `python3 scripts/run_tests.py` 5/5 PASS（sync 11/11、skills 55、council 41、hooks 51/51、e2e 9/9）；`workflow_check.py .` 0 FAIL；0 `__pycache__`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 12529c7..HEAD -- . ':!Model_Council'`（併審 `Model_Council` P4），核 D25 基準隔離、P2 門檻與 P3 退出碼。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 僅本地提交未 `push`；無 symlink 機器 `git pull` 後須重跑 `install_local_skills.sh`。

### 2026-12-09 16:50 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: ①user 於 16:50 明示「我看過 v21 結案」→ 記 `使用者已審閱結案`，涵蓋 `c3e4d58..12529c7`(Online v21/LOCAL v14)，清〈阻塞點〉並覆寫基準 `12529c7`；②記錄 D50 P1～P4 設計會審收斂結論（C=`opus/medium`、A=`gemini-4-neon-xhigh`，`converged`、2 輪 7 呼 0 重試、0 未解 blocking：Step 0 先封存→Step 1 共用層 `_workflow_lib.py`→Step 2 P1 `handover.py` `start`/`log`→Step 3 P2 `workflow_check.py`→Step 4 P3 `scripts/run_tests.py`→Step 5 P4 `council.py` `runs.jsonl`＋`COUNCIL_RUNS_FILE`）；③Step 0 封存 11-27～12-09 舊日誌入 `ARCHIVE.md` 瘦身。
- 驗證方式: 純記憶／封存檔更新；`LLM_MEMORY.md` 瘦身至 <8 KB；刪除 `/tmp/council/d50-harness-20261209-1540` 與暫存 brief。
- 下一個 agent 該做什麼: 依會審定案規格小步實作 Step 1→Step 5（每步跑 test）。
- 地雷警告: 僅本地提交未 `push`。

### 2026-12-09 15:30 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user 裁 1B 併加快速修憲條文升 Online v21／LOCAL v14（D51）：(1)雙版 §5 `Plain Replies` 補預設上限（`<=10 short lines`，非必需或未追問略檔名／hash／測試明細）；(2)雙版 §4 明訂小幅安全修憲略過草案前須先呈現字句並獲使用者明確回覆 `同意快速修憲`；同步 `skills/`、`README.md`、`COMPONENT_MAP.md`（封存 v18/v19 台帳入 `ARCHIVE.md`）；全 9 倉 39 處 `AGENTS.md` 同步為最終 v21 並分階段 commit（他倉純憲法同步免寫記憶，D45）。
- 驗證方式: `sync_skills.sh --check` 11/11 OK；`test_skills.py` 42/42 OK；`run_hook_tests.sh` 51/51 PASS；`run_e2e_playbook_tests.sh` 9/9 PASS；`Model_Council` 37/37 OK；`COMPONENT_MAP.md` 15,558 B <16 KB；全 9 倉 39 處 `UP_TO_DATE`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff c3e4d58..HEAD -- . ':!Model_Council'`，核 v21/v14 §5 條文、雙版同步點與 `ARCHIVE.md` 封存索引。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 全 9 倉皆僅本地提交未 `push`；v21 依 user 1B 裁示已同步全倉，審不過須回退各倉 `AGENTS.md`。

## G. 已封存結論（唯讀）

> 2026-07-05～12-09 舊日誌、A 區已解除歷史與 D1～D39 詳細決策皆存同 dir `ARCHIVE.md`（請先讀檔頭 `## 0. 索引總表`）。
> - 12-03～12-09 15:25：D49 `config/models.json`＋三級強度＋標記檔反推對照檔＋D50 定案計畫全數審結（詳 `COMPONENT_MAP.md` D49/D50、`ARCHIVE.md`）。
> - 11-27～12-02：D40～D48（3 支標準 Skills、Online v17～v20／LOCAL v11～v13、MIT 授權）全數審結（詳 `COMPONENT_MAP.md`、`ARCHIVE.md`）。

<!-- 專案技術脈絡見同 dir COMPONENT_MAP.md（AGENTS.md §0）。 -->
