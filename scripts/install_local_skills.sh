#!/bin/sh
# 將本倉 skills/* 安裝至本機各 AI Agent 全域 skills 目錄
#
# 用法：
#   sh scripts/install_local_skills.sh              # 自動偵測本機工具並以 symlink 安裝（git pull 即自動更新）
#   sh scripts/install_local_skills.sh --copy       # 改用複製安裝（寫入來源標記檔，適合無 symlink 權限環境）
#   sh scripts/install_local_skills.sh --status     # 唯讀檢視安裝狀態（含壞鏈／外來項／孤兒偵測）
#   sh scripts/install_local_skills.sh --uninstall  # 僅移除本倉安裝之 symlink／受管副本與孤兒項
#   sh scripts/install_local_skills.sh --force      # 強制覆寫／移除同名非受管目錄或外部 symlink
#   sh scripts/install_local_skills.sh --target DIR # 額外指定單一目標 skills 目錄

set -eu

MODE="link"
ACTION="install"
CUSTOM_TARGET=""
FORCE=0
MARKER=".agent-workflow-source"

while [ "$#" -gt 0 ]; do
  case "$1" in
    --copy) MODE="copy" ;;
    --link) MODE="link" ;;
    --status) ACTION="status" ;;
    --uninstall) ACTION="uninstall" ;;
    --force) FORCE=1 ;;
    --target)
      shift
      [ "$#" -gt 0 ] || { echo "錯誤：--target 缺少目錄參數" >&2; exit 2; }
      CUSTOM_TARGET="$1"
      ;;
    -h|--help)
      echo "用法：sh scripts/install_local_skills.sh [--link|--copy] [--status|--uninstall] [--force] [--target DIR]"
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
SKILLS_SRC=$(CDPATH= cd -P -- "$SKILLS_SRC" && pwd -P)

# 解析父目錄；不存在的尾端逐層接回，不追蹤待 unlink 的 symlink。
canonical_dir() (
  _path=$1
  _tail=""
  while [ ! -d "$_path" ]; do
    [ ! -e "$_path" ] && [ ! -L "$_path" ] || exit 1
    _tail="/$(basename -- "$_path")$_tail"
    _parent=$(dirname -- "$_path")
    [ "$_parent" != "$_path" ] || exit 1
    _path=$_parent
  done
  _base=$(CDPATH= cd -P -- "$_path" && pwd -P) || exit 1
  # 拒絕未存在路徑中的 ..，避免字串比較漏判。
  case "$_tail/" in */../*|*/./*) exit 1 ;; esac
  printf '%s%s\n' "${_base%/}" "$_tail"
)

guard_path() (
  if [ -f "$1" ] && [ ! -L "$1" ]; then
    _candidate="$(canonical_dir "$(dirname -- "$1")")/$(basename -- "$1")"
  else
    _candidate=$(canonical_dir "$1") || { echo "[HOLD:PATH] $1" >&2; exit 1; }
  fi
  _source=$SKILLS_SRC
  case "$(uname -s)" in
    MINGW*|MSYS*|CYGWIN*)
      _candidate=$(printf '%s' "$_candidate" | tr '[:upper:]' '[:lower:]')
      _source=$(printf '%s' "$_source" | tr '[:upper:]' '[:lower:]') ;;
  esac
  case "$_candidate/" in "$_source/"*) echo "[HOLD:OVERLAP] $1" >&2; exit 1 ;; esac
  case "$_source/" in "$_candidate/"*) echo "[HOLD:OVERLAP] $1" >&2; exit 1 ;; esac
)

remove_entry() {
  guard_path "$(dirname -- "$1")" || return 1
  if [ -L "$1" ]; then
    rm -f -- "$1"
  else
    guard_path "$1" || return 1
    rm -rf -- "$1"
  fi
}

# 呼叫者先備妥 $_tmp/new；替換失敗還原，失敗備份不得清除。
replace_install() {
  if [ -e "$dest" ] || [ -L "$dest" ]; then
    mv -- "$dest" "$_tmp/old" || exit 1
  fi
  if ! mv -- "$_tmp/new" "$dest"; then
    if [ -e "$_tmp/old" ] || [ -L "$_tmp/old" ]; then
      mv -- "$_tmp/old" "$dest" || { trap - EXIT; echo "[RECOVERY] $_tmp/old" >&2; }
    fi
    exit 1
  fi
}

# symlink 可能永遠無權限；先在暫存試建，成功或 copy 備妥才換舊安裝。
install_prepared() (
  guard_path "$target_root" || exit 1
  [ -L "$dest" ] || guard_path "$dest" || exit 1
  _tmp=$(mktemp -d "$target_root/.agent-install.XXXXXX") || exit 1
  trap 'rm -rf -- "$_tmp"' EXIT
  if [ "$MODE" = "link" ] && ln -s "$skill_dir" "$_tmp/new" 2>/dev/null && [ -L "$_tmp/new" ]; then
    replace_install
    printf '   [LINKED]  %-24s -> %s\n' "$name" "$skill_dir"
  else
    # MSYS2 ln 可能回傳成功但實際深複製；清掉探測產物，重新備妥受管副本。
    rm -rf -- "$_tmp/new"
    cp -R "$skill_dir" "$_tmp/new" || exit 1
    printf '%s\n' "$skill_dir" > "$_tmp/new/$MARKER"
    replace_install
    if [ "$MODE" = "link" ]; then
      printf '   [COPIED]  %-24s -> %s (symlink unavailable; managed copy supported)\n' "$name" "$skill_dir"
    else
      printf '   [COPIED]  %-24s -> %s\n' "$name" "$skill_dir"
    fi
  fi
)

is_repo_path() {
  case "$1" in
    "$SKILLS_SRC"/*) return 0 ;;
    *) return 1 ;;
  esac
}

is_managed_link() {
  [ -L "$1" ] || return 1
  _lnk=$(readlink "$1")
  is_repo_path "$_lnk" && return 0
  case "$_lnk" in
    /*)
      _lnk_dir=$(dirname -- "$_lnk")
      [ -d "$_lnk_dir" ] || return 1
      _lnk_canon="$(CDPATH= cd -P -- "$_lnk_dir" 2>/dev/null && pwd -P)/$(basename -- "$_lnk")"
      is_repo_path "$_lnk_canon"
      ;;
    *) return 1 ;;
  esac
}

is_managed_copy() {
  [ -d "$1" ] && [ ! -L "$1" ] && [ -f "$1/$MARKER" ] || return 1
  _src=$(cat "$1/$MARKER" 2>/dev/null || true)
  is_repo_path "$_src"
}

scan_orphans() {
  _root="$1"
  _mode="$2" # report | prune
  [ -d "$_root" ] || return 0
  for _entry in "$_root"/*; do
    if [ -L "$_entry" ]; then
      _lnk=$(readlink "$_entry")
      if is_repo_path "$_lnk" && [ ! -f "$_lnk/SKILL.md" ]; then
        _oname=$(basename -- "$_entry")
        if [ "$_mode" = "prune" ]; then
          remove_entry "$_entry"
          printf '   [PRUNED]  %-24s (orphan symlink -> %s)\n' "$_oname" "$_lnk"
        else
          printf '   [ORPHAN]  %-24s -> %s (removed from repo; re-run install/--uninstall)\n' "$_oname" "$_lnk"
        fi
      fi
    elif is_managed_copy "$_entry"; then
      _src=$(cat "$_entry/$MARKER" 2>/dev/null || true)
      if [ ! -f "$_src/SKILL.md" ]; then
        _oname=$(basename -- "$_entry")
        if [ "$_mode" = "prune" ]; then
          remove_entry "$_entry"
          printf '   [PRUNED]  %-24s (orphan managed copy)\n' "$_oname"
        else
          printf '   [ORPHAN]  %-24s (managed copy removed from repo; re-run install/--uninstall)\n' "$_oname"
        fi
      fi
    fi
  done
}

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

echo "=== Local Skills Manager (action=${ACTION}, mode=${MODE}, force=${FORCE}) ==="

printf '%s\n' "$TARGETS" | while IFS= read -r target_root; do
  [ -n "$target_root" ] || continue
  echo "-> Target: $target_root"

  if [ "$ACTION" = "install" ] || [ "$ACTION" = "uninstall" ]; then
    guard_path "$target_root"
    scan_orphans "$target_root" "prune"
  fi

  for skill_dir in "$SKILLS_SRC"/*; do
    [ -d "$skill_dir" ] || continue
    [ -f "$skill_dir/SKILL.md" ] || continue
    name=$(basename -- "$skill_dir")
    dest="$target_root/$name"

    case "$ACTION" in
      status)
        if [ -L "$dest" ]; then
          link_to=$(readlink "$dest")
          if [ ! -e "$dest" ]; then
            printf '   [BROKEN]  %-24s -> %s\n' "$name" "$link_to"
          elif is_repo_path "$link_to"; then
            printf '   [LINK]    %-24s -> %s\n' "$name" "$link_to"
          else
            printf '   [FOREIGN] %-24s -> %s (external symlink)\n' "$name" "$link_to"
          fi
        elif is_managed_copy "$dest"; then
          printf '   [COPY]    %-24s (managed directory)\n' "$name"
        elif [ -d "$dest" ]; then
          printf '   [FOREIGN] %-24s (unmanaged directory)\n' "$name"
        elif [ -e "$dest" ]; then
          printf '   [FOREIGN] %-24s (unmanaged file)\n' "$name"
        else
          printf '   [MISSING] %-24s\n' "$name"
        fi
        ;;
      uninstall)
        if [ -L "$dest" ]; then
          link_to=$(readlink "$dest")
          if is_repo_path "$link_to" || [ "$FORCE" -eq 1 ]; then
            remove_entry "$dest"
            printf '   [REMOVED] %-24s (symlink)\n' "$name"
          else
            printf '   [WARN]    %-24s skipped (external symlink -> %s; use --force)\n' "$name" "$link_to"
          fi
        elif [ -d "$dest" ]; then
          if is_managed_copy "$dest" || [ "$FORCE" -eq 1 ]; then
            remove_entry "$dest"
            printf '   [REMOVED] %-24s (directory)\n' "$name"
          else
            printf '   [WARN]    %-24s skipped (unmanaged directory; use --force)\n' "$name"
          fi
        elif [ -e "$dest" ]; then
          if [ "$FORCE" -eq 1 ]; then
            remove_entry "$dest"
            printf '   [REMOVED] %-24s (file)\n' "$name"
          else
            printf '   [WARN]    %-24s skipped (unmanaged file; use --force)\n' "$name"
          fi
        else
          printf '   [SKIP]    %-24s (not present)\n' "$name"
        fi
        ;;
      install)
        mkdir -p "$target_root"
        if [ -L "$dest" ] && ! is_managed_link "$dest" && [ "$FORCE" -ne 1 ]; then
          link_to=$(readlink "$dest")
          printf '   [WARN]    %-24s skipped (external symlink -> %s; use --force)\n' "$name" "$link_to"
          continue
        elif [ -d "$dest" ] && [ ! -L "$dest" ] && ! is_managed_copy "$dest" && [ "$FORCE" -ne 1 ]; then
          printf '   [WARN]    %-24s skipped (existing unmanaged directory; use --force)\n' "$name"
          continue
        elif [ -e "$dest" ] && [ ! -L "$dest" ] && [ ! -d "$dest" ] && [ "$FORCE" -ne 1 ]; then
          printf '   [WARN]    %-24s skipped (existing file; use --force)\n' "$name"
          continue
        fi

        install_prepared
        ;;
    esac
  done

  if [ "$ACTION" = "status" ]; then
    scan_orphans "$target_root" "report"
  fi
done
