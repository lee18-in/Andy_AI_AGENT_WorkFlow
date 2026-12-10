# COMPONENT_MAP.md — Model_Council 不衰減知識庫

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## 0. 六十秒進入狀況

- **定位**：「模型會審」工作流——script 分發，n≥2 方(C Claude/A Gemini/O Codex/G Grok)先各自盲抽、合組 1 方合併成一稿，再審組 m≥1 方(A/C)輪流審改；審組每方各 1 棒無異議(無 blocking 且未改稿)即收斂，滿 3 輪未過停下交 user(D13)；主 session 只寫 brief、列選項與寫回現有工作流，不分發不合併(D3/D5/D8)；兩側模型＋強度每次 user 手挑(D9)。現處 `[build]`(B3 原型)，規劃見 `LLM_MEMORY.md` B 區。
- **管轄**：母倉 `Andy_AI_AGENT_WorkFlow` 下獨立子工作流(同 dir 成對 `AGENTS.md`＋`LLM_MEMORY.md`)，交接與審閱獨立於母倉。
- **Build**：無需建置；入口 `sh council.sh {list|defaults|pick|check|run}`(`-h` 看參數)。
- **Test**：`python3 -m unittest discover -s tests -v`(於本 dir；假 CLI `tests/fake_bin/`＋temp dir，零額度，53 項)；改 `lib/`、`schemas/`、`prompts/` 後**必**跑。**Windows 無 WSL**：測試依 `os.name` 改用 `fake_bin/{claude,agy}.py`，`lib/council.py` `bin_argv()` 遇 `.py` 以 `sys.executable` 直跑，全項可跑(否決 `.cmd` shim：`cmd.exe` `%*` 拆壞多行 `-p` prompt；真 CLI 若為 npm `.cmd` 同風險，winget `.exe` 不受影響)。
- **程式碼慣例**：`council.sh` POSIX sh 薄殼 → `lib/council.py`(python3.9 stdlib，禁第三方套件)；註解繁中；CLI 路徑經 env 覆寫(`COUNCIL_CLAUDE_BIN`/`COUNCIL_AGY_BIN`/`COUNCIL_CODEX_BIN`/`COUNCIL_GROK_BIN`/`COUNCIL_CLAUDE_PLANS_DIR`/`COUNCIL_DEFAULTS_FILE`/`COUNCIL_RUNS_FILE`)供 test。

## 1. 結構與跨模組契約

```
Model_Council/
├── AGENTS.md            ← 憲法(Online v21，與母倉逐 byte 一致)
├── CLAUDE.md / GEMINI.md ← @./AGENTS.md
├── LLM_MEMORY.md / COMPONENT_MAP.md
├── ARCHIVE.md           ← 封存區(頂部索引，按需查)
├── README.md
├── council.sh           ← 入口(POSIX sh)→ lib/council.py
├── lib/council.py       ← 清單/預檢/分發接力/停止判定/final 組裝
├── schemas/{draft,merge,review}.json  ← B0.2 模型輸出契約(經 --json-schema 傳；script 另自驗)
├── prompts/{draft,merge,review}.md    ← prompt 範本；佔位 `{name}` 以單次 `re.sub` 填(brief 含大括號禁 str.format；禁連環 str.replace，值內佔位字串會遭後續替換污染)
├── docs/verification.md ← 驗證台帳 V1～(按需讀)
└── tests/               ← test_council.py＋fake_bin/{claude,agy,codex,grok,fake_cli.py}
```

- **council.sh 契約**：退出碼 0 成功／1 無有效預設／2 參數或預檢錯(不呼模型)／3 盲抽全敗；`run` stdout 只印 `final.md` 路徑，進度走 stderr，結束 best-effort 附 1 行 JSONL（v3 18 欄，含 `spec`/`drafters`/`reviewers`/`merger`/`models`/`skipped`；不含 brief；舊 v2 行並存）至 `~/.config/agent-council/runs.jsonl`（`COUNCIL_RUNS_FILE` 覆寫、空字串停用；`list`/`defaults`/`check`/參數錯不寫）；支援可重複 `--add-dir <dir>`(啟動前驗目錄存在，展開為絕對路徑並透傳兩側 CLI)；中間產物 `<workdir>/<id>/{brief.md,turns/,side_effects/,final.json,final.md}`(預設 `/tmp/council`)；`--id` 已存在即拒(防覆寫)。

- **skill 發佈契約**：本 dir 為 `agent-council` 唯一 SSOT；母倉 `scripts/sync_skills.sh` 單向複製 `council.sh`/`lib/council.py`/`schemas/*`/`prompts/*` 至母倉 `skills/agent-council/`(`SKILL.md` 只存母倉)；改上列檔後**必**於母倉根跑 `sh scripts/sync_skills.sh`＋`--check`，**禁**直改 `skills/agent-council/` 副本。

- Git hook：沿用母倉根 `scripts/hooks/`(`core.hooksPath=scripts/hooks`)；`pre-commit` 依最近成對錨點判本 dir 管轄。

### 1.1 跨 repo 相關資料夾(唯讀參考；皆已完成對側反向登記)

- **`~/Github/ko-cli`**（獨立私有倉 `lee18-in/ko-cli`，2026-12-02 自 `CLI_IDE_Setting/ko-cli/` 拆出）：純 Python 3.9+ stdlib `ko`(AI CLI 控制台)＋`cli`(tmux 多工器)，`~/.local/bin/{ko,cli}` symlink 至此；新機部署速查 `docs/ko-cli-deploy-guide.md`；契約真相源＝該倉 `COMPONENT_MAP.md`。
  - 會審可借用: tmux 常駐/多開模式(`cli`)、`DEFAULT_PROTECTED_SESSIONS`(會審若開 tmux session 須避撞 `llm-server`/`comfyui`/`pure-llm-guard`)。
- **`~/Github/Development_Learning_Notes/CLI_IDE_Setting/`**（remote `lee18-in/Development_Learning_Notes`）：各家 CLI 權限旗標表見 `ai-agent-cli-execution-guide.md`；契約真相源＝該 dir `COMPONENT_MAP.md`。
- **`~/Github/Development_Learning_Notes/MAC/`**(mini 本地 LLM 部署)：Mac mini M6 32GB；雙主力 MLX `Qwen3.8-27B-4bit+MTP`(`27b`)／`Qwen3.6-35B-A3B-4bit+MTP`(`35b`)；router `http://127.0.0.1:8080`(區網 `http://192.168.50.207:8080`)，端點 `/health`、`/v1/router/status`、`/v1/router/switch`；Claude Code 走 `claude-local` 直連；SOP `本地LLM-32GB-4bit.md`、KV 上限 `本地LLM-KV上限實測報告.md`；契約真相源＝該 dir `COMPONENT_MAP.md`。
  - 會審相關紅線(引自對側，本 dir 未重驗): 桌面登入時 KV 保守檔(`35b` ≤81920、`27b` ≤65536)；Claude Code 直連**嚴禁 `auto` 權限模式**(分類器 ~33K tokens 撞爆 32K)；`MAX_OUTPUT_TOKENS=8192`；`llm-server` 與 ComfyUI 32GB 禁雙開；Claude Code 自動壓縮下限 100K 致 ≤96K 檔位被墊高。
- 改動同步: 上列為他 repo 事實，引用前以對側 `COMPONENT_MAP.md` 為準；本 dir 不得改他 repo(需 user 授權)。

## 2. 核心決策與否決理由

- D1～D9 已定案(user 2026-12-02)，表見 `LLM_MEMORY.md` B1；D2 須修憲生效後方可用；D4＝Claude 側只走 `claude`、`agy` 只用 Gemini；D5＝合併固定 Claude 側；D8＝盲抽→C 合併→交替審改(否決: 平行盲抽＋交叉審＋各自修稿，雙稿難追；否決: 既有稿/新題分兩模式，改單一流程)；D9＝模型＋強度每次手挑、程式碼無預設(否決: 寫死模型名，廠商每月改名)；D10(2026-12-09)＝`--tier S|A|B --effort L|M|H|X` 自母倉 `config/models.json`(母倉 D49)取兩側模型，明示 `--model-*`/`--effort-c` 優先；強度不支援時逐側往下降至最近可用(user：無 X 降 H；白名單 model 層優先、否則 side 層；Carbon 無 xhigh、Grok 整側只收 low/medium/high 實測)；查找序 `--models-file` > env `COUNCIL_MODELS_FILE` > 預設檔 `MODELS_FILE` > 自 `lib/` 實體路徑往上 ≤4 層 > 複製安裝標記檔 `.agent-workflow-source`(內容＝來源 `<repo>/skills/<name>`，反推母倉；Windows 轉 Git Bash `/c/`)；C 側允許別名加 `fable`。複製安裝免手設 `MODELS_FILE`(該鍵只作覆寫，不影響 `defaults` 指令判定)。
- **D11 多方盲抽**(2026-12-10，規格 `LLM_MEMORY.md` B0.10)：`--drafters` A/C 必含＋O/G 選加；O/G 只盲抽不審(否決: O/G 入互審，棒數與額度倍增)；O/G 敗略過不降級(`skipped_drafters`)；A 首棒附全部非 C 原稿。
- **D12 統一代號**(2026-12-10，B0.11)：`--spec "[會審 abl cbl obl gbl抽 aam cam審]"` 唯一快捷格式(`parse_spec()` 去 `[`/`]`/`會審`/空白後全串比對)；不合法 rc=2 不呼模型交 LLM 問；`--spec` 與 `--tier/--effort/--model-*` 互斥；每方逐一 `resolve_sides()` 取模型(可各自分級)；取代 D11 `--drafters/--draft-tier/--draft-effort/--model-o|g`(未上線即廢)。
- **D13 選單＋快速代號**(2026-12-10，B0.12)：`[會審]`→LLM 4 步選單(skill 流程，不寫 code)；`--spec "[會審 [n抽m審] …抽 …審 …合]"`(人數頭選填，有寫須相符；或句點分組 `抽 . 審 . 合`，禁混組名)，代號方必打、等級/強度選填(預設表 `SPEC_EFFORT_DEFAULT`)，**代號須空白分隔**(`ca` 讀成 c 方 a 級)；`apply_roles()` 產 `drafters`/`reviewers`/`merger`，無 `--spec` 時低階 C/A 參數＝盲抽 AC、審 A→C、C 合併；盲抽敗一律略過(否決: A/C 敗即降級，浪費其餘稿)；剩 1 稿免合併；審組非合併方先(首棒查漏)；審只 a/c(否決: O/G 入審，沿 D11 理由)。
- **D14 選單**(2026-12-10)：`pick`＝`Picker` 純狀態機(test 直驅)＋`run_picker()` curses 殼；須真 TTY(非 TTY rc=2；agent shell／Claude Code `!` 皆不可)；curses keypad 下 pty 送 `ESC [ B` 不轉譯→`getch()==27` 時手動讀 2 碼；Windows 原生 python 無 curses→提示改對話框；剪貼簿 best-effort `pbcopy`/`clip`(test 須 mock `shutil.which` 防污染 user 剪貼簿)；`COUNCIL_LAST_SPEC_FILE` 覆寫存檔路徑。
- 執行細則已定案(user 2026-12-02)：B0.7 啟動流程定案；`final.json` 拆 `status`＋`degraded` 兩欄；單側降級直出 final 標單側、禁剩一側自審；C 側清單只列 `opus`/`sonnet`＋自填全名，script 呼叫前驗 `--effort`、呼叫後驗 `modelUsage`。

- **原型實作細則**(2026-12-02 build；V11 實模型 5 呼收斂已驗)：
  - issue id 由 script 改寫為 `T<棒>.<原 id>`(跨棒唯一)；`issues_log` 每筆加 `turn`/`side`。
  - A 首棒(Turn 1)新 context: prompt 經 `{first_turn_ref}` 附 gemini 原稿＋v1 sources，否則無從查 v1 漏點(D5)；後續棒不附。
  - 無異議棒一律沿用當前稿(忽略模型回傳 draft)；review 契約違反(change 對應非 blocking)＝該呼叫失敗走重試。
  - 失敗定義：rc≠0、逾時、非 JSON、`is_error`、無 `structured_output`、schema 不符、C 側 `modelUsage` key 不含所選模型；重試 1 次。
  - 滿 6 棒未收斂: `unresolved_blocking`＝第 6 棒 blocking，若無則取第 5 棒 blocking(末次修改未經對方 2 棒確認)；側敗降級: 取上一棒 blocking。
  - claude plan 檔副作用: 每次呼叫前後比對 `~/.claude/plans/` 新增檔，**移入** workdir `side_effects/claude_plans/`(不刪，誤搬可追回)；`agy` brain dir 不動。

## 3. 環境隱性條件與地雷

1. **本機無 `gemini` CLI**(2026-12-02 `which gemini` not found)；Gemini 訂閱經 `agy`(Antigravity CLI `1.5.21`)使用。
2. **CLI 事實(2026-12-02 `--help`／`agy models` 實查，headless 實效未驗)**：
   - `agy models` 輸出 tab 分隔 `<id>\t<顯示名>`；強度嵌 id 後綴: `gemini-4-neon-{low,medium,high,xhigh}`、`gemini-4-hydrogen-{low,medium,high,xhigh}`、`gemini-4-carbon-{low,medium,high}`(無 xhigh)；另有 `gemini-pro-orchestrator{,-neon,-argon}`(非單一模型)、`claude-{opus,sonnet}-5-5-{low,medium,high}`。
   - `agy -p "<prompt>" --model <id> --mode plan --output-format json [--json-schema <schema|path>] [--print-timeout <dur>]`；另有 `--effort (low|medium|high|xhigh|max)`(與後綴 id 衝突 rc=1，見 §4 V2)、`--sandbox`、`--disable-slash-commands`。
   - `claude -p "<prompt>" --model <id> --effort <lv> --permission-mode plan --output-format json [--json-schema <schema>]`(Claude Code `2.1.311`)；`--effort` low|medium|high|xhigh|max；`--model` 收別名(`fable`/`opus`/`sonnet`，指最新版)或全名。
3. **plan 模式寫檔與副作用**(V7)：兩 CLI plan 模式皆未寫入 cwd(屬模式＋模型配合，非硬性沙箱證明)；但**各自寫檔至 repo 外**: `claude` → `~/.claude/plans/<隨機名>.md`、`agy` → `~/.gemini/antigravity-cli/brain/<conversation_id>/implementation_plan.md` → script 須記錄並於收尾清除(或 prompt 明令不寫 plan 檔)。`claude -p` 無 stdin 會等 3 s 並警告 → 一律 `< /dev/null`。限流未量測。
4. **C 側參數須 script 自驗**(V3/V5)：`claude` 錯 effort 不擋(rc=0 照跑)、別名可能被靜默替換(`haiku`→sonnet) → 呼叫前比對允許值、呼叫後比對 `modelUsage` key；`fable` 需另購 usage credits。
5. **`agy` 內 Claude 模型額度很少**(user 2026-12-02 告知，未量測)：D4 規定 Claude 側只走 `claude` CLI。
6. **`agy -p` 非互動權限攔截地雷**(2026-12-02 實測)：`agy -p --mode plan` 遇任一未授權操作(讀工作區外檔或複合 shell 指令如 `;`/`|`)會直接中止並回 `rc=0`/`status=SUCCESS`/`response=""`/無 `structured_output`，真實原因在 JSON `denied_actions` 與 `stderr`(`jetski: no output produced`)；解法：① `lib/council.py` `AGY_PLAN_SETTINGS` 放行 `read_file(*)`＋`command(*)`，`deny` 黑名單 `AGY_DENY_COMMANDS` 擋破壞性指令(user 2026-12-02 裁 1A：A 側寬權限，風險靠 git 歷史回復)；2026-12-03 user 令補 `cp`/`tee`/`sed`/`git pull`/`git cherry-pick`/`git revert`/`git am`/`git apply`/`git config`/`git worktree`(代價：`sed -n`/`git config --get` 唯讀用法亦被擋，模型須改 `read_file`)；② `_once()` 優先判 `denied_actions` 並落檔 `.err.txt`；③ `prompts/*.md` 允許唯讀終端查詢、嚴禁寫檔/刪除/改 git 狀態；④ `call()` 首呼因 `denied_actions` 失敗時重試 prompt 尾附 `DENIED_RETRY_HINT`，**禁**原樣重送。
   - **權限規則事實**(V13 實測)：`command(<指令>)` 以完整 token 錨定比對，可限子指令(`command(git show)` 放行 `git show`、不含 `git log`)；`deny` 優先於 `allow`，且 deny 命中只回工具錯誤給模型、**不中止整輪**(未放行才中止)；deny 比對含 `&&` 各段，但**不**看包裝內容(`find -delete`、`python3 -c os.remove` 可繞過；`bash -c` 已列 deny)。
   - **放行 command 即失 plan 防寫**：未列 deny 之寫入(如 `git show --output=<檔>`、`python3` 寫檔)實際生效 → A 側非唯讀沙箱，僅 prompt 約束＋黑名單；C 側 `claude --permission-mode plan` 仍擋。
7. **O/G CLI 事實**(2026-12-10 實打)：`codex exec -m <id> -c model_reasoning_effort=<lv> -s read-only --skip-git-repo-check --ephemeral --output-schema <檔> -o <檔> -- <prompt>` 可用(`-o` 檔＝終稿 JSON；codex `--add-dir` 為**可寫**目錄，禁傳；無 `modelUsage`)；`grok -p <prompt> -m <id> --effort <lv> --permission-mode plan --disallowed-tools CreatePlan --sandbox enabled --allow "Bash(*)" --deny ... --output-format json --no-memory --no-subagents`，JSON `result`＝文字、有 `modelUsage`；**`--json-schema` 遇 Cursor 代管推論 rc=1** → schema 附 prompt、script 解析自驗；**headless `--permission-mode plan` 兩雷**：(a)遇非白名單 shell 直接 `is_error=true` 中止（`dontAsk` 同敗）→ 補 `--sandbox enabled --allow "Bash(*)"`＋`--deny` 黑名單（命中 deny 僅回工具錯不中止）；(b)跑完工具後會呼叫 `CreatePlan` 中斷而未輸出 JSON → 補 `--disallowed-tools CreatePlan`；且多輪工具呼叫會將旁白串進 `result` 開頭 → `parse_json_text()` 擷取尾端最後一個 JSON 物件（含 code fence）；grok 會寫 `~/.grok/sessions/`。

## 4. 驗證台帳

- 全表(V1～V14)移同 dir `docs/verification.md`(按需讀；新增驗證追加該檔)。要點：V2 A 側只傳後綴 id 禁 `--effort`；V3/V5 C 側錯 effort rc=0 須 script 擋、別名可被替換須驗 `modelUsage`；V7 兩 CLI plan 模式寫 repo 外 plan 檔；V13 agy 放行 command 即失 plan 防寫；V14 ACOG 實模型通過。
