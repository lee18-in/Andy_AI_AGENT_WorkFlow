#!/usr/bin/env python3
"""假 claude/agy（回歸 test 用，不耗額度）。

argv[1]＝side（claude|gemini|codex|grok），其餘為原 CLI 參數。
劇本 $FAKE_SCENARIO：{"claude": [resp...], "gemini": [resp...], "codex": [...], "grok": [...]}，各側依序消耗；
codex 終稿寫 `-o` 檔、grok 終稿放 `result` 文字（text＝原樣文字，可模擬 code fence）；
resp 欄位：out（structured_output）、rc、raw（原樣 stdout）、usage_model（claude modelUsage key）、
plan_file（true＝模擬寫 ~/.claude/plans/）。呼叫紀錄追加至 $FAKE_STATE/calls.jsonl。
"""
import json
import os
import sys

side = sys.argv[1]
args = sys.argv[2:]
state = os.environ["FAKE_STATE"]

if side == "gemini" and args[:1] == ["models"]:
    sys.stderr.write("Fetching available models...\n")
    for mid, name in (("gemini-4-neon-high", "Gemini 4 Neon (High)"),
                      ("gemini-4-neon-low", "Gemini 4 Neon (Low)"),
                      ("gemini-pro-orchestrator", "Orchestrator"),
                      ("claude-opus-5-5-high", "Claude Opus (High)")):
        print("%s\t%s" % (mid, name))
    sys.exit(0)

cnt_file = os.path.join(state, side + ".count")
n = int(open(cnt_file).read()) if os.path.exists(cnt_file) else 0
open(cnt_file, "w").write(str(n + 1))

st = os.fstat(0)
if hasattr(st, "st_rdev"):
    stdin_devnull = st.st_rdev == os.stat(os.devnull).st_rdev
else:  # Windows 無 st_rdev：NUL 為字元裝置（管線／檔案皆非）
    import stat as _stat
    stdin_devnull = _stat.S_ISCHR(st.st_mode)
rec = {"side": side, "n": n, "args": args, "stdin_devnull": stdin_devnull}
with open(os.path.join(state, "calls.jsonl"), "a") as f:
    f.write(json.dumps(rec, ensure_ascii=False) + "\n")

scen = json.load(open(os.environ["FAKE_SCENARIO"])).get(side, [])
if n >= len(scen):
    sys.stderr.write("劇本用盡\n")
    sys.exit(9)
r = scen[n]
if r.get("plan_file"):
    d = os.environ["COUNCIL_CLAUDE_PLANS_DIR"]
    open(os.path.join(d, "fake-plan-%d.md" % n), "w").write("plan")
if r.get("stderr"):
    sys.stderr.write(r["stderr"])
if "raw" in r:
    sys.stdout.write(r["raw"])
    sys.exit(r.get("rc", 0))
if r.get("rc"):
    if not r.get("stderr"):
        sys.stderr.write("fake error\n")
    sys.exit(r["rc"])
if side == "codex":
    with open(args[args.index("-o") + 1], "w") as f:
        f.write(r.get("text", json.dumps(r.get("out"), ensure_ascii=False)))
    print("banner")
    sys.exit(0)
model = args[args.index("-m" if side == "grok" else "--model") + 1]
if side == "grok":
    print(json.dumps({"type": "result", "is_error": False,
                      "result": r.get("text", json.dumps(r.get("out"), ensure_ascii=False)),
                      "modelUsage": {r.get("usage_model", model): {}}}, ensure_ascii=False))
    sys.exit(0)
res = {"type": "result", "is_error": False}
if "out" in r:
    res["structured_output"] = r["out"]
if "denied_actions" in r:
    res["denied_actions"] = r["denied_actions"]
if side == "claude":
    res["modelUsage"] = {r.get("usage_model", "claude-%s-5-5" % model): {}}
print(json.dumps(res, ensure_ascii=False))
