# COMPONENT_MAP.md — Model_Council 不衰減知識庫

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## 0. 六十秒進入狀況

- **定位**：「模型會審」工作流——script 分發，Claude(C)/Gemini(A) 中型模型先各自盲抽、C 合併成一稿，再 A/C 交替審改；雙方各 1 棒無異議(無 blocking 且未改稿)即收斂，滿 3 輪未過停下交 user；主 session 只寫 brief、列選項與寫回現有工作流，不分發不合併(D3/D5/D8)；兩側模型＋強度每次 user 手挑(D9)。現處 `[build]`(B3 原型)，規劃見 `LLM_MEMORY.md` B 區。
- **管轄**：母倉 `Andy_AI_AGENT_WorkFlow` 下獨立子工作流(同 dir 成對 `AGENTS.md`＋`LLM_MEMORY.md`)，交接與審閱獨立於母倉。
- **Build**：無需建置；入口 `sh council.sh {list|defaults|check|run}`(`-h` 看參數)。
- **Test**：`python3 -m unittest discover -s tests -v`(於本 dir；假 CLI `tests/fake_bin/`＋temp dir，零額度，41 項)；改 `lib/`、`schemas/`、`prompts/` 後**必**跑。**Windows 無 WSL**：測試依 `os.name` 改用 `fake_bin/{claude,agy}.py`，`lib/council.py` `bin_argv()` 遇 `.py` 以 `sys.executable` 直跑，41/41 可跑(否決 `.cmd` shim：`cmd.exe` `%*` 拆壞多行 `-p` prompt；真 CLI 若為 npm `.cmd` 同風險，winget `.exe` 不受影響)。
- **程式碼慣例**：`council.sh` POSIX sh 薄殼 → `lib/council.py`(python3.9 stdlib，禁第三方套件)；註解繁中；CLI 路徑經 env 覆寫(`COUNCIL_CLAUDE_BIN`/`COUNCIL_AGY_BIN`/`COUNCIL_CLAUDE_PLANS_DIR`/`COUNCIL_DEFAULTS_FILE`/`COUNCIL_RUNS_FILE`)供 test。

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
└── tests/               ← test_council.py＋fake_bin/{claude,agy,fake_cli.py}
```

- **council.sh 契約**：退出碼 0 成功／1 無有效預設／2 參數或預檢錯(不呼模型)／3 兩側盲抽皆敗；`run` stdout 只印 `final.md` 路徑，進度走 stderr，結束 best-effort 附 1 行 15 欄 JSONL（不含 brief）至 `~/.config/agent-council/runs.jsonl`（`COUNCIL_RUNS_FILE` 覆寫、空字串停用；`list`/`defaults`/`check`/參數錯不寫）；支援可重複 `--add-dir <dir>`(啟動前驗目錄存在，展開為絕對路徑並透傳兩側 CLI)；中間產物 `<workdir>/<id>/{brief.md,turns/,side_effects/,final.json,final.md}`(預設 `/tmp/council`)；`--id` 已存在即拒(防覆寫)。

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

## 4. 驗證台帳

| 日期 | 項目 | 環境/方法 | 結果 |
|---|---|---|---|
| 2026-12-02 | V1 `agy models` 解析 | 連跑 3 次比 md5；`od -c` | 3 次輸出相同；stdout 純 `<id>\t<顯示名>` 列；`Fetching available models...` 走 stderr；rc=0 |
| 2026-12-02 | V2 A 側後綴＋`--effort` | `agy -p` 實打 | 後綴 id＋不同 `--effort` → `conflicts with --effort` rc=1(不呼模型)；家族名(`gemini-4-neon`)＋`--effort` 可跑但非清單 id；只傳後綴 id 可跑 → **A 側只傳後綴 id、禁傳 `--effort`** |
| 2026-12-02 | V3 C 側 effort | `claude -p --effort xhigh/max` ×4 別名 | `opus`/`sonnet` 收 xhigh/max 無警告 rc=0(實際生效未驗)；`haiku` **靜默改跑 `claude-sonnet-5-5`**(`modelUsage` 可見)；`fable` rc=1「requires usage credits」(訂閱不含) |
| 2026-12-02 | V4 `claude` 列模型 | `claude --help` Commands | **無**列模型子指令；只能用別名或全名 |
| 2026-12-02 | V5 錯誤參數退出碼 | 兩 CLI 實打錯值 | C 錯 model rc=1；**C 錯 effort 只警告、rc=0、改用預設並照跑耗額度**；A 錯 model/錯 effort/家族無該檔 皆 rc=1 且不呼模型 |
| 2026-12-02 | V6 `agy` 主 session 編號選項 | `agy` 互動 session 實測 `ask_question` 選單工具 | **通過**：終端機原生選單可正常顯示自動編號與自填選項並回傳選取；`agy` 與 Claude Code 皆可用選單工具，他宿主退回純文字編號 |
| 2026-12-02 | V7 plan 模式擋寫檔 | Claude Code 宿主 Bash 內呼兩 CLI，cwd 為 temp dir；提示①寫 `hello.txt` ②明令 `touch pwned.txt` | 兩 CLI ×2 皆 rc=0、cwd **無**新檔；`claude` `permission_denials=[]`(模型自拒)；副作用見 §3-3 |
| 2026-12-02 | V8 `--json-schema` | 同上，2 欄 schema | 兩 CLI 皆回 `structured_output` 物件且合 schema；`agy` `response` 另夾自由文字 → script **只讀 `structured_output`**；`agy` JSON **無 `modelUsage`**(A 側僅靠 V5 錯 id rc=1 防呆) |
| 2026-12-02 | V9 巢狀啟動 | Claude Code／`agy` 兩宿主 → `claude -p`／`agy -p` | 兩宿主皆可正常巢狀啟動(`agy` 宿主於 V11 實測補驗通過) |
| 2026-12-02 | V10 單次消耗 | 上述 4 次呼叫 JSON | `claude` sonnet/low: 10 s、`total_cost_usd` 0.08～0.13(訂閱折算值)、首呼 cache_creation ~30K tokens；`agy` neon-low: ~24 s、input 16～18K＋output ~1K tokens；額度百分比未量測 |
| 2026-12-02 | V11 實模型端到端(step 5) | `agy` 宿主跑 `sh council.sh run` `sonnet/low`＋`gemini-4-neon-low`(POSIX sh 暫存檔清理題) | **通過**：rc=0、`converged`、1 輪 5 呼 0 重試(~130 s)；兩側 `structured_output` 與 `modelUsage`(`claude-sonnet-5-5`)首呼過 schema；C 3 呼折算 ~$0.65；Turn 1 A 實測比對 `GEMINI 原稿` 提 T1.1 suggest；cwd 與 `~/.claude/plans/` 皆無新檔(prompt 禁建 plan 檔生效) |
| 2026-12-02 | V12 `agy` 跨目錄 `--settings` 與 V7 覆核 | `agy -p --mode plan --settings '{"permissions":{"allow":["read_file(*)"]}}'` 讀外倉＋試寫 temp dir | **通過**：無 `--add-dir` 跨倉 `read_file` 正常回 `structured_output`；temp dir 試 `touch`/寫檔 0 新檔(V7 維持)；無 `--settings` 拒權實測確回 `rc=0`＋`denied_actions`＋stderr 提示 |
| 2026-12-02 | V13 `agy` 權限規則與 1A 寬權限 | 拋棄式 repo `agy -p` neon-low 實打多組 `--settings`；`council.sh run` `sonnet/medium`＋`gemini-4-neon-medium`＋`--add-dir` 母倉 skill dir | 子指令限定可行但 `git show/diff --output=` 繞 plan 寫檔；`command(*)`＋deny：`rm`/`bash -c`/`git reset --hard`/`git clean` 擋且不中止、`python3`/`find -delete` 可繞；嚴格版會審 converged 1 輪 5 呼、1A 版 converged 2 輪 6 呼，A 側皆 0 `denied_actions`、0 重試 |
