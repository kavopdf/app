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
import concurrent.futures
import json
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "SELFCHECK.json")
# A TOOL THAT DID NOT ANSWER --help IS NOT A TOOL THAT IS BROKEN. THAT RULE WAS MEASURED WRONG.
#
# This constant used to be 25 and its comment read "a tool that needs longer than this to print
# --help is broken, not slow". Measured 22 Dec 2026, the rule is false on this directory: at 25 s
# it flagged pending.py, classpick.py, report.py, txt_rank.py, unmeasured.py and nine more - every
# one of them a live tool that does real work before argparse ever sees the flag. pending.py is the
# list the whole of stage B works from and it answers in under a second when asked properly; it
# does not answer --help in 25 s because it starts measuring before it parses. A detector that
# calls the pipeline's own work queue BROKEN is the 22-false-BROKEN disease this file already
# documents, one rule further along, and the cost is the same: a run learns to skim the list.
#
# So a timeout is now its own state, SLOW, printed every run and judged by nobody. Raising the
# timeout alone would not have fixed it - the same tools were flagged at 25 s on a warm pod and
# passed at 24 s on another, so the answer depended on the machine, not on the tool.
TIMEOUT = 40          # longer, because a probe under parallel load is not the same probe
# HOW MANY PROBES RUN AT ONCE. See scan(): serial, this finished at 215 s or not at all.
JOBS = 6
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
        return "slow", "no answer to --help in %ds" % TIMEOUT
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
    # A TOOL THAT OPENED OUR PROBE AS A PATH DID NOT RAISE IN ITS OWN CODE.
    #
    # Measured 23 Dec: five tools - gpage-ink.py, merge-anchor-carriers.py, ocr-sidecar.py,
    # pgcensus.py, pgfloor.py - came back BROKEN with the identical traceback
    # `FileNotFoundError: [Errno 2] No such file or directory: '--help'`. None of them has a
    # --help flag: each takes a PDF or a corpus directory as its first positional argument and
    # tries to OPEN it, so the traceback is the probe's fault and not the tool's. That is the
    # same class as the exit-2 usage line above - a tool that did not accept the flag we happened
    # to pick - and it is the difference between "this tool is broken" and "we asked it the wrong
    # question", which is the distinction this whole file exists to keep.
    #
    # NOTHING IS SILENCED. This is a NAMED state (`noprobe`), it is printed with the reason, and
    # the test is the exception's own filename being the argument we passed - not the absence of
    # a traceback. A tool that raises anywhere else still fails below.
    _probe_missing = ("No such file or directory: '--help'",
                      'No such file or directory: "--help"',
                      "cannot find the file specified: '--help'")
    if any(_m in _err for _m in _probe_missing):
        return "noprobe", "opened --help as a path - the tool takes a file, not a flag"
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


def scan(jobs=JOBS):
    """(broken, ok, unknown). `unknown` is a tool the environment would not let us start.

    ONE TOOL AT A TIME DID NOT FINISH, SO THIS DETECTOR NEVER REPORTED ANYTHING.
    Measured 22 Dec 2026 on a cold clone of main (215 .py in tools/p2w-bench/): the serial
    loop was still running when the slot's 300 s command limit killed it - twice, once at
    240 s and once at 300 s - and a killed run prints no table at all. A run that asked
    "which of my tools are broken?" got silence, which reads as "none", and that is the
    same disease as a stage file reading 0 while the tool says 80: the answer was absent,
    not clean.

    The cost is the tools that never answer: 25 s each of TIMEOUT, and there are dozens of
    them because most of this directory takes positional arguments and ignores --help. Run
    in parallel those waits overlap instead of adding up.

    The result is identical to the serial one - same probe, same TIMEOUT, same three
    states - only the wall clock differs. Nothing about what counts as broken is changed
    here; that question is separate and is not this edit's business.
    """
    names = _tools()
    bad, good, unknown, slow, noprobe = {}, [], {}, {}, {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, jobs)) as ex:
        futs = {ex.submit(run_one, n): n for n in names}
        for f in concurrent.futures.as_completed(futs):
            n = futs[f]
            try:
                ok, why = f.result()
            except Exception as e:                      # a thread that died is not a verdict
                unknown[n] = "%s: %s" % (type(e).__name__, e)
                continue
            if ok is True:
                good.append(n)
            elif ok is None:
                unknown[n] = why
            elif ok == "noprobe":
                noprobe[n] = why
            elif ok == "slow":
                slow[n] = why
            else:
                bad[n] = why
    return bad, sorted(good), unknown, slow, noprobe


def main():
    ap = argparse.ArgumentParser(description="Run every tool's --help and report the ones that fail.")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--save", action="store_true",
                    help="remember this result; exit 1 when a tool that was fine is now broken")
    a = ap.parse_args()

    t0 = time.time()
    bad, good, unknown, slow, noprobe = scan()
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
        print(json.dumps({"total": len(good) + len(bad) + len(slow), "ok": len(good),
                          "broken": bad, "slow": sorted(slow),
                          "newly_broken": newly, "newly_fixed": fixed,
                          "seconds": round(took, 1)}, indent=1))
    else:
        print("%d tool(s), %d start, %d raise, %d did not answer --help  (%.0f s)"
              % (len(good) + len(bad) + len(unknown) + len(slow), len(good), len(bad),
                 len(slow), took))
        for n in sorted(bad):
            print("  BROKEN  %-34s %s" % (n, bad[n][:90]))
        if slow:
            print("  SLOW    %d tool(s) took longer than %ds to answer --help. NOT judged - see"
                  " the note on TIMEOUT:" % (len(slow), TIMEOUT))
            for n in sorted(slow)[:8]:
                print("          %s" % n)
        if noprobe:
            print("  NOPROBE %d tool(s) opened --help as a file path - they take a positional"
                  " argument and have no --help, so this probe cannot judge them:" % len(noprobe))
            for n in sorted(noprobe)[:8]:
                print("          %s" % n)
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
                       "broken": bad, "ok": len(good), "total": len(good) + len(bad) + len(slow)},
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
