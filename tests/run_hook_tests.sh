#!/bin/sh
# 模板 6 兩支 Git Hook 的回歸測試套件。
#
# 為什麼有這支腳本：v3～v6 連續四輪審閱不通過，每一輪的驗證都是臨時手刻沙箱、測完即刪，
# 下一個 agent 接手時無從複驗，只能重新發明測試標準，於是每輪都「找到新缺陷」卻無法收斂。
# 本套件把歷來每一個真實缺陷固化成永久測項：修好一個就補一條，往後只會累加不會遺失。
#
# 用法：
#   sh tests/run_hook_tests.sh
#   PLAYBOOK=/path/to/other.md sh .../run_hook_tests.sh   # 指定別份 playbook
#
# 測的是「出貨內容」：腳本直接從 src/AI_AGENT_Playbook_Online.md 的模板 6 圍籬內抽出，
# 不另存副本，所以模板改了測試立刻跟著改，不會出現「測試通過但出貨的是舊版」。
#
# 退出碼：0 = 全過；1 = 有測項失敗；2 = 抽取或環境準備失敗。

set -u

SELF_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
PLAYBOOK=${PLAYBOOK:-"$SELF_DIR/../src/AI_AGENT_Playbook_Online.md"}

[ -f "$PLAYBOOK" ] || { echo "找不到 playbook：$PLAYBOOK" >&2; exit 2; }

WORK=$(mktemp -d 2>/dev/null) || { echo "mktemp 失敗" >&2; exit 2; }
trap 'rm -rf "$WORK"' EXIT INT TERM

PASS=0
FAIL=0
FAILED_NAMES=""

ok()  { PASS=$((PASS + 1)); printf '  \033[32mPASS\033[0m  %s\n' "$1"; }
bad() {
  FAIL=$((FAIL + 1))
  FAILED_NAMES="$FAILED_NAMES
  - $1"
  printf '  \033[31mFAIL\033[0m  %s\n' "$1"
  [ $# -gt 1 ] && printf '%s\n' "$2" | sed 's/^/          /'
  return 0
}
section() { printf '\n\033[1m%s\033[0m\n' "$1"; }

# ---------------------------------------------------------------------------
# 從 playbook 抽出兩支腳本
#
# 標記行必須整行精確等於 `scripts/hooks/<name>`：——不能只用 index() 比對，
# 因為模板 6 的標題行同時含有兩個檔名，會讓 commit-msg 抽到 pre-commit 的區塊。
# ---------------------------------------------------------------------------
extract_hook() {
  awk -v want="\`scripts/hooks/$1\`：" '
    $0 == want            { found = 1; next }
    found && /^```sh$/    { inblock = 1; next }
    inblock && /^```$/    { exit }
    inblock               { print }
  ' "$PLAYBOOK"
}

mkdir -p "$WORK/hooks"
extract_hook pre-commit > "$WORK/hooks/pre-commit"
extract_hook commit-msg > "$WORK/hooks/commit-msg"
chmod +x "$WORK/hooks/pre-commit" "$WORK/hooks/commit-msg"

[ -s "$WORK/hooks/pre-commit" ] || { echo "pre-commit 抽取失敗（圍籬標記可能被改動）" >&2; exit 2; }
[ -s "$WORK/hooks/commit-msg" ] || { echo "commit-msg 抽取失敗（圍籬標記可能被改動）" >&2; exit 2; }
head -n 1 "$WORK/hooks/pre-commit" | grep -q '^#!/bin/sh$' || { echo "pre-commit 首行不是 shebang" >&2; exit 2; }
head -n 1 "$WORK/hooks/commit-msg" | grep -q '^#!/bin/sh$' || { echo "commit-msg 首行不是 shebang" >&2; exit 2; }

# ---------------------------------------------------------------------------
# 測試工具
# ---------------------------------------------------------------------------
# 每次都用 mktemp 產生全新目錄。
# 不要改回自增計數器：newrepo 是在 `R=$(newrepo)` 的命令替換子 shell 裡執行的，
# 計數器的遞增傳不回父 shell，會讓每個測試共用同一個目錄、互相污染狀態
# （初版就是這樣，導致除了最後一項以外的測試結果全部無效）。
newrepo() {
  r=$(mktemp -d "$WORK/repoXXXXXX") || exit 2
  mkdir -p "$r/scripts/hooks"
  cp "$WORK/hooks/pre-commit" "$WORK/hooks/commit-msg" "$r/scripts/hooks/"
  chmod +x "$r/scripts/hooks/pre-commit" "$r/scripts/hooks/commit-msg"
  (
    cd "$r" || exit 1
    git init -q 2>/dev/null
    git config user.email t@example.com
    git config user.name tester
    git config commit.gpgsign false
    git config core.hooksPath scripts/hooks
    git config core.autocrlf false
  )
  printf '%s' "$r"
}

# seed <repo> — 建立初始 commit，讓後續測試有 HEAD 可用。
# 用 --no-verify 是刻意的：這是「佈景」不是「受測行為」，不繞過就得先滿足 hook。
seed() {
  (
    cd "$1" || exit 1
    echo seed > .seed
    git add -A >/dev/null 2>&1
    git commit -q --no-verify -m "[build] seed" >/dev/null 2>&1
  )
}

# expect_commit <repo> <期望退出碼> <描述> [必須出現的訊息片段]
expect_commit() {
  _r=$1; _exp=$2; _desc=$3; _needle=${4:-}
  _out=$(cd "$_r" && git commit -m "[build] test commit" 2>&1)
  _rc=$?
  if [ "$_rc" -ne "$_exp" ]; then
    bad "$_desc" "退出碼 ${_rc}，期望 $_exp
$_out"
    return 0
  fi
  if [ -n "$_needle" ] && ! printf '%s' "$_out" | grep -q "$_needle"; then
    bad "$_desc" "退出碼正確但訊息未含「${_needle}」
$_out"
    return 0
  fi
  ok "$_desc"
}

# expect_msg <repo> <commit訊息> <期望退出碼> <描述>
expect_msg() {
  _r=$1; _msg=$2; _exp=$3; _desc=$4
  _out=$(cd "$_r" && git commit --allow-empty -m "$_msg" 2>&1)
  _rc=$?
  if [ "$_rc" -eq "$_exp" ]; then
    ok "$_desc"
  else
    bad "$_desc" "退出碼 ${_rc}，期望 $_exp
$_out"
  fi
}

# ===========================================================================
section "1. 語法檢查（可攜性）"
# ===========================================================================
for shell in sh bash dash ksh; do
  if command -v "$shell" >/dev/null 2>&1; then
    for hook in pre-commit commit-msg; do
      if err=$("$shell" -n "$WORK/hooks/$hook" 2>&1); then
        ok "$shell -n $hook"
      else
        bad "$shell -n $hook" "$err"
      fi
    done
  else
    printf '  SKIP  %s 未安裝\n' "$shell"
  fi
done

# ===========================================================================
section "2. 根目錄工作流"
# ===========================================================================
R=$(newrepo)
seed "$R"
( cd "$R" && echo A > AGENTS.md && echo M > LLM_MEMORY.md && git add AGENTS.md LLM_MEMORY.md >/dev/null )
expect_commit "$R" 0 "建立工作流根目錄（AGENTS.md + LLM_MEMORY.md 同時入列）"

( cd "$R" && echo code > app.py && git add app.py >/dev/null )
expect_commit "$R" 1 "根層改 app.py 未帶記憶檔 → 擋下" "未包含下列 LLM_MEMORY.md"

( cd "$R" && echo more >> LLM_MEMORY.md && git add LLM_MEMORY.md >/dev/null )
expect_commit "$R" 0 "補上記憶檔 → 放行"

# ===========================================================================
section "3. 巢狀工作流（D26：上層不代管子目錄）"
# ===========================================================================
R=$(newrepo)
seed "$R"
(
  cd "$R" || exit
  echo A > AGENTS.md; echo M > LLM_MEMORY.md
  mkdir -p sub
  echo A > sub/AGENTS.md; echo M > sub/LLM_MEMORY.md
  git add -A >/dev/null
)
expect_commit "$R" 0 "建立雙層工作流"

( cd "$R" && echo x > sub/app.py && git add sub/app.py >/dev/null )
expect_commit "$R" 1 "改 sub/ 未帶任何記憶檔 → 擋下" "sub/LLM_MEMORY.md"

( cd "$R" && echo x >> LLM_MEMORY.md && git add LLM_MEMORY.md >/dev/null )
expect_commit "$R" 1 "改 sub/ 只帶根記憶檔 → 仍擋下（上層不代管子目錄）" "sub/LLM_MEMORY.md"

( cd "$R" && echo x >> sub/LLM_MEMORY.md && git add sub/LLM_MEMORY.md >/dev/null )
expect_commit "$R" 0 "改 sub/ 帶上 sub 記憶檔 → 放行"

( cd "$R" && echo y > root.py && git add root.py >/dev/null )
expect_commit "$R" 1 "改根層未帶根記憶檔 → 擋下（子目錄那份不頂用）" "^  - LLM_MEMORY.md"

# ===========================================================================
section "4. 非 ASCII 檔名（R1 致命 bug 回歸）"
# ===========================================================================
R=$(newrepo)
seed "$R"
(
  cd "$R" || exit
  mkdir -p 測試區
  echo A > 測試區/AGENTS.md; echo M > 測試區/LLM_MEMORY.md
  git add -A >/dev/null
)
expect_commit "$R" 0 "建立中文目錄工作流"

( cd "$R" && echo x > 測試區/筆記.md && git add 測試區/筆記.md >/dev/null )
expect_commit "$R" 1 "中文路徑正確要求中文目錄的記憶檔（quotePath 修法未回歸）" "測試區/LLM_MEMORY.md"

# ===========================================================================
section "5. V1 錨點收斂：工作流根目錄＝AGENTS.md 與 LLM_MEMORY.md 成對"
# ===========================================================================
R=$(newrepo)
seed "$R"
(
  cd "$R" || exit
  echo A > AGENTS.md; echo M > LLM_MEMORY.md
  mkdir -p examples/demo
  # 範例資料夾只有一份樣本記憶檔，沒有 AGENTS.md → 不該成為錨點
  echo "sample" > examples/demo/LLM_MEMORY.md
  git add -A >/dev/null
)
expect_commit "$R" 0 "建立含範例記憶檔的 repo"

( cd "$R" && echo x > examples/demo/app.py && echo x >> LLM_MEMORY.md && git add examples/demo/app.py LLM_MEMORY.md >/dev/null )
expect_commit "$R" 0 "範例目錄的樣本記憶檔不成錨點，改由根層管轄 → 帶根記憶檔即放行"

( cd "$R" && echo y > examples/demo/app2.py && echo y >> examples/demo/LLM_MEMORY.md && git add examples/demo/app2.py examples/demo/LLM_MEMORY.md >/dev/null )
expect_commit "$R" 1 "只帶樣本記憶檔不被接受（仍要求根層那份）" "^  - LLM_MEMORY.md"

# ===========================================================================
section "6. V1 保險：記憶檔被 .gitignore 忽略且未納入版控"
# ===========================================================================
R=$(newrepo)
seed "$R"
(
  cd "$R" || exit
  echo A > AGENTS.md; echo M > LLM_MEMORY.md
  mkdir -p boxed
  echo '*.md' > boxed/.gitignore
  echo A > boxed/AGENTS.md
  git add -A >/dev/null 2>&1
  git add -f boxed/AGENTS.md >/dev/null 2>&1
  git commit -q --no-verify -m "[build] setup" >/dev/null 2>&1
  # 記憶檔存在於工作樹但被忽略、從未納入版控 → 死鎖情境
  echo M > boxed/LLM_MEMORY.md
  echo x > boxed/app.py
  git add -f boxed/app.py >/dev/null 2>&1
)
expect_commit "$R" 1 "忽略且未版控的記憶檔 → 印可操作訊息" "被 .gitignore 忽略且未納入版控"

R=$(newrepo)
seed "$R"
(
  cd "$R" || exit
  echo '*.md' > .gitignore
  echo A > AGENTS.md; echo M > LLM_MEMORY.md
  # 已強制納入版控，雖符合忽略樣式，但不該被誤判為 blocked
  git add .gitignore >/dev/null 2>&1
  git add -f AGENTS.md LLM_MEMORY.md >/dev/null 2>&1
  git commit -q --no-verify -m "[build] setup" >/dev/null 2>&1
  echo x > app.py
  git add app.py >/dev/null 2>&1
)
expect_commit "$R" 1 "已納入版控但符合忽略樣式 → 走一般訊息，無誤報" "未包含下列 LLM_MEMORY.md"

# ===========================================================================
section "7. 已知限制：配對缺失時靜默放行（F1，刻意接受的代價）"
# ===========================================================================
R=$(newrepo)
seed "$R"
(
  cd "$R" || exit
  mkdir -p halfway
  # 匯入中斷：只建了 LLM_MEMORY.md，AGENTS.md 還沒建 → 全域無成對錨點
  echo M > halfway/LLM_MEMORY.md
  echo x > halfway/app.py
  git add -A >/dev/null
)
expect_commit "$R" 0 "配對缺失（只有 LLM_MEMORY.md）→ 靜默放行，不受約束"

# ===========================================================================
section "8. 已知限制：工作樹判定，拆除工作流時管轄上移（V7）"
# ===========================================================================
R=$(newrepo)
seed "$R"
(
  cd "$R" || exit
  echo A > AGENTS.md; echo M > LLM_MEMORY.md
  mkdir -p sub
  echo A > sub/AGENTS.md; echo M > sub/LLM_MEMORY.md
  git add -A >/dev/null
  git commit -q --no-verify -m "[build] setup" >/dev/null 2>&1
  # 刪掉子層 AGENTS.md → 該層不再是工作流根目錄
  git rm -q sub/AGENTS.md >/dev/null 2>&1
  echo x > sub/app.py
  git add sub/app.py >/dev/null
)
expect_commit "$R" 1 "拆除子工作流後，其下異動改由上一層管轄" "^  - LLM_MEMORY.md"

# ===========================================================================
section "9. 純改名（--diff-filter 含 R，不得漏抓）"
# ===========================================================================
R=$(newrepo)
seed "$R"
(
  cd "$R" || exit
  echo A > AGENTS.md; echo M > LLM_MEMORY.md
  mkdir -p sub
  echo A > sub/AGENTS.md; echo M > sub/LLM_MEMORY.md
  echo code > sub/app.py
  git add -A >/dev/null
  git commit -q --no-verify -m "[build] setup" >/dev/null 2>&1
  git mv sub/app.py sub/renamed.py >/dev/null 2>&1
)
expect_commit "$R" 1 "純改名仍受管轄（R 在 filter 內）" "sub/LLM_MEMORY.md"

# ===========================================================================
section "10. commit-msg 訊息格式"
# ===========================================================================
R=$(newrepo)
seed "$R"
for tag in plan build maintain takeover; do
  expect_msg "$R" "[$tag] 正常訊息" 0 "[$tag] 通過"
done
for prefix in "Merge branch 'x'" "Revert \"x\"" "fixup! x" "squash! x"; do
  expect_msg "$R" "$prefix" 0 "白名單放行：${prefix%% *}"
done
expect_msg "$R" "沒有標籤的訊息" 1 "無標籤 → 擋下"
expect_msg "$R" "[wrong] 不存在的標籤" 1 "[wrong] → 擋下"
expect_msg "$R" "prefix [build] 標籤不在開頭" 1 "標籤不在行首 → 擋下"

# ===========================================================================
section "11. 空 staged"
# ===========================================================================
R=$(newrepo)
seed "$R"
( cd "$R" && echo A > AGENTS.md && echo M > LLM_MEMORY.md && git add -A >/dev/null && git commit -q --no-verify -m "[build] s" >/dev/null 2>&1 )
if ( cd "$R" && sh scripts/hooks/pre-commit >/dev/null 2>&1 ); then
  ok "staged 為空時 pre-commit 放行（交由 git 自己擋空 commit）"
else
  bad "staged 為空時 pre-commit 放行"
fi

# ===========================================================================
section "12. 前提缺失偵測與接手自檢（D29 / D32 / v13 2A：未設 core.hooksPath、缺目錄／缺腳本防誤設）"
# ===========================================================================
R=$(newrepo)
seed "$R"
(
  cd "$R" || exit
  echo A > AGENTS.md; echo M > LLM_MEMORY.md
  git add AGENTS.md LLM_MEMORY.md >/dev/null
  git commit -q -m "[build] init workflow" >/dev/null 2>&1
  # 模擬 git clone 後未設定 core.hooksPath 的真實狀態
  git config --unset core.hooksPath
  echo x > app.py
  git add app.py >/dev/null
)
expect_commit "$R" 0 "未設 core.hooksPath 時，漏記憶檔之違規 commit 會靜默通過（證明前提缺失可被偵測）"
expect_msg "$R" "無標籤違規訊息" 0 "未設 core.hooksPath 時，無標籤之違規訊息也會靜默通過"

# 模擬 v13 §0 環境自檢：缺 scripts/hooks/ 目錄時保留空值，不誤設無效路徑
R_nodir=$(newrepo)
seed "$R_nodir"
(
  cd "$R_nodir" || exit
  git config --unset core.hooksPath
  rm -rf scripts/hooks
  hp=$(git config --get core.hooksPath || true)
  if [ -z "$hp" ] && [ -f scripts/hooks/pre-commit ] && [ -f scripts/hooks/commit-msg ]; then
    git config core.hooksPath scripts/hooks
  fi
)
if [ -z "$(cd "$R_nodir" && git config --get core.hooksPath || true)" ]; then
  ok "缺 scripts/hooks/ 時，§0 自檢保留 core.hooksPath 空值而不誤設無效路徑"
else
  bad "缺 scripts/hooks/ 時，§0 自檢誤設了 core.hooksPath"
fi

# 模擬 v13 §0 環境自檢：缺單支腳本（commit-msg）時保留空值，不誤設無效路徑
R_noscript=$(newrepo)
seed "$R_noscript"
(
  cd "$R_noscript" || exit
  git config --unset core.hooksPath
  rm -f scripts/hooks/commit-msg
  hp=$(git config --get core.hooksPath || true)
  if [ -z "$hp" ] && [ -f scripts/hooks/pre-commit ] && [ -f scripts/hooks/commit-msg ]; then
    git config core.hooksPath scripts/hooks
  fi
)
if [ -z "$(cd "$R_noscript" && git config --get core.hooksPath || true)" ]; then
  ok "scripts/hooks/ 缺 commit-msg 時，§0 自檢保留 core.hooksPath 空值而不誤設無效路徑"
else
  bad "scripts/hooks/ 缺 commit-msg 時，§0 自檢誤設了 core.hooksPath"
fi

# 模擬 §0 接手環境自檢：目錄與兩支腳本均在 → 設為 scripts/hooks → 攔截恢復生效
(
  cd "$R" || exit
  hp=$(git config --get core.hooksPath || true)
  if [ -z "$hp" ] && [ -f scripts/hooks/pre-commit ] && [ -f scripts/hooks/commit-msg ]; then
    git config core.hooksPath scripts/hooks
    chmod +x scripts/hooks/*
  fi
  echo y >> app.py
  git add app.py >/dev/null
)
expect_commit "$R" 1 "執行 §0 接手自檢修復 core.hooksPath 後，漏記憶檔立即恢復攔截" "未包含下列 LLM_MEMORY.md"
expect_msg "$R" "無標籤違規訊息" 1 "執行 §0 接手自檢修復 core.hooksPath 後，無標籤訊息立即恢復攔截"

# ===========================================================================
section "13. 純憲法同步豁免（v19／D45：僅改 AGENTS.md／轉接頭免改 LLM_MEMORY.md，混改仍硬擋）"
# ===========================================================================
R=$(newrepo)
seed "$R"
(
  cd "$R" || exit
  echo A > AGENTS.md; echo M > LLM_MEMORY.md
  mkdir -p sub docs
  echo A > sub/AGENTS.md; echo M > sub/LLM_MEMORY.md
  git add -A >/dev/null
  git commit -q --no-verify -m "[build] setup" >/dev/null 2>&1
)

( cd "$R" && echo A2 > AGENTS.md && git add AGENTS.md >/dev/null )
expect_commit "$R" 0 "根層僅改 AGENTS.md（純憲法同步）→ 免帶記憶檔放行"

( cd "$R" && echo A3 > AGENTS.md && echo "@./AGENTS.md" > CLAUDE.md && echo "@./AGENTS.md" > GEMINI.md && git add AGENTS.md CLAUDE.md GEMINI.md >/dev/null )
expect_commit "$R" 0 "根層僅改 AGENTS.md + CLAUDE.md + GEMINI.md → 免帶記憶檔放行"

( cd "$R" && echo S2 > sub/AGENTS.md && git add sub/AGENTS.md >/dev/null )
expect_commit "$R" 0 "巢狀 sub/ 僅改 sub/AGENTS.md → 免帶任何記憶檔放行"

( cd "$R" && echo A4 > AGENTS.md && echo code > app.py && git add AGENTS.md app.py >/dev/null )
expect_commit "$R" 1 "根層混改 AGENTS.md + app.py 未帶記憶檔 → 仍硬擋" "未包含下列 LLM_MEMORY.md"
( cd "$R" && git reset -q HEAD app.py AGENTS.md && git checkout -- AGENTS.md && rm -f app.py )

( cd "$R" && echo S3 > sub/AGENTS.md && echo root > root.py && git add sub/AGENTS.md root.py >/dev/null )
expect_commit "$R" 1 "巢狀 sub/AGENTS.md + 根層 root.py 未帶根記憶檔 → 僅要求根記憶檔" "^  - LLM_MEMORY.md"
( cd "$R" && echo M2 >> LLM_MEMORY.md && git add LLM_MEMORY.md >/dev/null )
expect_commit "$R" 0 "補根記憶檔（未改 sub/LLM_MEMORY.md）→ 放行"

( cd "$R" && echo fake > docs/AGENTS.md && git add docs/AGENTS.md >/dev/null )
expect_commit "$R" 1 "非工作流子目錄 docs/AGENTS.md（無成對記憶檔）→ 不豁免，要求根記憶檔" "^  - LLM_MEMORY.md"

# ===========================================================================
printf '\n\033[1m========================================\033[0m\n'
printf '通過 %s 項，失敗 %s 項\n' "$PASS" "$FAIL"
if [ "$FAIL" -gt 0 ]; then
  printf '\n失敗項目：%s\n' "$FAILED_NAMES"
  exit 1
fi
printf '\033[32m全部通過\033[0m\n'
exit 0
