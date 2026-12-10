# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態(每次交接必更新)

- 目前階段: build
- 最後更新: 2026-12-10 16:29 / 當時階段: build
- 交接基準 commit: 77d8056 [build] 記錄主倉 D50 重審會審通過結案
  (接手時填,工作期間不再更動;HEAD 領先本欄屬正常。禁止改填本次 commit hash,見 AGENTS.md §2)
- 進行中任務: D11＋D12＋D13 實作完成，待併審。
- 阻塞點: 16:07 D11＋D12 待審 `77d8056..`(user 令與 D13 一起審，範圍併入 D13 日誌)

## B. 規劃(規劃階段 [plan] 專屬區;狀態: 草稿 | 已定案)

### B0. 目標與角色(已定案)

- 目標: 一題由 Claude、Gemini 兩中型模型先各自盲抽、C 合併成一稿，再接力審改至雙方無異議；結論寫回現有工作流。Online v20 起同機制可兼作 §2.1 commit 審閱(D2/D47)。
- 角色:
  - **主 session**: 任一互動工具；寫 brief、列選項、啟動 script、把 final 寫回目標倉記憶、commit。**唯一可寫 repo 者**；**不**分發、**不**合併。
  - **C(Claude 側)**: `claude -p`(Claude 訂閱，D4)。
  - **A(Gemini 側)**: `agy -p` 僅 Gemini 4 系模型(D4)。
  - **合併者**: 固定 C(D5)；D13 起改合組任選 1 方(B0.12)。
  - **本地 Qwen**: 暫不納入(D6)。
  - **模型＋強度**: 每次 user 手挑(D9，流程見 B0.7)；script/skill **禁**寫死模型名、強度或預設值。
- 分發/接力/停止判定/計數一律 script(零 token、確定性)，**禁**用模型分發。

### B0.1 會審流程(D8；D13 起抽/審/合組成與收斂改依 B0.12)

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

### B0.7 啟動流程(D9；細節移 `ARCHIVE.md` §23，選單已由 D13/B0.12 取代)

- 仍有效：每機預設檔 `~/.config/agent-council/defaults`(鍵 `C_MODEL`/`C_EFFORT`/`A_MODEL`，不進 git、skill dir **禁**放)，失效即視同無預設；開跑前 script 只比對清單(零額度)、**不**試打；user 確認才啟動。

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
| D9 | C、A 模型＋強度每次 user 手挑(先模型後強度)；script 必填、程式碼無預設；預設僅存每機設定檔且仍須確認(B0.7) | 廠商約每月改版改名，寫死需頻繁改 skill | 已定案；模型部分由 D10 修訂 |
| D10 | 模型名改由母倉 `config/models.json`(單一真相源，母倉 D49)提供 S/A/B 等級；`--tier` 取 C/A 模型，明示 `--model-c`/`--model-a` 優先覆寫；強度仍每次手挑；開跑前仍列實際組合給 user 確認；程式碼仍禁寫死模型名 | 改名只改 1 檔、各機 `git pull` 生效；保留 D9「程式碼無模型名」本意 | 已定案(user 2026-12-09 授權直接開工) |
| D11 | 盲抽方可選 `--drafters`(A、C 必含，可加 O=`codex`、G=`grok`；預設 AC)；O/G 只盲抽、唯讀、敗則略過照跑並於 final 註明；合併仍固定 C、互審仍只 A/C；A 首棒對照全部非 C 原稿查漏；盲抽可另設 `--draft-tier/--draft-effort`(B0.10) | 多廠商稿補漏；O/G 不進互審免流程膨脹 | 已定案(user 2026-12-10 15:4x 裁 1A 2A 3A＋指令分級) |
| D13 | 會審改 `[會審]` 選單(D14：對話框簡化＋終端機 `pick`)＋`[會審 n抽m審 …抽 …審 …合]` 快速啟動；代號只方必打、等級/強度選填走預設；審 m≥1(a/c)、合任一側 1 方；盲抽敗略過照跑(B0.12) | 選單免記格式、代號熟手快啟；取代 D12 格式與 D5/D8 固定 C 合併＋A/C 交替 | 已定案(user 2026-12-10 16:2x 裁 1B 2 3 4A 5，令「先改後面再一起審」；D14 user 16:4x 裁「兩種都做」) |
| D12 | 會審組合統一為三碼代號串＋`--spec`，取代 D11 參數(規格原文見 `ARCHIVE.md` §23) | 單一格式零歧義 | 已定案，格式由 D13 取代(user 2026-12-10 16:0x) |

(D1～D9 user 2026-12-02 裁定；D10 user 2026-12-09；D11～D13 user 2026-12-10)

### B0.9 會審等級(D10；已定案)

- 等級: S＝C `CF`(fable)＋A `AC`；A＝`CO`(opus)＋`AN`；B＝`CS`(sonnet)＋`AH`(實際 id 見母倉 `config/models.json`)。
- 對照檔查找序: `--models-file` > env `COUNCIL_MODELS_FILE` > 預設檔鍵 `MODELS_FILE` > 自 `lib/` 實體路徑往上 ≤4 層找 `config/models.json` > 複製安裝標記檔 `.agent-workflow-source` 反推母倉(user 2026-12-09 14:30 令「他機免手設」追加)；找不到且用 `--tier` → rc=2。
- 強度(user 2026-12-09 追加)：`--effort L|M|H|X`(X＝xhigh)兩側共用；A 側 id 存家族名＋後綴；模型不支援即逐側往下降(無 X 降 H)。
- `fable` 納入 C 側允許別名(S 級需要；需另購額度屬 user 已知)。

### B0.12 會審代號＋選單(D13/D14；已定案，取代 B0.11)

- 選單(D14)：只打 `[會審]` → 對話框簡化版(1 次問抽/審/合＋要改哪組，只問要改的組逐方等級強度)；另 `council.sh pick` 終端機游標選單(↑↓ 列、空白勾、Tab 切欄、←→ 調值、Enter 下步)，代號存 `~/.config/agent-council/last_spec`＋剪貼簿。
- 快速：`[會審 n抽m審 <抽組>抽 <審組>審 <合>合]`；代號＝方(a/c/o/g，**必打**)＋選填等級(s/a/b)＋選填強度(l/m/h/x)，空白分隔、組序不拘。
- 規則：`n抽m審` 選填(user 16:5x 改：省略依代號數，有寫須相符)；亦可句點分組 `抽 . 審 . 合`(固定序、禁混組名，user 17:0x)；觸發詞別名 `MC`；n≥2、m≥1；審組只收 a/c；合組恰 1 方(任一側)；同組同方不重複。
- 預設：等級 a；強度 抽 m、審 a h／c m、合 a h／c m／o m／g h；x 不支援自動降。
- 流程：盲抽任一方敗略過照跑(4A)，剩 1 稿免合併、全敗 rc=3；審組非合併方先、輪流，每方各 1 棒無異議收斂，滿 3 輪(3m 棒)停；合/審敗＝`degraded`；m=1 或單一廠商審，`final.md` 標「非跨模型互審」(user 同意：不得當 §2.1 會審通過)。
- B0.10(D11)/B0.11(D12)原文移 `ARCHIVE.md` §23；O/G CLI 細節見 `COMPONENT_MAP.md` §3-7。

### B0.4～B0.5、B2/B3(全完成)：已移 `ARCHIVE.md` §17(D2 修憲軌跡、風險 3 項：額度限流未量測、C 合併偏袒→`sources`＋A 首棒查漏、plan 擋寫已解)

### B4. 長期目標

- [ ] `agent-council` skill 化並經 `install_local_skills.sh` 部署各機(本機已部署；他機 `git pull` 後重跑 install)
- [x] D2 審閱模式隨 Online v20 生效(B0.1 第 7 步；`SKILL.md` 依目標倉 §2.1 判定)

## C. 交接日誌(只追加,不刪改;最新在最上,每筆一個小節)

<!-- 規則見 AGENTS.md §0/§2；標題：### YYYY-MM-DD HH:MM [階段] <工具>；欄：完成了什麼/驗證方式/下一個 agent 該做什麼/地雷警告 -->

### 2026-12-10 16:29 [build] Claude Code (Opus 5.5)

- 完成了什麼: user 裁定 D13(B0.12)並令直接實作：`parse_spec()` 改 `n抽m審`＋合組＋選填等級/強度預設；`apply_roles()` 定抽/審/合三組；`run()` 任一盲抽敗略過、剩 1 稿免合併、合併任一側、審組 m 方輪流(非合併方先)；`final.md` 列三組＋單廠商警示；JSONL v3 18 欄；test 47→50。16:5x `n抽m審` 改選填。追加 D14：`Picker` 狀態機＋curses `pick`(ESC 序列手動解析)、`save_last_spec()`；test→53。
- 驗證方式: unittest 53/53 OK；母倉 `run_tests.py` 5 套 PASS；真 config `check --spec` 零額度通過；`pick` 以 pty 模擬按鍵(CSI 與 SS3 方向鍵、q 取消)產合法代號；實模型 V16 converged 7 呼。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 77d8056..HEAD -- Model_Council`(D11＋D12＋D13 併審)；查 `parse_spec` 預設/邊界、單稿免合併、審組順序與 3m 棒上限、`degraded` 語意、`pick` 按鍵。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 未 `push`；runs.jsonl 由 v2(19 欄)改 v3(18 欄)，舊行並存。

### 2026-12-10 16:07 [build] Claude Code (Opus 5.5)

- 完成了什麼: 實作 D12(B0.11)：`lib/council.py` `--spec`＋`parse_spec()`/`apply_spec()`，刪 D11 `--drafters/--draft-tier/--draft-effort/--model-o|g/--effort-o|g`；`final.md` 列代號、JSONL 加 `spec`(19 欄)；test 改寫＋解析變體/錯格式案。
- 驗證方式: unittest 47/47 OK；母倉 `run_tests.py` 5 套 PASS；實模型 V15(`abl cbl obl gbl抽 aam cam審`) converged 7 呼；錯格式 rc=2 未呼模型。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 77d8056..HEAD -- Model_Council`(D11＋D12 併審)；查 `parse_spec` 邊界、`--spec` 互斥、O/G 敗略過。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 未 `push`。

### 2026-12-10 15:57 [build] Claude Code (Opus 5.5)

- 完成了什麼: 實作 D11(B0.10)：`lib/council.py` `--drafters`/`--draft-tier`/`--draft-effort`/`--model-o|g`/`--effort-o|g`、codex/grok 呼叫與解析、O/G 敗略過、C 合併 N 稿、A 首棒附全部非 C 原稿、JSONL v2 18 欄；`prompts/{draft,merge}.md`、`schemas/merge.json` 加 codex/grok；假 CLI＋5 新 test；驗證台帳分流 `docs/verification.md`(COMPONENT_MAP 防超 16 KB)。
- 驗證方式: unittest 46/46 OK；母倉 `run_tests.py` 5 套全 PASS；實模型 V14 ACOG(盲抽 B/L、審 A/L) converged 2 輪 8 呼。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 77d8056..HEAD -- Model_Council`；查 codex `-o` 解析、grok 無 schema 自驗、`apply_drafters` 覆寫優先序、O/G 敗不降級。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: grok `--json-schema` 本機 rc=1；codex `--add-dir`＝可寫目錄禁傳；未 `push`。

## D. 已封存結論(自〈交接日誌〉壓縮搬入,唯讀)

<!-- 專案技術脈絡（建置指令、測試指令、程式碼慣例）自 v10 起一律記載於同目錄的 COMPONENT_MAP.md（見 AGENTS.md §0）。 -->

- 2026-12-02～12-09 歷史交接（含 12-09 16:50～20:45 D50 P4 會審通過，§21；D1～D10 定案、V1～V13、原型實作、`--add-dir`、agy 寬權限與 deny 黑名單、D10 `--tier/--effort` 與 marker 反推）全數已封存至同 dir `ARCHIVE.md` §1～§20（請先讀頂部 `## 0. 索引總表`）。
