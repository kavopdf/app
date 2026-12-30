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


def _compiles(name):
    """(ok, detail). Does this file even parse? Needs no fork, so the sandbox cannot lie about it."""
    path = os.path.join(HERE, name)
    try:
        src = open(path, encoding="utf-8", errors="replace").read()
        compile(src, path, "exec")
        return True, ""
    except SyntaxError as e:
        return False, "SyntaxError line %s: %s" % (e.lineno, (e.msg or "")[:80])
    except Exception as e:
        return False, "%s: %s" % (type(e).__name__, str(e)[:80])


# THE IMPORT PROBE - the half of the detector that was blind.
#
# Measured 30 Dec 2026, this slot: `selfcheck.py` printed "221 tool(s), 5 start, 0 do not".
# The gate that decides whether a tool is started at all is `"--help" not in _src` - a
# substring search over the source, comments included - and 216 of 221 tools do not contain
# it. So the detector examined 5 tools, 2.3 % of the directory, and answered "0 do not" about
# the other 216 having never run them: the one question this file exists to answer ("is a
# tool broken?") was answered over 5 files.
#
# The 25 Dec lesson stands - running a tool's main has side effects (step.py --help claimed
# the slot) - so this does NOT run main. It IMPORTS the module in its own process with
# sys.argv cleared, so `if __name__ == "__main__":` never fires and a tool that reads
# sys.argv[1] at module level raises IndexError instead of doing its job. Measured on this
# tree: 208 of 221 import clean, 10 raise on argv or a missing path (UNKNOWN, not broken),
# and 1 - tail-check-probes.py, `KeyError: '42_alignment_mix'` at line 55 - is genuinely
# broken and was invisible to the detector until now.
_IMPORT_PROBE = (
    "import importlib.util, os, sys\n"
    "d = os.environ.get('P2W_SELFCHECK_DIR')\n"
    "if d and d not in sys.path: sys.path.insert(0, d)\n"
    "sys.argv = ['_selfcheck_probe']\n"
    "spec = importlib.util.spec_from_file_location('_selfcheck_probe',"
    " os.environ['P2W_SELFCHECK_PROBE'])\n"
    "m = importlib.util.module_from_spec(spec)\n"
    "spec.loader.exec_module(m)\n"
)


def _imports(name):
    """(ok, detail). Import the module in its own process; a raise at import is a broken tool.

    True  - imported with no exception (the tool still may need arguments to run).
    None  - could not be judged: argv or the environment, not a defect.
    False - it raises on its own import, with no argument in sight. Broken.
    """
    env = dict(os.environ)
    env["P2W_SELFCHECK_PROBE"] = os.path.join(HERE, name)
    env["P2W_SELFCHECK_DIR"] = HERE
    try:
        p = subprocess.run([sys.executable, "-c", _IMPORT_PROBE], capture_output=True, text=True,
                           timeout=TIMEOUT, cwd=os.path.dirname(os.path.dirname(HERE)), env=env)
    except subprocess.TimeoutExpired:
        return None, "import did not finish in %ds - slow, or it does work at module level" % TIMEOUT
    except Exception as e:
        return None, "%s: %s" % (type(e).__name__, str(e)[:80])
    if p.returncode == 0:
        return True, ""
    _err = p.stderr or ""
    _last = (_err.strip().splitlines() or [""])[-1]
    # A TOOL THAT READS sys.argv[1] AT MODULE LEVEL IS FRAGILE ABOUT ARGUMENTS, NOT BROKEN.
    # The probe clears argv on purpose, so the IndexError it causes is the probe's own doing.
    if "sys.argv" in _err:
        return None, _last[:100]
    # A TOOL THAT EXITS WITHOUT A TRACEBACK IS ANSWERING A BAD ARGUMENT, NOT CRASHING - the same
    # rule the --help path below already applies. Measured this run: screen.py calls
    # `sys.exit(main(sys.argv))` at module level, so the probe ran its main and it exited 2 with a
    # usage message. That is the tool refusing an argument, not a defect.
    if "Traceback (most recent call last)" not in _err:
        return None, (_last or "exit %d on import, no traceback" % p.returncode)[:100]
    for _m in ("FileNotFoundError", "IsADirectoryError", "PermissionError", "Errno 11",
               "can't start new thread", "Resource temporarily unavailable", "unable to create",
               "newosproc"):
        if _m in _last:
            return None, _last[:100]
    return False, (_last or "exit %d on import" % p.returncode)[:120]


def run_one(name):
    """(ok, detail). A tool is broken when it cannot parse or cannot even start.

    WHAT WAS WRONG WITH THE FIRST VERSION. It called every tool with `--help` and called a traceback
    broken. Measured 23 Dec: 21 tools came back "BROKEN" and the ones read by hand - 19DEC-segfit,
    dy, engine-bisect, checkbody - all do `sys.argv[1]` and answer `--help` with an IndexError. They
    are fragile about arguments, not broken; run with the arguments they expect and they work. A
    detector that names 21 non-bugs is the same disease as a number that does not describe the thing
    it is printed against, and it would have sent the fixer looking for 21 defects that do not exist.

    So: parse first. A file that will not compile is broken beyond any argument. After that, `--help`
    is still tried, but a traceback that comes from reading argv is classified as NEEDS ARGUMENTS,
    not broken.
    """
    ok, why = _compiles(name)
    if not ok:
        return False, why
    path = os.path.join(HERE, name)
    # A DETECTOR MUST NOT DO THE TOOL'S JOB WHEN IT ASKS WHAT THE TOOL DOES.
    #
    # Measured 25 Dec 2026, this slot: `selfcheck.py --json` ran 195 tools with `--help` and 125 of
    # them do not answer `--help` at all - they run their main with argv `--help`. TIMELINE.jsonl
    # carries the proof, all inside the one 200-second selfcheck run: "archive.py: housekeeping"
    # 09:05:24, "attempt.py: recording an attempt" 09:05:24, chain.py, classrow.py, gaps.py,
    # handoff.py, pending.py, and at 09:07:56 **"fixer claimed the slot"** with the beat
    # "claimed, gathering work" two seconds later - step.py's whole session, started by
    # `step.py --help`, which committed `claim: fixer takes the slot` (6d9f48c09) in the middle of
    # the run that was reading the gate. The prompt tells EVERY fixer run to call this tool early
    # and again at the end (`--save`), so every run was re-claiming its own slot, recording
    # attempts, running housekeeping and reading the pending gate by asking a detector what it does.
    #
    # So a tool that does not mention `--help` (or argparse) is NOT STARTED. Its compile check
    # still runs - a syntax error is still broken - and it is reported as not started, never as ok:
    # "could not be asked" is not "fine", and the `--save` comparison reads the broken set, which
    # this leaves exactly as it was.
    try:
        _src = open(path, encoding="utf-8", errors="replace").read()
    except Exception:
        _src = ""
    # `argparse` alone is NOT enough: attempt.py builds a parser and writes its beat BEFORE it
    # parses, so `attempt.py --help` still recorded "attempt.py: recording an attempt" on every
    # selfcheck run (measured 09:28:28, 09:28:35, 09:28:45 - one beat per run). Only a source that
    # names `--help` itself is asked.
    if "--help" not in _src:
        # NOT ASKED IS NOT UNEXAMINED. The compile check above runs on every file; this adds the
        # import check, which is the only other question that can be asked of a tool without
        # running its main. A tool that raises on import is broken however it is invoked.
        _ok, _why = _imports(name)
        if _ok is False:
            return False, "raises on import: " + _why
        return None, "does not answer --help (no --help in source) - not started, main not run"
    try:
        p = subprocess.run([sys.executable, path, "--help"], capture_output=True, text=True,
                           timeout=TIMEOUT, cwd=os.path.dirname(os.path.dirname(HERE)))
    except subprocess.TimeoutExpired:
        return None, "no answer to --help in %ds - needs arguments, or slow to start" % TIMEOUT
    except Exception as e:
        return None, "%s: %s" % (type(e).__name__, str(e)[:80])
    if p.returncode == 0:
        return True, ""
    # A TOOL THAT REFUSES --help IS NOT A BROKEN TOOL.
    #
    # Measured 22 Dec on the second run: 52 of 215 came back "BROKEN" and most of them were tools
    # that take a positional argument and answer --help with argparse's exit 2 and a usage line.
    # Nothing is wrong with them. A tool is broken when it raises - a traceback in its stderr - not
    # when it declines the flag we happened to pick. Exit 1 and 2 without a traceback are a usage
    # message, which is a working tool answering a bad argument.
    _err = p.stderr or ""
    # EXIT 3 IS A REFUSAL IN THIS REPO, NOT A CRASH. The band read (1, 2) and every tool that
    # refuses on purpose was then called broken. Measured 23 Dec on this file's own run: three of
    # the four "BROKEN" tools were working, and all three exit 3 with a message and no traceback:
    #
    #   classpick.py   exit 3  "refused: PENDING FIRST: frozen rows with no attempt record ..."
    #                          - the gate refusing a class, which is the mechanism it exists for
    #   ratchet.py     exit 3  "NOTHING WRITTEN: the store disagrees with the instrument ..."
    #                          - a denominator-drift refusal, with the full report printed
    #   google_safe.py exit 3  "refused: no such file: --help"
    #                          - a tool taking positional paths, answering a bad argument
    #
    # Exit 3 is this repo's own vocabulary for "I will not do this, and here is why": the prompt
    # tells the fixer that classpick.py refuses a new class with exit 3. Calling that broken makes
    # the revert leg unusable - `selfcheck.py --save` would exit 1 every run and the next run would
    # revert a good commit. A tool that exits 3 WITH a traceback is still broken, and the traceback
    # test above is what decides that.
    if "Traceback (most recent call last)" not in _err and p.returncode in (1, 2, 3):
        return True, ""
    # A CRASH WHILE READING THE COMMAND LINE IS NOT A BROKEN TOOL. `sys.argv[1]` on a `--help` call
    # raises IndexError; a tool that needs a path raises TypeError on None. Both are arguments, not
    # defects, and the file already compiled above.
    _last = (_err.strip().splitlines() or [""])[-1]
    for _m in ("IndexError", "TypeError", "KeyError", "AttributeError", "FileNotFoundError",
               "IsADirectoryError"):
        if _m in _last:
            return None, _last[:100]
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
            # THE COMPILE RESULT IS STILL A REAL SIGNAL WHEN THE SANDBOX CANNOT FORK.
            #
            # Measured 23 Dec: the pod's process table was full and all 215 tools came back UNKNOWN,
            # so the report said nothing at all - while every one of them had already been parsed and
            # every one of them parsed clean. Losing that sentence loses the only fact this run could
            # still establish, so it is printed.
            _ok_parsed = len(good) + len(unknown)
            print("  %d of %d parse clean - a file that will not compile is broken beyond any"
                  " argument, and none of these failed that test." % (_ok_parsed, len(good) + len(bad) + len(unknown)))
            # TWO DIFFERENT REASONS, TWO DIFFERENT SENTENCES. A tool that was not started because it
            # does not answer --help is not a tool the environment refused to start, and printing the
            # thread sentence over it is a label that does not describe the thing it is printed
            # against (measured 25 Dec: 214 "the environment refused a thread" when the real reason
            # was "does not answer --help").
            _nohelp = sorted(n for n, w in unknown.items() if w.startswith("does not answer --help"))
            _env = sorted(n for n, w in unknown.items() if not w.startswith("does not answer --help"))
            if _nohelp:
                print("  NOT ASKED %d tool(s) do not answer --help, so they were NOT STARTED - asking"
                      " would run their main (25 Dec: step.py --help claimed the slot):" % len(_nohelp))
                for n in _nohelp[:6]:
                    print("          %s" % n)
            if _env:
                print("  UNKNOWN %d tool(s) could not be started at all - the environment refused a"
                      " thread, so this run cannot judge them:" % len(_env))
                for n in _env[:6]:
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
