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
# D52 五檢（2026-12-11 定案 2A＋3A＋R1～R4）：每檢至少 1 正向擋／警告＋1 負向放行
# ===========================================================================

# expect_c <repo> <commit訊息> <期望退出碼> <描述> [必須出現片段] [不得出現片段]
expect_c() {
  _r=$1; _msg=$2; _exp=$3; _desc=$4; _needle=${5:-}; _absent=${6:-}
  _out=$(cd "$_r" && git commit -q -m "$_msg" 2>&1)
  _rc=$?
  if [ "$_rc" -ne "$_exp" ]; then
    bad "$_desc" "退出碼 ${_rc}，期望 $_exp
$_out"
    return 0
  fi
  if [ -n "$_needle" ] && ! printf '%s' "$_out" | grep -q -- "$_needle"; then
    bad "$_desc" "退出碼正確但訊息未含「${_needle}」
$_out"
    return 0
  fi
  if [ -n "$_absent" ] && printf '%s' "$_out" | grep -q -- "$_absent"; then
    bad "$_desc" "訊息不應含「${_absent}」
$_out"
    return 0
  fi
  ok "$_desc"
}

# tpe <秒差> — 台北時間（UTC+8，與 hook 之 TZ=UTC-8 一致）「YYYY-MM-DD HH:MM」
tpe() {
  perl -e 'my @t = gmtime(time + 8 * 3600 + $ARGV[0]); printf "%04d-%02d-%02d %02d:%02d", $t[5] + 1900, $t[4] + 1, $t[3], $t[2], $t[1]' -- "$1"
}

# mem_with <檔> <標題時間> — 寫一份含〈交接日誌〉區的 LLM_MEMORY.md
mem_with() {
  printf '# LLM_MEMORY\n\n## A. 目前狀態\n\n- x\n\n## F. 交接日誌\n\n### %s [build] tester\n\n- 完成了什麼: x\n\n## G. 已封存結論\n' "$2" > "$1"
}

if ! command -v perl >/dev/null 2>&1; then
  printf '  SKIP  D52 測項：本機無 perl\n'
else

# ===========================================================================
section "14. D52 檢1 日誌時間（台北 TZ=UTC-8；未來 +2 min 擋、早 >3 h 警告）"
# ===========================================================================
R=$(newrepo)
seed "$R"
( cd "$R" && mem_with LLM_MEMORY.md "$(tpe 86400)" && git add LLM_MEMORY.md >/dev/null )
expect_c "$R" "[build] t" 1 "檢1 日誌標題晚於現在 1 天 → 擋" "檢1 日誌時間"

( cd "$R" && mem_with LLM_MEMORY.md "$(tpe 0)" && git add LLM_MEMORY.md >/dev/null )
expect_c "$R" "[build] t" 0 "檢1 日誌標題＝現在 → 放行且無警告" "" "（D52）"

R=$(newrepo)
seed "$R"
( cd "$R" && mem_with LLM_MEMORY.md "$(tpe 60)" && git add LLM_MEMORY.md >/dev/null )
expect_c "$R" "[build] t" 0 "檢1 晚 1 min（2 min 容差內）→ 放行" "" "（D52）"

R=$(newrepo)
seed "$R"
( cd "$R" && mem_with LLM_MEMORY.md "$(tpe -18000)" && git add LLM_MEMORY.md >/dev/null )
expect_c "$R" "[build] t" 0 "檢1 早於現在 5 h → 放行但警告" "檢1 日誌時間"

R=$(newrepo)
seed "$R"
( cd "$R" && mem_with LLM_MEMORY.md "$(tpe -7200)" && git add LLM_MEMORY.md >/dev/null )
expect_c "$R" "[build] t" 0 "檢1 早於現在 2 h（3 h 內）→ 放行無警告" "" "（D52）"

R=$(newrepo)
seed "$R"
( cd "$R" && printf '# A\n\n## B. 計畫\n\n### %s 未來里程碑\n' "$(tpe 86400)" > LLM_MEMORY.md && printf '### %s x\n' "$(tpe 86400)" > ARCHIVE.md && git add -A >/dev/null )
expect_c "$R" "[build] t" 0 "檢1 只檢〈交接日誌〉區：其他區／ARCHIVE.md 之未來日期標題不擋" "" "檢1"

R=$(newrepo)
seed "$R"
OLD=$(tpe -864000)
( cd "$R" && mkdir -p sub && mem_with sub/LLM_MEMORY.md "$OLD" && git add -A >/dev/null && git commit -q --no-verify -m "[build] setup" >/dev/null 2>&1 \
  && mem_with LLM_MEMORY.md "$OLD" && git rm -q sub/LLM_MEMORY.md && git add LLM_MEMORY.md >/dev/null )
expect_c "$R" "[build] t" 0 "檢1 R2：同 commit 刪除行已有之標題（搬移／merge）排除，舊時間不警告" "" "檢1"

# ===========================================================================
section "15. D52 檢2 鎖定決策保護（commit-msg；2A LOCKED 標記＋R1）"
# ===========================================================================
R=$(newrepo)
seed "$R"
(
  cd "$R" || exit
  printf '# M\n\n<!-- LOCKED:START -->\n- 決策 A：用 perl\n- [ ] 步驟一\n<!-- LOCKED:END -->\n\n自由區\n\n說明 `<!-- LOCKED:START -->` 行內不算標記\n' > plan.md
  git add plan.md >/dev/null
  git commit -q --no-verify -m "[plan] setup" >/dev/null 2>&1
)
( cd "$R" && sed 's/用 perl/用 python/' plan.md > p.tmp && mv p.tmp plan.md && git add plan.md >/dev/null )
expect_c "$R" "[build] 改決策" 1 "檢2 [build] 改鎖定區行 → 擋" "檢2 鎖定決策"
expect_c "$R" "[maintain] 改決策" 1 "檢2 [maintain] 改鎖定區行 → 擋" "檢2 鎖定決策"
expect_c "$R" "[plan] 改決策" 0 "檢2 [plan] 改鎖定區行 → 放行" "" "檢2"

( cd "$R" && sed 's/自由區/自由區改/' plan.md > p.tmp && mv p.tmp plan.md && git add plan.md >/dev/null )
expect_c "$R" "[build] 改非鎖定區" 0 "檢2 [build] 改鎖定區外 → 放行無警告" "" "檢2"

( cd "$R" && sed 's/^說明 /說明改 /' plan.md > p.tmp && mv p.tmp plan.md && git add plan.md >/dev/null )
expect_c "$R" "[build] 改行內標記說明" 0 "檢2 行內 code 之標記字樣不算鎖定區 → 放行" "" "檢2"

( cd "$R" && sed 's/^- \[ \] 步驟一/- [x] 步驟一/' plan.md > p.tmp && mv p.tmp plan.md && git add plan.md >/dev/null )
expect_c "$R" "[build] 勾選" 0 "檢2 R1：鎖定區純勾選 - [ ]→- [x] → 放行無警告" "" "檢2"

( cd "$R" && sed 's/^- \[x\] 步驟一/- [x] 步驟一\n- 新增一行/' plan.md > p.tmp && mv p.tmp plan.md && git add plan.md >/dev/null )
expect_c "$R" "[build] 鎖定區加行" 0 "檢2 鎖定區純新增行 → 放行但警告" "鎖定區新增行"

( cd "$R" && grep -v 'LOCKED:END' plan.md > p.tmp && mv p.tmp plan.md && git add plan.md >/dev/null )
expect_c "$R" "[build] 刪標記" 1 "檢2 刪 LOCKED:END 標記 → 擋" "檢2 鎖定決策"
expect_c "$R" "Merge branch 'x'" 0 "檢2 merge 白名單訊息先行放行（刻意邊界，已寫明）"

( cd "$R" && git rm -q plan.md >/dev/null )
expect_c "$R" "[build] 刪檔" 1 "檢2 刪除含鎖定區之整檔 → 擋" "檢2 鎖定決策"

( cd "$R" && git reset -q --hard HEAD && echo x > other.txt && git add other.txt >/dev/null )
expect_c "$R" "[build] 無關檔" 0 "檢2 未動 md → 放行無警告" "" "（D52）"

# ===========================================================================
section "16. D52 檢3 md 相對連結（死檔擋、錨點警告；R3 搬移／排除項）"
# ===========================================================================
R=$(newrepo)
seed "$R"
(
  cd "$R" || exit
  mkdir -p docs
  printf '# 指南\n\n## 安裝步驟\n\n## 中文 標題（附註）\n' > docs/guide.md
  printf 'x\n' > 'docs/my file.md'
  printf '# R\n' > README.md
  git add -A >/dev/null
  git commit -q --no-verify -m "[build] setup" >/dev/null 2>&1
)
( cd "$R" && printf '見 [x](docs/missing.md)\n' > a.md && git add a.md >/dev/null )
expect_c "$R" "[build] t" 1 "檢3 連結目標檔不存在 → 擋" "檢3 md 連結"
( cd "$R" && printf '見 [x](docs/guide.md) 與 [y](docs/my%%20file.md) 與 [z](<docs/my file.md>) 與 [d](docs/) 與 [w](https://example.com/none.md)\n' > a.md && git add a.md >/dev/null )
expect_c "$R" "[build] t" 0 "檢3 既有檔／%20／<>／目錄／外部 URL → 放行無警告" "" "（D52）"
( cd "$R" && printf '[x](docs/guide.md#安裝步驟) [y](docs/guide.md#中文-標題附註) [z](#本檔)\n\n## 本檔\n' > b.md && git add b.md >/dev/null )
expect_c "$R" "[build] t" 0 "檢3 中文錨點與本檔錨點對得上 → 放行無警告" "" "（D52）"
( cd "$R" && printf '[x](docs/guide.md#不存在的段落)\n' > c.md && git add c.md >/dev/null )
expect_c "$R" "[build] t" 0 "檢3 錨點對不上 → 放行但警告" "檢3 md 錨點"
( cd "$R" && printf '[x](readme.md)\n' > d.md && git add d.md >/dev/null )
expect_c "$R" "[build] t" 1 "檢3 大小寫不符（readme.md vs README.md，macOS 不分大小寫）→ 擋" "檢3 md 連結"
( cd "$R" && git rm -q --cached d.md && rm -f d.md && printf '例：\n\n~~~\n[x](nope.md)\n~~~\n\n行內 `[y](nope2.md)` 不算\n' > e.md && printf '[x](nope.md)\n' > ARCHIVE.md && git add e.md ARCHIVE.md >/dev/null )
expect_c "$R" "[build] t" 0 "檢3 code fence／inline code／ARCHIVE.md 之死連結不擋" "" "檢3"
( cd "$R" && printf '正文[^1]。\n\n[^1]: 這是一段中文註腳\n[^note]: See section 2 for details\n[build]: 開始實作階段\n[注意]: 不要刪除此行\n' > f.md && git add f.md >/dev/null )
expect_c "$R" "[build] t" 0 "檢3 GFM 註腳與行首「[標籤]: 說明」不當連結 → 放行無警告" "" "檢3"
( cd "$R" && printf '[ref]: docs/missing.md "標題"\n' > g.md && git add g.md >/dev/null )
expect_c "$R" "[build] t" 1 "檢3 參考連結定義目標不存在 → 仍擋" "檢3 md 連結"
( cd "$R" && git rm -q --cached g.md && rm -f g.md )
( cd "$R" && git mv docs/guide.md docs/manual.md >/dev/null 2>&1 )
expect_c "$R" "[build] 搬檔" 1 "檢3 R3：搬移 .md 時他檔仍連舊路徑 → 擋" "仍指向本次刪除"
( cd "$R" && for f in b.md a.md c.md; do sed 's#docs/guide.md#docs/manual.md#g' "$f" > p.tmp && mv p.tmp "$f"; done && git add a.md b.md c.md >/dev/null )
expect_c "$R" "[build] 搬檔＋改連結" 0 "檢3 R3：搬移並同步改連結 → 放行" "" "檢3 md 連結"

# ===========================================================================
section "17. D52 檢4 異常文字（韓文警告、日文假名不檢）"
# ===========================================================================
R=$(newrepo)
seed "$R"
( cd "$R" && printf '筆記 \355\225\234 字\n' > k.md && git add k.md >/dev/null )
expect_c "$R" "[build] t" 0 "檢4 新增行含韓文音節 → 放行但警告" "檢4 異常文字"
( cd "$R" && printf '符號 \343\204\261\n' > k2.txt && git add k2.txt >/dev/null )
expect_c "$R" "[build] t" 0 "檢4 R4：相容字母 U+3130–318F → 警告" "檢4 異常文字"
( cd "$R" && printf 'PSE \343\201\202\343\202\242 日文假名\n' > j.md && git add j.md >/dev/null )
expect_c "$R" "[build] t" 0 "檢4 日文假名不檢 → 放行無警告" "" "（D52）"

# ===========================================================================
section "18. D52 檢5 已刪字串殘留（啟發式，永不擋）"
# ===========================================================================
R=$(newrepo)
seed "$R"
(
  cd "$R" || exit
  printf 'call("legacy_sync_all")\nkeep("ok")\n' > app.py
  printf '執行 `legacy_sync_all` 完成同步\n' > doc.md
  git add -A >/dev/null
  git commit -q --no-verify -m "[build] setup" >/dev/null 2>&1
  printf 'keep("ok")\n' > app.py
  git add app.py >/dev/null
)
expect_c "$R" "[build] t" 0 "檢5 code 刪字串但 md 仍提及 → 放行但警告" "檢5 已刪字串殘留"
(
  cd "$R" || exit
  printf 'call("legacy_sync_all", 2)\nkeep("ok")\n' > app.py
  git add app.py >/dev/null
  git commit -q --no-verify -m "[build] re" >/dev/null 2>&1
  printf 'call("legacy_sync_all", 3)\nkeep("ok")\n' > app.py
  git add app.py >/dev/null
)
expect_c "$R" "[build] t" 0 "檢5 字串仍見於本次新增行（僅改同行）→ 無警告" "" "檢5"
(
  cd "$R" || exit
  printf 'short("abc")\n' > s.py && git add s.py >/dev/null && git commit -q --no-verify -m "[build] s" >/dev/null 2>&1
  printf '提到 abc\n' >> doc.md && : > s.py && git add s.py doc.md >/dev/null
)
expect_c "$R" "[build] t" 0 "檢5 <6 字之短字串不檢 → 無警告" "" "檢5"

# ===========================================================================
section "19. D52 缺 perl：略過並印 1 行警告，不擋 commit"
# ===========================================================================
R=$(newrepo)
seed "$R"
NOPERL="$WORK/noperl"
mkdir -p "$NOPERL"
for c in git sh sort date head grep cat dirname printf; do
  p=$(command -v "$c" 2>/dev/null) && case "$p" in /*) ln -sf "$p" "$NOPERL/$c" ;; esac
done
( cd "$R" && printf '[x](missing.md)\n' > a.md && git add a.md >/dev/null )
_out=$(cd "$R" && PATH="$NOPERL" sh scripts/hooks/pre-commit 2>&1); _rc=$?
if [ "$_rc" -eq 0 ] && printf '%s' "$_out" | grep -q "找不到 perl"; then ok "pre-commit 缺 perl → 放行並警告"; else bad "pre-commit 缺 perl → 放行並警告" "rc=$_rc
$_out"; fi
printf '[build] t\n' > "$WORK/msg.txt"
_out=$(cd "$R" && PATH="$NOPERL" sh scripts/hooks/commit-msg "$WORK/msg.txt" 2>&1); _rc=$?
if [ "$_rc" -eq 0 ] && printf '%s' "$_out" | grep -q "找不到 perl"; then ok "commit-msg 缺 perl → 放行並警告"; else bad "commit-msg 缺 perl → 放行並警告" "rc=$_rc
$_out"; fi

fi

# ===========================================================================
printf '\n\033[1m========================================\033[0m\n'
printf '通過 %s 項，失敗 %s 項\n' "$PASS" "$FAIL"
if [ "$FAIL" -gt 0 ]; then
  printf '\n失敗項目：%s\n' "$FAILED_NAMES"
  exit 1
fi
printf '\033[32m全部通過\033[0m\n'
exit 0
