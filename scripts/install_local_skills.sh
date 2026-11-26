#!/bin/sh
# 將本倉 skills/* 安裝至本機各 AI Agent 全域 skills 目錄
#
# 用法：
#   sh scripts/install_local_skills.sh              # 自動偵測本機工具並以 symlink 安裝（git pull 即自動更新）
#   sh scripts/install_local_skills.sh --copy       # 改用複製安裝（適合 Windows Git Bash 無 symlink 權限環境）
#   sh scripts/install_local_skills.sh --status     # 唯讀檢視安裝狀態
#   sh scripts/install_local_skills.sh --uninstall  # 移除本倉安裝之 skills 連結／副本
#   sh scripts/install_local_skills.sh --target DIR # 額外指定單一目標 skills 目錄

set -eu

MODE="link"
ACTION="install"
CUSTOM_TARGET=""

while [ "$#" -gt 0 ]; do
  case "$1" in
    --copy) MODE="copy" ;;
    --link) MODE="link" ;;
    --status) ACTION="status" ;;
    --uninstall) ACTION="uninstall" ;;
    --target)
      shift
      [ "$#" -gt 0 ] || { echo "錯誤：--target 缺少目錄參數" >&2; exit 2; }
      CUSTOM_TARGET="$1"
      ;;
    -h|--help)
      echo "用法：sh scripts/install_local_skills.sh [--link|--copy] [--status|--uninstall] [--target DIR]"
      exit 0
      ;;
    *)
      echo "錯誤：未知參數 $1" >&2
      exit 2
      ;;
  esac
  shift
done

SELF_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
REPO_ROOT=$(CDPATH= cd -- "$SELF_DIR/.." && pwd)
SKILLS_SRC="$REPO_ROOT/skills"

if [ ! -d "$SKILLS_SRC" ]; then
  echo "錯誤：找不到 $SKILLS_SRC" >&2
  exit 2
fi

# 決定要操作的目標 skills 根目錄清單
TARGETS=""
add_target() {
  if [ -z "$TARGETS" ]; then
    TARGETS="$1"
  else
    TARGETS="$TARGETS
$1"
  fi
}

if [ -n "$CUSTOM_TARGET" ]; then
  add_target "$CUSTOM_TARGET"
else
  # 僅針對本機已存在的工具組態根目錄安裝（加 ~/.agents/skills 作為跨工具標準）
  [ -d "$HOME/.gemini/config" ] && add_target "$HOME/.gemini/config/skills"
  [ -d "$HOME/.claude" ] && add_target "$HOME/.claude/skills"
  [ -d "$HOME/.codex" ] && add_target "$HOME/.codex/skills"
  [ -d "$HOME/.cursor" ] && add_target "$HOME/.cursor/skills"
  add_target "$HOME/.agents/skills"
fi

if [ -z "$TARGETS" ]; then
  echo "未偵測到任何本機 Agent 工具目錄；請用 --target DIR 指定。" >&2
  exit 1
fi

echo "=== Local Skills Manager (action=${ACTION}, mode=${MODE}) ==="

printf '%s\n' "$TARGETS" | while IFS= read -r target_root; do
  [ -n "$target_root" ] || continue
  echo "-> Target: $target_root"

  for skill_dir in "$SKILLS_SRC"/*; do
    [ -d "$skill_dir" ] || continue
    [ -f "$skill_dir/SKILL.md" ] || continue
    name=$(basename -- "$skill_dir")
    dest="$target_root/$name"

    case "$ACTION" in
      status)
        if [ -L "$dest" ]; then
          link_to=$(readlink "$dest")
          printf '   [LINK]    %-24s -> %s\n' "$name" "$link_to"
        elif [ -d "$dest" ]; then
          printf '   [COPY]    %-24s (directory)\n' "$name"
        else
          printf '   [MISSING] %-24s\n' "$name"
        fi
        ;;
      uninstall)
        if [ -L "$dest" ]; then
          rm -f "$dest"
          printf '   [REMOVED] %-24s (symlink)\n' "$name"
        elif [ -d "$dest" ]; then
          rm -rf "$dest"
          printf '   [REMOVED] %-24s (directory)\n' "$name"
        else
          printf '   [SKIP]    %-24s (not present)\n' "$name"
        fi
        ;;
      install)
        mkdir -p "$target_root"
        if [ "$MODE" = "link" ]; then
          if [ -d "$dest" ] && [ ! -L "$dest" ]; then
            rm -rf "$dest"
          fi
          ln -sfn "$skill_dir" "$dest"
          printf '   [LINKED]  %-24s -> %s\n' "$name" "$skill_dir"
        else
          rm -rf "$dest"
          cp -R "$skill_dir" "$dest"
          printf '   [COPIED]  %-24s -> %s\n' "$name" "$dest"
        fi
        ;;
    esac
  done
done
