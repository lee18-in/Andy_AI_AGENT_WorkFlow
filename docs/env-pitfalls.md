> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

# 環境地雷明細（`COMPONENT_MAP.md`〈專案環境〉分流子檔）

> 觸發：改 shell script、`install_local_skills.sh`、`workflow_upgrade.py`，或於 Win Git Bash／macOS 跑 test 前讀。跨倉通則已收 `crafts/windows-gitbash.md`／`crafts/macos-shell.md`。

## 1. MSYS2 路徑與 `ln -s` 陷阱

- Win Git Bash 傳 `/tmp/...` 給 `git config` 會轉 `C:/...`（`run_hook_tests.sh` 用 `*agent-hooks*`）；`python -c` 路徑改 `sys.argv` 傳入；MSYS2 `ln -s` 可能靜默深複製，`install_local_skills.sh` 先於暫存探測並驗 `[ -L ]`，失敗轉受管副本寫入 `.agent-workflow-source`。

## 2. macOS Bash 3.2.57 與 `/var` symlink 紅線（2026-11-27 實測）

- macOS `/bin/sh` 為 GNU bash `3.2.57`，`$(...)` 內禁寫 `case ... in pat)`（`pre-commit` 抽 `is_exempt_const_file()` 置外），且雙引號內變數緊接全形中文標點必寫 `${VAR}`（`run_hook_tests.sh` `${_rc}`/`${_needle}`）；macOS 暫存 `/var`→`/private/var` 屬 OS 上層 symlink，`workflow_upgrade.py` 改以 `has_symlink_in_repo_path(git_root, path.parent)` 僅攔 repo 內 symlink、`install_local_skills.sh` `is_managed_link` 同步正規化絕對連結父目錄。
