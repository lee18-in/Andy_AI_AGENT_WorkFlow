#!/usr/bin/env python3
"""Unified concise test runner for Andy_AI_AGENT_WorkFlow (P3).

Runs up to 5 suites (sync, skills, council, hooks, e2e), printing 1 line per
passing suite and concise failure excerpts on failure (use --verbose for full
output).

Exit codes:
  0  All selected suites passed (or --allow-skip with 0 failures)
  1  One or more suites failed
  2  CLI argument / unknown suite / missing repo error
  4  0 failures, but >=1 suite skipped (e.g., no POSIX sh on Windows)
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True

SUITE_ORDER = ("sync", "skills", "council", "hooks", "e2e")
RE_ANSI = re.compile(r"\x1b\[[0-9;]*m")


def configure_utf8_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except OSError:
                pass


def find_posix_sh() -> str | None:
    if "RUN_TESTS_SH" in os.environ:
        val = os.environ.get("RUN_TESTS_SH", "").strip()
        return val or None
    native = shutil.which("sh")
    if native:
        return native
    if os.name == "nt":
        candidates: list[Path] = []
        git_exe = shutil.which("git")
        if git_exe:
            git_root = Path(git_exe).resolve().parent.parent
            candidates.extend([git_root / "bin" / "sh.exe", git_root / "usr" / "bin" / "sh.exe"])
        candidates.extend(
            [
                Path(r"C:\Program Files\Git\bin\sh.exe"),
                Path(r"C:\Program Files\Git\usr\bin\sh.exe"),
            ]
        )
        for cand in candidates:
            if cand.is_file():
                return str(cand)
    return None


def _strip_ansi(text: str) -> str:
    return RE_ANSI.sub("", text)


def _summarize_suite(name: str, rc: int, out: str) -> str:
    clean = _strip_ansi(out)
    if name == "sync":
        oks = len(re.findall(r"^\[OK\]", clean, re.M))
        drifts = len(re.findall(r"^\[DRIFT\]", clean, re.M))
        if rc == 0:
            return f"{oks}/{oks} OK"
        return f"{drifts} DRIFT, rc={rc}"
    if name in ("skills", "council"):
        m_ran = re.search(r"Ran (\d+) tests?", clean)
        n = m_ran.group(1) if m_ran else "?"
        m_sk = re.search(r"skipped=(\d+)", clean)
        sk = f", skipped={m_sk.group(1)}" if m_sk else ""
        if rc == 0:
            return f"{n} OK{sk}"
        m_fl = re.search(r"failures=(\d+)", clean)
        m_er = re.search(r"errors=(\d+)", clean)
        f_cnt = m_fl.group(1) if m_fl else "0"
        e_cnt = m_er.group(1) if m_er else "0"
        return f"{n} ran (failures={f_cnt}, errors={e_cnt}{sk})"
    if name == "hooks":
        m = re.search(r"通過\s*(\d+)\s*項，失敗\s*(\d+)\s*項", clean)
        skips = len(re.findall(r"^[ \t]*SKIP[ \t]+", clean, re.M))
        sk = f", {skips} SKIP" if skips else ""
        if m:
            return f"{m.group(1)} PASS, {m.group(2)} FAIL{sk}"
        return f"rc={rc}{sk}"
    if name == "e2e":
        mp = re.search(r"^PASS:\s*(\d+)", clean, re.M)
        mf = re.search(r"^FAIL:\s*(\d+)", clean, re.M)
        if mp and mf:
            return f"{mp.group(1)} PASS, {mf.group(1)} FAIL"
        return f"rc={rc}"
    return f"rc={rc}"


def _extract_failures(name: str, out: str) -> list[str]:
    clean = _strip_ansi(out)
    lines = clean.splitlines()
    picked: list[str] = []
    if name == "sync":
        picked = [ln for ln in lines if ln.startswith(("[DRIFT]", "錯誤："))]
    elif name in ("skills", "council"):
        # Extract blocks starting with ====== followed by FAIL:/ERROR:
        i = 0
        while i < len(lines):
            if lines[i].startswith("======") and i + 1 < len(lines) and (
                lines[i + 1].startswith(("FAIL:", "ERROR:"))
            ):
                blk: list[str] = [lines[i]]
                i += 1
                while i < len(lines) and not lines[i].startswith(("======", "------\n")):
                    if lines[i].startswith("----------------------------------------------------------------------") and len(blk) > 3:
                        break
                    blk.append(lines[i])
                    if len(blk) >= 40:
                        blk.append("... (truncated; pass --verbose for full output)")
                        break
                    i += 1
                picked.extend(blk)
                continue
            i += 1
    elif name in ("hooks", "e2e"):
        i = 0
        while i < len(lines):
            if re.match(r"^[ \t]*FAIL[ \t]+", lines[i]):
                picked.append(lines[i])
                i += 1
                while i < len(lines) and (lines[i].startswith(("    ", "\t")) or not lines[i].strip()):
                    if lines[i].strip():
                        picked.append(lines[i])
                    i += 1
                continue
            i += 1
    if not picked:
        tail = lines[-40:] if len(lines) > 40 else lines
        picked = tail + ["(fallback tail; pass --verbose for full output)"]
    return picked


def build_suites(repo: Path, sh_exe: str | None) -> dict[str, tuple[list[str] | None, Path]]:
    py = sys.executable
    return {
        "sync": ([sh_exe, "scripts/sync_skills.sh", "--check"] if sh_exe else None, repo),
        "skills": ([py, "tests/test_skills.py", "-v"], repo),
        "council": ([py, "-m", "unittest", "discover", "-s", "tests", "-v"], repo / "Model_Council"),
        "hooks": ([sh_exe, "tests/run_hook_tests.sh"] if sh_exe else None, repo),
        "e2e": ([sh_exe, "tests/run_e2e_playbook_tests.sh"] if sh_exe else None, repo),
    }


def main() -> int:
    configure_utf8_stdio()
    parser = argparse.ArgumentParser(description="Unified concise test runner.")
    parser.add_argument(
        "--only",
        default="",
        help=f"Comma-separated subset of suites: {','.join(SUITE_ORDER)}",
    )
    parser.add_argument("--verbose", "-v", action="store_true", help="Print full suite output")
    parser.add_argument("--allow-skip", action="store_true", help="Exit 0 even if suites skipped")
    parser.add_argument("--timeout", type=int, default=600, help="Per-suite timeout in seconds")
    parser.add_argument("--repo", default="", help="Override repo root (for testing)")
    args = parser.parse_args()

    repo = Path(args.repo).resolve() if args.repo else Path(__file__).resolve().parent.parent
    if not repo.is_dir():
        print(f"ERROR: repo directory not found: {repo}", file=sys.stderr)
        return 2

    if args.only:
        selected = [s.strip() for s in args.only.split(",") if s.strip()]
        bad = [s for s in selected if s not in SUITE_ORDER]
        if bad or not selected:
            print(f"ERROR: unknown suite(s): {','.join(bad) or '<empty>'}", file=sys.stderr)
            return 2
    else:
        selected = list(SUITE_ORDER)

    sh_exe = find_posix_sh()
    env = os.environ.copy()
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["PYTHONUTF8"] = "1"
    if sh_exe:
        sh_dir = str(Path(sh_exe).resolve().parent)
        cur_path = env.get("PATH", "")
        if sh_dir not in cur_path.split(os.pathsep):
            env["PATH"] = sh_dir + os.pathsep + cur_path

    suites = build_suites(repo, sh_exe)
    passed = 0
    failed = 0
    skipped = 0
    t_all = time.monotonic()

    for name in selected:
        argv, cwd = suites[name]
        if argv is None:
            skipped += 1
            print(f"[SKIP] {name:8s} no POSIX sh")
            continue
        if not cwd.is_dir():
            failed += 1
            print(f"[FAIL] {name:8s} missing dir: {cwd}")
            continue

        t0 = time.monotonic()
        try:
            proc = subprocess.run(
                argv,
                cwd=str(cwd),
                env=env,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=args.timeout,
                check=False,
            )
            rc = proc.returncode
            out = proc.stdout or ""
        except subprocess.TimeoutExpired as exc:
            rc = 124
            raw_out = exc.stdout or ""
            if isinstance(raw_out, bytes):
                raw_out = raw_out.decode("utf-8", errors="replace")
            out = raw_out + f"\nTIMEOUT after {args.timeout}s\n"
        except OSError as exc:
            rc = 127
            out = f"OSError: {exc}\n"

        dt = time.monotonic() - t0
        summary = _summarize_suite(name, rc, out)
        if args.verbose:
            print(f"=== {name} ({dt:.1f}s, rc={rc}) ===")
            print(out, end="" if out.endswith("\n") else "\n")
        if rc == 0:
            passed += 1
            print(f"[PASS] {name:8s} {summary} ({dt:.1f}s)")
        else:
            failed += 1
            print(f"[FAIL] {name:8s} {summary} ({dt:.1f}s)")
            if not args.verbose:
                for ln in _extract_failures(name, out):
                    print(f"  {ln}")

    total_dt = time.monotonic() - t_all
    tag = "FAIL" if failed else ("INCOMPLETE" if skipped else "OK")
    print(
        f"--- {tag}: {passed} PASS, {failed} FAIL, {skipped} SKIP ({total_dt:.1f}s) ---"
    )
    if failed > 0:
        return 1
    if skipped > 0 and not args.allow_skip:
        return 4
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
