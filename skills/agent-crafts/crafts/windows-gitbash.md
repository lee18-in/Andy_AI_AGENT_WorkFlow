> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

# 職人層：Windows Git Bash／MSYS2

| 編號 | 情境 | 做法 | 為什麼 | 驗證方式＋日期 | 適用環境版本 | 來源倉 |
|-|-|-|-|-|-|-|
| CR-WIN-001 | Win PowerShell 跑 POSIX test | 用 Git Bash `sh.exe`（`<git>/bin/sh.exe`）；runner 找不到 `sh` 標 SKIP | PowerShell 預設無 `sh` | `run_tests.py` Win 無 sh 回 SKIP 4＋2026-11-18 | Win 10/11＋Git for Windows | Andy_AI_AGENT_WorkFlow |
| CR-WIN-002 | Git Bash 傳 `/tmp/...` 給 Windows 程式（`git config`、python） | 路徑經 `sys.argv` 傳入；script／heredoc 內改用相對或 `C:/` 路徑；比對用萬用（`*agent-hooks*`） | MSYS2 只轉換參數／環境變數中路徑，不轉 script 內字串 | `run_hook_tests.sh` 實測＋2026-11-27 | Git for Windows (MSYS2) | Andy_AI_AGENT_WorkFlow |
| CR-WIN-003 | Git Bash `ln -s` 建 symlink | 先於暫存探測並驗 `[ -L ]`；失敗轉受管副本＋來源標記檔 | 無 symlink 權限時 MSYS2 `ln -s` 靜默深複製 | `install_local_skills.sh` 實測＋2026-11-27 | Win 無開發者模式 | Andy_AI_AGENT_WorkFlow |
| CR-WIN-004 | Windows 工作樹 `core.autocrlf` 下做 byte 比對 | 比對前去 CR（`tr -d '\r'`／`replace(b"\r\n", b"\n")`）；需逐 byte 出貨之模板以 `.gitattributes` `text eol=lf` 鎖定 | autocrlf 使工作樹為 CRLF、index 為 LF，`cmp` 誤判漂移 | `sync_skills.sh --check` 根 `AGENTS.md` 互驗＋2026-12-18 | Git for Windows autocrlf=true | Andy_AI_AGENT_WorkFlow |
