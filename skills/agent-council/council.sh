#!/bin/sh
# Model_Council 會審入口（POSIX sh；邏輯在 lib/council.py，python3 stdlib）
#
# 用法：
#   sh council.sh list                      # 列兩側可選模型（零額度）
#   sh council.sh defaults                  # 驗每機預設檔 ~/.config/agent-council/defaults
#   sh council.sh check --model-c <id> --effort-c <lv> --model-a <agy id>
#   sh council.sh run   --model-c <id> --effort-c <lv> --model-a <agy id> --brief <brief.md> [--id <題目id>] [--add-dir <dir>]...
#   sh council.sh run   --tier A --effort L --drafters ACOG --draft-tier B --draft-effort L --brief <brief.md>
#                       # D11：A/C/O(codex)/G(grok) 四方盲抽(B/L)，C 合併＋A/C 互審(A/L)；O/G 敗則略過
#
# 退出碼：0 = 成功；1 = 無有效預設；2 = 參數／預檢錯誤（不呼模型）；3 = 執行失敗（A、C 盲抽皆敗）。
# 模型與強度禁寫死、無預設（D9）；run 印 final.md 路徑，主 session 只讀該檔。

set -u

SELF_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)

if ! command -v python3 >/dev/null 2>&1; then
  echo "錯誤：需要 python3" >&2
  exit 2
fi

exec python3 "$SELF_DIR/lib/council.py" "$@"
