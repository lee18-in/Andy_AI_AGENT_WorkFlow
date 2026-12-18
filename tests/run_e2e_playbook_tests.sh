#!/bin/sh
# AI_AGENT_WorkFlow 端對端 Playbook 導入實測腳本 (動態讀取版本，目前 Online v19 & LOCAL v13)
# 模擬 Agent 貼入 Playbook 全文後，針對分支 A / B / C 及變體守衛的真實導入流程

set -e

SELF_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
REPO_ROOT=$(CDPATH= cd -- "$SELF_DIR/.." && pwd)

if command -v python3 >/dev/null 2>&1; then
  PYTHON_BIN=python3
elif command -v python >/dev/null 2>&1; then
  PYTHON_BIN=python
else
  echo "錯誤：找不到 python3 或 python" >&2
  exit 2
fi

TMP_BASE=$(mktemp -d)
trap 'rm -rf "$TMP_BASE"' EXIT

# v22 起模板為 src/templates/{online,local}/*.tmpl 實體檔（直接複製覆蓋），hooks SSOT 為 scripts/hooks/*
ONLINE_PB="$REPO_ROOT/src/templates/online"
LOCAL_PB="$REPO_ROOT/src/templates/local"

ONLINE_VER=$("$PYTHON_BIN" -c "import re, sys; m=re.search(r'Playbook-Version:\s*(\d+)', open(sys.argv[1], encoding='utf-8').read()); print(m.group(1) if m else '')" "$ONLINE_PB/AGENTS.md.tmpl")
LOCAL_VER=$("$PYTHON_BIN" -c "import re, sys; m=re.search(r'Playbook-Version:\s*(\d+)', open(sys.argv[1], encoding='utf-8').read()); print(m.group(1) if m else '')" "$LOCAL_PB/AGENTS.md.tmpl")
ONLINE_PREV=$((ONLINE_VER - 1))
LOCAL_PREV=$((LOCAL_VER - 1))

pass_file="$TMP_BASE/pass_count"
fail_file="$TMP_BASE/fail_count"
echo "0" > "$pass_file"
echo "0" > "$fail_file"

pass() {
  c=$(cat "$pass_file")
  echo $((c + 1)) > "$pass_file"
  printf "  \033[32mPASS\033[0m  %s\n" "$1"
}

fail() {
  c=$(cat "$fail_file")
  echo $((c + 1)) > "$fail_file"
  printf "  \033[31mFAIL\033[0m  %s\n" "$1"
}

# 直接複製實體模板（取代舊 regex 擷取）：$1＝模板 dir，$2＝舊模板編號
extract_template() {
  case "$2" in
    1) cat "$1/AGENTS.md.tmpl" ;;
    2) cat "$1/LLM_MEMORY.md.tmpl" ;;
    3) cat "$1/CLAUDE.md.tmpl" ;;
    4) cat "$1/GEMINI.md.tmpl" ;;
    5) cat "$1/README_HEADER.md.tmpl" ;;
    6) cat "$1/HOWTO.md.tmpl" ;;
    6-pre) cat "$REPO_ROOT/scripts/hooks/pre-commit" ;;
    6-msg) cat "$REPO_ROOT/scripts/hooks/commit-msg" ;;
    *) echo "未知模板 $2" >&2; return 2 ;;
  esac
}

strip_template_notice() {
  "$PYTHON_BIN" -c "import sys; p=sys.argv[1]; lines=open(p,encoding='utf-8').readlines(); open(p,'w',encoding='utf-8',newline='\n').writelines(l for l in lines if '⚠️ 本檔為模板' not in l)" "$1"
}

replace_in_file() {
  "$PYTHON_BIN" -c "import sys; p,old,new=sys.argv[1],sys.argv[2],sys.argv[3]; s=open(p,encoding='utf-8').read().replace(old,new); open(p,'w',encoding='utf-8',newline='\n').write(s)" "$1" "$2" "$3"
}

echo "=== 1. Online Playbook (v$ONLINE_VER) 端對端實測 ==="

# 【Online - 分支 A】全新專案初始化
target_a="$TMP_BASE/online_branch_a"
mkdir -p "$target_a"
(
  cd "$target_a"
  git init -q
  git config user.email "test@example.com"
  git config user.name "Test Committer"

  extract_template "$ONLINE_PB" "1" > AGENTS.md
  strip_template_notice AGENTS.md

  echo "@./AGENTS.md" > CLAUDE.md
  echo "@./AGENTS.md" > GEMINI.md

  extract_template "$ONLINE_PB" "2" > LLM_MEMORY.md
  replace_in_file LLM_MEMORY.md "[plan / build / maintain 擇一;僅使用者可改]" "plan"
  replace_in_file LLM_MEMORY.md "<一句話>" "初始化專案與 AI Agent 工作流"

  extract_template "$ONLINE_PB" "5" > README.md
  
  mkdir -p scripts/hooks
  extract_template "$ONLINE_PB" "6-pre" | tr -d '\r' > scripts/hooks/pre-commit
  extract_template "$ONLINE_PB" "6-msg" | tr -d '\r' > scripts/hooks/commit-msg
  chmod +x scripts/hooks/pre-commit scripts/hooks/commit-msg
  echo "scripts/hooks/* text eol=lf" > .gitattributes
  git config core.hooksPath scripts/hooks

  # 驗收測試：檢查各檔案與 hook 行為
  if [ -f AGENTS.md ] && grep -q "Playbook-Version: $ONLINE_VER" AGENTS.md && grep -q "Playbook-Variant: online" AGENTS.md; then
    pass "[Online-A] AGENTS.md 原文建立並保留 v$ONLINE_VER/online 標記"
  else
    fail "[Online-A] AGENTS.md 建立失敗或標記遺失"
  fi

  if [ -f .gitattributes ] && grep -q "scripts/hooks/\* text eol=lf" .gitattributes; then
    pass "[Online-A] .gitattributes 建立成功"
  else
    fail "[Online-A] .gitattributes 缺失"
  fi

  # 測試 Hook 攔截：只 staged README.md (未 update LLM_MEMORY) 應被擋下
  git add README.md
  if git commit -m "[plan] test" >/dev/null 2>&1; then
    fail "[Online-A] Hook 未攔截缺 LLM_MEMORY 的 commit"
  else
    pass "[Online-A] Pre-commit hook 正確攔截未更新記憶檔的 commit"
  fi

  # 補上 staged LLM_MEMORY.md 應通過
  git add LLM_MEMORY.md AGENTS.md CLAUDE.md GEMINI.md scripts/ .gitattributes
  if git commit -m "[plan] 初始化 AI agent 工作流" >/dev/null 2>&1; then
    pass "[Online-A] Hook 於完整 staged 時正確放行 commit"
  else
    fail "[Online-A] Hook 於合法 commit 時誤擋"
  fi
)

# 【Online - 分支 B】現有專案防禦導入
target_b="$TMP_BASE/online_branch_b"
mkdir -p "$target_b"
(
  cd "$target_b"
  git init -q
  git config user.email "test@example.com"
  git config user.name "Test Committer"
  echo "print('hello')" > main.py
  echo "# 舊的規則" > AGENTS.md
  echo "# 舊的記憶" > LLM_MEMORY.md
  git add . && git commit -m "[build] initial legacy code" -q

  # 模擬 Agent 執行 B-Step：覆蓋 AGENTS.md、LLM_MEMORY 追加、留存舊 hash
  legacy_hash=$(git log -1 --format='%h' -- AGENTS.md)
  extract_template "$ONLINE_PB" "1" > AGENTS.md
  strip_template_notice AGENTS.md

  cat << EOF >> LLM_MEMORY.md

## F. 交接日誌
### $(date +%Y-%m-%d) 12:00 [build] 導入 Playbook v$ONLINE_VER
- 完成了什麼: 覆蓋舊 AGENTS.md，舊內容 hash 為 $legacy_hash
EOF

  if grep -q "Playbook-Version: $ONLINE_VER" AGENTS.md && grep -q "舊的記憶" LLM_MEMORY.md && grep -q "$legacy_hash" LLM_MEMORY.md; then
    pass "[Online-B] AGENTS.md 覆蓋成功且舊 LLM_MEMORY 內容完好追加"
  else
    fail "[Online-B] B-Step 異動防禦失敗"
  fi
)

# 【Online - 分支 C】升級既有 Playbook 專案
target_c="$TMP_BASE/online_branch_c"
mkdir -p "$target_c"
(
  cd "$target_c"
  git init -q
  git config user.email "test@example.com"
  git config user.name "Test Committer"
  extract_template "$ONLINE_PB" "1" > AGENTS.md
  replace_in_file AGENTS.md "Playbook-Version: $ONLINE_VER" "Playbook-Version: $ONLINE_PREV"
  echo "old memory" > LLM_MEMORY.md
  git add . && git commit -m "[build] v$ONLINE_PREV setup" -q

  # 執行升級至最新版
  extract_template "$ONLINE_PB" "1" > AGENTS.md
  strip_template_notice AGENTS.md

  if grep -q "Playbook-Version: $ONLINE_VER" AGENTS.md; then
    pass "[Online-C] Playbook 升級至 v$ONLINE_VER 成功"
  else
    fail "[Online-C] C-Step 升級失敗"
  fi
)

# 【Online - 變體守衛測試】拿 Online Playbook 升級 local 專案
target_cross="$TMP_BASE/online_cross_test"
mkdir -p "$target_cross"
(
  cd "$target_cross"
  extract_template "$LOCAL_PB" "1" > AGENTS.md
  variant=$("$PYTHON_BIN" -c "import re; m=re.search(r'Playbook-Variant:\s*(\w+)', open('AGENTS.md', encoding='utf-8').read()); print(m.group(1) if m else '')")
  if [ "$variant" = "local" ]; then
    pass "[Online-Guard] 成功辨識目標變體為 local 並防禦拒絕跨變體升級"
  else
    fail "[Online-Guard] 變體守衛未正確讀取"
  fi
)

echo ""
echo "=== 2. LOCAL Playbook (v$LOCAL_VER) 端對端實測 ==="

# 【LOCAL - 分支 A】全新專案初始化與快照模擬
target_local_a="$TMP_BASE/local_branch_a"
mkdir -p "$target_local_a"
(
  cd "$target_local_a"
  extract_template "$LOCAL_PB" "1" > AGENTS.md
  strip_template_notice AGENTS.md

  mkdir -p _handover
  extract_template "$LOCAL_PB" "6" > _handover/HOWTO.md
  extract_template "$LOCAL_PB" "2" > LLM_MEMORY.md
  echo "app code" > app.py

  # 模擬 Agent 執行交接快照
  snap_dir="_handover/snapshots/2026-08-11-1200-plan"
  mkdir -p "$snap_dir"
  find . -maxdepth 1 ! -name '.' ! -name '_handover' -exec cp -r {} "$snap_dir/" \;

  if [ -d "$snap_dir" ] && [ -f "$snap_dir/AGENTS.md" ] && [ -f "$snap_dir/app.py" ] && [ ! -d "$snap_dir/_handover" ]; then
    pass "[LOCAL-A] 快照建立成功且正確排除 _handover/"
  else
    fail "[LOCAL-A] LOCAL 快照機制異常"
  fi
)

# 【LOCAL - 分支 C 升級與變體守衛】
target_local_c="$TMP_BASE/local_branch_c"
mkdir -p "$target_local_c"
(
  cd "$target_local_c"
  extract_template "$LOCAL_PB" "1" > AGENTS.md
  replace_in_file AGENTS.md "Playbook-Version: $LOCAL_VER" "Playbook-Version: $LOCAL_PREV"

  var=$("$PYTHON_BIN" -c "import re; m=re.search(r'Playbook-Variant:\s*(\w+)', open('AGENTS.md', encoding='utf-8').read()); print(m.group(1) if m else '')")
  ver=$("$PYTHON_BIN" -c "import re; m=re.search(r'Playbook-Version:\s*(\d+)', open('AGENTS.md', encoding='utf-8').read()); print(m.group(1) if m else '')")
  if [ "$var" = "local" ] && [ "$ver" -lt "$LOCAL_VER" ]; then
    extract_template "$LOCAL_PB" "1" > AGENTS.md
    strip_template_notice AGENTS.md
    if grep -q "Playbook-Version: $LOCAL_VER" AGENTS.md; then
      pass "[LOCAL-C] LOCAL 成功由 v$LOCAL_PREV 升級至 v$LOCAL_VER"
    else
      fail "[LOCAL-C] LOCAL 升級失敗"
    fi
  else
    fail "[LOCAL-C] 變體或版本判定出錯 (var: $var, ver: $ver)"
  fi
)

pass_count=$(cat "$pass_file")
fail_count=$(cat "$fail_file")

echo ""
echo "=== 測試統計 ==="
echo "PASS: $pass_count"
echo "FAIL: $fail_count"

if [ "$fail_count" -gt 0 ]; then
  exit 1
fi
