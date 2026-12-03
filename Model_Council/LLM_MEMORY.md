# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態(每次交接必更新)

- 目前階段: build
- 最後更新: 2026-12-03 09:02 / 當時階段: build
- 交接基準 commit: b08daba Merge pull request #2 from lee18-in/claude/tender-cannon-iapoju
  (接手時填,工作期間不再更動;HEAD 領先本欄屬正常。禁止改填本次 commit hash,見 AGENTS.md §2)
- 進行中任務: （無）
- 阻塞點: 無

## B. 規劃(規劃階段 [plan] 專屬區;狀態: 草稿 | 已定案)

### B0. 目標與角色(已定案)

- 目標: 一題由 Claude、Gemini 兩中型模型先各自盲抽、C 合併成一稿，再接力審改至雙方無異議；結論寫回現有工作流。Online v20 起同機制可兼作 §2.1 commit 審閱(D2/D47)。
- 角色:
  - **主 session**: 任一互動工具；寫 brief、列選項、啟動 script、把 final 寫回目標倉記憶、commit。**唯一可寫 repo 者**；**不**分發、**不**合併。
  - **C(Claude 側)**: `claude -p`(Claude 訂閱，D4)。
  - **A(Gemini 側)**: `agy -p` 僅 Gemini 4 系模型(D4)。
  - **合併者**: 固定 C(D5)。
  - **本地 Qwen**: 暫不納入(D6)。
  - **模型＋強度**: 每次 user 手挑(D9，流程見 B0.7)；script/skill **禁**寫死模型名、強度或預設值。
- 分發/接力/停止判定/計數一律 script(零 token、確定性)，**禁**用模型分發。

### B0.1 會審流程(D8)

```
0. brief   主 session: 讀目標倉三檔 → brief.md(題目/限制/驗收標準/相關 file；審閱或改稿時附既有稿)
1. 盲抽    script 平行: A、C 各出 draft(互不看)
2. 合併    C 讀雙稿 → v1(注明各點取自哪方)
3. 接力    A 審改 → C 審改 → A 審改 → C 審改 …(1 輪＝A＋C 各 1 棒)
4. 停止    script 讀 JSON:
           - 無異議＝當棒 blocking==0 **且** changes 為空(suggest 只列不套用，彙入 final 交 user)
           - 連續 2 棒(A、C 各 1)無異議 → 收斂，當棒稿＝終稿
           - 滿 3 輪(6 棒)仍未收斂 → 停，未解 blocking 列表交 user 裁決，**禁**自行再跑
5. final   script 組 final.json/final.md(終稿＋全 issue 紀錄＋未解分歧)；不呼模型
6. 寫回    主 session 摘要寫目標倉 LLM_MEMORY〈B〉；user 拍板〈已定案〉→ [build]
7. 審閱模式(D2，Online v20 已啟用；判準以目標倉 §2.1 `Council Review` 條為準): brief 附 `git diff <基準>..HEAD`，終稿判 pass/fail，主 session 記錄
```

- 防來回改: 改回對方前棒因某 issue 所做修改，**須**提新 blocking issue 並引該 issue id 說明，否則禁改回。
- 輸入瘦身: 每棒只給 brief＋當前稿＋上一棒 issues；全歷史由 script 存 `/tmp/council/<題目id>/`，僅組 final 時用。
- 每棒獨立 context: script 每棒新起 `claude -p`/`agy -p` 程序，**禁**用 `--continue`/`--resume` 等接續旗標。
- 主 session 只讀 `final.md`，**禁**讀中間各棒 JSON(防主 context 膨脹)。
- 附件門檻(暫定，build 實測後調): brief 附 diff/file 合計 > 50 KB → 改附 `git diff --stat`＋相關 hunk 摘要＋file path 清單，模型需全文自行唯讀查閱。
- 呼叫量: 最少 5 次(2 抽＋1 合＋2 棒)；上限 9 次(2＋1＋6)。僅架構設計、難解 bug、審閱用，小修禁開。

### B0.2 輸出契約

- **模型輸出(3 份 JSON schema，經 `--json-schema` 強制；驗證失敗＝該呼叫失敗)**:
  - `draft`: `{conclusion, rationale[], risks[], unverified[]}`
  - `merge`(C 合併 v1): 同 `draft` 加 `sources:[{point, from: claude|gemini|both}]`
  - `review`(每棒審改): `{issues:[{id, severity: blocking|suggest, target, reason}], changes:[{issue_id, change}], draft:{同 draft}}`；每筆 change **須**對應 blocking `issue_id`；`suggest` **禁**套用；無 blocking **禁**改稿。
- **script 組裝(不呼模型)**:
  - `final.json`: `{status: converged|unresolved, degraded: null|claude|gemini, rounds, final_draft:{同 draft}, sources[], issues_log[], unresolved_blocking[], suggestions[]}`；`degraded` 記失敗側，非 null 時 `final.md` 開頭**須**標「單側結論，非雙方共識」。
  - `final.md`: 由 `final.json` 渲染供主 session 讀；開頭**須**記本次兩側模型＋強度。

### B0.3 執行環境

- `council.sh` 必填參數: `--model-c <id>`、`--effort-c <lv>`、`--model-a <agy id>`(A 側強度嵌 id 後綴)；缺則報錯退出，**禁**自帶預設。A 側**禁**另傳 `--effort`(V2: 與後綴衝突即報錯)。
- CLI 呼叫形(實效 V7～V13 已驗；A 另帶 `--settings` 權限 JSON，見 `COMPONENT_MAP.md` §3-6):
  - C: `claude -p --model <id> --effort <lv> --permission-mode plan --output-format json --json-schema <s>`
  - A: `agy -p --model <id> --mode plan --output-format json --json-schema <s> --print-timeout <dur>`
- C 側防呆: 呼叫前比對 `--effort` 允許值(`claude` 錯值 rc=0 照跑)；呼叫後比對 `modelUsage` key 與所選模型，不符即判該呼叫失敗(走失敗處理)。
- 中間產物: repo 外 `/tmp/council/<題目id>/`(§2 temp 規則)，合併寫回後刪；僅記憶摘要進 commit。
- 失敗處理: 單側逾時/額度耗盡/schema 失敗 → 重試 1 次，仍敗則停止接力，以當前稿直接組 final 並填 `degraded`，**禁**剩一側自審、**禁**靜默當雙方共識。
- 長時任務可用 tmux(`cli`)，session 名**禁**撞 `llm-server`/`comfyui`/`pure-llm-guard`。
- script 慣例: 入口 `council.sh`(POSIX sh，守 macOS Bash 3.2 禁忌)，JSON 處理 `python3` stdlib；參照母倉 `skills/` 既有結構。
- 本地 Qwen 日後納入時限制(引自 `MAC/`): 桌面登入 KV 保守檔(`35b` ≤81920、`27b` ≤65536)、Claude Code 直連嚴禁 `auto` 權限模式、`MAX_OUTPUT_TOKENS=8192`。

### B0.4 憲法相容與 D2 修憲(已生效 Online v20，user 2026-12-02 裁 1A/2A/3A/4A＋授權照推薦執行)

- 寫入權: 只主 session 寫檔與 commit；C 側 plan 擋寫，A 側放行 command 後非唯讀沙箱(僅 prompt＋黑名單約束，`COMPONENT_MAP.md` §3-6)。
- 裁定: 1A 寫 code 之 session 可經 user 觸發自啟會審(只轉交 brief、照抄結論)；2A 不過＝照 §2.1 Fail 停手待裁、禁自修；3A 僅改 Online(LOCAL 無 git diff 作 brief，維持 v13)；4A 草案寫此處；實際未建 `修憲草案.md`，直接升版(D47)。
- 單一真相源(D40): 規則只寫憲法 §2.1；`agent-council` SKILL.md 只引 §2.1，**禁**重抄判準。
- 條文: 逐字已落地母倉 Playbook Online v20 模板 1 §2.1(`Council Review` 條＋`No Self-Review` 例外括號)；以該處為準，此處不重抄。
- 版本: Online v19→v20(D47，2026-12-02 已升並全倉同步)；LOCAL v13 不動。

### B0.5 風險

1. 訂閱額度與限流未量測；`agy` 內 Claude 額度少(D4 已迴避)。
2. C 合併偏袒自家稿 → `sources`＋A 首棒查漏(已實作)。
3. (已解) plan 模式擋寫檔 V7、宿主巢狀 V9 均過。

### B0.7 啟動流程(D9 細化；已定案)

```
0. 觸發  `[會審] <題目>`；可選帶 `C=<model>/<effort> A=<agy id>`，已帶者略過對應步驟
1. 清單  script 零 token 取: A 側 `agy models` 即時解析(過濾 `claude-*`(D4)與 `gemini-pro-orchestrator*`(非單一模型))；C 側無列模型指令(V4)，只列 `opus`/`sonnet`＋允許自填全名(`fable` 需另購額度、`haiku` 靜默換 sonnet)
2. 選模型 編號選項(1A/1B…)；Claude Code／agy 可用選單工具(V6)，其他宿主純文字編號；user 預設檔有效時該組排首位標「(預設)」仍須 user 確認，否則**禁**預選；附註挑選四原則(兩側等級對等、依難度同升降、C 側不弱於 A、不經 agy 呼 Claude)
3. 選強度 C 側 `--effort` low|medium|high|xhigh|max(V3: opus/sonnet 皆收)；A 側強度嵌於 id 後綴 → 先選家族(Neon/Carbon/Hydrogen)再選該家族實有後綴
4. 確認  顯示題目、兩側模型＋強度、預估 5～9 次呼叫 → user 確認才啟動
5. 預檢  script 只比對清單(零額度)，不合即退；**不**試打
```

- 預設檔: 每機 `~/.config/agent-council/defaults`(不進 git，改即生效免 commit)，鍵 `C_MODEL`/`C_EFFORT`/`A_MODEL`；初值 `opus`/`medium`/`gemini-4-neon-high`(Neon 較弱但便宜，以 high 補)。檔缺或值不在當下清單 → 視同無預設、提示失效，**禁**改用他模型。skill dir **禁**放(部署會覆蓋)。
- 觀察項: 實測若 Neon 幾乎每棒零 blocking(疑跟不上) → 改 Hydrogen 或 Neon xhigh。
- 開工前驗證: V1～V6 全數通過，結果見 `COMPONENT_MAP.md` §4／§3-4。

### B1. 架構決策(已定案後鎖定,建置/維運階段不得改)

| # | 決策 | 理由 | 狀態 |
|---|------|------|------|
| D1 | 封裝為第 3 支 skill `agent-council`(`[會審]` 觸發＋`council.sh`)，置母倉 `skills/` | 各倉共用、可寫 test；代價＝skill 清單常駐 token | 已定案 |
| D2 | 會審(user 觸發＋跨模型＋全新 context)可兼作 §2.1 審閱 | 省另開 session；**須先修憲**(B0.4)，生效前不得使用 | 已定案，Online v20 生效 |
| D3 | 最終合併由中型模型之一負責，非堪用模型 | 品質優先，接受每題多 1 次額度 | 已定案 |
| D4 | Claude 側一律 `claude -p`；Gemini 側 `agy -p` **僅選 Gemini 模型**，禁經 `agy` 呼 Claude；稿件由 script 落檔互傳 | `agy` 內 Claude 額度很少 | 已定案 |
| D5 | 合併者固定 Claude 側；合併 prompt 須於 `sources` 逐點標出處(`claude|gemini|both`)、不得省略任一方論點 | 額度穩、判準一致；偏袒由 `sources`＋A 首棒查漏抑制 | 已定案 |
| D6 | 本地 Qwen 暫不納入會審 | 先跑通雙雲，降低複雜度與 mini KV 限制干擾 | 已定案 |
| D7 | 原型先做於本 dir，穩定後搬母倉 `skills/agent-council/`(搬遷需 user 授權＋母倉待審先處理) | 不碰母倉未結待審；代價＝最後搬一次 | 已定案 |
| D8 | 單一流程: 盲抽 → C 合併 v1 → A/C 交替審改；連續 2 棒無異議收斂；改回對方修改須新 blocking；滿 3 輪(6 棒)未過交 user(B0.1) | 雙稿保留多樣性、單稿好追；上限防無限互審 | 已定案 |
| D9 | C、A 模型＋強度每次 user 手挑(先模型後強度)；script 必填、程式碼無預設；預設僅存每機設定檔且仍須確認(B0.7) | 廠商約每月改版改名，寫死需頻繁改 skill | 已定案 |

(D1～D9 皆 user 2026-12-02 裁定)

### B2. 短期目標(本週)

- [x] 開工閘門: V1～V6 實測(記 `COMPONENT_MAP.md` §4)＋B0.6/B0.8 裁定＋B0.7 定案
- [x] user 切 [build] 後首項 CLI 實測: plan 模式擋寫檔、`--json-schema` 生效、巢狀啟動、單次額度消耗(V7～V10；V9 `agy` 宿主已於 V11 補驗通過)

### B3. 中期目標(本月)

- [x] [build] 本 dir 原型 `council.sh`＋3 份 schema＋prompt 範本＋temp 回歸 test＋實模型端到端(V11)
- [x] D2 修憲提案 → 直接升 Online v20(D47，2026-12-02 11:21 user 免審結案)

### B4. 長期目標

- [ ] `agent-council` skill 化並經 `install_local_skills.sh` 部署各機(本機已部署；他機 `git pull` 後重跑 install)
- [x] D2 審閱模式隨 Online v20 生效(B0.1 第 7 步；`SKILL.md` 依目標倉 §2.1 判定)

## C. 交接日誌(只追加,不刪改;最新在最上,每筆一個小節)

<!-- 規則見 AGENTS.md §0/§2；標題：### YYYY-MM-DD HH:MM [階段] <工具>；欄：完成了什麼/驗證方式/下一個 agent 該做什麼/地雷警告 -->

### 2026-12-03 09:02 [build] Claude Code (Opus 5.5)

- 完成了什麼: user 於 09:02 明示「當我看過，改了測，有問題遇到再說」→ 記 `使用者已審閱結案`，涵蓋 `808367c..0efafa1`(agy deny 黑名單補 10 項)；覆寫基準 `b08daba`。
- 驗證方式: 純 `LLM_MEMORY.md` 更新；結案範圍最後一次 test 見前筆(28 OK／42 OK／`--check` rc=0)。
- 下一個 agent 該做什麼: 無；新 deny 項未經實機 `agy` 驗證，日後會審出現誤擋依 `[maintain]` 調整。
- 地雷警告: 未經獨立審閱即結案(user 明示)。

### 2026-12-03 08:58 [build] Claude Code (Opus 5.5)

- 完成了什麼: 依 user「禁用清單依照建議做」於 `lib/council.py` `AGY_DENY_COMMANDS` 補 `cp`/`tee`/`sed`/`git pull`/`git cherry-pick`/`git revert`/`git am`/`git apply`/`git config`/`git worktree`(堵 08:53 審閱 suggest 所列改檔/改 git 狀態漏洞)；test 加 4 項 deny 斷言；`COMPONENT_MAP` §3-6 記代價；母倉 `sync_skills.sh` 同步副本。prompt 內 `python3` 範例未動(user 未令)。
- 驗證方式: unittest 28/28 OK；母倉 `sync_skills.sh --check` rc=0、`test_skills` 42 OK；未實機跑 `agy`(新 deny 項實效未驗)。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 808367c..HEAD -- Model_Council`，核新增 deny 項無誤擋必要唯讀查詢(`sed -n`/`git config --get` 被擋屬已知代價)、test 斷言與副本一致。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 依 user 1A 推送 `claude/tender-cannon-iapoju`(push≠審結)。

### 2026-12-03 08:53 [build] Claude Code (Opus 5.5)

- 完成了什麼: ①new session 審閱 `881e723..808367c -- Model_Council`(14:17 `871a7d2` agy 寬權限＋拒權重試)→**通過**：`_once()` 全 return 改 3-tuple 無遺漏、唯一呼叫端 `call()` 已接；僅 `denied_actions` 時重試附 `DENIED_RETRY_HINT`(`{names}` 為唯一佔位符)；deny 黑名單合 user 1A 已接受風險；改動與 `COMPONENT_MAP` §3-6/V13 一致。②整理過時記憶：B0 改已定案、D2 審閱模式/B3/B4 標完成、B0.3/B0.4 舊「實效未驗/生效前」措辭更新；13:23／14:17 日誌移 `ARCHIVE.md` §15／§16；覆寫基準 `808367c`。
- 驗證方式: `hooksPath=scripts/hooks`(本雲端容器自檢補設)；unittest 28/28 OK；母倉 `sync_skills.sh --check` rc=0、`test_skills` 42 OK；`git diff --check` 過。
- 下一個 agent 該做什麼: 無。可選 suggest(未套用)：deny 補 `cp`/`tee`/`sed`/`git pull`/`git cherry-pick`/`git revert`/`git am`/`git apply`/`git config`/`git worktree`；prompt 範例移除 `python3`(黑名單已知繞道)。
- 地雷警告: A 側仍非唯讀沙箱(user 1A)；未 `push`。

## D. 已封存結論(自〈交接日誌〉壓縮搬入,唯讀)

<!-- 專案技術脈絡（建置指令、測試指令、程式碼慣例）自 v10 起一律記載於同目錄的 COMPONENT_MAP.md（見 AGENTS.md §0）。 -->

- 2026-12-02 08:30～09:49 建倉、D1～D8 定案與多輪審閱、他倉補件審結 → 已移 `ARCHIVE.md` §1。
- 2026-12-02 09:53～10:03 D9 定案、B0.7 草稿、V1～V6、AGY 審 `f73a8af..8f0e7d8` → 已移 `ARCHIVE.md` §2。
- 2026-12-02 10:06～10:16 工作包整理、V1～V5 實測、B0.6/B0.8 裁定與審閱 → 已移 `ARCHIVE.md` §3。
- 2026-12-02 10:17～10:21 AGY 審 `394d36a..63af680`、V6 通過、B0.7 定案與減重 → 已移 `ARCHIVE.md` §4。
- 2026-12-02 10:31～10:36 審 `884674e..cfce1a2` 過、切 build、V7～V10 實測、AGY 審 `cfce1a2..64f5bbc` 過 → 已移 `ARCHIVE.md` §5。
- 2026-12-02 10:49 B3 原型 step 1～4(council.sh＋lib＋schema＋prompt＋18 test) → 已移 `ARCHIVE.md` §6。
- 2026-12-02 10:54 AGY 初審 `c7b0311..90625fe` 不通過(2 缺陷，已於 11:01 修、11:02 過) → 已移 `ARCHIVE.md` §7。
- 2026-12-02 11:01～11:02 修 2 缺陷＋補 5 test、AGY 重審 `c7b0311..8610876` 過 → 已移 `ARCHIVE.md` §8。
- 2026-12-02 11:09 step 5 實模型端到端 V9/V11(11:11 審過) → 已移 `ARCHIVE.md` §9。
- 2026-12-02 11:11 審 `5d64730..9d92756` 過 → 已移 `ARCHIVE.md` §10。
- 2026-12-02 11:15～11:20 D2 修憲草案、skill 單向同步契約與升 Online v20（11:21 user 免審結案） → 已移 `ARCHIVE.md` §11。
- 2026-12-02 11:21～11:43 免審結案、`--add-dir` 透傳實作與 user 結案 → 已移 `ARCHIVE.md` §12。
- 2026-12-02 13:09 補記 `agy -p` 跨倉 `--add-dir` 無 `structured_output` 異常 → 已移 `ARCHIVE.md` §13。
- 2026-12-02 13:18 `agy -p` `--settings` 唯讀放行＋`denied_actions` 診斷(13:23 user 結案) → 已移 `ARCHIVE.md` §14。
- 2026-12-02 13:23 user 結案 `7cd4bc3..50ccce6` 並同步母倉 → 已移 `ARCHIVE.md` §15。
- 2026-12-02 14:17 agy 寬權限(1A)＋拒權重試糾正(2026-12-03 08:53 審閱通過) → 已移 `ARCHIVE.md` §16。
