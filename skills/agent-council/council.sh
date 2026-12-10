#!/bin/sh
# Model_Council 會審入口（POSIX sh；邏輯在 lib/council.py，python3 stdlib）
#
# 用法：
#   sh council.sh list                      # 列兩側可選模型（零額度）
#   sh council.sh defaults                  # 驗每機預設檔 ~/.config/agent-council/defaults
#   sh council.sh pick                      # D14：游標選單（↑↓ 空白 Tab ←→ Enter）產代號，存 ~/.config/agent-council/last_spec
#   sh council.sh check --model-c <id> --effort-c <lv> --model-a <agy id>
#   sh council.sh run   --model-c <id> --effort-c <lv> --model-a <agy id> --brief <brief.md> [--id <題目id>] [--add-dir <dir>]...
#   sh council.sh run   --spec "[會審 4抽2審 abl cbl obl gbl抽 abm cbm審 cbm合]" --brief <brief.md>
#                       # D13：n(≥2)方盲抽、m(≥1)方審(a/c)、1 方合併(任一側)；盲抽敗方略過照跑
#
# 退出碼：0 = 成功；1 = 無有效預設；2 = 參數／預檢錯誤（不呼模型）；3 = 執行失敗（盲抽全敗）。
# 模型與強度禁寫死、無預設（D9）；run 印 final.md 路徑，主 session 只讀該檔。

set -u

SELF_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)

if ! command -v python3 >/dev/null 2>&1; then
  echo "錯誤：需要 python3" >&2
  exit 2
fi

exec python3 "$SELF_DIR/lib/council.py" "$@"
