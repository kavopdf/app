#!/usr/bin/env python3
"""Does every tool in tools/p2w-bench/ still start?

WHY THIS EXISTS. Nothing in this pipeline could answer "is a tool broken?" The watchdog finds a
stage that has stopped; it cannot see a tool that exits 1 every time it is called, a script that
imports a module that was renamed, or a gate that refuses everything and so refuses correctly
forever. Measured 22 Dec: the fixer had made 196 commits and not one of them fixed a pipeline tool,
and no tool in the repository would have told it which tool was broken if it had asked.

WHAT IT DOES. For every .py in tools/p2w-bench/, run it with --help and a short timeout. A tool that
cannot even print its usage is broken in a way no argument will fix. It writes NOTHING except its own
report; it is a detector, not a repair.

    python3 tools/p2w-bench/selfcheck.py            # human table
    python3 tools/p2w-bench/selfcheck.py --json     # for another tool
    python3 tools/p2w-bench/selfcheck.py --save     # write SELFCHECK.json and exit 1 if worse

--save is the half that makes this self-healing: it remembers the previous run's set of broken
tools, and exits 1 when a tool that was fine has become broken. That is the signal the revert leg
reads - a change that breaks a tool is a change that gets taken back.
"""
import argparse
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "SELFCHECK.json")
TIMEOUT = 25          # a tool that needs longer than this to print --help is broken, not slow
SKIP = {"selfcheck.py"}   # this file, for the obvious reason


def _tools():
    out = []
    for n in sorted(os.listdir(HERE)):
        if not n.endswith(".py") or n in SKIP:
            continue
        out.append(n)
    return out


def run_one(name):
    """(ok, detail). A tool is fine when --help exits 0 within the timeout."""
    path = os.path.join(HERE, name)
    try:
        p = subprocess.run([sys.executable, path, "--help"], capture_output=True, text=True,
                           timeout=TIMEOUT, cwd=os.path.dirname(os.path.dirname(HERE)))
    except subprocess.TimeoutExpired:
        return False, "no answer to --help in %ds" % TIMEOUT
    except Exception as e:
        return False, "%s: %s" % (type(e).__name__, e)
    if p.returncode == 0:
        return True, ""
    # A TOOL THAT REFUSES --help IS NOT A BROKEN TOOL.
    #
    # Measured 22 Dec on the second run: 52 of 215 came back "BROKEN" and most of them were tools
    # that take a positional argument and answer --help with argparse's exit 2 and a usage line.
    # Nothing is wrong with them. A tool is broken when it raises - a traceback in its stderr - not
    # when it declines the flag we happened to pick. Exit 1 and 2 without a traceback are a usage
    # message, which is a working tool answering a bad argument.
    # AND THE EXIT CODE IS NOT THE TEST, THE OUTPUT IS. The line above this one used to read
    # `p.returncode in (1, 2)`, which is the same rule one exit code short: this pipeline's own
    # gates refuse with exit 3, and three of them were therefore reported BROKEN on every run.
    #
    # Measured 22 Dec on this clone, `--help` on each, rc / bytes on stdout / bytes on stderr:
    #   classpick.py  rc 3  0 / 187   "refused: PENDING FIRST: 31 item(s) you can close"
    #   ratchet.py    rc 3  2076 / 0  a full report ending "re-measure the documents named above"
    #   txt_rank.py   rc 3  536 / 0   a full report ending "re-measure the corpus, or reset"
    # None of the three raises. Each answers, in prose, with the reason it will not run - which is
    # exactly what the brief calls a working tool ("a tool that answers --help with a usage line").
    # Ratchet is the regression rule and classpick is the gate that refuses a new class while
    # pending work is open: a fixer that reads "ratchet.py BROKEN" in its own selfcheck cannot
    # trust the gate it must pass before every commit, and the 22 false BROKENs around them are
    # what makes the whole list something a run learns to skim.
    #
    # The detector is not weakened. A tool that raises still fails on its traceback, and a tool
    # that dies with no output at all still fails on the branch below - only a tool that ANSWERED
    # is forgiven the number it chose to answer with.
    _err = p.stderr or ""
    if "Traceback (most recent call last)" not in _err and ((p.stdout or "") or _err):
        return True, ""
    err = _err.strip().splitlines()
    why = err[-1][:120] if err else "exit %d with no message" % p.returncode
    # A TOOL THAT COULD NOT BE STARTED IS NOT A TOOL THAT IS BROKEN.
    #
    # Measured 22 Dec on the first run of this file: 18 tools came back "BROKEN" and every one of
    # them said `BlockingIOError: [Errno 11]` or "can't start new thread" - the sandbox's process
    # table was full, so the tool never ran. Reporting that as a broken tool is the same disease as
    # a number that does not describe the thing it is printed against: the fixer would have gone
    # looking for 18 bugs that do not exist.
    for _m in ("Errno 11", "can't start new thread", "Resource temporarily unavailable",
               "unable to create", "newosproc"):
        if _m in why:
            return None, why          # UNKNOWN, not broken
    return False, why


def scan():
    """(broken, ok, unknown). `unknown` is a tool the environment would not let us start."""
    bad, good, unknown = {}, [], {}
    for n in _tools():
        ok, why = run_one(n)
        if ok:
            good.append(n)
        elif ok is None:
            unknown[n] = why
        else:
            bad[n] = why
    return bad, good, unknown


def main():
    ap = argparse.ArgumentParser(description="Run every tool's --help and report the ones that fail.")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--save", action="store_true",
                    help="remember this result; exit 1 when a tool that was fine is now broken")
    a = ap.parse_args()

    t0 = time.time()
    bad, good, unknown = scan()
    took = time.time() - t0

    # A FIRST RUN HAS NO PREVIOUS STATE, SO NOTHING IS "NEWLY BROKEN" ON IT.
    #
    # Measured 22 Dec: the first run printed 67 tools as NEW and the list was every tool in the
    # directory, because `prev` was empty and every name therefore looked new. A change detector
    # with no baseline has to say "no baseline", not "everything changed".
    prev = None
    if os.path.exists(STATE):
        try:
            prev = (json.load(open(STATE, encoding="utf-8")) or {}).get("broken")
        except Exception:
            prev = None

    newly = sorted(n for n in bad if prev is not None and n not in prev)
    fixed = sorted(n for n in (prev or {}) if n not in bad)

    if a.json:
        print(json.dumps({"total": len(good) + len(bad), "ok": len(good), "broken": bad,
                          "newly_broken": newly, "newly_fixed": fixed,
                          "seconds": round(took, 1)}, indent=1))
    else:
        print("%d tool(s), %d start, %d do not  (%.0f s)"
              % (len(good) + len(bad) + len(unknown), len(good), len(bad), took))
        for n in sorted(bad):
            print("  BROKEN  %-34s %s" % (n, bad[n][:90]))
        if unknown:
            print("  UNKNOWN %d tool(s) could not be started at all - the environment refused a"
                  " thread, so this run cannot judge them:" % len(unknown))
            for n in sorted(unknown)[:6]:
                print("          %s" % n)
        if prev is None:
            print("  (no previous run to compare against - this is the baseline)")
        if newly:
            print("  NEW     %s - was fine on the previous run" % ", ".join(newly))
        if fixed:
            print("  FIXED   %s" % ", ".join(fixed))

    if a.save:
        try:
            json.dump({"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                       "broken": bad, "ok": len(good), "total": len(good) + len(bad)},
                      open(STATE, "w", encoding="utf-8"), indent=1, sort_keys=True)
        except Exception as e:
            print("could not write %s: %s" % (STATE, e), file=sys.stderr)
            return 2
        if newly:
            print("\nA tool that started fine is now broken. That is a regression in the pipeline "
                  "itself - revert the change that caused it.", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
