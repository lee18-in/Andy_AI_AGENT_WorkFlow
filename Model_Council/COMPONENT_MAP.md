# COMPONENT_MAP.md — Model_Council 不衰減知識庫

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## 0. 六十秒進入狀況

- **定位**：「模型會審」工作流——script 分發，Claude(C)/Gemini(A) 中型模型先各自盲抽、C 合併成一稿，再 A/C 交替審改；雙方各 1 棒無異議(無 blocking 且未改稿)即收斂，滿 3 輪未過停下交 user；主 session 只寫 brief 與寫回現有工作流，不分發不合併(D3/D5/D8)。現處 `[plan]`，規劃見 `LLM_MEMORY.md` B 區。
- **管轄**：母倉 `Andy_AI_AGENT_WorkFlow` 下獨立子工作流(同 dir 成對 `AGENTS.md`＋`LLM_MEMORY.md`)，交接與審閱獨立於母倉。
- **Build**：無（新專案，待後續規劃）
- **Test**：無（新專案，待後續規劃）
- **程式碼慣例**：無（新專案，待後續規劃）

## 1. 結構與跨模組契約

```
Model_Council/
├── AGENTS.md            ← 憲法(Online v19，與母倉逐 byte 一致)
├── CLAUDE.md / GEMINI.md ← @./AGENTS.md
├── LLM_MEMORY.md / COMPONENT_MAP.md
└── README.md
```

- Git hook：沿用母倉根 `scripts/hooks/`(`core.hooksPath=scripts/hooks`)；`pre-commit` 依最近成對錨點判本 dir 管轄。

### 1.1 跨 repo 相關資料夾(唯讀參考；皆已完成對側反向登記)

- **`~/Github/ko-cli`**（獨立私有倉 `lee18-in/ko-cli`，2026-12-02 自 `CLI_IDE_Setting/ko-cli/` 拆出）：純 Python 3.9+ stdlib `ko`(AI CLI 控制台)＋`cli`(tmux 多工器)，`~/.local/bin/{ko,cli}` symlink 至此；新機部署速查 `docs/ko-cli-deploy-guide.md`；契約真相源＝該倉 `COMPONENT_MAP.md`。
  - 會審可借用: tmux 常駐/多開模式(`cli`)、`DEFAULT_PROTECTED_SESSIONS`(會審若開 tmux session 須避撞 `llm-server`/`comfyui`/`pure-llm-guard`)。
- **`~/Github/Development_Learning_Notes/CLI_IDE_Setting/`**（remote `lee18-in/Development_Learning_Notes`）：各家 CLI 權限旗標表見 `ai-agent-cli-execution-guide.md`；契約真相源＝該 dir `COMPONENT_MAP.md`。
- **`~/Github/Development_Learning_Notes/MAC/`**(mini 本地 LLM 部署)：Mac mini M6 32GB；雙主力 MLX `Qwen3.8-27B-4bit+MTP`(`27b`)／`Qwen3.6-35B-A3B-4bit+MTP`(`35b`)；router `http://127.0.0.1:8080`(區網 `http://192.168.50.207:8080`)，端點 `/health`、`/v1/router/status`、`/v1/router/switch`；Claude Code 走 `claude-local` 直連；SOP `本地LLM-32GB-4bit.md`、KV 上限 `本地LLM-KV上限實測報告.md`；契約真相源＝該 dir `COMPONENT_MAP.md`。
  - 會審相關紅線(引自對側，本 dir 未重驗): 桌面登入時 KV 保守檔(`35b` ≤81920、`27b` ≤65536)；Claude Code 直連**嚴禁 `auto` 權限模式**(分類器 ~33K tokens 撞爆 32K)；`MAX_OUTPUT_TOKENS=8192`；`llm-server` 與 ComfyUI 32GB 禁雙開；Claude Code 自動壓縮下限 100K 致 ≤96K 檔位被墊高。
- 改動同步: 上列為他 repo 事實，引用前以對側 `COMPONENT_MAP.md` 為準；本 dir 不得改他 repo(需 user 授權)。

## 2. 核心決策與否決理由

- D1～D8 已定案(user 2026-12-02)，表見 `LLM_MEMORY.md` B1；D2 須修憲生效後方可用；D4＝Claude 側只走 `claude`、`agy` 只用 Gemini；D5＝合併固定 Claude 側；D8＝盲抽→C 合併→交替審改(否決: 平行盲抽＋交叉審＋各自修稿，雙稿難追；既有稿/新題分兩模式，user 09:01 改為單一流程)。

## 3. 環境隱性條件與地雷

1. **本機無 `gemini` CLI**(2026-12-02 `which gemini` not found)；Gemini 訂閱經 `agy`(Antigravity CLI `1.5.21`)使用。`agy models` 列 Gemini 4 Neon/Hydrogen(low～xhigh)、Carbon(low～high，無 xhigh)、`gemini-pro-orchestrator*`、`claude-opus-5-5-*`、`claude-sonnet-5-5-*`。
2. **headless 旗標(2026-12-02 `--help` 實查，實效未驗)**：
   - `agy -p "<prompt>" --model <id> --mode plan --output-format json [--json-schema <schema|path>] [--print-timeout <dur>]`；另有 `--effort`、`--sandbox`、`--disable-slash-commands`。
   - `claude -p "<prompt>" --model <id> --permission-mode plan --output-format json [--json-schema <schema>]`(Claude Code `2.1.311`)。
   - **2026-12-02 09:57 實查補**：`agy models` 輸出 tab 分隔 `<id>\t<顯示名>`，強度嵌 id 後綴(`gemini-4-neon-{low,medium,high,xhigh}`、`gemini-4-carbon-{low,medium,high}`、`gemini-4-hydrogen-{low,medium,high,xhigh}`)，另有 `gemini-pro-orchestrator{,-neon,-argon}`、`claude-{opus,sonnet}-5-5-{low,medium,high}`；`agy --help` 另有 `--effort (low|medium|high|xhigh|max)`，與 id 後綴並用行為未驗。`claude --help`：`--effort <level>`(low|medium|high|xhigh|max)；`--model` 收別名(`fable`/`opus`/`sonnet`，指最新版)或全名。
3. 訂閱額度、限流、`--mode plan` 是否真擋寫檔：**未驗證**，build 前須實測記入〈4. 驗證台帳〉。
4. **`agy` 內 Claude 模型額度很少**(user 2026-12-02 告知，未量測)：D4 規定 Claude 側只走 `claude` CLI。

## 4. 驗證台帳

| 日期 | 項目 | 環境/方法 | 結果 |
|---|---|---|---|
