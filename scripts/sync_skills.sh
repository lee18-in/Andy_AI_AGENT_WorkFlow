#!/bin/sh
# 單向同步母倉 SSOT 至 skills/（避免雙份手動維護漂移）
#
# 用法：
#   sh scripts/sync_skills.sh          # 自 src/ 與 scripts/ 同步進 skills/ 並驗逐 byte 一致
#   sh scripts/sync_skills.sh --check  # 唯讀檢查是否已同步（未同步則回傳 1）

set -eu

CHECK_ONLY=0
for arg in "$@"; do
  case "$arg" in
    --check) CHECK_ONLY=1 ;;
    -h|--help)
      echo "用法：sh scripts/sync_skills.sh [--check]"
      exit 0
      ;;
    *)
      echo "錯誤：未知參數 $arg" >&2
      exit 2
      ;;
  esac
done

SELF_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
REPO_ROOT=$(CDPATH= cd -- "$SELF_DIR/.." && pwd)

sync_one() {
  src="$REPO_ROOT/$1"
  dst="$REPO_ROOT/$2"
  exec_flag="${3:-0}"

  if [ ! -f "$src" ]; then
    echo "錯誤：來源檔不存在：$src" >&2
    exit 2
  fi

  if [ "$CHECK_ONLY" -eq 1 ]; then
    if [ ! -f "$dst" ] || ! cmp -s "$src" "$dst"; then
      echo "[DRIFT] $2 與 $1 不一致（請執行 sh scripts/sync_skills.sh）" >&2
      return 1
    fi
    echo "[OK]    $2 == $1"
    return 0
  fi

  mkdir -p "$(dirname -- "$dst")"
  cp "$src" "$dst"
  if [ "$exec_flag" -eq 1 ]; then
    chmod +x "$dst" 2>/dev/null || true
  fi
  cmp -s "$src" "$dst"
  echo "[SYNC]  $1 -> $2 (byte-identical)"
}

# Playbook 拆檔：src/ 保持單檔（供全文貼給 agent），skill 副本將文末〈版本紀錄〉拆至 *-changelog.md，
# 主檔該節只留指引，平時導入／稽核少讀歷史；分支 C 版本比對才讀 changelog。
split_playbook() {
  src="$REPO_ROOT/$1"
  main="$2"
  log="${2%.md}-changelog.md"

  if [ ! -f "$src" ]; then
    echo "錯誤：來源檔不存在：$src" >&2
    exit 2
  fi
  if [ "$(grep -c '^## 版本紀錄$' "$src")" -ne 1 ]; then
    echo "錯誤：$1 須恰有 1 行 '## 版本紀錄'" >&2
    exit 2
  fi

  _tmp=$(mktemp -d)
  awk '/^## 版本紀錄$/{exit} {print}' "$src" > "$_tmp/main"
  printf '## 版本紀錄\n\n> 已拆至同 dir `%s`（僅分支 C 版本比對時讀取）。\n' "$(basename -- "$log")" >> "$_tmp/main"
  awk 'f{print} /^## 版本紀錄$/{f=1; print}' "$src" > "$_tmp/log"

  _rc=0
  for _pair in "main:$main" "log:$log"; do
    _k=${_pair%%:*}
    _dst=${_pair#*:}
    if [ "$CHECK_ONLY" -eq 1 ]; then
      if [ ! -f "$REPO_ROOT/$_dst" ] || ! cmp -s "$_tmp/$_k" "$REPO_ROOT/$_dst"; then
        echo "[DRIFT] $_dst 與 $1 拆檔結果不一致（請執行 sh scripts/sync_skills.sh）" >&2
        _rc=1
      else
        echo "[OK]    $_dst == split($1)"
      fi
    else
      mkdir -p "$(dirname -- "$REPO_ROOT/$_dst")"
      cp "$_tmp/$_k" "$REPO_ROOT/$_dst"
      echo "[SYNC]  $1 -> $_dst (split)"
    fi
  done
  rm -rf -- "$_tmp"
  return "$_rc"
}

FAILED=0
split_playbook "src/AI_AGENT_Playbook_Online.md" "skills/agent-workflow/references/playbook-online.md" || FAILED=1
split_playbook "src/AI_AGENT_Playbook_LOCAL.md" "skills/agent-workflow/references/playbook-local.md" || FAILED=1
sync_one "scripts/check_hooks.sh" "skills/agent-workflow/scripts/check_hooks.sh" 1 || FAILED=1
# agent-council：原型 SSOT 在 Model_Council/（子工作流自行開發與 test），此處只單向複製執行所需檔
sync_one "Model_Council/council.sh" "skills/agent-council/council.sh" 1 || FAILED=1
sync_one "Model_Council/lib/council.py" "skills/agent-council/lib/council.py" 0 || FAILED=1
for _n in draft merge review; do
  sync_one "Model_Council/schemas/$_n.json" "skills/agent-council/schemas/$_n.json" 0 || FAILED=1
  sync_one "Model_Council/prompts/$_n.md" "skills/agent-council/prompts/$_n.md" 0 || FAILED=1
done

if [ "$CHECK_ONLY" -eq 0 ]; then
  chmod +x "$REPO_ROOT/skills/agent-workflow/scripts/workflow_scan.py" 2>/dev/null || true
  chmod +x "$REPO_ROOT/skills/agent-workflow/scripts/workflow_upgrade.py" 2>/dev/null || true
  chmod +x "$REPO_ROOT/skills/agent-workflow/scripts/handover.py" 2>/dev/null || true
  chmod +x "$REPO_ROOT/skills/agent-workflow/scripts/workflow_check.py" 2>/dev/null || true
fi

exit "$FAILED"
