#!/usr/bin/env python3
"""council.sh 回歸 test：假 CLI（tests/fake_bin）＋temp dir，不耗額度。

執行：python3 -m unittest discover -s tests -v（於 Model_Council/）
"""
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAKE = os.path.join(ROOT, "tests", "fake_bin")
EXT = ".py" if os.name == "nt" else ""  # Windows 無 WSL：改用 .py 假 CLI（council.bin_argv 以 python 直跑）
OK_ARGS = ["--model-c", "opus", "--effort-c", "medium", "--model-a", "gemini-4-neon-high"]


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def draft(tag):
    return {"conclusion": "結論-" + tag, "rationale": ["r-" + tag], "risks": [], "unverified": []}


def merged(tag="v1"):
    d = draft(tag)
    d["sources"] = [{"point": "p1", "from": "both"}]
    return d


def quiet(cur, suggest=False):
    issues = [{"id": "1", "severity": "suggest", "target": "risks", "reason": "可補"}] if suggest else []
    return {"out": {"issues": issues, "changes": [], "draft": cur}}


def block(new_tag):
    return {"out": {"issues": [{"id": "1", "severity": "blocking", "target": "conclusion", "reason": "錯"}],
                    "changes": [{"issue_id": "1", "change": "改結論"}], "draft": draft(new_tag)}}


class CouncilTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="council-test-")
        self.state = os.path.join(self.tmp, "state")
        self.plans = os.path.join(self.tmp, "plans")
        self.work = os.path.join(self.tmp, "work")
        for d in (self.state, self.plans):
            os.makedirs(d)
        self.brief = os.path.join(self.tmp, "brief.md")
        with open(self.brief, "w", encoding="utf-8") as f:
            f.write("題目：測試 {大括號} 不得被吃掉\n")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def sh(self, args, scen=None, extra_env=None):
        env = dict(os.environ,
                   COUNCIL_CLAUDE_BIN=os.path.join(FAKE, "claude" + EXT),
                   COUNCIL_AGY_BIN=os.path.join(FAKE, "agy" + EXT),
                   COUNCIL_CODEX_BIN=os.path.join(FAKE, "codex" + EXT),
                   COUNCIL_GROK_BIN=os.path.join(FAKE, "grok" + EXT),
                   COUNCIL_CLAUDE_PLANS_DIR=self.plans,
                   COUNCIL_DEFAULTS_FILE=os.path.join(self.tmp, "defaults"),
                   COUNCIL_RUNS_FILE=os.path.join(self.tmp, "runs.jsonl"),
                   FAKE_STATE=self.state,
                   FAKE_SCENARIO=os.path.join(self.tmp, "scen.json"))
        if extra_env:
            env.update(extra_env)
        with open(env["FAKE_SCENARIO"], "w", encoding="utf-8") as f:
            json.dump(scen or {"claude": [], "gemini": []}, f, ensure_ascii=False)
        return subprocess.run(["sh", os.path.join(ROOT, "council.sh")] + args, env=env,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              universal_newlines=True, timeout=60)

    def run_council(self, scen, extra=()):
        p = self.sh(["run"] + OK_ARGS + ["--brief", self.brief, "--id", "t1",
                                         "--workdir", self.work] + list(extra), scen)
        return p

    def final(self):
        with open(os.path.join(self.work, "t1", "final.json"), encoding="utf-8") as f:
            return json.load(f)

    def calls(self):
        path = os.path.join(self.state, "calls.jsonl")
        if not os.path.exists(path):
            return []
        with open(path, encoding="utf-8") as f:
            return [json.loads(l) for l in f]

    # ---------- 參數與預檢：一律不呼模型 ----------

    def test_missing_required_args(self):
        p = self.sh(["run", "--model-c", "opus", "--brief", self.brief])
        self.assertEqual(p.returncode, 2)
        self.assertEqual(self.calls(), [])

    def test_bad_effort_c_rejected(self):
        # V5：claude 錯 effort rc=0 照跑 → script 須先擋
        p = self.sh(["check", "--model-c", "opus", "--effort-c", "huge", "--model-a", "gemini-4-neon-high"])
        self.assertEqual(p.returncode, 2)
        self.assertIn("--effort-c", p.stderr)

    def test_model_a_excluded(self):
        for m in ("claude-opus-5-5-high", "gemini-pro-orchestrator", "gemini-9-nope"):
            p = self.sh(["check", "--model-c", "opus", "--effort-c", "low", "--model-a", m])
            self.assertEqual(p.returncode, 2, m)

    def test_model_c_alias_rejected(self):
        p = self.sh(["check", "--model-c", "haiku", "--effort-c", "low", "--model-a", "gemini-4-neon-high"])
        self.assertEqual(p.returncode, 2)

    def test_list_filters(self):
        p = self.sh(["list"])
        self.assertEqual(p.returncode, 0)
        self.assertIn("gemini-4-neon-high", p.stdout)
        self.assertNotIn("gemini-pro-orchestrator", p.stdout)
        self.assertNotIn("claude-opus-5-5-high", p.stdout)

    def test_defaults(self):
        self.assertEqual(self.sh(["defaults"]).returncode, 1)
        with open(os.path.join(self.tmp, "defaults"), "w") as f:
            f.write("C_MODEL=opus\nC_EFFORT=medium\nA_MODEL=gemini-4-neon-high\n")
        p = self.sh(["defaults"])
        self.assertEqual(p.returncode, 0)
        self.assertIn("A_MODEL=gemini-4-neon-high", p.stdout)
        with open(os.path.join(self.tmp, "defaults"), "w") as f:
            f.write("C_MODEL=opus\nC_EFFORT=medium\nA_MODEL=gemini-0-gone\n")
        p = self.sh(["defaults"])
        self.assertEqual(p.returncode, 1)
        self.assertIn("失效", p.stdout)

    def test_brief_over_50kb_rejected(self):
        with open(self.brief, "w") as f:
            f.write("x" * (50 * 1024 + 1))
        p = self.run_council({"claude": [], "gemini": []})
        self.assertEqual(p.returncode, 2)
        self.assertEqual(self.calls(), [])

    # ---------- 流程 ----------

    def test_converge_min_5_calls(self):
        v1 = draft("v1")
        scen = {"claude": [{"out": draft("c")}, {"out": merged()}, quiet(v1, suggest=True)],
                "gemini": [{"out": draft("g")}, quiet(v1)]}
        p = self.run_council(scen)
        self.assertEqual(p.returncode, 0, p.stderr)
        r = self.final()
        self.assertEqual((r["status"], r["degraded"], r["rounds"], r["calls"]), ("converged", None, 1, 5))
        self.assertEqual(r["final_draft"], v1)
        self.assertEqual(r["sources"], [{"point": "p1", "from": "both"}])
        self.assertEqual(len(r["suggestions"]), 1)
        md = read(p.stdout.strip())
        self.assertIn("C=`opus`/`medium`", md)
        self.assertNotIn("單側結論", md)
        # brief 大括號原樣進 prompt
        pr = read(os.path.join(self.work, "t1", "turns", "01-draft-claude.prompt.md"))
        self.assertIn("{大括號}", pr)

    def test_cli_flags(self):
        v1 = draft("v1")
        scen = {"claude": [{"out": draft("c")}, {"out": merged()}, quiet(v1)],
                "gemini": [{"out": draft("g")}, quiet(v1)]}
        self.assertEqual(self.run_council(scen).returncode, 0)
        for c in self.calls():
            a = c["args"]
            self.assertTrue(c["stdin_devnull"], c)
            self.assertFalse({"--continue", "--resume", "-c", "-r"} & set(a), a)
            self.assertIn("--json-schema", a)
            if c["side"] == "claude":
                self.assertEqual(a[a.index("--permission-mode") + 1], "plan")
                self.assertEqual(a[a.index("--effort") + 1], "medium")
            else:
                self.assertEqual(a[a.index("--mode") + 1], "plan")
                self.assertNotIn("--effort", a)  # V2
                cfg = json.loads(a[a.index("--settings") + 1])
                perm = cfg["permissions"]
                self.assertEqual(perm["allow"], ["read_file(*)", "command(*)"])  # user 裁 1A
                for d in ("command(rm)", "command(bash)", "command(git reset)", "command(git push)",
                          "command(cp)", "command(sed)", "command(git pull)", "command(git config)"):
                    self.assertIn(d, perm["deny"])

    def test_blocking_then_converge(self):
        scen = {"claude": [{"out": draft("c")}, {"out": merged()}, quiet(draft("v2"))],
                "gemini": [{"out": draft("g")}, block("v2"), quiet(draft("v2"))]}
        self.assertEqual(self.run_council(scen).returncode, 0)
        r = self.final()
        self.assertEqual((r["status"], r["rounds"], r["calls"]), ("converged", 2, 6))
        self.assertEqual(r["final_draft"], draft("v2"))
        self.assertEqual(r["issues_log"][0]["id"], "T1.1")

    def test_unresolved_after_6_turns(self):
        scen = {"claude": [{"out": draft("c")}, {"out": merged()}] + [block("c%d" % i) for i in range(3)],
                "gemini": [{"out": draft("g")}] + [block("g%d" % i) for i in range(3)]}
        self.assertEqual(self.run_council(scen).returncode, 0)
        r = self.final()
        self.assertEqual((r["status"], r["rounds"], r["calls"]), ("unresolved", 3, 9))
        self.assertEqual(r["final_draft"], draft("c2"))
        self.assertEqual([i["id"] for i in r["unresolved_blocking"]], ["T6.1"])
        # 劇本未多給：證明第 7 棒未呼叫（禁自行再跑）

    def test_draft_side_fails_twice_skipped_single_draft(self):
        # D13 4A：盲抽敗方略過照跑；剩 1 稿免合併，直接進審
        scen = {"claude": [{"out": draft("c")}, quiet(draft("c"))],
                "gemini": [{"rc": 1}, {"rc": 1}, quiet(draft("c"))]}
        p = self.run_council(scen)
        self.assertEqual(p.returncode, 0, p.stderr)
        r = self.final()
        self.assertEqual((r["status"], r["degraded"], r["calls"], r["skipped_drafters"]),
                         ("converged", None, 5, ["gemini"]))
        self.assertEqual(r["final_draft"], draft("c"))
        self.assertFalse(os.path.exists(os.path.join(self.work, "t1", "turns", "02-merge.prompt.md")))
        md = read(p.stdout.strip())
        self.assertIn("盲抽僅剩 1 稿", md)
        self.assertNotIn("單側結論", md)

    def test_both_drafts_fail(self):
        p = self.run_council({"claude": [{"rc": 1}, {"rc": 1}], "gemini": [{"rc": 1}, {"rc": 1}]})
        self.assertEqual(p.returncode, 3)

    def test_review_fail_degraded_no_self_review(self):
        v1 = draft("v1")
        scen = {"claude": [{"out": draft("c")}, {"out": merged()}, {"rc": 1}, {"rc": 1}],
                "gemini": [{"out": draft("g")}, block("g1")]}
        self.assertEqual(self.run_council(scen).returncode, 0)
        r = self.final()
        self.assertEqual((r["degraded"], r["status"], r["calls"]), ("claude", "unresolved", 6))
        self.assertEqual(r["final_draft"], draft("g1"))
        self.assertEqual([i["id"] for i in r["unresolved_blocking"]], ["T1.1"])
        self.assertNotEqual(r["final_draft"], v1)

    def test_model_usage_mismatch_retry(self):
        # V3：haiku 被靜默換 sonnet 之類 → modelUsage 不符判失敗並重試
        v1 = draft("v1")
        scen = {"claude": [{"out": draft("c"), "usage_model": "claude-sonnet-5-5"}, {"out": draft("c")},
                           {"out": merged()}, quiet(v1)],
                "gemini": [{"out": draft("g")}, quiet(v1)]}
        p = self.run_council(scen)
        self.assertEqual(p.returncode, 0)
        self.assertIn("modelUsage", p.stderr)
        self.assertEqual(self.final()["calls"], 6)

    def test_schema_and_contract_violation_retry(self):
        v1 = draft("v1")
        bad_change = {"out": {"issues": [], "changes": [{"issue_id": "1", "change": "偷改"}], "draft": draft("x")}}
        scen = {"claude": [{"raw": "not json"}, {"out": draft("c")}, {"out": draft("缺 sources")},
                           {"out": merged()}, quiet(v1)],
                "gemini": [{"out": draft("g")}, bad_change, quiet(v1)]}
        p = self.run_council(scen)
        self.assertEqual(p.returncode, 0, p.stderr)
        r = self.final()
        self.assertEqual((r["status"], r["calls"]), ("converged", 8))
        self.assertEqual(r["final_draft"], v1)

    def test_render_no_chained_substitution(self):
        # brief／draft 內含佔位字串須原樣保留，不得被後續替換污染
        with open(self.brief, "w", encoding="utf-8") as f:
            f.write("題目 {draft_claude} {current} {prev_issues}\n")
        v1 = draft("v1")
        v1["conclusion"] = "v1 含 {prev_issues} {first_turn_ref}"
        m = dict(v1, sources=[{"point": "p1", "from": "both"}])
        scen = {"claude": [{"out": draft("c")}, {"out": m}, quiet(v1)],
                "gemini": [{"out": draft("g")}, quiet(v1)]}
        self.assertEqual(self.run_council(scen).returncode, 0)
        turns = os.path.join(self.work, "t1", "turns")
        pm = read(os.path.join(turns, "02-merge.prompt.md"))
        self.assertIn("題目 {draft_claude} {current} {prev_issues}", pm)
        self.assertEqual(pm.count("結論-c"), 1)
        pr = read(os.path.join(turns, "03-review-gemini.prompt.md"))
        self.assertIn("v1 含 {prev_issues} {first_turn_ref}", pr)
        self.assertIn("題目 {draft_claude} {current} {prev_issues}", pr)

    def test_first_turn_gets_gemini_draft(self):
        # D5：A 首棒須見 gemini 原稿＋sources；後續棒不附
        v1 = draft("v1")
        scen = {"claude": [{"out": draft("c")}, {"out": merged()}, block("v2")],
                "gemini": [{"out": draft("g")}, quiet(v1), quiet(draft("v2")), quiet(draft("v2"))]}
        self.assertEqual(self.run_council(scen).returncode, 0)
        turns = os.path.join(self.work, "t1", "turns")
        p1 = read(os.path.join(turns, "03-review-gemini.prompt.md"))
        self.assertIn("GEMINI 原稿", p1)
        self.assertIn("結論-g", p1)
        self.assertIn('"from": "both"', p1)
        p3 = read(os.path.join(turns, "05-review-gemini.prompt.md"))
        self.assertNotIn("GEMINI 原稿", p3)
        self.assertNotIn("結論-g", p3)

    def test_merge_fails_twice_degraded(self):
        scen = {"claude": [{"out": draft("c")}, {"rc": 1}, {"rc": 1}], "gemini": [{"out": draft("g")}]}
        p = self.run_council(scen)
        self.assertEqual(p.returncode, 0, p.stderr)
        r = self.final()
        self.assertEqual((r["status"], r["degraded"], r["calls"]), ("unresolved", "claude", 4))
        self.assertEqual(r["final_draft"], draft("g"))
        md = read(p.stdout.strip())
        self.assertIn("\n\n> **單側結論，非雙方共識**", md)

    def test_turn5_blocking_turn6_quiet_unresolved(self):
        # 第 6 棒無異議但未連 2 棒 → 取第 5 棒 blocking
        scen = {"claude": [{"out": draft("c")}, {"out": merged()}, block("c0"), block("c1"), quiet(draft("g2"))],
                "gemini": [{"out": draft("g")}, block("g0"), block("g1"), block("g2")]}
        self.assertEqual(self.run_council(scen).returncode, 0)
        r = self.final()
        self.assertEqual((r["status"], r["rounds"], r["calls"]), ("unresolved", 3, 9))
        self.assertEqual(r["final_draft"], draft("g2"))
        self.assertEqual([i["id"] for i in r["unresolved_blocking"]], ["T5.1"])

    def test_quiet_turn_draft_tamper_ignored(self):
        # 無 blocking 且無 changes 卻改 draft → 視同無異議，沿用當前稿
        v1 = draft("v1")
        scen = {"claude": [{"out": draft("c")}, {"out": merged()}, quiet(v1)],
                "gemini": [{"out": draft("g")}, quiet(draft("偷改"))]}
        self.assertEqual(self.run_council(scen).returncode, 0)
        r = self.final()
        self.assertEqual((r["status"], r["calls"]), ("converged", 5))
        self.assertEqual(r["final_draft"], v1)

    def test_plan_file_side_effect_stashed(self):
        v1 = draft("v1")
        scen = {"claude": [{"out": draft("c"), "plan_file": True}, {"out": merged()}, quiet(v1)],
                "gemini": [{"out": draft("g")}, quiet(v1)]}
        with open(os.path.join(self.plans, "user-own.md"), "w") as f:
            f.write("keep")
        self.assertEqual(self.run_council(scen).returncode, 0)
        self.assertEqual(os.listdir(self.plans), ["user-own.md"])
        stash = os.path.join(self.work, "t1", "side_effects", "claude_plans")
        self.assertEqual(os.listdir(stash), ["01-draft-claude__fake-plan-0.md"])

    def test_workdir_exists_refused(self):
        os.makedirs(os.path.join(self.work, "t1"))
        p = self.run_council({"claude": [], "gemini": []})
        self.assertEqual(p.returncode, 2)
        self.assertEqual(self.calls(), [])

    def test_add_dir_forwarded(self):
        d1 = os.path.join(self.tmp, "repo1")
        d2 = os.path.join(self.tmp, "repo2")
        os.makedirs(d1)
        os.makedirs(d2)
        v1 = draft("v1")
        scen = {"claude": [{"out": draft("c")}, {"out": merged()}, quiet(v1)],
                "gemini": [{"out": draft("g")}, quiet(v1)]}
        p = self.run_council(scen, extra=["--add-dir", d1, "--add-dir", d2])
        self.assertEqual(p.returncode, 0, p.stderr)
        calls = self.calls()
        self.assertEqual(len(calls), 5)
        tail = ["--add-dir", os.path.abspath(d1), "--add-dir", os.path.abspath(d2)]
        for c in calls:
            self.assertEqual(c["args"][-4:], tail)

    def test_add_dir_missing_rejected(self):
        missing = os.path.join(self.tmp, "no-such-dir")
        p = self.run_council({"claude": [], "gemini": []}, extra=["--add-dir", missing])
        self.assertEqual(p.returncode, 2)
        self.assertIn("--add-dir", p.stderr)
        self.assertEqual(self.calls(), [])

    def test_denied_actions_logged_and_stderr_saved(self):
        deny = {
            "denied_actions": [{"action": "run_command", "display_name": "RunCommand"}],
            "stderr": "jetski: no output produced — tool denied\n",
        }
        scen = {"claude": [{"out": draft("c")}, quiet(draft("c"))], "gemini": [deny, deny, quiet(draft("c"))]}
        p = self.run_council(scen)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("權限被拒（denied_actions=run_command）", p.stderr)
        self.assertIn("jetski: no output produced", p.stderr)
        r = self.final()
        self.assertEqual((r["status"], r["skipped_drafters"], r["calls"]), ("converged", ["gemini"], 5))
        err_file = os.path.join(self.work, "t1", "turns", "01-draft-gemini.err.txt")
        self.assertTrue(os.path.isfile(err_file))
        self.assertIn("jetski: no output produced", read(err_file))

    def test_denied_retry_appends_hint_and_converges(self):
        # V13：首呼 denied_actions=command → 重試 prompt 附糾正提示，非原樣重送
        deny = {"denied_actions": [{"action": "command", "display_name": "Bash"}]}
        scen = {"claude": [{"out": draft("c")}, {"out": merged()}, quiet(draft("v1"))],
                "gemini": [deny, {"out": draft("g")}, quiet(draft("v1"))]}
        p = self.run_council(scen)
        self.assertEqual(p.returncode, 0, p.stderr)
        r = self.final()
        self.assertEqual((r["status"], r["degraded"], r["calls"]), ("converged", None, 6))
        g = [c for c in self.calls() if c["side"] == "gemini"]
        first, retry, turn1 = (c["args"][c["args"].index("-p") + 1] for c in g)
        self.assertNotIn("重試糾正", first)
        self.assertIn("重試糾正", retry)
        self.assertIn("denied_actions=command", retry)
        self.assertTrue(retry.startswith(first))
        self.assertNotIn("重試糾正", turn1)
        saved = read(os.path.join(self.work, "t1", "turns", "01-draft-gemini-retry.prompt.md"))
        self.assertIn("denied_actions=command", saved)

    def test_non_denied_retry_prompt_unchanged(self):
        # 非拒權失敗（schema 不符等）重試維持原 prompt
        scen = {"claude": [{"out": draft("c")}, {"out": merged()}, quiet(draft("v1"))],
                "gemini": [{"rc": 1}, {"out": draft("g")}, quiet(draft("v1"))]}
        p = self.run_council(scen)
        self.assertEqual(p.returncode, 0, p.stderr)
        g = [c for c in self.calls() if c["side"] == "gemini"]
        a0 = g[0]["args"]
        a1 = g[1]["args"]
        self.assertEqual(a0[a0.index("-p") + 1], a1[a1.index("-p") + 1])

    # ---------- D10 會審等級（subprocess；POSIX 假 CLI） ----------

    # ---------- D11/D12 多方盲抽＋統一代號 --spec ----------

    def spec_models(self):
        """A/B 兩級含 O/G；A 側家族改 neon 以符假 agy 清單。"""
        mf = os.path.join(self.tmp, "models.json")
        data = json.loads(json.dumps(TIER_DATA))
        data["sides"]["O"] = {"effort": {"kind": "config"}}
        data["sides"]["G"] = {"effort": {"kind": "flag"}, "efforts": ["L", "M", "H"]}
        data["models"].update({"OS": {"side": "O", "id": "gpt-a"}, "OL": {"side": "O", "id": "gpt-b"},
                               "G6": {"side": "G", "id": "grok-a"}, "G5": {"side": "G", "id": "grok-b"}})
        data["models"]["AH"]["id"] = "gemini-4-neon"
        for t, o, g in (("A", "OS", "G6"), ("B", "OL", "G5")):
            data["tiers"][t].update({"O": o, "G": g})
        with open(mf, "w", encoding="utf-8") as f:
            json.dump(data, f)
        return mf

    def run_spec(self, spec, scen):
        return self.sh(["run", "--spec", spec, "--models-file", self.spec_models(), "--brief", self.brief,
                        "--id", "t1", "--workdir", self.work], scen)

    @staticmethod
    def model_of(c):
        a = c["args"]
        return a[a.index("-m" if "-m" in a else "--model") + 1]

    def test_spec_acog_split_tiers(self):
        # 盲抽四方 B/L，合併＋互審 A/L；O/G 只 1 呼
        v1 = draft("v1")
        scen = {"claude": [{"out": draft("c")}, {"out": merged()}, quiet(v1)],
                "gemini": [{"out": draft("g")}, quiet(v1)],
                "codex": [{"out": draft("o")}],
                "grok": [{"text": "```json\n%s\n```" % json.dumps(draft("x"), ensure_ascii=False)}]}
        p = self.run_spec("[會審 4抽2審 abl cbl obl gbl抽  aal cal審 cal合 ]", scen)
        self.assertEqual(p.returncode, 0, p.stderr)
        fin = self.final()
        self.assertEqual((fin["status"], fin["skipped_drafters"]), ("converged", []))
        self.assertEqual(fin["models"]["drafters"]["codex"], {"model": "gpt-b", "effort": "low"})
        calls = self.calls()
        self.assertEqual({c["side"]: self.model_of(c) for c in calls if c["n"] == 0},
                         {"claude": "sonnet", "gemini": "gemini-4-neon-low", "codex": "gpt-b", "grok": "grok-b"})
        self.assertEqual({(c["side"], self.model_of(c)) for c in calls if c["n"] > 0},
                         {("claude", "opus"), ("gemini", "gemini-4-neon-low")})
        turns = os.path.join(self.work, "t1", "turns")
        pm = read(os.path.join(turns, "02-merge.prompt.md"))
        for t in ("結論-c", "結論-g", "結論-o", "結論-x", "CODEX 稿", "GROK 稿", "4 份"):
            self.assertIn(t, pm)
        p1 = read(os.path.join(turns, "03-review-gemini.prompt.md"))
        for t in ("GEMINI 原稿", "CODEX 原稿", "GROK 原稿", "結論-o", "結論-x"):
            self.assertIn(t, p1)
        self.assertNotIn("結論-c", p1)
        fm = read(os.path.join(self.work, "t1", "final.md"))
        self.assertIn("代號：", fm)
        self.assertIn("盲抽：", fm)
        by = {c["side"]: c["args"] for c in calls}
        o = by["codex"]
        self.assertEqual(o[:1], ["exec"])
        self.assertEqual(o[o.index("-s") + 1], "read-only")
        self.assertIn("model_reasoning_effort=low", o)
        self.assertIn("--ephemeral", o)
        self.assertNotIn("--add-dir", o)  # codex --add-dir＝可寫目錄
        g = by["grok"]
        self.assertEqual(g[g.index("--permission-mode") + 1], "plan")
        self.assertNotIn("--json-schema", g)  # Cursor 代管推論不支援
        self.assertIn("JSON Schema", g[g.index("-p") + 1])
        self.assertEqual(sum(c["side"] in ("codex", "grok") for c in calls), 2)

    def test_spec_og_fail_skipped_and_noted(self):
        v1 = draft("v1")
        scen = {"claude": [{"out": draft("c")}, {"out": merged()}, quiet(v1)],
                "gemini": [{"out": draft("g")}, quiet(v1)],
                "codex": [{"rc": 1}, {"rc": 1}],
                "grok": [{"text": "不是 JSON"}, {"out": {"conclusion": "缺欄"}}]}
        p = self.run_spec("4抽2審 abl cbl obl gbl抽 aal cal審 cal合", scen)
        self.assertEqual(p.returncode, 0, p.stderr)
        fin = self.final()
        self.assertEqual((fin["status"], fin["degraded"]), ("converged", None))
        self.assertEqual(fin["skipped_drafters"], ["codex", "grok"])
        self.assertIn("略過盲抽", read(os.path.join(self.work, "t1", "final.md")))
        pm = read(os.path.join(self.work, "t1", "turns", "02-merge.prompt.md"))
        self.assertIn("2 份", pm)
        self.assertNotIn("CODEX 稿", pm)

    def test_spec_grok_model_usage_mismatch_skipped(self):
        v1 = draft("v1")
        scen = {"claude": [{"out": draft("c")}, {"out": merged()}, quiet(v1)],
                "gemini": [{"out": draft("g")}, quiet(v1)],
                "grok": [{"out": draft("x"), "usage_model": "grok-other"}] * 2}
        p = self.run_spec("3抽2審 aal cal gbl抽 aal cal審 cal合", scen)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(self.final()["skipped_drafters"], ["grok"])

    # ---------- D13 n抽m審＋合組 ----------

    def test_spec_grok_merges_single_reviewer(self):
        # 合併改 G、審組僅 C：1 棒無異議即收斂；首棒附全部非合併方原稿
        v1 = draft("v1")
        scen = {"claude": [{"out": draft("c")}, quiet(v1)], "gemini": [{"out": draft("g")}],
                "grok": [{"out": merged()}]}
        p = self.run_spec("2抽1審 aal cal抽 cal審 gbl合", scen)
        self.assertEqual(p.returncode, 0, p.stderr)
        fin = self.final()
        self.assertEqual((fin["status"], fin["rounds"], fin["calls"], fin["final_draft"]), ("converged", 1, 4, v1))
        self.assertEqual(fin["models"]["merger"], {"side": "grok", "model": "grok-b", "effort": "low"})
        turns = os.path.join(self.work, "t1", "turns")
        self.assertIn("不得偏袒自家（grok）稿", read(os.path.join(turns, "02-merge.prompt.md")))
        p1 = read(os.path.join(turns, "03-review-claude.prompt.md"))
        for t in ("CLAUDE 原稿", "GEMINI 原稿", "v1 sources"):
            self.assertIn(t, p1)
        md = read(os.path.join(self.work, "t1", "final.md"))
        self.assertIn("審閱僅單一廠商", md)
        self.assertIn("- 合：G=`grok-b`/`low`", md)

    def test_spec_single_reviewer_unresolved_after_3_turns(self):
        scen = {"claude": [{"out": draft("c")}, {"out": merged()}],
                "gemini": [{"out": draft("g")}] + [block("g%d" % i) for i in range(3)]}
        p = self.run_spec("2抽1審 aal cal抽 aal審 cal合", scen)
        self.assertEqual(p.returncode, 0, p.stderr)
        fin = self.final()
        self.assertEqual((fin["status"], fin["rounds"], fin["calls"]), ("unresolved", 3, 6))
        self.assertEqual([i["id"] for i in fin["unresolved_blocking"]], ["T3.1"])

    def test_spec_reviewer_order_non_merger_first(self):
        # 審組打 c a、合併 a → 非合併方 C 先審
        v1 = draft("v1")
        scen = {"claude": [{"out": draft("c")}, quiet(v1)],
                "gemini": [{"out": draft("g")}, {"out": merged()}, quiet(v1)]}
        p = self.run_spec("2抽2審 aal cal抽 cal aal審 aal合", scen)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual((self.final()["status"], self.final()["calls"]), ("converged", 5))
        turns = os.path.join(self.work, "t1", "turns")
        for f in ("03-review-claude.prompt.md", "04-review-gemini.prompt.md"):
            self.assertTrue(os.path.isfile(os.path.join(turns, f)), f)
        self.assertNotIn("審閱僅單一廠商", read(os.path.join(self.work, "t1", "final.md")))

    # ---------- D14 pick 游標選單 ----------

    def test_pick_keys_build_valid_spec(self):
        lib = load_lib()
        pk = lib.Picker(self.spec_models())
        self.assertIn("gemini-4-neon-medium", "\n".join(pk.lines()))
        pk.key("enter")  # 預設抽 a c
        self.assertEqual(pk.step, 1)
        pk.key("down")
        pk.key("space")  # 審取消 c
        pk.key("up")
        pk.key("left")  # a 等級 A→S
        pk.key("tab")
        pk.key("right")  # a 強度 H→X
        pk.key("enter")
        for k in ("down", "down", "space", "enter"):  # 合改 O
            pk.key(k)
        self.assertEqual(pk.spec(), "[會審 2抽1審 aam cam抽 asx審 oam合]")
        self.assertIn("代號：", "\n".join(pk.lines()))
        pk.key("enter")
        self.assertIs(pk.done, True)
        self.assertEqual(lib.parse_spec(pk.spec())["審"], [("A", "S", "X")])

    def test_pick_guards_back_and_quit(self):
        lib = load_lib()
        pk = lib.Picker(self.spec_models())
        pk.key("space")  # 抽只剩 c → 擋
        pk.key("enter")
        self.assertEqual((pk.step, pk.msg), (0, "至少選 2 家"))
        pk.key("space")
        pk.key("enter")
        pk.key("enter")
        pk.key("right")  # 合：調 a 等級即改選 a（單選）
        self.assertEqual(pk.picked("合"), ["A"])
        pk.key("back")
        self.assertEqual(pk.step, 1)
        pk.key("quit")
        self.assertIs(pk.done, False)

    def test_pick_requires_tty_and_save_last_spec(self):
        p = self.sh(["pick", "--models-file", self.spec_models()])
        self.assertEqual(p.returncode, 2)
        self.assertIn("互動終端機", p.stderr)
        lib = load_lib()
        path = os.path.join(self.tmp, "cfg", "last_spec")
        with mock.patch.dict(os.environ, {"COUNCIL_LAST_SPEC_FILE": path}), \
             mock.patch.object(lib.shutil, "which", return_value=None):
            self.assertEqual(lib.save_last_spec("[會審 x]"), path)
        self.assertEqual(read(path), "[會審 x]\n")

    def test_spec_x_downgrade_and_ac_only(self):
        # gbx：G 無 xhigh 降 high；只 AC 盲抽時無 O/G 呼叫
        p = self.sh(["check", "--spec", "3抽2審 abl cbx gbx抽 aal cal審 cal合", "--models-file", self.spec_models()])
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("G=grok-b/high", p.stdout)
        self.assertIn("C=sonnet/xhigh", p.stdout)
        self.assertEqual(self.calls(), [])

    def test_spec_invalid_rejected_no_calls(self):
        mf = self.spec_models()
        for spec in ("", "abl抽 aal審 cal合",                     # 省略 n抽m審 仍須抽 ≥2
                     "1抽1審 abl抽 aal審 cal合",                   # n<2
                     "2抽0審 abl cbl抽 cal合",                     # m<1／缺審組
                     "3抽2審 abl cbl抽 aal cal審 cal合",           # n 與代號數不符
                     "2抽1審 abl cbl抽 aal cal審 cal合",           # m 與代號數不符
                     "2抽1審 abl cbl抽 obl審 cal合",               # 審只收 a、c
                     "2抽1審 abl abm抽 aal審 cal合",               # 同方重複
                     "2抽1審 azl cbl抽 aal審 cal合",               # 無法辨識
                     "2抽1審 abl cbl抽 aal審",                     # 缺合組
                     "2抽1審 abl cbl抽 aal審 cal aal合",           # 合須 1 方
                     "2抽1審 abl cbl抽 aal審 cal合 多餘",
                     "2抽1審 abl cbl抽 aal審 cal合 abl抽",         # 組重複
                     "2抽1審 abl cbl抽 aal審 cal",                 # 代號後缺組名
                     "2抽1審 ablcbl抽 aal審 cal合",                # 代號須空白分隔
                     "abl cbl . aal . cal . abl",                  # 句點須恰 3 段
                     "abl cbl抽 . aal . cal",                      # 句點與組名混用
                     "abl cbl . . cal",                            # 句點段無代號
                     "abl . aal . cal"):                           # 句點分組仍須抽 ≥2
            p = self.sh(["check", "--spec", spec, "--models-file", mf])
            self.assertEqual(p.returncode, 2, (spec, p.stdout))
            self.assertIn("代號", p.stderr, (spec, p.stderr))
        p = self.sh(["check", "--spec", "2抽1審 abl cbl抽 aal審 cal合", "--tier", "A", "--models-file", mf])
        self.assertEqual(p.returncode, 2)
        self.assertIn("--spec 不得與", p.stderr)
        p = self.sh(["check", "--spec", "", "--tier", "A", "--effort", "H", "--models-file", mf])
        self.assertEqual(p.returncode, 2, p.stdout)
        self.assertIn("--spec 不得與", p.stderr)
        self.assertEqual(self.calls(), [])

    def test_spec_solo_single_code_degraded(self):
        # D15：單一代號＝單審，只呼 1 次，走降級輸出（非會審）
        p = self.sh(["check", "--spec", "[MC aal]", "--models-file", self.spec_models()])
        self.assertEqual(p.returncode, 0, p.stderr)
        lib = load_lib()
        self.assertEqual(lib.parse_spec("[MC aam]"), {"抽": [("A", "A", "M")], "審": [], "合": []})
        self.assertEqual(lib.parse_spec("cbh")["抽"], [("C", "B", "H")])
        g = draft("g")
        p = self.run_spec("[MC aal]", {"claude": [], "gemini": [{"out": g}]})
        self.assertEqual(p.returncode, 0, p.stderr)
        fin = self.final()
        self.assertEqual((fin["degraded"], fin["calls"], fin["final_draft"]), ("gemini", 1, g))
        self.assertEqual([c["side"] for c in self.calls()], ["gemini"])
        md = read(os.path.join(self.work, "t1", "final.md"))
        self.assertIn("單側結論，非雙方共識", md)
        self.assertNotIn("- 合：", md)

    def test_single_draft_non_merger_skips_first_turn_ref(self):
        # B2：只剩 1 稿且存活者非合併方（C 合併但 C 盲抽兩次皆敗，只剩 A）→ 免合併且 Turn 1 不附首棒查漏
        d_a = draft("only-a")
        scen = {"claude": [{"rc": 1}, {"rc": 1}, quiet(d_a)],
                "gemini": [{"out": d_a}, quiet(d_a)]}
        p = self.run_spec("2抽2審 aal cal抽 aal cal審 cal合", scen)
        self.assertEqual(p.returncode, 0, p.stderr)
        fin = self.final()
        self.assertEqual((fin["status"], fin["single_draft"], fin["skipped_drafters"]), ("converged", True, ["claude"]))
        turns = os.path.join(self.work, "t1", "turns")
        self.assertFalse(os.path.exists(os.path.join(turns, "02-merge.prompt.md")))
        p1 = read(os.path.join(turns, "03-review-gemini.prompt.md"))
        self.assertNotIn("首棒專責", p1)
        self.assertNotIn("v1 sources", p1)

    def test_non_dict_model_usage_and_non_str_grok_result_degrade(self):
        # B3：modelUsage 非 dict 或 grok result 非字串 → 走重試與降級，不得拋 AttributeError
        bad_mu = json.dumps({"type": "result", "is_error": False, "modelUsage": "bad", "result": "{}"})
        bad_res = json.dumps({"type": "result", "is_error": False, "modelUsage": {"grok-b": {}}, "result": {"x": 1}})
        for idx, raw in enumerate((bad_mu, bad_res)):
            shutil.rmtree(self.state)
            os.makedirs(self.state)
            tid = "b3_%d" % idx
            scen = {"claude": [{"out": draft("c")}], "gemini": [{"out": draft("g")}],
                    "grok": [{"raw": raw}, {"raw": raw}]}
            p = self.sh(["run", "--spec", "2抽1審 aal cal抽 cal審 gbl合", "--models-file", self.spec_models(),
                         "--brief", self.brief, "--workdir", self.work, "--id", tid], scen=scen)
            self.assertEqual(p.returncode, 0, p.stderr)
            fin = json.loads(read(os.path.join(self.work, tid, "final.json")))
            self.assertEqual((fin["status"], fin["degraded"]), ("unresolved", "grok"))
        # Claude 非 dict modelUsage 亦走重試與降級
        shutil.rmtree(self.state)
        os.makedirs(self.state)
        scen_c = {"claude": [{"out": draft("c")}, {"raw": bad_mu}, {"raw": bad_mu}], "gemini": [{"out": draft("g")}]}
        p = self.sh(["run"] + OK_ARGS + ["--brief", self.brief, "--workdir", self.work, "--id", "b3_c"], scen=scen_c)
        self.assertEqual(p.returncode, 0, p.stderr)
        fin_c = json.loads(read(os.path.join(self.work, "b3_c", "final.json")))
        self.assertEqual(fin_c["degraded"], "claude")

    def test_merge_sources_rejects_non_drafter_side(self):
        # B4：只有 AC 交稿，合併稿若將 sources.from 標為 codex → extra_check 擋下重試
        bad_m = dict(draft("v1"), sources=[{"point": "p1", "from": "codex"}])
        ok_m = merged("v1")
        scen = {"claude": [{"out": draft("c")}, {"out": bad_m}, {"out": ok_m}, quiet(draft("v1"))],
                "gemini": [{"out": draft("g")}, quiet(draft("v1"))]}
        p = self.sh(["run"] + OK_ARGS + ["--brief", self.brief, "--workdir", self.work, "--id", "t1"], scen=scen)
        self.assertEqual(p.returncode, 0, p.stderr)
        fin = self.final()
        self.assertEqual((fin["status"], fin["calls"]), ("converged", 6))
        self.assertEqual(fin["sources"], [{"point": "p1", "from": "both"}])

    def test_grok_cmd_sandbox_allow_deny_and_prose_json_extraction(self):
        # Grok CLI 須帶 --sandbox enabled --allow Bash(*) ＋ --deny 黑名單；result 串有前綴旁白時亦能抽出尾端 JSON
        prose_draft = "我先查核 {README} 與 diff。\n\n" + json.dumps(draft("g-prose"), ensure_ascii=False)
        scen = {"claude": [{"out": draft("c")}, {"out": merged("v1")}, quiet(draft("v1"))],
                "gemini": [{"out": draft("g")}, quiet(draft("v1"))],
                "grok": [{"text": prose_draft}]}
        p = self.run_spec("3抽2審 aal cal gbl抽 aal cal審 cal合", scen)
        self.assertEqual(p.returncode, 0, p.stderr)
        fin = self.final()
        self.assertEqual((fin["status"], fin["skipped_drafters"]), ("converged", []))
        g_calls = [c for c in self.calls() if c["side"] == "grok"]
        self.assertEqual(len(g_calls), 1)
        g_args = g_calls[0]["args"]
        for tok in ("--disallowed-tools", "CreatePlan", "--sandbox", "enabled", "--allow", "Bash(*)", "--deny", "Bash(rm *)", "Bash(git push *)"):
            self.assertIn(tok, g_args)
        lib = load_lib()
        self.assertEqual(lib.parse_json_text('旁白\n```json\n{"k": 1}\n```'), {"k": 1})
        self.assertEqual(lib.parse_json_text('前 {bad} 中 {"old": 1} 後 {"new": 2}'), {"new": 2})
        self.assertIsNone(lib.parse_json_text("純文字無物件"))
        self.assertIsNone(lib.parse_json_text(123))

    def test_parse_spec_variants(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("council_lib", os.path.join(ROOT, "lib", "council.py"))
        lib = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(lib)
        want = {"抽": [("A", "B", "L"), ("C", "B", "L"), ("O", "B", "L"), ("G", "B", "L")],
                "審": [("A", "A", "M"), ("C", "A", "M")], "合": [("C", "B", "M")]}
        for text in ("[ 會審 4抽2審 abl cbl obl gbl抽  aam cam審 cbm合 ]", "4抽 2審 ABL CBL OBL GBL抽 AAM CAM審 CBM合",
                     "4抽2審 cbm合 aam cam 審 abl cbl obl gbl 抽"):
            self.assertEqual(lib.parse_spec(text), want, text)
        # 未打等級／強度：等級補 a；強度 抽 m、審 a 高 c 中、合 a 高 c 中 o 中 g 高
        got = lib.parse_spec("[會審 4抽1審 a c o gs抽 c審 g合]")
        self.assertEqual(got["抽"], [("A", "A", "M"), ("C", "A", "M"), ("O", "A", "M"), ("G", "S", "M")])
        self.assertEqual((got["審"], got["合"]), ([("C", "A", "M")], [("G", "A", "H")]))
        # 句點分組：抽 . 審 . 合（可帶 n抽m審）
        for text in ("會審  abl cbl obl gbl  .   aam cam  .   cbm  ", "[會審 4抽2審 abl cbl obl gbl . aam cam . cbm]",
                     "[MC abl cbl obl gbl . aam cam . cbm]", "mc4抽2審 abl cbl obl gbl抽 aam cam審 cbm合"):
            self.assertEqual(lib.parse_spec(text), want, text)
        # n抽m審 可省略（依代號數）
        self.assertEqual(lib.parse_spec("[會審 abl cbl obl gbl抽 aam cam審 cbm合]"), want)
        got = lib.parse_spec("2抽2審 ah cbx抽 a ch審 om合")
        self.assertEqual(got["抽"], [("A", "A", "H"), ("C", "B", "X")])
        self.assertEqual((got["審"], got["合"]), ([("A", "A", "H"), ("C", "A", "H")], [("O", "A", "M")]))

    def test_tier_check_fills_models_and_override(self):
        mf = os.path.join(self.tmp, "models.json")
        with open(mf, "w", encoding="utf-8") as f:
            json.dump(TIER_DATA, f)
        p = self.sh(["check", "--tier", "A", "--effort", "H", "--models-file", mf])
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("C=opus/high A=gemini-4-neon-high", p.stdout)
        # 明示 --model-c／--effort-c 優先於 --tier／--effort
        p = self.sh(["check", "--tier", "A", "--effort", "H", "--model-c", "sonnet", "--effort-c", "low",
                     "--models-file", mf])
        self.assertIn("C=sonnet/low A=gemini-4-neon-high", p.stdout)
        # B 級 A 側 id 不在假 agy 清單 → 預檢擋下；--tier 缺 --effort → 擋
        for args in (["--tier", "B", "--effort", "L"], ["--tier", "A"]):
            p = self.sh(["check"] + args + ["--models-file", mf])
            self.assertEqual(p.returncode, 2, args)
        self.assertEqual(self.calls(), [])


TIER_DATA = {
    "efforts": {"L": "low", "M": "medium", "H": "high", "X": "xhigh"},
    "sides": {"C": {"effort": {"kind": "flag", "flag": "--effort"}},
              "A": {"effort": {"kind": "suffix", "sep": "-"}}},
    "models": {
        "CF": {"side": "C", "id": "fable"}, "CO": {"side": "C", "id": "opus"},
        "CS": {"side": "C", "id": "sonnet"},
        "AC": {"side": "A", "id": "gemini-4-carbon", "efforts": ["L", "M", "H"]},
        "AN": {"side": "A", "id": "gemini-4-neon"}, "AH": {"side": "A", "id": "gemini-4-hydrogen"},
    },
    "tiers": {"S": {"C": "CF", "A": "AC"}, "A": {"C": "CO", "A": "AN"}, "B": {"C": "CS", "A": "AH"}},
}


def load_lib():
    import importlib.util
    spec = importlib.util.spec_from_file_location("council_lib", os.path.join(ROOT, "lib", "council.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TierLibTest(unittest.TestCase):
    """D10 等級／強度解析（in-process，不需假 CLI，Windows 亦可跑）。"""

    def setUp(self):
        self.lib = load_lib()
        self.tmp = tempfile.mkdtemp(prefix="council-tier-")
        self.mf = os.path.join(self.tmp, "models.json")
        self.write(TIER_DATA)
        self.env = mock.patch.dict(os.environ, {}, clear=False)
        self.env.start()
        os.environ.pop(self.lib.MODELS_FILE_ENV, None)
        self.lib.DEFAULTS_FILE = os.path.join(self.tmp, "defaults")

    def tearDown(self):
        self.env.stop()
        shutil.rmtree(self.tmp)

    def write(self, data):
        with open(self.mf, "w", encoding="utf-8") as f:
            if isinstance(data, str):
                f.write(data)
            else:
                json.dump(data, f)

    def test_resolve_each_tier_and_effort(self):
        r = self.lib.resolve_tier
        self.assertEqual(r("S", self.mf, "H")[:3], ("fable", "high", "gemini-4-carbon-high"))
        self.assertEqual(r("A", self.mf, "M")[:3], ("opus", "medium", "gemini-4-neon-medium"))
        self.assertEqual(r("B", self.mf, "L")[:3], ("sonnet", "low", "gemini-4-hydrogen-low"))
        self.assertEqual(r("A", self.mf, "X")[:3], ("opus", "xhigh", "gemini-4-neon-xhigh"))
        self.assertEqual(r("S", self.mf)[:3], ("fable", None, "gemini-4-carbon"))  # list 用：不帶強度
        self.assertTrue(self.lib.c_model_ok("fable"))

    def test_x_downgrades_only_unsupported_side(self):
        mc, ec, ma, note = self.lib.resolve_tier("S", self.mf, "X")
        self.assertEqual((ec, ma), ("xhigh", "gemini-4-carbon-high"))  # C 維持 X，A 降 H
        self.assertIn("AC 無 X 自動降為 H", note)

    def test_downgrade_skips_to_nearest_lower(self):
        data = json.loads(json.dumps(TIER_DATA))
        data["models"]["AC"]["efforts"] = ["L"]
        self.write(data)
        self.assertEqual(self.lib.resolve_tier("S", self.mf, "X")[2], "gemini-4-carbon-low")
        data["models"]["AC"]["efforts"] = ["X"]
        self.write(data)
        with self.assertRaises(self.lib.CouncilError):  # 無更低可用 → 報錯
            self.lib.resolve_tier("S", self.mf, "H")

    def test_resolve_errors(self):
        E = self.lib.CouncilError
        with self.assertRaises(E):
            self.lib.resolve_tier("X", self.mf, "H")
        with self.assertRaises(E):
            self.lib.resolve_tier("S", self.mf, "Z")
        with self.assertRaises(E):
            self.lib.resolve_tier("S", os.path.join(self.tmp, "missing.json"), "H")
        bad = json.loads(json.dumps(TIER_DATA))
        bad["models"]["AC"]["side"] = "C"
        self.write(bad)
        with self.assertRaises(E):  # 代號側別不符
            self.lib.resolve_tier("S", self.mf, "H")
        self.write("{broken")
        with self.assertRaises(E):
            self.lib.resolve_tier("S", self.mf, "H")

    def test_find_models_file_order(self):
        other = os.path.join(self.tmp, "other.json")
        with open(self.lib.DEFAULTS_FILE, "w", encoding="utf-8") as f:
            f.write("MODELS_FILE=%s\n" % other)
        self.assertEqual(self.lib.find_models_file(), os.path.abspath(other))
        os.environ[self.lib.MODELS_FILE_ENV] = self.mf
        self.assertEqual(self.lib.find_models_file(), os.path.abspath(self.mf))
        self.assertEqual(self.lib.find_models_file("/x/explicit.json"), os.path.abspath("/x/explicit.json"))

    def test_models_file_from_copy_marker(self):
        # 複製安裝：skill 根 .agent-workflow-source＝<repo>/skills/agent-council → <repo>/config/models.json
        repo = os.path.join(self.tmp, "repo")
        os.makedirs(os.path.join(repo, "config"))
        shutil.copyfile(self.mf, os.path.join(repo, "config", "models.json"))
        skill = os.path.join(self.tmp, "installed", "agent-council")
        os.makedirs(os.path.join(skill, "lib"))
        src = os.path.join(repo, "skills", "agent-council")
        if os.name == "nt":  # 模擬 Git Bash 寫入之 /c/... 路徑
            d, rest = os.path.splitdrive(src)
            src = "/" + d[0].lower() + rest.replace("\\", "/")
        with open(os.path.join(skill, self.lib.INSTALL_MARKER), "w", encoding="utf-8") as f:
            f.write(src + "\n")
        fake = os.path.join(skill, "lib", "council.py")
        with mock.patch.object(self.lib, "__file__", fake):
            got = self.lib.models_file_from_marker()
            self.assertEqual(os.path.normcase(os.path.abspath(got)),
                             os.path.normcase(os.path.join(repo, "config", "models.json")))
            os.remove(os.path.join(skill, self.lib.INSTALL_MARKER))
            self.assertIsNone(self.lib.models_file_from_marker())

    def test_repo_models_file_found_and_valid(self):
        # 無任何指定時，自 lib/ 往上找到母倉 config/models.json（本 repo 實檔），三級×四強度皆可解析
        found = self.lib.find_models_file()
        self.assertTrue(found and found.endswith(os.path.join("config", "models.json")), found)
        for t in self.lib.TIERS:
            for e in ("L", "M", "H", "X"):
                self.lib.resolve_tier(t, found, e)

    def test_apply_tier_fill_override_and_missing(self):
        import argparse
        E = self.lib.CouncilError

        def ns(**kw):
            base = dict(tier=None, effort=None, models_file=self.mf, model_c=None, effort_c=None, model_a=None)
            base.update(kw)
            return argparse.Namespace(**base)

        a = ns(tier="S", effort="M", model_a="gemini-x")
        self.assertIn("S 級", self.lib.apply_tier(a))
        self.assertEqual((a.model_c, a.effort_c, a.model_a), ("fable", "medium", "gemini-x"))
        for bad in (ns(model_c="opus"), ns(tier="S"), ns(effort="H", model_c="opus", effort_c="low", model_a="g")):
            with self.assertRaises(E):
                self.lib.apply_tier(bad)
        a = ns(model_c="opus", effort_c="low", model_a="gemini-4-neon-low")  # 舊用法不受影響
        self.assertIsNone(self.lib.apply_tier(a))


class RunLogTest(unittest.TestCase):
    EXPECTED_KEYS = {
        "v", "ts", "id", "tier", "effort", "spec", "drafters", "reviewers", "merger", "models",
        "skipped", "rounds", "calls", "status", "degraded", "duration_s", "exit_code", "error",
    }

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="council-logtest-")
        self.state = os.path.join(self.tmp, "state")
        self.plans = os.path.join(self.tmp, "plans")
        self.work = os.path.join(self.tmp, "work")
        for d in (self.state, self.plans):
            os.makedirs(d)
        self.brief = os.path.join(self.tmp, "brief.md")
        with open(self.brief, "w", encoding="utf-8") as f:
            f.write("題目：測試會審紀錄\n")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def sh(self, args, scen=None, extra_env=None):
        st = tempfile.mkdtemp(dir=self.state)
        env = dict(os.environ,
                   COUNCIL_CLAUDE_BIN=os.path.join(FAKE, "claude" + EXT),
                   COUNCIL_AGY_BIN=os.path.join(FAKE, "agy" + EXT),
                   COUNCIL_CODEX_BIN=os.path.join(FAKE, "codex" + EXT),
                   COUNCIL_GROK_BIN=os.path.join(FAKE, "grok" + EXT),
                   COUNCIL_CLAUDE_PLANS_DIR=self.plans,
                   COUNCIL_DEFAULTS_FILE=os.path.join(self.tmp, "defaults"),
                   COUNCIL_RUNS_FILE=os.path.join(self.tmp, "runs.jsonl"),
                   FAKE_STATE=st,
                   FAKE_SCENARIO=os.path.join(st, "scen.json"))
        if extra_env:
            env.update(extra_env)
        with open(env["FAKE_SCENARIO"], "w", encoding="utf-8") as f:
            json.dump(scen or {"claude": [], "gemini": []}, f, ensure_ascii=False)
        return subprocess.run(["sh", os.path.join(ROOT, "council.sh")] + args, env=env,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              text=True, encoding="utf-8")

    def _converge_scen(self):
        return {
            "claude": [{"out": draft("c")}, {"out": merged("v1")}, quiet(draft("v1"))],
            "gemini": [{"out": draft("g")}, quiet(draft("v1"))],
        }

    def test_converged_and_tier_appends_18_fields(self):
        log_path = os.path.join(self.tmp, "nested", "runs.jsonl")
        r1 = self.sh(["run"] + OK_ARGS + ["--brief", self.brief, "--workdir", self.work, "--id", "t1"],
                     scen=self._converge_scen(), extra_env={"COUNCIL_RUNS_FILE": log_path})
        self.assertEqual(r1.returncode, 0, r1.stderr)
        r2 = self.sh(["run", "--tier", "A", "--effort", "H", "--brief", self.brief, "--workdir", self.work, "--id", "t2"],
                     scen=self._converge_scen(), extra_env={"COUNCIL_RUNS_FILE": log_path})
        self.assertEqual(r2.returncode, 0, r2.stderr)
        lines = [json.loads(ln) for ln in read(log_path).splitlines() if ln.strip()]
        self.assertEqual(len(lines), 2)
        for rec in lines:
            self.assertEqual(set(rec.keys()), self.EXPECTED_KEYS)
            self.assertEqual(rec["v"], 3)
            self.assertEqual((rec["drafters"], rec["reviewers"], rec["merger"], rec["spec"], rec["skipped"]),
                             ("AC", "AC", "C", None, []))
            self.assertIn("合 C=", rec["models"])
            self.assertEqual(rec["status"], "converged")
            self.assertIsNone(rec["degraded"])
            self.assertEqual(rec["exit_code"], 0)
            self.assertIsNone(rec["error"])
        self.assertIsNone(lines[0]["tier"])
        self.assertEqual((lines[1]["tier"], lines[1]["effort"]), ("A", "H"))

    def test_degraded_and_both_failed_logged(self):
        log_path = os.path.join(self.tmp, "fail_runs.jsonl")
        scen_deg = {"claude": [{"out": draft("c")}, {"rc": 1}, {"rc": 1}], "gemini": [{"out": draft("g")}]}
        r1 = self.sh(["run"] + OK_ARGS + ["--brief", self.brief, "--workdir", self.work, "--id", "deg1"],
                     scen=scen_deg, extra_env={"COUNCIL_RUNS_FILE": log_path})
        self.assertEqual(r1.returncode, 0, r1.stderr)

        scen_both = {"claude": [{"rc": 1}, {"rc": 1}], "gemini": [{"rc": 1}, {"rc": 1}]}
        r2 = self.sh(["run"] + OK_ARGS + ["--brief", self.brief, "--workdir", self.work, "--id", "both1"],
                     scen=scen_both, extra_env={"COUNCIL_RUNS_FILE": log_path})
        self.assertEqual(r2.returncode, 3)

        lines = [json.loads(ln) for ln in read(log_path).splitlines() if ln.strip()]
        self.assertEqual(len(lines), 2)
        self.assertEqual((lines[0]["degraded"], lines[0]["exit_code"]), ("claude", 0))
        self.assertEqual((lines[1]["status"], lines[1]["degraded"], lines[1]["exit_code"]), ("failed", "all", 3))
        self.assertTrue(lines[1]["error"])

    def test_non_run_commands_and_disabled_do_not_write(self):
        log_path = os.path.join(self.tmp, "should_not_exist.jsonl")
        for cmd in (["list"], ["defaults"], ["check"] + OK_ARGS,
                    ["run"] + OK_ARGS + ["--brief", os.path.join(self.tmp, "missing.md")]):
            self.sh(cmd, extra_env={"COUNCIL_RUNS_FILE": log_path})
        self.assertFalse(os.path.exists(log_path))

        # Empty COUNCIL_RUNS_FILE disables logging
        r = self.sh(["run"] + OK_ARGS + ["--brief", self.brief, "--workdir", self.work, "--id", "off1"],
                    scen=self._converge_scen(), extra_env={"COUNCIL_RUNS_FILE": ""})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertFalse(os.path.exists(log_path))

    def test_unwritable_log_best_effort_and_unexpected_exception(self):
        # Directory path as log file -> OSError, best-effort rc=0
        dir_as_file = os.path.join(self.tmp, "as_dir")
        os.makedirs(dir_as_file)
        r = self.sh(["run"] + OK_ARGS + ["--brief", self.brief, "--workdir", self.work, "--id", "be1"],
                    scen=self._converge_scen(), extra_env={"COUNCIL_RUNS_FILE": dir_as_file})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("無法寫入會審紀錄", r.stderr)

        # In-process unexpected RuntimeError -> logs status=failed exit_code=1 and propagates
        import importlib.util
        spec = importlib.util.spec_from_file_location("council_lib_exc", os.path.join(ROOT, "lib", "council.py"))
        lib = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(lib)
        exc_log = os.path.join(self.tmp, "exc.jsonl")
        with mock.patch.dict(os.environ, {"COUNCIL_RUNS_FILE": exc_log}), \
             mock.patch.object(lib, "preflight", return_value=None), \
             mock.patch.object(lib.Council, "run", side_effect=RuntimeError("boom")):
            with self.assertRaises(RuntimeError):
                lib.main(["run"] + OK_ARGS + ["--brief", self.brief, "--workdir", self.work, "--id", "exc1"])
        rec = json.loads(read(exc_log).strip())
        self.assertEqual((rec["status"], rec["exit_code"]), ("failed", 1))
        self.assertIn("RuntimeError: boom", rec["error"])


if __name__ == "__main__":
    unittest.main()
