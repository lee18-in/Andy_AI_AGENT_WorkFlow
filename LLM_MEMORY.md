# LLM_MEMORY.md — 工作記憶（本倉用；規則見 AGENTS.md）

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

層級: L3 工作記憶（規則見 AGENTS.md）

## A. 目前狀態

- 目前階段: plan（user 於 2026-12-18 21:36「套本倉」＝切 plan 遷移本倉升 v22；前 build 自 2026-12-18 16:15）
- 最後更新: 2026-12-18 21:43 / 當時階段: plan
- 交接基準 commit: e32bd15 [build] 封存 12-18 17:37～21:08 舊日誌，LLM_MEMORY.md 降回 16 KB 以下
- 進行中任務: 本倉 v22 已遷移（待 new session 審閱）→ 試行 2 週至 2027-01-01 → 他倉交 Duet；`Model_Council/` 子工作流維持 v21，試行後隨他倉升（user 2026-12-18 裁 1A）；D52 ⑤試行至 12-31。
- 阻塞點:
  - 2026-12-18 21:35 需要審閱（基準 `e32bd15..HEAD`）：
    ### 2026-12-18 21:35 [build] Claude Code (Opus 5.5)

    - 完成了什麼: user「直接改這版」→ 確認選 1A，套 21:24 複審 2 suggest：① `skills/agent-workflow/SKILL.md` v22 流程第 2 步補註 `--confirm-item` 限單一工作流 dir（workspace rc=2、不遞迴巢狀）；② `COMPONENT_MAP.md`〈六十秒〉test 數更新（sync 13→31、skills 83→85）。純文件，未動 code。
    - 驗證方式: macOS `python3 scripts/run_tests.py` 5/5 PASS（sync 31、skills 85、council 58、hooks 87、e2e 14）；`workflow_upgrade.py:686-693` 核對 rc=2 條件與註記一致。
    - 下一個 agent 該做什麼: 本次改動需要審閱：`git diff e32bd15..HEAD`（`SKILL.md` 註記措辭是否與 code 行為一致、`COMPONENT_MAP.md` 數字）。等待 new session（或 `/clear` 清空 context，建議換模型）審閱；過後待 user 切 `[plan]` 遷移本倉升 v22。
    - 地雷警告: 未 push；根 `AGENTS.md` 仍 v21（sync 標 PENDING 屬預期）；`COMPONENT_MAP.md` 約 16.25 KB 近 16 KB 門檻。
- 已解除: 12-18 21:24 `6ea6e83..6c7d927`（`--confirm-item` 單 dir＋Bash 3.2 test 擴充）new session 複審 Pass；12-18 21:11 v22／v15 build `3cd9c48..c0dc3bc` new session 複審 Pass；12-18 16:03 r4～r11 草案審過；12-17 D52 實作與 `COMPONENT_MAP.md` 分流審結；更早見 `ARCHIVE.md`。

## C. 短期目標

- [ ] v22 本倉試行 2 週（至 2027-01-01；`修憲草案.md` §6-5）→ 其餘倉交 Duet 批次升級（§6-7，`CR-AGENT-001`）。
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

<!-- 中／長期目標屬 L1，見同 dir COMPONENT_MAP.md〈專案根本法〉 -->

## F. 交接日誌

### 2026-12-18 21:43 [plan] Claude Code (Opus 5.5)

- 完成了什麼: user「套本倉」→ 切 plan，`workflow_upgrade.py` 遷移本倉 v21→v22（舊 `AGENTS.md` hash `12529c7`）。`COMPONENT_MAP.md` 重組 L1〈專案根本法〉／L2〈專案環境〉，結構樹分流 `docs/structure.md`（16,873→15,294 B）；例外條款照 `修憲草案.md` §6-6；B 區＋C 區 3 項 [x] 移 `ARCHIVE.md`（v22 L3 只留短期目標）。
- 驗證方式: finalize ①～④ 通過；②④ 依據見 script 紀錄（②原 §0～§4→L1/L2；④地雷 1/2/3 標 `#職人候選`、4/6/8 已收 crafts）；`AGENTS.md`＝v22 模板逐 byte；macOS `run_tests.py` 5/5 PASS（sync 32、skills 85、council 58、hooks 87、e2e 14）；`workflow_check.py` clean。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff e32bd15..HEAD`（含〈阻塞點〉21:35 項）：L1/L2 歸類、LOCKED 範圍、`docs/structure.md` 分流、B/C 封存無遺失。等待 new session（或 `/clear`，建議換模型）審閱。
- 地雷警告: 未 push；L1〈最終目標〉user 裁 2A 填定位句；`Model_Council/` 依 user 1A 試行後再升；`修憲草案.md` 未 git rm（§6-7 仍引用）。

### 2026-12-18 21:35 [build] Claude Code (Opus 5.5)

- 完成了什麼: user「直接改這版」→ 確認選 1A，套 21:24 複審 2 suggest：① `skills/agent-workflow/SKILL.md` v22 流程第 2 步補註 `--confirm-item` 限單一工作流 dir（workspace rc=2、不遞迴巢狀）；② `COMPONENT_MAP.md`〈六十秒〉test 數更新（sync 13→31、skills 83→85）。純文件，未動 code。
- 驗證方式: macOS `python3 scripts/run_tests.py` 5/5 PASS（sync 31、skills 85、council 58、hooks 87、e2e 14）；`workflow_upgrade.py:686-693` 核對 rc=2 條件與註記一致。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff e32bd15..HEAD`（`SKILL.md` 註記措辭是否與 code 行為一致、`COMPONENT_MAP.md` 數字）。等待 new session（或 `/clear` 清空 context，建議換模型）審閱；過後待 user 切 `[plan]` 遷移本倉升 v22。
- 地雷警告: 未 push；根 `AGENTS.md` 仍 v21（sync 標 PENDING 屬預期）；`COMPONENT_MAP.md` 約 16.25 KB 近 16 KB 門檻。

### 2026-12-18 21:24 [build] Claude Code (Opus 5.5)

- 完成了什麼: new session（`/clear`）複審 `6ea6e83..6c7d927`：Pass。`--confirm-item` 限含 `AGENTS.md`＋`LLM_MEMORY.md` 單 dir、workspace rc=2、不遞迴巢狀子工作流；Bash 3.2 test 擴至 `scripts/hooks/*`＋`skills/*/scripts/*.sh`，僅略單引號 heredoc（不展開，正確）；`ARCHIVE.md` 索引已補。基準覆蓋至 `6c7d927`。
- 驗證方式: macOS `python3 scripts/run_tests.py` 5/5 PASS（sync 31、skills 85、council 58、hooks 87、e2e 14）；`workflow_check.py` 2 dir clean。
- 下一個 agent 該做什麼: 待 user 切 `[plan]` 遷移本倉（`workflow_upgrade.py --apply`→②④ `--apply --confirm-item`→`--finalize --apply`）。suggest（未套用）：① `SKILL.md:59` 補註 `--confirm-item` 僅限單一工作流 dir；② `COMPONENT_MAP.md`〈六十秒〉test 數過時（skills 83→85、sync 13→31）。
- 地雷警告: 未 push；根 `AGENTS.md` 仍 v21（sync 標 PENDING 屬預期）；`COMPONENT_MAP.md` 16,250 B 近 16 KB 門檻。

### 2026-12-18 21:18 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: user「做建議」→ 套 21:11 複審 2 suggest：① `workflow_upgrade.py` 限 `--confirm-item` 僅單一工作流 dir 且不遞迴子工作流（多倉 workspace 報錯 rc=2）；② `test_skills.py` 補單 dir／不遞迴 test，並擴充 Bash 3.2 變數 test 涵蓋 `scripts/hooks/*` 與 `skills/*/scripts/*.sh`（略單引號 heredoc 內嵌 Perl）。16:52／17:06 舊日誌封存至 `ARCHIVE.md`。
- 驗證方式: macOS `run_tests.py --only sync,skills,hooks,e2e` 4/4 PASS（sync 31、skills 85、hooks 87、e2e 14；`Model_Council` 未動）；`workflow_check.py` 0 FAIL／0 WARN。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 6ea6e83..HEAD`（`--confirm-item` 單 dir 限制＋Bash 3.2 test 擴充）。等待 new session（或 `/clear` 清空 context，建議換模型）審閱；過後待 user 切 `[plan]` 遷移本倉升 v22。
- 地雷警告: 未 push；根 `AGENTS.md` 仍 v21（sync 標 PENDING 屬預期）；`COMPONENT_MAP.md` 16,250 B 近 16 KB 門檻。

### 2026-12-18 21:11 [build] Claude Code (Opus 5.5)

- 完成了什麼: new session 複審 `3cd9c48..c0dc3bc`（v22/v15 build＋17:37／21:08 修正）：Pass。17:06 四組（目標段計數／合併標題 HOLD、confirm 須 `--apply`＋壞紀錄 HOLD＋先 LLM 後原子換 AGENTS、提案籃禁區／空範圍／glob 展開、Playbook 覆蓋移遷移第 4 步後）與 21:04 Bash 3.2 修正皆到位；移除〈阻塞點〉，基準覆蓋至 `c0dc3bc`。
- 驗證方式: macOS `python3 scripts/run_tests.py` 5/5 PASS（sync 31、skills 84、council 58、hooks 87、e2e 14）；script 核草案 §1／§4 16 段逐字區塊皆在模板；`workflow_check.py` 0 警告；`git diff --check` 無誤。
- 下一個 agent 該做什麼: 待 user 切 `[plan]` 遷移本倉（`workflow_upgrade.py --apply`→②④ `--confirm`→`--finalize --apply`）。suggest（未套用）：① `--confirm-item` 對 workspace 多倉目標會對所有遷移中倉寫同一確認，宜限單一 dir；② Bash 3.2 regression 未涵蓋 `scripts/hooks/*` 與 `skills/*/scripts/*.sh`。
- 地雷警告: 未 push；根 `AGENTS.md` 仍 v21（sync 標 PENDING 屬預期）；`COMPONENT_MAP.md` 16,250 B 近 16 KB 門檻。

## G. 已封存結論（唯讀）

> 2026-07-05～12-18 17:06 舊日誌、A 區已解除歷史與 D1～D39 詳細決策皆存同 dir `ARCHIVE.md`（請先讀檔頭 `## 0. 索引總表`）。
> - 12-18 17:37～21:08：v22 Fail 四組修正、macOS Bash 3.2 審閱 Fail 與修正（已於 21:11 複審 Pass，原文在 `ARCHIVE.md`）。
> - 12-18 16:52～17:06：v22／v15 build 初版與 Codex 審閱 Fail 四組（已修並於 21:11 複審 Pass，原文在 `ARCHIVE.md`）。
> - 12-18 13:20～16:17：修憲草案 r3～r11 歷次修訂、會審與 new session 審閱 Pass→定案切 build（原文均在 `ARCHIVE.md`）。
> - 12-11～12-17：D52 盤點／定案／實作／9 倉同步、`COMPONENT_MAP.md` 分流與分層記憶提案（原文均在 `ARCHIVE.md`）。
> - 11-27～12-11：Online v17～v21／LOCAL v11～v14、D40～D51 與 3 支標準 Skills（詳 `COMPONENT_MAP.md`、`ARCHIVE.md`）。

<!-- 專案技術脈絡見同 dir COMPONENT_MAP.md（AGENTS.md §0）。 -->
