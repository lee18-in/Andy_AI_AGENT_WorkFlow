#!/bin/sh
# 跨倉 core.hooksPath 健檢與修復腳本（母本運維工具，不進 Playbook 模板 6）
#
# 用法：
#   sh scripts/check_hooks.sh [BASE_DIR]        # 唯讀掃描（預設父目錄）
#   sh scripts/check_hooks.sh --fix [BASE_DIR]  # 僅修復空值倉 core.hooksPath 與 chmod +x，不覆寫他值
#
# 退出碼：0 = 全部正常（或已修復）；1 = 存在未修復之空值或權限異常倉；2 = 參數或目錄錯誤。

set -u

FIX=0
BASE_DIR=""

for arg in "$@"; do
  case "$arg" in
    --fix)
      FIX=1
      ;;
    -h|--help)
      echo "用法：sh scripts/check_hooks.sh [--fix] [BASE_DIR]"
      echo "  預設唯讀掃描父目錄下所有含 .git 之倉庫；--fix 僅修復 core.hooksPath 空值倉與 chmod +x，不覆寫已有他值。"
      exit 0
      ;;
    -*)
      echo "錯誤：未知參數 $arg" >&2
      exit 2
      ;;
    *)
      if [ -n "$BASE_DIR" ]; then
        echo "錯誤：僅接受單一 BASE_DIR 參數" >&2
        exit 2
      fi
      BASE_DIR="$arg"
      ;;
  esac
done

if [ -z "$BASE_DIR" ]; then
  SELF_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
  BASE_DIR=$(CDPATH= cd -- "$SELF_DIR/../.." && pwd)
fi

if [ ! -d "$BASE_DIR" ]; then
  echo "錯誤：目標目錄不存在：$BASE_DIR" >&2
  exit 2
fi

TOTAL=0
OK=0
FIXED=0
EMPTY=0
CUSTOM=0
NO_HOOKS=0
NONEXEC=0

echo "=== core.hooksPath 健檢（目錄：${BASE_DIR}，模式：$([ "$FIX" -eq 1 ] && echo FIX || echo READ-ONLY)）==="

for entry in "$BASE_DIR"/*; do
  [ -d "$entry" ] || continue
  [ -e "$entry/.git" ] || continue

  name=$(basename -- "$entry")
  TOTAL=$((TOTAL + 1))

  pre="$entry/scripts/hooks/pre-commit"
  msg="$entry/scripts/hooks/commit-msg"
  hp=$(git -C "$entry" config --get core.hooksPath 2>/dev/null || true)

  if [ ! -f "$pre" ] || [ ! -f "$msg" ]; then
    NO_HOOKS=$((NO_HOOKS + 1))
    printf '  [NO_HOOKS] %-32s hooksPath=%s（缺 scripts/hooks 雙腳本，不設定）\n' "$name" "${hp:-<empty>}"
    continue
  fi

  if [ -z "$hp" ]; then
    if [ "$FIX" -eq 1 ]; then
      git -C "$entry" config core.hooksPath scripts/hooks
      chmod +x "$pre" "$msg" 2>/dev/null || true
      FIXED=$((FIXED + 1))
      printf '  [FIXED]    %-32s core.hooksPath 已設為 scripts/hooks 並 chmod +x\n' "$name"
    else
      EMPTY=$((EMPTY + 1))
      printf '  [EMPTY]    %-32s core.hooksPath 為空（可加 --fix 修復）\n' "$name"
    fi
    continue
  fi

  if [ "$hp" != "scripts/hooks" ]; then
    CUSTOM=$((CUSTOM + 1))
    printf '  [CUSTOM]   %-32s hooksPath=%s（保留他值不覆寫）\n' "$name" "$hp"
    continue
  fi

  if [ ! -x "$pre" ] || [ ! -x "$msg" ]; then
    if [ "$FIX" -eq 1 ]; then
      chmod +x "$pre" "$msg" 2>/dev/null || true
      FIXED=$((FIXED + 1))
      printf '  [FIXED]    %-32s hooksPath=scripts/hooks（已補 chmod +x）\n' "$name"
    else
      NONEXEC=$((NONEXEC + 1))
      printf '  [NO_EXEC]  %-32s hooksPath=scripts/hooks（腳本缺 +x 權限，可加 --fix）\n' "$name"
    fi
    continue
  fi

  OK=$((OK + 1))
  printf '  [OK]       %-32s hooksPath=scripts/hooks\n' "$name"
done

echo "--- 統計：共 ${TOTAL} 倉｜OK=${OK}｜FIXED=${FIXED}｜EMPTY=${EMPTY}｜NO_EXEC=${NONEXEC}｜CUSTOM=${CUSTOM}｜NO_HOOKS=${NO_HOOKS} ---"

if [ "$EMPTY" -gt 0 ] || [ "$NONEXEC" -gt 0 ]; then
  exit 1
fi
exit 0
