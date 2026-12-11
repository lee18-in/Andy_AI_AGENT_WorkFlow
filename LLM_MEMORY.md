# LLM_MEMORY.md — 工作記憶（本倉用；規則見 AGENTS.md）

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態

- 目前階段: build
- 最後更新: 2026-12-11 11:24 / 當時階段: build
- 交接基準 commit: f9f744e [build] 記錄 changelog 拆檔會審通過結案
- 進行中任務: `agent-council` D15 單審模式同步，待 user 審閱。
- 阻塞點: 無
- 已解除: 2026-12-11 10:58 會審通過 `5a1435c..c297263`(changelog 拆檔)；2026-12-10 20:03 會審通過 `97917d9..12264bd`(Grok headless 修復)；19:33 會審通過 `77d8056..57764e0`(D11～D14＋B1～B4)；2026-12-09 21:01 會審通過 `12529c7..827c094`(D50)；歷次見〈G〉及 `ARCHIVE.md`。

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

### 2026-12-10 20:03 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 §2.1 `Council Review`（抽 A=`gemini-4-neon-low`/C=`opus/low`/O=`gpt-6.2-sol/low`/G=`grok-4.7/low` 四方全成、審 A=`gemini-4-neon-medium`/C=`opus/medium`、合 C=`opus/medium`，`converged` 1 輪 8 呼、`degraded=None`）併審 `97917d9..12264bd` → **會審通過（PASS，0 blocking）**。SSOT 11/11 逐 byte 一致、受保護檔零改動、交接基準與記憶檔合規全過。清〈阻塞點〉、覆寫基準 `12264bd`。suggest（`parse_json_text` fence/尾端優先序與 dict 過濾等）未套用。
- 驗證方式: `agent-council` `grok-fix-review-20261210-1957`（`final.md`）；純記憶更新未改 code；已刪 `/tmp/council/` 與暫存 brief。
- 下一個 agent 該做什麼: 無（主倉與 `Model_Council` 均無待審；下次寫 `COMPONENT_MAP.md` 前須先封存/分流，現 15,555 B >94%）。
- 地雷警告: 僅本地提交未 `push`；無 symlink 機器 `git pull` 後須重跑 `install_local_skills.sh`。

### 2026-12-10 19:46 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user 授權修畢 `Model_Council` Grok headless 三項根因後，執行 `sh scripts/sync_skills.sh` 單向同步 `lib/council.py` 至 `skills/agent-council/lib/council.py`（11/11 逐 byte 一致）；覆寫基準 `97917d9`（無待審）。
- 驗證方式: `python3 scripts/run_tests.py` 5/5 PASS（sync 11/11、skills 56、council 57、hooks 51/51、e2e 9/9）；實打 `Council.call("grok", ...)` 1 呼通過 `draft` schema；`workflow_check.py .` 0 FAIL；0 `__pycache__`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 97917d9..HEAD -- skills/agent-council`（與 `Model_Council` 併審 Grok CLI 參數與 JSON 擷取）。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: `COMPONENT_MAP.md` 15,555 B（>94%）下次寫前先分流；僅本地提交未 `push`。

### 2026-12-10 19:33 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 §2.1 `Council Review`（抽 A=`gemini-4-neon-high`/C=`opus/medium`/O=`gpt-6.2-sol/medium`/G=`grok-4.7/medium`(略過)、審 A/C、合 C，`converged` 1 輪 8 呼、`degraded=None`）複審 `77d8056..57764e0` → **會審通過（PASS，0 blocking）**。B1～B4 修正、SSOT 11/11 逐 byte 一致、受保護檔零改動與記憶檔合規全過。清〈阻塞點〉、覆寫基準 `57764e0`。suggest（`README.md` L49「4 步選單」文案、`council.py` L1064 空字串互斥等）未套用。
- 驗證方式: `agent-council` `d11-14-rereview-20261210-1927`（`final.md`）；純記憶更新未改 code；已刪 `/tmp/council/` 與暫存 brief。
- 下一個 agent 該做什麼: 無（主倉與 `Model_Council` 均無待審；下次寫 `COMPONENT_MAP.md` 前須先封存/分流，現 15,555 B >94%）。
- 地雷警告: 僅本地提交未 `push`；無 symlink 機器 `git pull` 後須重跑 `install_local_skills.sh`。

### 2026-12-10 19:22 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user 裁決修畢 `Model_Council` 會審 blocking B1～B4 後，執行 `sh scripts/sync_skills.sh` 將 `lib/council.py` 單向同步至 `skills/agent-council/lib/council.py`（11/11 逐 byte 一致）。
- 驗證方式: `python3 scripts/run_tests.py` 5/5 PASS（sync 11/11、skills 56、council 56、hooks 51/51、e2e 9/9）；`workflow_check.py .` 0 FAIL；0 `__pycache__`。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 77d8056..HEAD -- skills/agent-council README.md`（與 `Model_Council` 併重審 B1～B4 修法及 SSOT 零漂移）。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 基準維持 `77d8056` 不覆寫；`COMPONENT_MAP.md` 15,555 B（>94%）下次寫前先分流；僅本地提交未 `push`。

### 2026-12-10 19:01 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 §2.1 `Council Review`（抽 A=`gemini-4-neon-high`/C=`opus/medium`/O=`gpt-6.2-sol/medium`/G=`grok-4.7/medium`(略過)、審 A/C、合 C，`converged` 1 輪 8 呼、`degraded=None`）併審 `77d8056..af63fcc` → **主倉：FAIL；Model_Council：FAIL**。4 項 blocking 全於 `lib/council.py`（`skills/agent-council/` 同步副本連帶受影響）：(B1)`--spec ""` 真假值繞過驗證與互斥；(B2)單稿非合併方仍附首棒查漏與空 sources；(B3)Claude/Grok 異常型別致 `AttributeError` 跳過重試/`degraded`；(B4)`sources` 未核對交稿者。SSOT 11/11 與 SKILL 契約過；suggest 未套用。順封存 12-09 日誌入 `ARCHIVE.md`。
- 驗證方式: `agent-council` `d11-14-review-20261210-1851`（`final.md`）；純記憶／封存更新；已刪 `/tmp/council/` 與 brief。
- 下一個 agent 該做什麼: 等 user 裁決 4 項 blocking，先修 `Model_Council`＋補測再同步重審 `77d8056..HEAD`；基準維持 `77d8056`。
- 地雷警告: 依 §2.1 審敗禁自修已停手；`COMPONENT_MAP.md` 15,555 B（>94%）下次寫前先分流；僅本地提交未 `push`。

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

## G. 已封存結論（唯讀）

> 2026-07-05～12-09 舊日誌、A 區已解除歷史與 D1～D39 詳細決策皆存同 dir `ARCHIVE.md`（請先讀檔頭 `## 0. 索引總表`）。
> - 12-09 15:30～21:01：Online v21/LOCAL v14（D51）全 9 倉同步與 D50 P1～P4 實作／會審通過全數審結（詳 `ARCHIVE.md`）。
> - 12-03～12-09 15:25：D49 `config/models.json`＋三級強度＋標記檔反推對照檔＋D50 定案計畫全數審結（詳 `COMPONENT_MAP.md` D49/D50、`ARCHIVE.md`）。
> - 11-27～12-02：D40～D48（3 支標準 Skills、Online v17～v20／LOCAL v11～v13、MIT 授權）全數審結（詳 `COMPONENT_MAP.md`、`ARCHIVE.md`）。

<!-- 專案技術脈絡見同 dir COMPONENT_MAP.md（AGENTS.md §0）。 -->
