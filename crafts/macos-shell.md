> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

# 職人層：macOS shell

| 編號 | 情境 | 做法 | 為什麼 | 驗證方式＋日期 | 適用環境版本 | 來源倉 |
|-|-|-|-|-|-|-|
| CR-MAC-001 | macOS `/bin/sh` 寫 `$(...)` 命令替換 | `$(...)` 內禁寫 `case ... in pat)`，抽成函式置外 | `/bin/sh`＝GNU bash 3.2.57，`$(` 內 `)` 誤配對致語法錯 | `run_hook_tests.sh` ksh 語法 2 項＋2026-11-27 | macOS bash 3.2.57 | Andy_AI_AGENT_WorkFlow |
| CR-MAC-002 | 雙引號內變數緊接全形中文標點 | 一律寫 `${VAR}` | bash 3.2 多 byte 字元併入變數名 | `run_hook_tests.sh` `${_rc}` 實測＋2026-11-27 | macOS bash 3.2.57 | Andy_AI_AGENT_WorkFlow |
| CR-MAC-003 | 暫存目錄 `/var/...` symlink 判定 | 只攔 repo 內 symlink（自 git root 逐段查），忽略 OS 上層 | `/var`→`/private/var` 為 OS symlink，全路徑 `resolve()` 比對誤判 | `workflow_upgrade.py` `has_symlink_in_repo_path`＋2026-11-27 | macOS 全版本 | Andy_AI_AGENT_WorkFlow |
