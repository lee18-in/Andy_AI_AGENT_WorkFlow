#!/bin/sh
# 單向同步母倉 SSOT 至 skills/（避免雙份手動維護漂移）
#
# 用法：
#   sh scripts/sync_skills.sh          # 自 src/（Playbook／CHANGELOG／templates）與 scripts/ 同步進 skills/ 並驗逐 byte 一致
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

# v22 解綁單檔自足：Playbook／CHANGELOG／模板／hooks 全線逐 byte 同步（廢 awk 拆檔與 regex 擷取）
FAILED=0
sync_one "src/AI_AGENT_Playbook_Online.md" "skills/agent-workflow/references/playbook-online.md" 0 || FAILED=1
sync_one "src/AI_AGENT_Playbook_LOCAL.md" "skills/agent-workflow/references/playbook-local.md" 0 || FAILED=1
sync_one "src/CHANGELOG_Online.md" "skills/agent-workflow/references/playbook-online-changelog.md" 0 || FAILED=1
sync_one "src/CHANGELOG_LOCAL.md" "skills/agent-workflow/references/playbook-local-changelog.md" 0 || FAILED=1
for _var in online local; do
  for _src in "$REPO_ROOT"/src/templates/$_var/*.tmpl; do
    _n=$(basename -- "$_src")
    sync_one "src/templates/$_var/$_n" "skills/agent-workflow/templates/$_var/$_n" 0 || FAILED=1
  done
  # 孤兒檢查：skill 副本有而 src 無之模板 → 漂移（同步模式直接刪除）
  for _dst in "$REPO_ROOT"/skills/agent-workflow/templates/$_var/*.tmpl; do
    [ -f "$_dst" ] || continue
    _n=$(basename -- "$_dst")
    if [ ! -f "$REPO_ROOT/src/templates/$_var/$_n" ]; then
      if [ "$CHECK_ONLY" -eq 1 ]; then
        echo "[DRIFT] skills/agent-workflow/templates/$_var/$_n 無對應 src（孤兒）" >&2
        FAILED=1
      else
        rm -f -- "$_dst"
        echo "[RM]    skills/agent-workflow/templates/$_var/$_n (orphan)"
      fi
    fi
  done
done
sync_one "scripts/hooks/pre-commit" "skills/agent-workflow/templates/online/hooks/pre-commit" 1 || FAILED=1
sync_one "scripts/hooks/commit-msg" "skills/agent-workflow/templates/online/hooks/commit-msg" 1 || FAILED=1
sync_one "scripts/check_hooks.sh" "skills/agent-workflow/scripts/check_hooks.sh" 1 || FAILED=1
# 職人層：母倉 crafts/*.md → skills/agent-crafts/crafts/（孤兒同模板規則）
for _src in "$REPO_ROOT"/crafts/*.md; do
  [ -f "$_src" ] || continue
  _n=$(basename -- "$_src")
  sync_one "crafts/$_n" "skills/agent-crafts/crafts/$_n" 0 || FAILED=1
done
for _dst in "$REPO_ROOT"/skills/agent-crafts/crafts/*.md; do
  [ -f "$_dst" ] || continue
  _n=$(basename -- "$_dst")
  if [ ! -f "$REPO_ROOT/crafts/$_n" ]; then
    if [ "$CHECK_ONLY" -eq 1 ]; then
      echo "[DRIFT] skills/agent-crafts/crafts/$_n 無對應 crafts/（孤兒）" >&2
      FAILED=1
    else
      rm -f -- "$_dst"
      echo "[RM]    skills/agent-crafts/crafts/$_n (orphan)"
    fi
  fi
done
# agent-council：原型 SSOT 在 Model_Council/（子工作流自行開發與 test），此處只單向複製執行所需檔
sync_one "Model_Council/council.sh" "skills/agent-council/council.sh" 1 || FAILED=1
sync_one "Model_Council/lib/council.py" "skills/agent-council/lib/council.py" 0 || FAILED=1
for _n in draft merge review; do
  sync_one "Model_Council/schemas/$_n.json" "skills/agent-council/schemas/$_n.json" 0 || FAILED=1
  sync_one "Model_Council/prompts/$_n.md" "skills/agent-council/prompts/$_n.md" 0 || FAILED=1
done

# SSOT 互驗：本倉 dogfood AGENTS.md 須與 Online 模板同版同內容（去 CR 比對：Windows autocrlf 工作樹）。
# 本倉版號落後模板＝待遷移（v21→v22 須先於 [plan] 完成記憶遷移，r7 先遷移後覆蓋）→ 僅提示不算漂移。
_root_ver=$(sed -n 's/^<!-- Playbook-Version: \([0-9]*\) -->.*/\1/p' "$REPO_ROOT/AGENTS.md" | head -n 1)
_tpl_ver=$(sed -n 's/^<!-- Playbook-Version: \([0-9]*\) -->.*/\1/p' "$REPO_ROOT/src/templates/online/AGENTS.md.tmpl" | head -n 1)
if [ -n "$_root_ver" ] && [ -n "$_tpl_ver" ] && [ "$_root_ver" -lt "$_tpl_ver" ]; then
  echo "[PENDING] AGENTS.md v${_root_ver} < 模板 v${_tpl_ver}（本倉待 [plan] 記憶遷移後覆蓋）"
elif tr -d '\r' < "$REPO_ROOT/AGENTS.md" | cmp -s - "$REPO_ROOT/src/templates/online/AGENTS.md.tmpl"; then
  echo "[OK]    AGENTS.md == src/templates/online/AGENTS.md.tmpl"
else
  echo "[DRIFT] AGENTS.md 與 src/templates/online/AGENTS.md.tmpl 不一致" >&2
  FAILED=1
fi

if [ "$CHECK_ONLY" -eq 0 ]; then
  chmod +x "$REPO_ROOT/skills/agent-workflow/scripts/workflow_scan.py" 2>/dev/null || true
  chmod +x "$REPO_ROOT/skills/agent-workflow/scripts/workflow_upgrade.py" 2>/dev/null || true
  chmod +x "$REPO_ROOT/skills/agent-workflow/scripts/handover.py" 2>/dev/null || true
  chmod +x "$REPO_ROOT/skills/agent-workflow/scripts/workflow_check.py" 2>/dev/null || true
fi

exit "$FAILED"
