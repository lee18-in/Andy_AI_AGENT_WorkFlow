#!/usr/bin/env python3
"""Model_Council 會審 script（python3 stdlib；入口 council.sh）。

子命令：
  list                 列兩側可選模型（零額度）
  defaults             讀每機預設檔並驗是否仍在清單（零額度）
  pick                 終端機游標選單產會審代號（零額度，D14）
  check  <必填參數>     只預檢參數與清單（零額度，不呼模型）
  run    <必填參數> --brief <file>  跑完整會審，印 final.md 路徑

流程與契約見 LLM_MEMORY.md B0.1～B0.3、B0.7、B0.12、B0.13（D8/D9/D11/D13/D14）。
"""
import argparse
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SCHEMA_DIR = os.path.join(ROOT, "schemas")
PROMPT_DIR = os.path.join(ROOT, "prompts")

CLAUDE_BIN = os.environ.get("COUNCIL_CLAUDE_BIN", "claude")
AGY_BIN = os.environ.get("COUNCIL_AGY_BIN", "agy")
CODEX_BIN = os.environ.get("COUNCIL_CODEX_BIN", "codex")  # D13：O 側可盲抽／合併
GROK_BIN = os.environ.get("COUNCIL_GROK_BIN", "grok")  # D13：G 側可盲抽／合併


def bin_argv(path):
    """`.py` 結尾之 CLI（test 假 CLI）以本 python 直跑：Windows 經 .cmd/cmd.exe 會拆壞多行 -p prompt。"""
    return [sys.executable, path] if path.endswith(".py") else [path]
CLAUDE_PLANS_DIR = os.environ.get(
    "COUNCIL_CLAUDE_PLANS_DIR", os.path.expanduser("~/.claude/plans"))
DEFAULTS_FILE = os.environ.get(
    "COUNCIL_DEFAULTS_FILE", os.path.expanduser("~/.config/agent-council/defaults"))

C_EFFORTS = ("low", "medium", "high", "xhigh", "max")
O_EFFORTS = ("low", "medium", "high", "xhigh")  # codex -c model_reasoning_effort
G_EFFORTS = ("low", "medium", "high")  # grok 實測只收 low/medium/high（母倉 config/models.json）
C_ALIASES = ("fable", "opus", "sonnet")  # V4：claude 無列模型指令；haiku 會被靜默換 sonnet；fable 需另購（V3，D10 S 級納入）
TIERS = ("S", "A", "B")
MODELS_FILE_ENV = "COUNCIL_MODELS_FILE"
MODELS_FILE_REL = os.path.join("config", "models.json")  # 母倉單一真相源（D10／母倉 D49）
INSTALL_MARKER = ".agent-workflow-source"  # 母倉 install_local_skills.sh --copy 寫入之來源標記
RUNS_FILE_ENV = "COUNCIL_RUNS_FILE"
DEFAULT_RUNS_FILE = os.path.expanduser("~/.config/agent-council/runs.jsonl")
A_EXCLUDE_PREFIX = ("claude-", "gemini-pro-orchestrator")  # D4、非單一模型
# agy -p --mode plan headless 遇未放行工具會直接中止整輪（無 structured_output）→ 放行 read_file＋全部 command（user 2026-12-02 裁 1A）
# 黑名單 deny 優先於 allow、被擋只回工具錯誤不中止；但只比對指令名（含 && 各段），bash -c／python3／find -delete 可繞過，
# 且放行 command 後 plan 模式不再擋寫（V13）→ 屬 user 接受之風險，靠 git 歷史回復
AGY_DENY_COMMANDS = (
    "rm", "rmdir", "unlink", "shred", "truncate", "mv", "cp", "tee", "sed", "dd", "mkfs", "newfs_apfs", "newfs_exfat",
    "diskutil", "sudo", "chmod", "chown", "kill", "killall", "pkill", "launchctl",
    "bash", "sh", "zsh",
    "git clean", "git reset", "git checkout", "git restore", "git switch", "git rm", "git mv",
    "git push", "git commit", "git rebase", "git merge", "git stash", "git branch -D", "git branch -d",
    "git pull", "git cherry-pick", "git revert", "git am", "git apply", "git config", "git worktree",
    "git tag -d", "git update-ref", "git filter-branch", "git gc", "git prune", "git reflog expire",
    "gh repo delete", "gh release delete",
)
AGY_PLAN_SETTINGS = json.dumps({"permissions": {
    "allow": ["read_file(*)", "command(*)"],
    "deny": ["command(%s)" % c for c in AGY_DENY_COMMANDS],
}}, separators=(",", ":"))
# grok -p --permission-mode plan 遇非白名單 shell 會直接 is_error 中止 → 比照 agy 放行 Bash(*)＋sandbox＋黑名單
GROK_DENY_ARGS = [
    x for c in AGY_DENY_COMMANDS
    for x in ("--deny", "Bash(%s *)" % c, "--deny", "Bash(%s)" % c)
]
# denied_actions 失敗後重試附加的糾正提示；{names}＝被拒 action
DENIED_RETRY_HINT = (
    "\n\n===== 重試糾正 =====\n"
    "上一次呼叫因嘗試呼叫被沙盒拒絕的工具（denied_actions={names}）而中止；"
    "本次嚴禁再呼叫該工具，改以 read_file、唯讀終端指令與 brief 現有內容完成作答，"
    "無法直接驗證者列入 unverified。\n"
)
BRIEF_LIMIT = 50 * 1024  # B0.1 附件門檻 50 KB
MAX_ROUNDS = 3  # 1 輪＝審組每方各 1 棒（D13）
SIDE_NAME = {"claude": "Claude(C)", "gemini": "Gemini(A)", "codex": "Codex(O)", "grok": "Grok(G)"}
LETTER_SIDE = {"C": "claude", "A": "gemini", "O": "codex", "G": "grok"}
SIDE_LETTER = {v: k for k, v in LETTER_SIDE.items()}
DRAFTER_ORDER = "ACOG"
# grok 走 Cursor 代管推論時 --json-schema 直接 rc=1（2026-12-10 實測）→ schema 改附 prompt，script 自驗
GROK_SCHEMA_HINT = (
    "\n\n===== 輸出格式 =====\n"
    "只輸出一個符合下列 JSON Schema 的 JSON 物件，不得有任何其他文字或 code fence：\n{schema}\n"
)

EXIT_ARG = 2
EXIT_RUN = 3


class CouncilError(Exception):
    pass


def log(msg):
    sys.stderr.write("[council] %s\n" % msg)
    sys.stderr.flush()


# ---------- 清單與預檢（零額度） ----------

def list_a_models():
    """`agy models` 即時解析；stdout 每列 `<id>\\t<顯示名>`（V1）。"""
    try:
        p = subprocess.run(bin_argv(AGY_BIN) + ["models"], stdin=subprocess.DEVNULL,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                           universal_newlines=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired) as e:
        raise CouncilError("無法執行 `%s models`：%s" % (AGY_BIN, e))
    if p.returncode != 0:
        raise CouncilError("`%s models` rc=%d：%s" % (AGY_BIN, p.returncode, p.stderr.strip()))
    out = []
    for line in p.stdout.splitlines():
        if "\t" not in line:
            continue
        mid, name = line.split("\t", 1)
        mid = mid.strip()
        if not mid or mid.startswith(A_EXCLUDE_PREFIX):
            continue
        out.append((mid, name.strip()))
    if not out:
        raise CouncilError("`%s models` 無可用 Gemini 模型" % AGY_BIN)
    return out


def c_model_ok(model):
    return model in C_ALIASES or model.startswith("claude-")


def preflight(model_c, effort_c, model_a, a_models=None):
    errs = []
    if not c_model_ok(model_c):
        errs.append("--model-c 須為 %s 或 claude-* 全名：%r" % ("/".join(C_ALIASES), model_c))
    if effort_c not in C_EFFORTS:
        # V5：claude 錯 effort 只警告且 rc=0 照跑 → 必須在此擋
        errs.append("--effort-c 須為 %s：%r" % ("|".join(C_EFFORTS), effort_c))
    if a_models is None:
        a_models = list_a_models()
    if model_a not in [m for m, _ in a_models]:
        errs.append("--model-a 不在 `agy models` 清單（已排除 claude-*/orchestrator）：%r" % model_a)
    if errs:
        raise CouncilError("；".join(errs))


def read_defaults_raw():
    """只解析預設檔 KEY=VALUE（不驗證）；檔缺回空 dict。"""
    d = {}
    if not os.path.isfile(DEFAULTS_FILE):
        return d
    with open(DEFAULTS_FILE, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            d[k.strip()] = v.strip().strip('"').strip("'")
    return d


def find_models_file(explicit=None):
    """查找序（B0.9）：--models-file > env > 預設檔 MODELS_FILE > 自 lib/ 實體路徑往上 ≤4 層；找不到回 None。"""
    for cand in (explicit, os.environ.get(MODELS_FILE_ENV), read_defaults_raw().get("MODELS_FILE")):
        if cand:
            return os.path.abspath(os.path.expanduser(cand))
    cur = os.path.dirname(os.path.realpath(__file__))
    for _ in range(4):
        cur = os.path.dirname(cur)
        p = os.path.join(cur, MODELS_FILE_REL)
        if os.path.isfile(p):
            return p
    return models_file_from_marker()


def models_file_from_marker():
    """複製安裝之 skill：讀安裝標記檔（內容＝來源 <repo>/skills/<name>）反推母倉對照檔；免各機手設 MODELS_FILE。"""
    marker = os.path.join(os.path.dirname(os.path.dirname(os.path.realpath(__file__))), INSTALL_MARKER)
    try:
        with open(marker, encoding="utf-8") as f:
            src = f.readline().strip()
    except (OSError, UnicodeDecodeError):
        return None
    m = re.match(r"^/([A-Za-z])(/.*)?$", src)
    if os.name == "nt" and m:  # Git Bash 路徑 /c/x → C:/x
        src = m.group(1).upper() + ":" + (m.group(2) or "/")
    p = os.path.join(os.path.dirname(os.path.dirname(src)), MODELS_FILE_REL) if src else ""
    return p if p and os.path.isfile(p) else None


def load_models(models_file):
    if not models_file or not os.path.isfile(models_file):
        raise CouncilError("找不到模型對照檔 config/models.json（可用 --models-file、%s 或預設檔 MODELS_FILE= 指定）"
                           % MODELS_FILE_ENV)
    try:
        with open(models_file, encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data.get("efforts"), dict):
            raise KeyError("efforts")
        return data
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        raise CouncilError("模型對照檔格式錯（%s）：%s" % (models_file, e))


def effort_name(data, code):
    """強度代號 L|M|H|X → low|medium|high|xhigh（以對照檔 efforts 為準）。"""
    names = data["efforts"]
    if code not in names:
        raise CouncilError("--effort 須為 %s：%r" % ("|".join(names), code))
    return names[code]


def resolve_tier(tier, models_file, effort=None):
    """回傳 (model_c, effort_c, model_a, 說明)。A 側 id＝家族名＋後綴強度；effort=None 時 effort_c/model_a 後綴留空。"""
    got, note = resolve_sides(tier, models_file, effort, "CA")
    return got["C"][1], got["C"][2], got["A"][1], note


def resolve_sides(tier, models_file, effort=None, letters="CA"):
    """回傳 ({側字母: (代號, 模型 id, 強度名或 None)}, 說明)；A 側 id 已接後綴強度（D10/D11）。"""
    if tier not in TIERS:
        raise CouncilError("--tier 須為 %s：%r" % ("|".join(TIERS), tier))
    data = load_models(models_file)
    try:
        row = data["tiers"][tier]
        picked = {}
        for side in letters:
            code = row[side]
            m = data["models"][code]
            if m.get("side") != side or not m.get("id"):
                raise KeyError(code)
            picked[side] = (code, m)
        sep = data["sides"]["A"]["effort"].get("sep", "-")
    except (KeyError, TypeError, AttributeError) as e:
        raise CouncilError("模型對照檔格式錯（%s）：%s" % (models_file, e))
    if effort is not None:
        effort_name(data, effort)  # 驗代號
    got, notes, parts = {}, [], []
    for side in letters:
        code, m = picked[side]
        mid, ename = m["id"], None
        if effort is not None:
            allowed = m.get("efforts", data["sides"].get(side, {}).get("efforts"))  # 模型白名單優先，否則整側
            e = effort_downgrade(data, effort, allowed)
            if e != effort:
                notes.append("%s 無 %s 自動降為 %s" % (code, effort, e))
            ename = effort_name(data, e)
            if side == "A":
                mid = mid + sep + ename
        got[side] = (code, mid, ename)
        shown = mid if side == "A" else mid + ("/" + ename if ename else "")
        parts.append("%s=%s(%s)" % (side, code, shown))
    note = "%s 級：%s" % (tier, " ".join(parts))
    if notes:
        note += "；" + "；".join(notes)
    return got, note


def effort_downgrade(data, effort, allowed):
    """模型不支援所選強度時往下降至最近可用者（user 2026-12-09：無 X 降 H）；無可用者報錯。"""
    if allowed is None or effort in allowed:
        return effort
    order = list(data["efforts"])  # 由低到高：L M H X
    for e in reversed(order[:order.index(effort)]):
        if e in allowed:
            return e
    raise CouncilError("強度 %s 以下皆不可用（可用：%s）" % (effort, "|".join(allowed)))


def bin_ok(path):
    return os.path.isfile(path) or shutil.which(path) is not None


def preflight_roles(roles, a_models=None):
    """D13：抽／審／合各方參數預檢（零額度）；roles＝[(側, spec)]；C/A 同 preflight，O/G 驗強度與 CLI 存在。"""
    errs = []
    for side, spec in roles:
        if side == "claude":
            if not c_model_ok(spec["model"]) or spec["effort"] not in C_EFFORTS:
                errs.append("C 側模型／強度不合法：%s/%s" % (spec["model"], spec["effort"]))
        elif side == "gemini":
            if a_models is None:
                a_models = list_a_models()
            if spec["model"] not in [m for m, _ in a_models]:
                errs.append("A 側不在 `agy models` 清單：%r" % spec["model"])
        else:
            allowed, binp = (O_EFFORTS, CODEX_BIN) if side == "codex" else (G_EFFORTS, GROK_BIN)
            if not spec["model"]:
                errs.append("%s 缺模型" % SIDE_NAME[side])
            if spec["effort"] not in allowed:
                errs.append("%s 強度須為 %s：%r" % (SIDE_NAME[side], "|".join(allowed), spec["effort"]))
            if not bin_ok(binp):
                errs.append("%s 找不到 CLI：%s" % (SIDE_NAME[side], binp))
    if errs:
        raise CouncilError("；".join(errs))


def read_defaults():
    """回傳 (dict, 失效原因或 None)；檔缺視同無預設。"""
    if not os.path.isfile(DEFAULTS_FILE):
        return {}, "預設檔不存在：%s" % DEFAULTS_FILE
    d = read_defaults_raw()
    missing = [k for k in ("C_MODEL", "C_EFFORT", "A_MODEL") if not d.get(k)]
    if missing:
        return {}, "預設檔缺鍵：%s" % ",".join(missing)
    try:
        preflight(d["C_MODEL"], d["C_EFFORT"], d["A_MODEL"])
    except CouncilError as e:
        return {}, "預設值失效：%s" % e
    return d, None


# ---------- JSON 驗證（僅支援本 dir schema 用到的子集） ----------

def validate(obj, schema, path="$"):
    t = schema.get("type")
    if t == "object":
        if not isinstance(obj, dict):
            return "%s 應為 object" % path
        for k in schema.get("required", []):
            if k not in obj:
                return "%s 缺 %s" % (path, k)
        props = schema.get("properties", {})
        if schema.get("additionalProperties") is False:
            extra = [k for k in obj if k not in props]
            if extra:
                return "%s 多餘欄位 %s" % (path, extra)
        for k, sub in props.items():
            if k in obj:
                e = validate(obj[k], sub, path + "." + k)
                if e:
                    return e
    elif t == "array":
        if not isinstance(obj, list):
            return "%s 應為 array" % path
        for i, it in enumerate(obj):
            e = validate(it, schema.get("items", {}), "%s[%d]" % (path, i))
            if e:
                return e
    elif t == "string":
        if not isinstance(obj, str):
            return "%s 應為 string" % path
        if "enum" in schema and obj not in schema["enum"]:
            return "%s 值 %r 不在 %s" % (path, obj, schema["enum"])
    return None


def load_schema(name):
    with open(os.path.join(SCHEMA_DIR, name + ".json"), encoding="utf-8") as f:
        return json.load(f)


def render(name, **kw):
    with open(os.path.join(PROMPT_DIR, name + ".md"), encoding="utf-8") as f:
        s = f.read()
    # 單次掃描只換範本內佔位；不用 str.format(brief 常含大括號)、不連環 replace(值內佔位字串會被後續替換污染)
    return re.sub(r"\{(\w+)\}", lambda m: kw.get(m.group(1), m.group(0)), s)


def dump(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2)


def parse_json_text(text):
    """grok 回自由文字（多輪工具呼叫前常串有旁白）：去 code fence 或擷取尾端最後一個 JSON 物件；失敗回 None。"""
    if not isinstance(text, str):
        return None
    s = text.strip()
    if not s:
        return None
    try:
        return json.loads(s)
    except ValueError:
        pass
    fences = re.findall(r"```(?:json)?\s*\n(.*?)\n```", s, re.S)
    for block in reversed(fences):
        try:
            return json.loads(block.strip())
        except ValueError:
            continue
    dec = json.JSONDecoder()
    best = None
    best_end = -1
    pos = 0
    while True:
        i = s.find("{", pos)
        if i < 0:
            break
        try:
            obj, end = dec.raw_decode(s, i)
            if isinstance(obj, dict) and end >= best_end:
                best, best_end = obj, end
            pos = end
        except ValueError:
            pos = i + 1
    return best


def check_merge(got):
    """B0.2/D11 merge 契約：sources[].from 須為實際交稿方或 both。"""
    allowed = set(got) | {"both"}

    def _check(out):
        for s in out["sources"]:
            if s["from"] not in allowed:
                return "sources.from %r 非本次交稿方（允許 %s）" % (s["from"], sorted(allowed))
        return None

    return _check


def check_review(out):
    """B0.2 review 契約：change 須對應 blocking；無 blocking 禁改稿。"""
    blocking = {i["id"] for i in out["issues"] if i["severity"] == "blocking"}
    for c in out["changes"]:
        if c["issue_id"] not in blocking:
            return "change 對應非 blocking issue_id %r" % c["issue_id"]
    return None


# ---------- 單次呼叫 ----------

class Council(object):
    def __init__(self, a):
        self.a = a
        self.work = a.workdir_topic
        self.calls = 0
        self.lock = threading.Lock()
        self.schemas = {n: load_schema(n) for n in ("draft", "merge", "review")}

    def _cmd(self, side, prompt, schema, spec, base):
        js = json.dumps(schema, ensure_ascii=False)
        extra = []
        for d in self.a.add_dir:
            extra.extend(["--add-dir", d])
        if side == "claude":
            # 每棒新程序；禁 --continue/--resume（B0.1）
            return bin_argv(CLAUDE_BIN) + ["-p", prompt, "--model", spec["model"],
                    "--effort", spec["effort"], "--permission-mode", "plan",
                    "--output-format", "json", "--json-schema", js] + extra
        if side == "codex":
            # read-only 沙箱可讀全機、禁寫；--add-dir 在 codex 為「可寫」目錄故不傳；終稿寫 -o 檔
            with open(base + ".schema.json", "w", encoding="utf-8") as f:
                f.write(js)
            return bin_argv(CODEX_BIN) + ["exec", "-m", spec["model"],
                    "-c", "model_reasoning_effort=%s" % spec["effort"], "-s", "read-only",
                    "--skip-git-repo-check", "--ephemeral", "--color", "never",
                    "--output-schema", base + ".schema.json", "-o", base + ".last.json", "--", prompt]
        if side == "grok":
            return bin_argv(GROK_BIN) + ["-p", prompt + GROK_SCHEMA_HINT.replace("{schema}", js),
                    "-m", spec["model"], "--effort", spec["effort"], "--permission-mode", "plan",
                    "--disallowed-tools", "CreatePlan", "--sandbox", "enabled", "--allow", "Bash(*)"] + GROK_DENY_ARGS + [
                    "--output-format", "json", "--no-memory", "--no-subagents"] + extra
        # A 側強度嵌 id 後綴，禁傳 --effort（V2）；--settings 放行 read_file＋command、黑名單擋破壞性指令，防 headless 拒權中止
        return bin_argv(AGY_BIN) + ["-p", prompt, "--model", spec["model"], "--mode", "plan",
                "--settings", AGY_PLAN_SETTINGS,
                "--output-format", "json", "--json-schema", js,
                "--print-timeout", "%ds" % self.a.timeout] + extra

    def _plans(self):
        try:
            return set(os.listdir(CLAUDE_PLANS_DIR))
        except OSError:
            return set()

    def _once(self, side, tag, prompt, schema_name, extra_check, spec):
        """回 (out, err, denied)；denied＝被拒 action 名 list（無則空），供 call() 重試附糾正提示。"""
        schema = self.schemas[schema_name]
        before = self._plans() if side == "claude" else None
        with self.lock:
            self.calls += 1
        base = os.path.join(self.work, "turns", tag)
        with open(base + ".prompt.md", "w", encoding="utf-8") as f:
            f.write(prompt)
        try:
            p = subprocess.run(self._cmd(side, prompt, schema, spec, base), stdin=subprocess.DEVNULL,
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                               universal_newlines=True, timeout=self.a.timeout + 30)
        except subprocess.TimeoutExpired:
            return None, "逾時 %ds" % (self.a.timeout + 30), []
        except OSError as e:
            return None, "無法執行：%s" % e, []
        finally:
            if before is not None:
                self._stash_plans(before, tag)
        with open(base + ".out.json", "w", encoding="utf-8") as f:
            f.write(p.stdout)
        err_text = (p.stderr or "").strip()
        if err_text:
            with open(base + ".err.txt", "w", encoding="utf-8") as f:
                f.write(p.stderr)
        if p.returncode != 0:
            return None, "rc=%d：%s" % (p.returncode, (err_text or p.stdout.strip())[:300]), []
        if side == "codex":
            # stdout 雖亦印終稿，以 -o 檔為準（不受橫幅／警告干擾）
            try:
                with open(base + ".last.json", encoding="utf-8") as f:
                    out = parse_json_text(f.read())
            except OSError:
                return None, "無 -o 輸出檔", []
            return self._checked(out, schema, extra_check)
        try:
            res = json.loads(p.stdout)
        except ValueError:
            return None, "stdout 非 JSON", []
        if not isinstance(res, dict):
            return None, "stdout 非 JSON object", []
        if res.get("is_error"):
            return None, "is_error：%s" % str(res.get("result"))[:300], []
        if side in ("claude", "grok"):
            mu = res.get("modelUsage")
            if not isinstance(mu, dict):
                return None, "modelUsage 非 object", []
            used = list(mu.keys())
            if not any(spec["model"] in k for k in used):
                # V3：別名可能被靜默替換
                return None, "modelUsage %s 不含所選 %s" % (used, spec["model"]), []
        if side == "grok":
            raw_res = res.get("result")
            if not isinstance(raw_res, str):
                return None, "grok result 非字串", []
            return self._checked(parse_json_text(raw_res), schema, extra_check)
        denied = res.get("denied_actions")
        if denied:
            names = [
                (d.get("action") or d.get("display_name") or str(d)) if isinstance(d, dict) else str(d)
                for d in (denied if isinstance(denied, list) else [denied])
            ]
            tail = "：" + err_text[:250] if err_text else ""
            return None, "權限被拒（denied_actions=%s）%s" % (",".join(names), tail), names
        out = res.get("structured_output")  # V8：只讀 structured_output
        if out is None:
            tail = "：" + err_text[:250] if err_text else ""
            return None, "無 structured_output%s" % tail, []
        return self._checked(out, schema, extra_check)

    @staticmethod
    def _checked(out, schema, extra_check):
        if out is None:
            return None, "輸出非 JSON", []
        err = validate(out, schema) or (extra_check(out) if extra_check else None)
        if err:
            return None, "schema 不符：%s" % err, []
        return out, None, []

    def _stash_plans(self, before, tag):
        """V7：claude plan 模式會寫 ~/.claude/plans/；本次新增者移入 workdir（不刪，可追回）。"""
        new = self._plans() - before
        if not new:
            return
        dst = os.path.join(self.work, "side_effects", "claude_plans")
        os.makedirs(dst, exist_ok=True)
        for n in sorted(new):
            try:
                shutil.move(os.path.join(CLAUDE_PLANS_DIR, n), os.path.join(dst, tag + "__" + n))
                log("plan 檔副作用已移入 workdir：%s" % n)
            except OSError as e:
                log("plan 檔移動失敗 %s：%s" % (n, e))

    def call(self, side, tag, prompt, schema_name, spec, extra_check=None):
        """失敗重試 1 次（B0.3）；仍敗回 None。spec＝該角色模型（D13 抽／審／合各自）。"""
        denied = []
        for attempt in (1, 2):
            t = tag if attempt == 1 else tag + "-retry"
            p = prompt
            if denied:
                # 原樣重送必再踩同一拒權（V13）；重試附糾正提示
                p = prompt + DENIED_RETRY_HINT.format(names=",".join(denied))
            log("呼叫 %s %s（第 %d 次）" % (SIDE_NAME[side], tag, attempt))
            out, err, denied = self._once(side, t, p, schema_name, extra_check, spec)
            if out is not None:
                return out
            log("%s %s 失敗：%s" % (SIDE_NAME[side], tag, err))
        return None

    # ---------- 流程（B0.1） ----------

    def run(self, brief):
        res = {"status": "unresolved", "degraded": None, "rounds": 0, "final_draft": None,
               "sources": [], "issues_log": [], "unresolved_blocking": [], "suggestions": [],
               "skipped_drafters": []}

        a = self.a
        # 1. 盲抽（平行；D13 n≥2 方）
        drafts = {}

        def worker(side):
            drafts[side] = self.call(side, "01-draft-" + side,
                                     render("draft", side=SIDE_NAME[side], brief=brief), "draft",
                                     a.drafters[side])
        ths = [threading.Thread(target=worker, args=(s,)) for s in a.drafters]
        for t in ths:
            t.start()
        for t in ths:
            t.join()
        got = [s for s in a.drafters if drafts.get(s) is not None]
        if not got:
            raise CouncilError("全部盲抽皆失敗，無稿可組 final")
        # D13 4A：任一方盲抽敗皆略過照跑（final 註明）；剩 1 稿免合併
        res["skipped_drafters"] = [s for s in a.drafters if drafts.get(s) is None]
        msite, mspec = a.merger
        others = [s for s in got if s != msite]

        if not a.reviewers:
            res["degraded"] = got[0]
            res["final_draft"] = drafts[got[0]]
            return res
        # 2. 合併（D13 合組 1 方，可為任一側）
        if len(got) == 1:
            res["single_draft"] = True
            current = drafts[got[0]]
        else:
            m = self.call(msite, "02-merge", render(
                "merge", brief=brief, n=str(len(got)), names="、".join(s + " 稿" for s in got),
                labels="｜".join("`%s`" % s for s in got), self_side=msite,
                drafts="\n\n".join("===== %s 稿 =====\n%s" % (s.upper(), dump(drafts[s])) for s in got)),
                "merge", mspec, check_merge(got))
            if m is None:
                res["degraded"] = msite
                res["final_draft"] = drafts[(others or got)[0]]
                return res
            res["sources"] = m.pop("sources")
            current = m

        # 3～4. 接力：審組輪流（非合併方先）；審組每方連續各 1 棒無異議收斂
        nr = len(a.reviewers)
        prev_issues = []
        quiet = 0
        for turn in range(1, MAX_ROUNDS * nr + 1):
            side, spec = a.reviewers[(turn - 1) % nr]
            # D5/D11：首棒新 context，須附全部非合併方原稿＋sources 才查得出 v1 漏點；單稿免合併不附
            first = turn == 1 and len(got) > 1 and bool(others)
            note = ("- 首棒專責：對照下方「%s」與 sources，查 v1 是否漏掉各稿要點，漏者列 blocking。\n"
                    % "、".join(s.upper() + " 原稿" for s in others) if first else "")
            ref = ("".join("\n===== %s 原稿（首棒查漏用）=====\n%s\n" % (s.upper(), dump(drafts[s]))
                           for s in others) +
                   "\n===== v1 sources =====\n" + dump(res["sources"]) + "\n" if first else "")
            prompt = render("review", turn=str(turn), side=SIDE_NAME[side], brief=brief,
                            current=dump(current),
                            prev_issues=dump(prev_issues) if prev_issues else "（無）",
                            first_turn_note=note, first_turn_ref=ref)
            r = self.call(side, "%02d-review-%s" % (turn + 2, side), prompt, "review", spec, check_review)
            res["rounds"] = (turn + nr - 1) // nr
            if r is None:
                res["degraded"] = side
                res["final_draft"] = current
                res["unresolved_blocking"] = prev_issues_blocking(prev_issues)
                return res
            issues = []
            for i in r["issues"]:
                e = dict(i, id="T%d.%s" % (turn, i["id"]), turn=turn, side=side)
                issues.append(e)
                res["issues_log"].append(e)
                if i["severity"] == "suggest":
                    res["suggestions"].append(e)
            blocking = [i for i in issues if i["severity"] == "blocking"]
            if not blocking and not r["changes"]:
                quiet += 1  # suggest 只列不套用；draft 一律沿用當前稿
            else:
                quiet = 0
                current = r["draft"]
            prev_issues = issues
            if quiet >= nr:
                res["status"] = "converged"
                break
        else:
            res["unresolved_blocking"] = prev_issues_blocking(prev_issues)
            if not res["unresolved_blocking"]:
                # 末棒無異議但未滿審組一圈：取最近一次有 blocking 之棒
                last = max(i["turn"] for i in res["issues_log"] if i["severity"] == "blocking")
                res["unresolved_blocking"] = [i for i in res["issues_log"]
                                              if i["turn"] == last and i["severity"] == "blocking"]
        res["final_draft"] = current
        return res


def prev_issues_blocking(issues):
    return [i for i in issues if i["severity"] == "blocking"]


# ---------- final 組裝（不呼模型，B0.2） ----------

def fmt_role(side, spec, md=False):
    """`C=opus/medium`（md＝加反引號）；A 側強度嵌 id 後綴不另列。"""
    q = "`" if md else ""
    eff = "/%s%s%s" % (q, spec["effort"], q) if spec.get("effort") else ""
    return "%s=%s%s%s%s" % (SIDE_LETTER[side], q, spec["model"], q, eff)


def roles_note(a, md=False):
    if not a.reviewers:
        return "單審 %s" % " ".join(fmt_role(s, v, md) for s, v in a.drafters.items())
    return "抽 %s｜審 %s｜合 %s" % (" ".join(fmt_role(s, v, md) for s, v in a.drafters.items()),
                                  " ".join(fmt_role(s, v, md) for s, v in a.reviewers),
                                  fmt_role(a.merger[0], a.merger[1], md))


def render_final_md(res, a):
    L = ["# 會審結果：%s" % a.topic_id, ""]
    if getattr(a, "spec", None):
        L.append("- 代號：`%s`" % a.spec)
    L += ["- 單審：%s" % " ".join(fmt_role(s, v, True) for s, v in a.drafters.items())] if not a.reviewers else [
          "- 盲抽：%s" % " ".join(fmt_role(s, v, True) for s, v in a.drafters.items()),
          "- 審：%s" % " ".join(fmt_role(s, v, True) for s, v in a.reviewers),
          "- 合：%s" % fmt_role(a.merger[0], a.merger[1], True)]
    L += ["- 狀態：%s；輪數 %d；呼叫 %d 次" % (res["status"], res["rounds"], res["calls"])]
    if res.get("skipped_drafters"):
        L.append("- 略過盲抽（失敗）：%s" % "、".join(SIDE_NAME[s] for s in res["skipped_drafters"]))
    warn = []
    if res["degraded"]:
        warn.append("> **單側結論，非雙方共識**（%s 側失敗）" % SIDE_NAME[res["degraded"]])
    if res.get("single_draft"):
        warn.append("> **盲抽僅剩 1 稿，已略過合併**")
    if len({s for s, _ in a.reviewers}) < 2:
        warn.append("> **審閱僅單一廠商，非跨模型互審**")
    L[1:1] = [x for w in warn for x in ("", w)]
    d = res["final_draft"] or {}
    L += ["", "## 結論", "", d.get("conclusion", "")]
    for key, title in (("rationale", "理由"), ("risks", "風險"), ("unverified", "未驗證")):
        L += ["", "## " + title, ""] + ["- " + x for x in d.get(key, [])] + ([] if d.get(key) else ["（無）"])
    if res["sources"]:
        L += ["", "## 出處(v1 合併)", ""] + ["- [%s] %s" % (s["from"], s["point"]) for s in res["sources"]]
    L += ["", "## 未解 blocking（交 user 裁決）", ""]
    L += ["- %s %s｜%s｜%s" % (i["id"], SIDE_NAME[i["side"]], i["target"], i["reason"])
          for i in res["unresolved_blocking"]] or ["（無）"]
    L += ["", "## 建議（suggest，未套用）", ""]
    L += ["- %s %s｜%s｜%s" % (i["id"], SIDE_NAME[i["side"]], i["target"], i["reason"])
          for i in res["suggestions"]] or ["（無）"]
    L += ["", "## issue 紀錄", ""]
    L += ["- %s %s [%s]｜%s｜%s" % (i["id"], SIDE_NAME[i["side"]], i["severity"], i["target"], i["reason"])
          for i in res["issues_log"]] or ["（無）"]
    return "\n".join(L) + "\n"


# ---------- CLI ----------

def add_model_args(p):
    p.add_argument("--tier", default=None, help="會審等級 %s：自 config/models.json 取兩側模型（D10）" % "|".join(TIERS))
    p.add_argument("--models-file", default=None, help="模型對照檔路徑（預設自動查找，B0.9）")
    p.add_argument("--model-c", default=None, help="Claude 側模型（%s 或 claude-* 全名；優先於 --tier）"
                   % "/".join(C_ALIASES))
    p.add_argument("--effort", default=None, help="兩側統一強度代號 L|M|H|X（配 --tier；X＝xhigh）")
    p.add_argument("--effort-c", default=None, help="Claude 側強度 %s（優先於 --effort）" % "|".join(C_EFFORTS))
    p.add_argument("--model-a", default=None, help="Gemini 側 agy 模型 id（含強度後綴；優先於 --tier）")
    p.add_argument("--spec", default=None,
                   help="會審代號（D13），如 \"%s\"；代號＝方 a/c/o/g＋選填等級 s/a/b＋選填強度 l/m/h/x" % SPEC_EXAMPLE)


def apply_tier(a):
    """--tier/--effort 補齊未明示之兩側模型與 C 強度；仍缺則報錯（不呼模型）。回傳等級說明或 None。"""
    note = None
    if a.effort and not a.tier:
        raise CouncilError("--effort 須配 --tier（無等級時用 --effort-c 與含後綴 --model-a）")
    if a.tier:
        if not a.effort and not (a.effort_c and a.model_a):
            raise CouncilError("--tier 須配 --effort L|M|H|X")
        mc, ec, ma, note = resolve_tier(a.tier, find_models_file(a.models_file), a.effort)
        a.model_c = a.model_c or mc
        a.effort_c = a.effort_c or ec
        a.model_a = a.model_a or ma
    missing = [n for n, v in (("--model-c", a.model_c), ("--effort-c", a.effort_c), ("--model-a", a.model_a))
               if not v]
    if missing:
        raise CouncilError("缺 %s（或改用 --tier %s --effort L|M|H|X）" % ("、".join(missing), "|".join(TIERS)))
    return note


SPEC_KINDS = ("抽", "審", "合")
# D13：未打等級補 A；未打強度依組別逐方預設（審組只收 a、c）
SPEC_EFFORT_DEFAULT = {"抽": dict.fromkeys("ACOG", "M"), "審": {"A": "H", "C": "M"},
                       "合": {"A": "H", "C": "M", "O": "M", "G": "H"}}
SPEC_EXAMPLE = "4抽2審 abl cbl obl gbl抽 abm cbm審 cbm合"


def parse_spec(text):
    """D13：解析 `[會審 n抽m審 <抽組>抽 <審組>審 <合>合]` → {組: [(方, 等級, 強度)…]}；不合法 raise（不呼模型）。
    `n抽m審` 選填（user 2026-12-10 16:5x）：省略則依代號數，有寫則須相符；亦可用句點分組 `<抽> . <審> . <合>`。
    代號＝方 a/c/o/g＋選填等級 s/a/b＋選填強度 l/m/h/x，代號間以空白分隔（如 `ca` 會被讀成 c 方 a 級）。"""
    def bad(why):
        return CouncilError("會審代號%s（例：%s）：%r" % (why, SPEC_EXAMPLE, text))
    body = re.sub(r"[\[\]]|會審", " ", text or "").lower()
    body = re.sub(r"^\s*mc(?=[\s\d]|$)", " ", body)  # 觸發詞別名 MC（Multi-model／Model Council，user 2026-12-10）
    solo = re.fullmatch(r"\s*([acog])([sab]?)([lmhx]?)\s*", body)
    if solo:
        # D15 單審（user 2026-12-11）：單一代號＝叫該方 1 次，走降級輸出，不算會審
        side, tier, eff = solo.groups()
        return {"抽": [(side.upper(), (tier or "a").upper(), (eff or "m").upper())], "審": [], "合": []}
    head = re.match(r"\s*(\d+)\s*抽\s*(\d+)\s*審", body)
    rest = body[head.end() if head else 0:]
    groups, pending = {}, []
    if "." in rest:
        # 句點分組（user 2026-12-10 17:0x）：固定 抽 . 審 . 合，禁與組名混用
        if re.search(r"[抽審合]", rest):
            raise bad("句點分組不得再寫 抽／審／合")
        segs = rest.split(".")
        if len(segs) != len(SPEC_KINDS):
            raise bad("句點分組須恰 3 段（抽 . 審 . 合）")
        for kind, seg in zip(SPEC_KINDS, segs):
            codes = seg.split()
            bads = [c for c in codes if not re.fullmatch(r"[acog][sab]?[lmhx]?", c)]
            if bads or not codes:
                raise bad("%s段含無法辨識的 %r 或無代號" % (kind, bads))
            groups[kind] = codes
        rest = ""
    for tok in rest.split():
        mt = re.fullmatch(r"([acog][sab]?[lmhx]?)?(抽|審|合)?", tok)
        if not mt:
            raise bad("含無法辨識的 %r" % tok)
        code, kind = mt.groups()
        if code:
            pending.append(code)
        if kind:
            if kind in groups or not pending:
                raise bad("%s組重複或無代號" % kind)
            groups[kind], pending = pending, []
    if pending or set(groups) != set(SPEC_KINDS):
        raise bad("須抽、審、合各一組且組名接在代號後")
    out = {}
    for kind in SPEC_KINDS:
        rows = []
        for code in groups[kind]:
            side, tier, eff = re.fullmatch(r"([acog])([sab]?)([lmhx]?)", code).groups()
            side = side.upper()
            if side in [r[0] for r in rows]:
                raise bad("%s組同方重複：%s" % (kind, side.lower()))
            if side not in SPEC_EFFORT_DEFAULT[kind]:
                raise bad("審組只能選 a、c")
            rows.append((side, (tier or "a").upper(), (eff or SPEC_EFFORT_DEFAULT[kind][side]).upper()))
        out[kind] = rows
    n, m = (int(head.group(1)), int(head.group(2))) if head else (len(out["抽"]), len(out["審"]))
    if n < 2 or len(out["抽"]) != n:
        raise bad("抽須 ≥2 方且與 n 相符")
    if len(out["審"]) != m:
        raise bad("審須與 m 相符")
    if len(out["合"]) != 1:
        raise bad("合須恰 1 方")
    return out


def apply_roles(a):
    """D13：定盲抽／審／合三組模型（a.drafters dict、a.reviewers [(側, spec)]、a.merger (側, spec)）。
    --spec 逐方自對照檔取；否則沿用 C/A 低階參數（盲抽 AC、審 A→C、C 合併）。"""
    if a.spec is None:
        c = {"model": a.model_c, "effort": a.effort_c}
        g = {"model": a.model_a, "effort": None}
        a.drafters = {"gemini": g, "claude": c}
        a.reviewers = [("gemini", g), ("claude", c)]
        a.merger = ("claude", c)
        return
    mf = find_models_file(a.models_file)

    def pick(letter, tier, eff):
        _, mid, ename = resolve_sides(tier, mf, eff, letter)[0][letter]
        return LETTER_SIDE[letter], {"model": mid, "effort": None if letter == "A" else ename}
    g = parse_spec(a.spec)
    a.drafters = dict(pick(*r) for r in g["抽"])
    a.merger = pick(*(g["合"] or g["抽"])[0])
    # 首棒查漏宜由非合併方擔任 → 非合併方排前（穩定排序）
    a.reviewers = sorted((pick(*r) for r in g["審"]), key=lambda r: r[0] == a.merger[0])


# ---------- pick：終端機游標選單（D14；零額度，只產代號） ----------

LAST_SPEC_ENV = "COUNCIL_LAST_SPEC_FILE"
DEFAULT_LAST_SPEC = os.path.expanduser("~/.config/agent-council/last_spec")
PICK_STEPS = (("抽", "ACOG", "盲抽（至少 2 家）"), ("審", "AC", "審閱（至少 1 家，只限 Gemini／Claude）"),
              ("合", "ACOG", "合併（選 1 家）"))
PICK_DEFAULT_ON = {"抽": "AC", "審": "AC", "合": "C"}
PICK_TIERS = "SAB"
PICK_EFFORTS = "LMHX"


class Picker(object):
    """選單狀態機（與 curses 分離以便 test）：key() 吃 up/down/left/right/tab/space/enter/back/quit。
    ↑↓ 選列、空白勾選（合＝單選）、Tab 切等級／強度欄、←→ 調該欄值、Enter 下一步、back 上一步。"""

    def __init__(self, models_file):
        self.mf = models_file
        load_models(models_file)  # 先驗對照檔
        self.step, self.row, self.col, self.msg, self.done = 0, 0, 0, "", None
        self.state = {}
        for kind, sides, _ in PICK_STEPS:
            self.state[kind] = {s: {"on": s in PICK_DEFAULT_ON[kind], "tier": "A",
                                    "eff": SPEC_EFFORT_DEFAULT[kind][s]} for s in sides}

    def model(self, side, tier, eff):
        try:
            got, note = resolve_sides(tier, self.mf, eff, side)
            return got[side][1] + ("" if side == "A" else "/" + got[side][2]) + ("（降級）" if "降為" in note else "")
        except CouncilError:
            return "（對照檔無此等級）"

    def picked(self, kind):
        return [s for s, v in self.state[kind].items() if v["on"]]

    def spec(self):
        parts = []
        for kind, _, _ in PICK_STEPS:
            parts.append(" ".join("%s%s%s" % (s.lower(), v["tier"].lower(), v["eff"].lower())
                                  for s, v in self.state[kind].items() if v["on"]) + kind)
        return "[會審 %d抽%d審 %s]" % (len(self.picked("抽")), len(self.picked("審")), " ".join(parts))

    def key(self, k):
        self.msg = ""
        if k == "quit":
            self.done = False
            return
        if self.step == len(PICK_STEPS):  # 確認頁
            if k == "enter":
                parse_spec(self.spec())  # 防呆：選單產物必合法
                self.done = True
            elif k == "back":
                self.step -= 1
            return
        kind, sides, _ = PICK_STEPS[self.step]
        cur = self.state[kind][sides[self.row]]
        if k == "up":
            self.row = (self.row - 1) % len(sides)
        elif k == "down":
            self.row = (self.row + 1) % len(sides)
        elif k == "tab":
            self.col = 1 - self.col
        elif k in ("left", "right"):
            d = 1 if k == "right" else -1
            if self.col == 0:
                cur["tier"] = PICK_TIERS[(PICK_TIERS.index(cur["tier"]) + d) % len(PICK_TIERS)]
            else:
                cur["eff"] = PICK_EFFORTS[(PICK_EFFORTS.index(cur["eff"]) + d) % len(PICK_EFFORTS)]
            cur["on"] = True
            if kind == "合":
                self._only(kind, sides[self.row])
        elif k == "space":
            if kind == "合":
                self._only(kind, sides[self.row])
            else:
                cur["on"] = not cur["on"]
        elif k == "enter":
            n, need = len(self.picked(kind)), {"抽": 2, "審": 1, "合": 1}[kind]
            if n < need:
                self.msg = "至少選 %d 家" % need
            else:
                self.step, self.row, self.col = self.step + 1, 0, 0
        elif k == "back" and self.step > 0:
            self.step, self.row, self.col = self.step - 1, 0, 0

    def _only(self, kind, side):
        for s, v in self.state[kind].items():
            v["on"] = s == side

    def lines(self):
        if self.step == len(PICK_STEPS):
            L = ["━━ 會審 確認 ━━━━━━━━━━━━━━━━━━━━", "", "代號：" + self.spec(), ""]
            for kind, _, _ in PICK_STEPS:
                L.append("%s：%s" % (kind, "、".join(
                    self.model(s, v["tier"], v["eff"]) for s, v in self.state[kind].items() if v["on"])))
            return L + ["", "Enter 存檔並結束（代號複製到剪貼簿）  b 上一步  q 取消"]
        kind, sides, title = PICK_STEPS[self.step]
        L = ["━━ 會審 %d/%d：%s ━━━━━━━━━━" % (self.step + 1, len(PICK_STEPS), title), "",
             "      家             等級    強度    模型"]
        for i, s in enumerate(sides):
            v = self.state[kind][s]
            box = ("(•)" if v["on"] else "( )") if kind == "合" else ("[x]" if v["on"] else "[ ]")
            t = ("◀%s▶" if i == self.row and self.col == 0 else " %s ") % v["tier"].lower()
            e = ("◀%s▶" if i == self.row and self.col == 1 else " %s ") % v["eff"].lower()
            L.append("%s %s %-12s  %s     %s     %s" % ("▸" if i == self.row else " ", box,
                                                    SIDE_NAME[LETTER_SIDE[s]], t, e,
                                                    self.model(s, v["tier"], v["eff"])))
        L += ["", "↑↓ 移動  空白 勾選  Tab 切等級/強度  ←→ 調整  Enter 下一步  b 上一步  q 取消",
              "等級 s 最高 a 中 b 省；強度 l 低 m 中 h 高 x 最高（不支援自動降）"]
        if self.msg:
            L += ["", "⚠ " + self.msg]
        return L


def save_last_spec(spec):
    """存最近一次選單代號（供 LLM 讀）；best-effort 複製到剪貼簿（macOS pbcopy／Windows clip）。回傳存檔路徑。"""
    path = os.path.abspath(os.path.expanduser(os.environ.get(LAST_SPEC_ENV) or DEFAULT_LAST_SPEC))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(spec + "\n")
    for tool in ("pbcopy", "clip"):
        if shutil.which(tool):
            try:
                subprocess.run([tool], input=spec, universal_newlines=True, timeout=5)
            except (OSError, subprocess.SubprocessError):
                pass
            break
    return path


def run_picker(picker):
    """curses 畫面；回傳 True＝確認、False＝取消。"""
    try:
        import curses
    except ImportError:
        raise CouncilError("本機 python 無 curses（如 Windows 原生 python）：改用對話框選單或直接打代號")
    import locale
    locale.setlocale(locale.LC_ALL, "")  # 中文寬字元
    os.environ.setdefault("ESCDELAY", "25")
    keymap = {curses.KEY_UP: "up", curses.KEY_DOWN: "down", curses.KEY_LEFT: "left", curses.KEY_RIGHT: "right",
              9: "tab", ord(" "): "space", 10: "enter", 13: "enter", curses.KEY_ENTER: "enter",
              ord("b"): "back", curses.KEY_BACKSPACE: "back", 127: "back", 27: "back",
              ord("q"): "quit", ord("k"): "up", ord("j"): "down", ord("h"): "left", ord("l"): "right"}

    def loop(scr):
        curses.curs_set(0)
        while picker.done is None:
            scr.erase()
            h, w = scr.getmaxyx()
            for y, line in enumerate(picker.lines()[:h - 1]):
                try:
                    scr.addstr(y, 0, line[:w - 1])
                except curses.error:
                    pass
            scr.refresh()
            c = scr.getch()
            if c == 27:  # 終端機未轉譯之方向鍵 ESC [ A／ESC O A；單按 ESC＝上一步
                scr.nodelay(True)
                seq = [scr.getch(), scr.getch()]
                scr.nodelay(False)
                if seq[0] in (ord("["), ord("O")):
                    c = {ord("A"): curses.KEY_UP, ord("B"): curses.KEY_DOWN,
                         ord("C"): curses.KEY_RIGHT, ord("D"): curses.KEY_LEFT}.get(seq[1], -1)
            k = keymap.get(c)
            if k:
                picker.key(k)
    curses.wrapper(loop)
    return picker.done


def main(argv=None):
    ap = argparse.ArgumentParser(prog="council.sh", description="Model_Council 會審")
    sub = ap.add_subparsers(dest="cmd")
    sub.add_parser("list", help="列兩側可選模型（零額度）")
    sub.add_parser("defaults", help="讀每機預設檔並驗證（零額度）")
    pp = sub.add_parser("pick", help="終端機游標選單產會審代號（零額度；須互動終端機）")
    pp.add_argument("--models-file", default=None, help="模型對照檔路徑（預設自動查找，B0.9）")
    pc = sub.add_parser("check", help="只預檢（零額度）")
    add_model_args(pc)
    pr = sub.add_parser("run", help="跑完整會審")
    add_model_args(pr)
    pr.add_argument("--brief", required=True, help="brief.md 路徑")
    pr.add_argument("--id", dest="topic_id", default=None, help="題目 id（預設時間戳）")
    pr.add_argument("--workdir", default="/tmp/council", help="中間產物根 dir（repo 外）")
    pr.add_argument("--timeout", type=int, default=600, help="單次呼叫逾時秒數")
    pr.add_argument("--add-dir", action="append", default=[], metavar="DIR",
                    help="額外工作區目錄（可重複；透傳兩側 CLI，避免跨 repo 唯讀被擋）")
    try:
        a = ap.parse_args(argv)
    except SystemExit as e:
        return EXIT_ARG if e.code else 0
    if not a.cmd:
        ap.print_help(sys.stderr)
        return EXIT_ARG
    try:
        if a.cmd == "list":
            print("# C（claude）：無列模型指令（V4），可選別名或自填 claude-* 全名")
            for m in C_ALIASES:
                print("C\t%s" % m)
            print("# C 強度：%s" % "|".join(C_EFFORTS))
            print("# A（agy，已排除 claude-*/orchestrator；強度嵌 id 後綴）")
            for mid, name in list_a_models():
                print("A\t%s\t%s" % (mid, name))
            mf = find_models_file()
            if mf:
                print("# 等級（%s）" % mf)
                for t in TIERS:
                    try:
                        try:
                            print("T\t%s" % resolve_sides(t, mf, None, DRAFTER_ORDER)[1])
                        except CouncilError:  # 對照檔無 O/G 列時只列 C/A
                            print("T\t%s" % resolve_tier(t, mf)[3])
                    except CouncilError as e:
                        print("T\t%s 級：%s" % (t, e))
            return 0
        if a.cmd == "pick":
            if not (sys.stdin.isatty() and sys.stdout.isatty()):
                raise CouncilError("pick 須在互動終端機執行（另開終端機分頁跑 `sh council.sh pick`）")
            picker = Picker(find_models_file(a.models_file))
            if not run_picker(picker):
                log("已取消")
                return 1
            spec = picker.spec()
            path = save_last_spec(spec)
            print(spec)
            log("已存 %s 並複製到剪貼簿；回對話打「%s <題目>」即可" % (path, spec))
            return 0
        if a.cmd == "defaults":
            d, why = read_defaults()
            if why:
                print("無有效預設：%s" % why)
                return 1
            print("C_MODEL=%s\nC_EFFORT=%s\nA_MODEL=%s" % (d["C_MODEL"], d["C_EFFORT"], d["A_MODEL"]))
            return 0
        a_models = None
        if a.spec is not None:
            if a.tier or a.effort or a.model_c or a.effort_c or a.model_a:
                raise CouncilError("--spec 不得與 --tier/--effort/--model-*/--effort-c 併用")
            apply_roles(a)
        else:
            a.tier_note = apply_tier(a)
            if a.tier_note:
                log(a.tier_note)
            a_models = list_a_models()
            preflight(a.model_c, a.effort_c, a.model_a, a_models)
            apply_roles(a)
        log("會審組合：%s" % roles_note(a))
        preflight_roles(list(a.drafters.items()) + a.reviewers + [a.merger], a_models)
        if a.cmd == "check":
            if a.spec:
                print("預檢通過：%s" % roles_note(a))
            else:
                print("預檢通過：C=%s/%s A=%s" % (a.model_c, a.effort_c, a.model_a))
            return 0
        # run
        if not os.path.isfile(a.brief):
            raise CouncilError("brief 不存在：%s" % a.brief)
        if os.path.getsize(a.brief) > BRIEF_LIMIT:
            raise CouncilError("brief > 50 KB：改附 `git diff --stat`＋相關 hunk 摘要＋file path 清單（B0.1）")
        with open(a.brief, encoding="utf-8") as f:
            brief = f.read()
        if a.timeout <= 0:
            raise CouncilError("--timeout 須 > 0")
        add_dirs = []
        for d in a.add_dir:
            p = os.path.abspath(os.path.expanduser(d))
            if not os.path.isdir(p):
                raise CouncilError("--add-dir 目錄不存在：%s" % d)
            add_dirs.append(p)
        a.add_dir = add_dirs
        a.topic_id = a.topic_id or datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
        if "/" in a.topic_id or a.topic_id in (".", ".."):
            raise CouncilError("--id 不得含 / ：%r" % a.topic_id)
        a.workdir_topic = os.path.join(a.workdir, a.topic_id)
        if os.path.exists(a.workdir_topic):
            raise CouncilError("workdir 已存在，換 --id 或先清：%s" % a.workdir_topic)
        os.makedirs(os.path.join(a.workdir_topic, "turns"))
        shutil.copy(a.brief, os.path.join(a.workdir_topic, "brief.md"))
    except CouncilError as e:
        log("錯誤：%s" % e)
        return EXIT_ARG

    c = Council(a)
    t0 = time.monotonic()
    rec = {
        "v": 3,
        "ts": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
        "id": a.topic_id,
        "tier": a.tier or None,
        "effort": a.effort or None,
        "spec": a.spec,
        "drafters": "".join(SIDE_LETTER[s] for s in a.drafters),
        "reviewers": "".join(SIDE_LETTER[s] for s, _ in a.reviewers),
        "merger": SIDE_LETTER[a.merger[0]],
        "models": roles_note(a),
        "skipped": [],
        "rounds": 0,
        "calls": 0,
        "status": "failed",
        "degraded": None,
        "duration_s": 0.0,
        "exit_code": 1,
        "error": None,
    }
    try:
        res = c.run(brief)
        res["calls"] = c.calls
        res["models"] = {"drafters": a.drafters,
                         "reviewers": [dict(v, side=s) for s, v in a.reviewers],
                         "merger": dict(a.merger[1], side=a.merger[0])}
        if a.tier:
            res["models"]["tier"] = a.tier
            res["models"]["effort"] = a.effort
        if a.spec:
            res["models"]["spec"] = a.spec
        fj = os.path.join(a.workdir_topic, "final.json")
        fm = os.path.join(a.workdir_topic, "final.md")
        with open(fj, "w", encoding="utf-8") as f:
            f.write(dump(res) + "\n")
        with open(fm, "w", encoding="utf-8") as f:
            f.write(render_final_md(res, a))
        rec.update({
            "skipped": res["skipped_drafters"],
            "rounds": res["rounds"],
            "calls": res["calls"],
            "status": res["status"],
            "degraded": res["degraded"],
            "exit_code": 0,
            "error": None,
        })
        log("完成：status=%s degraded=%s rounds=%d calls=%d" % (
            res["status"], res["degraded"], res["rounds"], res["calls"]))
        print(fm)
        return 0
    except CouncilError as e:
        rec.update({
            "calls": c.calls,
            "status": "failed",
            "degraded": "all",
            "exit_code": EXIT_RUN,
            "error": str(e)[:200],
        })
        log("錯誤：%s" % e)
        return EXIT_RUN
    except Exception as e:
        rec.update({
            "calls": c.calls,
            "status": "failed",
            "degraded": None,
            "exit_code": 1,
            "error": ("%s: %s" % (type(e).__name__, e))[:200],
        })
        raise
    finally:
        rec["duration_s"] = round(time.monotonic() - t0, 1)
        append_run_log(rec)


def append_run_log(rec):
    """Best-effort 附加 1 行緊湊 JSONL 執行紀錄（不寫 brief／結論內文）；寫入失敗僅記警告不中斷主流程。"""
    try:
        if RUNS_FILE_ENV in os.environ:
            raw_path = os.environ.get(RUNS_FILE_ENV, "").strip()
            if not raw_path:
                return
        else:
            raw_path = DEFAULT_RUNS_FILE
        path = os.path.abspath(os.path.expanduser(raw_path))
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        line = json.dumps(rec, ensure_ascii=False, separators=(",", ":")) + "\n"
        with open(path, "a", encoding="utf-8") as f:
            f.write(line)
    except Exception as exc:
        log("警告：無法寫入會審紀錄（%s）" % exc)


if __name__ == "__main__":
    sys.exit(main())
