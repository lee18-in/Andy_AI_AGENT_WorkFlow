# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態(每次交接必更新)

- 目前階段: build
- 最後更新: 2026-12-02 10:35 / 當時階段: build
- 交接基準 commit: cfce1a2 [plan] Model_Council V6 實測通過、B0.7 定案與記憶減重
  (接手時填,工作期間不再更動;HEAD 領先本欄屬正常。禁止改填本次 commit hash,見 AGENTS.md §2)
- 進行中任務: `[build]` 首項 CLI 實測 V7～V10 完(待審)；下一步原型 `council.sh`＋3 份 schema
- 阻塞點: 無

## B. 規劃(規劃階段 [plan] 專屬區;狀態: 草稿 | 已定案)

### B0. 目標與角色(草稿)

- 目標: 一題由 Claude、Gemini 兩中型模型先各自盲抽、C 合併成一稿，再接力審改至雙方無異議；結論寫回現有工作流。D2 修憲生效後，同機制兼作 §2.1 commit 審閱。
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
7. 審閱模式(D2，修憲後才啟用): brief 附 `git diff <基準>..HEAD`，終稿判 pass/fail，主 session 記錄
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
- CLI 呼叫形(`--help` 實查，實效未驗):
  - C: `claude -p --model <id> --effort <lv> --permission-mode plan --output-format json --json-schema <s>`
  - A: `agy -p --model <id> --mode plan --output-format json --json-schema <s> --print-timeout <dur>`
- C 側防呆: 呼叫前比對 `--effort` 允許值(`claude` 錯值 rc=0 照跑)；呼叫後比對 `modelUsage` key 與所選模型，不符即判該呼叫失敗(走失敗處理)。
- 中間產物: repo 外 `/tmp/council/<題目id>/`(§2 temp 規則)，合併寫回後刪；僅記憶摘要進 commit。
- 失敗處理: 單側逾時/額度耗盡/schema 失敗 → 重試 1 次，仍敗則停止接力，以當前稿直接組 final 並填 `degraded`，**禁**剩一側自審、**禁**靜默當雙方共識。
- 長時任務可用 tmux(`cli`)，session 名**禁**撞 `llm-server`/`comfyui`/`pure-llm-guard`。
- script 慣例: 入口 `council.sh`(POSIX sh，守 macOS Bash 3.2 禁忌)，JSON 處理 `python3` stdlib；參照母倉 `skills/` 既有結構。
- 本地 Qwen 日後納入時限制(引自 `MAC/`): 桌面登入 KV 保守檔(`35b` ≤81920、`27b` ≤65536)、Claude Code 直連嚴禁 `auto` 權限模式、`MAX_OUTPUT_TOKENS=8192`。

### B0.4 憲法相容

- 中型模型一律 plan/唯讀模式；只有主 session 寫檔與 commit，hook 與 §1 階段權限原樣適用。
- D2 修憲生效前: 會審＝草稿互審，**不等於** §2.1；build 後仍需 new session 審。
- 不違 D40(否決 `[審]` 理由＝與 §2.1 雙份維護)；D2 修憲時須一併處理 `agent-council` 與 §2.1 條文單一真相源。

### B0.5 風險

1. `--mode plan`/`--permission-mode plan` 是否真擋寫檔未驗 → build 首項實測，不擋則改 `--sandbox`／唯讀 dir。
2. 訂閱額度與限流未量測；`agy` 內 Claude 額度少(D4 已迴避)。
3. C 合併偏袒自家稿／定調 → 合併須注明各點出處(`sources`)，A 首棒專查被漏掉的 A 稿要點。
4. 宿主(`agy`/`claude`)內巢狀啟動對側 CLI 未驗 → build 首項實測。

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
| D2 | 會審(user 觸發＋跨模型＋全新 context)可兼作 §2.1 審閱 | 省另開 session；**須先修憲**(B0.4)，生效前不得使用 | 已定案，待修憲 |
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
- [x] user 切 [build] 後首項 CLI 實測: plan 模式擋寫檔、`--json-schema` 生效、巢狀啟動、單次額度消耗(V7～V10；`agy` 宿主巢狀未驗)

### B3. 中期目標(本月)

- [ ] [build] 本 dir 原型 `council.sh`＋3 份 schema＋prompt 範本＋temp 回歸 test
- [ ] D2 修憲提案 → 修憲草案

### B4. 長期目標

- [ ] `agent-council` skill 化並經 `install_local_skills.sh` 部署各機
- [ ] D2 修憲生效後啟用審閱模式(B0.1 第 7 步)

## C. 交接日誌(只追加,不刪改;最新在最上,每筆一個小節)

<!-- 規則見 AGENTS.md §0/§2；標題：### YYYY-MM-DD HH:MM [階段] <工具>；欄：完成了什麼/驗證方式/下一個 agent 該做什麼/地雷警告 -->

### 2026-12-02 10:35 [build] Claude Code (Opus 5.5)

- 完成了什麼: user 10:32 明示切 `[build]`(目前階段改 build)。跑 B2 首項 CLI 實測 V7～V10 記 `COMPONENT_MAP` §4、§3-3 改寫：兩 CLI plan 模式皆未寫 cwd、`--json-schema` 生效(只讀 `structured_output`)、Claude Code 宿主巢狀啟動 OK、單次耗時/token 量測；發現 plan 檔副作用(`~/.claude/plans/`、`~/.gemini/antigravity-cli/brain/`)與 `claude -p` 須 `< /dev/null`。測試產生之 `~/.claude/plans/` 2 檔已刪。
- 驗證方式: 4 次實打(sonnet/low、gemini-4-neon-low)，`ls` cwd 無新檔、解析 out JSON `structured_output`/`modelUsage`/`usage`；`agy` 宿主巢狀未驗。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff cfce1a2..HEAD -- Model_Council` 核 §3-3/§4 V7～V10 與日誌描述一致、未改 B 區已定案內容。等待 new session（或 /clear 清空 context，建議換模型）審閱；審後開工原型 `council.sh`＋3 份 schema(B3)，並將 plan 檔清除、`< /dev/null`、只讀 `structured_output` 納入實作。
- 地雷警告: plan 模式不擋 repo 外 plan 檔寫入；`agy` brain dir 未清(屬 agy 正常對話紀錄)；未 `push`。

### 2026-12-02 10:31 [plan] Claude Code (Opus 5.5)

- 完成了什麼: /clear 後 new session 跨模型審 `884674e..cfce1a2 -- Model_Council` **通過**：V6 台帳紀錄完整；B0.7 標〈已定案〉僅改步驟 2 宿主描述；B0.6(1A/2A)、B0.8(3A/4A)內容逐條已載 B0.2/B0.3/B0.7 與 `COMPONENT_MAP` §2，移除無漏；`COMPONENT_MAP` §3-2 已對齊 V2、B2 閘門勾選；`ARCHIVE` §3 搬移＋索引頂插、降序合規；B1 D1～D9 未動；僅動本 dir。非阻塞: `ARCHIVE` §3 含 10:17 審閱摘要，與〈C〉10:17 日誌重複，下次封存時去重即可。覆寫基準 `cfce1a2`；僅動本檔(免審)。
- 驗證方式: `hooksPath=scripts/hooks`；`git diff --check 884674e..HEAD -- .` OK；`wc -c` LLM_MEMORY 13922／COMPONENT_MAP 7069／ARCHIVE 4469 B 皆 < 16 KB；〈C〉約 2.5 KB < 10 KB。
- 下一個 agent 該做什麼: 本 dir 無待審；請 user 裁示是否切 `[build]`，切後首項跑 B2 CLI 實測(plan 模式擋寫檔、`--json-schema`、巢狀啟動、單次額度)記 `COMPONENT_MAP` §4。
- 地雷警告: 仍 `[plan]`(未經 user 明示不切)；三倉均未 `push`。

### 2026-12-02 10:21 [plan] Antigravity (Gemini 4 Neon)

- 完成了什麼: 於 `agy` 互動 session 以 `ask_question` 選單工具實測 V6 **通過**(自動編號＋自填選項皆正常回傳)，記 `COMPONENT_MAP` §4；依 user 裁定將 B0.7 標為〈已定案〉並更新步驟 2(`agy` 亦可用選單工具)。順修前次 2 項非阻塞(`COMPONENT_MAP` §3-2 對齊 V2、B2 閘門勾選)；減重：移除已併入之 B0.6/B0.8(摘要入 `COMPONENT_MAP` §2)、10:06/10:14 日誌移 `ARCHIVE` §3。覆寫基準 `884674e`。
- 驗證方式: `agy` 實時呼叫 `ask_question` 並收到 user 選取回傳(V6)；`git diff --check 884674e..HEAD -- .` OK；`wc -c` 三檔皆 < 16 KB。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 884674e..HEAD -- Model_Council` 核 V6 紀錄、B0.7 定案、B0.6/B0.8 移除無漏、ARCHIVE §3 搬移與索引合規、D1～D9 未動。等待 new session（或 /clear 清空 context，建議換模型）審閱；審過後即可請 user 決定是否切 `[build]`。
- 地雷警告: 仍 `[plan]`(未經 user 明示不切 `[build]`)；三倉均未 `push`。

### 2026-12-02 10:17 [plan] Antigravity (Gemini 4 Neon)

- 完成了什麼: new session 跨模型審 `394d36a..63af680 -- Model_Council` **通過**：`COMPONENT_MAP` §4 V1～V5 台帳與實測描述一致(抽驗 V1/V2/V4 吻合)、§3-4 防呆結論正確；B0.2/B0.3/B0.7 依 V2 與 B0.6/B0.8 裁定更新，已定案 D1～D9 未動；`ARCHIVE` §2 搬移與索引合規；僅動本 dir。非阻塞順修(留次改併清)：①`COMPONENT_MAP` §3-2 仍留「與 id 後綴並用行為未驗」(V2 已驗) ②B2 閘門列仍寫 V1～V6/B0.6 待辦。覆寫基準 `63af680`；僅動本檔(免審)。
- 驗證方式: `hooksPath=scripts/hooks`；`git diff --check 394d36a..HEAD -- .` OK；抽驗零額度 CLI(`agy models` stdout/stderr、`agy -p` 後綴與 `--effort` 衝突 rc=1、`claude --help` Commands 無列模型)；`wc -c` 三檔均 < 16 KB。
- 下一個 agent 該做什麼: 本 dir 無待審；待 user 於 `agy` 實測 V6 並拍板 B0.7 定案(順清上述 2 項與減重 `LLM_MEMORY.md`)後再切 `[build]`。
- 地雷警告: 仍 `[plan]`；本檔逾 15 KB，下次加日誌前須先壓縮/清已併入之 B0.6/B0.8；三倉均未 `push`。

## D. 已封存結論(自〈交接日誌〉壓縮搬入,唯讀)

<!-- 專案技術脈絡（建置指令、測試指令、程式碼慣例）自 v10 起一律記載於同目錄的 COMPONENT_MAP.md（見 AGENTS.md §0）。 -->

- 2026-12-02 08:30～09:49 建倉、D1～D8 定案與多輪審閱、他倉補件審結 → 已移 `ARCHIVE.md` §1。
- 2026-12-02 09:53～10:03 D9 定案、B0.7 草稿、V1～V6、AGY 審 `f73a8af..8f0e7d8` → 已移 `ARCHIVE.md` §2。
- 2026-12-02 10:06～10:16 工作包整理、V1～V5 實測、B0.6/B0.8 裁定與審閱 → 已移 `ARCHIVE.md` §3。
