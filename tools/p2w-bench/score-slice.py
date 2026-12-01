#!/usr/bin/env python3
"""score-slice.py - score the converted corpus in slices that each fit one 290 s call.

WHY THIS EXISTS
  The commit gate's third leg (regress.py --check) refuses an engine change until
  benchmarks/RANKING.csv was measured on the engine that is in the tree. rank.py is the publisher
  for that table and it is complete and committed - but nothing calls it, and nothing drives the
  measurement it publishes either. So every engine patch dies at leg 3 for want of a caller, not
  for want of a producer.

  A full score is ~43 minutes. `benchmarks/p2w.py --budget 250` is one 250 s slice of it, and the
  platform kills a call at 290-300 s, so a fixer must call it about nine times. Nine hand-written
  invocations, each of which has to be read and parsed to know whether more work remains, is the
  step every run so far has either skipped or mistimed. This is that driver, and it is the same
  shape as corpus-slice.py, which solved the identical problem for conversion:

    * it runs ONE slice, bounded by --budget, and prints what is left;
    * run it repeatedly until it says DONE;
    * it deletes nothing, and it never re-measures a document that already has a result (that is
      p2w.py's own behaviour; --force is the only thing that overrides it);
    * it does NOT publish. Publishing is rank.py's job and rank.py owns every refusal. This tool
      measures and reports; it never writes to benchmarks/.

  The completion signal is p2w.py's own `--status` line - `measured M/W ... remaining R` - read
  with a second, cheap process. It is deliberately not inferred from RANKING.partial.csv, because
  R7 in rank.py already reads that file, and one gate should not be re-implemented in two places.

USAGE
  python3 tools/p2w-bench/score-slice.py            # score as many as fit in 200 s
  python3 tools/p2w-bench/score-slice.py --budget 240
  python3 tools/p2w-bench/score-slice.py --status   # what is left, costs nothing
  python3 tools/p2w-bench/score-slice.py --until-done   # loop in-process (only on a big call)

  The full sequence an engine change needs, after the corpus is converted and stamped:

    python3 tools/p2w-bench/score-slice.py          # repeat until "DONE"
    python3 tools/p2w-bench/rank.py                 # publishes RANKING.csv + STATE.json
    python3 tools/p2w-bench/regress.py --stamp --only docx
    python3 tools/p2w-bench/regress.py --check      # leg 3 must now pass

EXIT 0  more work may remain ("R to go") or the corpus is fully scored ("DONE")
EXIT 1  p2w.py refused (validate/corpus/engine abort) - it says which, and nothing was scored
EXIT 2  the slice overran its own timeout and was killed - some documents were scored, run again
"""
import argparse
import os
import re
import importlib.util
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
P2W = os.path.join(ROOT, "benchmarks", "p2w.py")


def beat(doing):
    """Say the run is alive from inside a slice that can go minutes without printing.

    Same reasoning as corpus-slice.py's beat(): a watchdog cannot tell a long measurement from a
    dead run, and two relay reports have already released a claim on that silence. Every failure is
    swallowed - a beat that cannot be written must never cost a measurement.
    """
    try:
        subprocess.run([sys.executable, os.path.join(HERE, "round.py"),
                        "--heartbeat", "--doing", doing],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=45)
    except Exception:
        pass


REMAIN = re.compile(r"measured\s+(\d+)\s*/\s*(\d+)\s+remaining\s+(\d+)")


def remaining():
    """(measured, want, remaining) from p2w.py's own --status line, or None if it cannot be read.

    --status does no work: it counts PDFs, .docx and result files. It is the same denominator
    rank.py's R6 uses (gate.py's _expected_docs) because it is the same count, and it already
    excludes EXEMPT.json, which is why `remaining` can reach 0 on a corpus with exempt documents.
    """
    try:
        r = subprocess.run([sys.executable, P2W, "--status"], capture_output=True,
                           text=True, timeout=120)
    except Exception:
        return None
    m = REMAIN.search((r.stdout or "") + (r.stderr or ""))
    if not m:
        return None
    return int(m.group(1)), int(m.group(2)), int(m.group(3))


def _changed_only_ok():
    """True when P2W_CHANGED_ONLY may be set safely. Returns (ok, why).

    p2w.py already has a --changed-only path: it reads benchmarks/DOCX-CHANGED.json and scores only
    the documents whose .docx actually moved. It is guarded twice - the manifest must parse, and its
    mtime must be NEWER than the corpus stamp, because a manifest that predates the build describes
    bytes that no longer exist.

    This driver never set it, so a full score always ran: ~43 minutes for 213 documents even when the
    patch touched two. Measured 1 Dec: the guarded row-pitch patch changes w:trHeight on 2 documents
    of 214, and the slot that measured it spent 43 minutes on the other 211.

    WHY THE GUARD IS HERE AND NOT LEFT TO p2w.py. When the manifest is stale, p2w.py logs
    "refusing; run corpus-changed.py --record after the build" and RETURNS - exit 0 having scored
    nothing. This driver decides "DONE" from what it prints and its exit code, so a refusal read as a
    finished pass would let the gate pass on an unmeasured corpus. That is the one failure this whole
    tool exists to prevent, so the manifest is checked here, before the variable is ever set, and any
    doubt falls back to the full score.

    Failing safe: missing file, unreadable JSON, missing stamp, or an older manifest all return False
    and the caller scores everything. The cost of being wrong that way is 43 minutes. The cost of being
    wrong the other way is a commit measured on nothing.
    """
    import json as _j
    man = os.path.join(ROOT, "benchmarks", "DOCX-CHANGED.json")
    # THE STAMP MUST BE THE ONE p2w.py READS, WHICH IS NOT DERIVED FROM THIS FILE'S ROOT.
    #
    # p2w.py:66 sets its own ROOT - /scratch/work/p2w - and DOCX=ROOT+"/out", so its stamp is
    # /scratch/work/p2w/.stamp. This file's ROOT is the REPOSITORY, a different directory. The first
    # version of this guard guessed /scratch/work/p2w/out/.stamp, which does not exist, and then a
    # second guess of dirname(P2W_OUT or ...) landed on /scratch/work/p2w/.stamp - a stamp belonging
    # to whatever corpus happened to be there, not necessarily the one about to be scored.
    #
    # Caught by testing the stale branch against a temporary tree: it returned True, because it was
    # comparing a fresh manifest against an unrelated stamp. A guard that answers about the wrong
    # file is worse than no guard - it passes.
    #
    # So the value is READ FROM p2w.py ITSELF. If that cannot be done, the guard fails safe and the
    # caller does the full score.
    try:
        _spec = importlib.util.spec_from_file_location("_p2w_probe", P2W)
        _p2w = importlib.util.module_from_spec(_spec)
        _spec.loader.exec_module(_p2w)
        stamp = os.path.join(os.path.dirname(_p2w.DOCX.rstrip("/")), ".stamp")
    except Exception as _pe:
        return False, ("could not read p2w.py's DOCX to find its stamp (%s) - scoring everything"
                       % type(_pe).__name__)
    try:
        if not os.path.exists(man):
            return False, "no benchmarks/DOCX-CHANGED.json"
        d = _j.load(open(man, encoding="utf-8"))
        todo = d.get("todo") or []
        if not todo:
            return False, "the manifest lists no changed documents"
        if not os.path.exists(stamp):
            return False, "no corpus stamp to compare the manifest against"
        if os.path.getmtime(man) <= os.path.getmtime(stamp):
            return False, ("the manifest is older than the corpus - it describes bytes that no "
                           "longer exist; run corpus-changed.py --record after the build")
        return True, "%d of %s documents moved since the last record" % (len(todo), d.get("of"))
    except Exception as _e:
        return False, "the manifest could not be read (%s)" % type(_e).__name__


def one_slice(budget, outer):
    """Run one bounded p2w.py --budget pass, beating while it works. Returns p2w's exit code."""
    t0 = time.time()
    _env = dict(os.environ)
    # MEASURE THE TREE THE CORPUS WAS CONVERTED FROM, NOT A CLONE OF COMMITTED HEAD.
    #
    # p2w.py takes its engine source from P2W_ENGINE_SRC and falls back to ROOT/repo - a clone it
    # fetches and checks out to FETCH_HEAD, i.e. committed HEAD with no patch in it. corpus-convert.py
    # has no such indirection: it runs the engine in tools/engine-verify/out, which build-engine.sh
    # writes from the WORKING TREE. So without this line an uncommitted engine change is converted by
    # one engine and scored by another, and p2w.py's own docx() pass then re-converts the corpus from
    # committed HEAD and throws the patch away.
    #
    # Measured 02 Dec: with the two 18_displacement patches in app/ and the corpus converted on engine
    # 3ee9ea38920b2eca, this driver logged "engine -- building from /scratch/work/p2w/repo" and
    # "engine: ok head=521f52a1", then measured 0 new documents in four consecutive slices. The clone
    # was at 521f52a1 with the patch absent (grep of the added guard: 0 hits there, 1 here).
    #
    # An explicit P2W_ENGINE_SRC from the caller still wins - p2w.py has a local-tree path for it and
    # a run may point it elsewhere on purpose.
    _env.setdefault("P2W_ENGINE_SRC", ROOT)
    _ok, _why = _changed_only_ok()
    if _ok:
        _env["P2W_CHANGED_ONLY"] = "1"
        print("  changed-only: %s" % _why)
    else:
        print("  full score: %s" % _why)
    p = subprocess.Popen([sys.executable, P2W, "--budget", str(budget)],
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                         cwd=ROOT, env=_env)
    lines = []
    killed = False
    try:
        while True:
            line = p.stdout.readline()
            if line:
                lines.append(line)
                s = line.strip()
                if s:
                    print("  " + s[:200])
                continue
            if p.poll() is not None:
                break
            if time.time() - t0 > outer:
                p.kill()
                killed = True
                print("  slice overran %d s - killed; the documents already scored are on disk"
                      % outer)
                break
            beat("score-slice: scoring, %d s in" % int(time.time() - t0))
            time.sleep(15)
    finally:
        try:
            p.stdout.close()
        except Exception:
            pass
    rc = p.wait()
    return rc, killed, lines


def from_lines(lines):
    """The last `remaining R` p2w.py printed in this slice, or None.

    p2w.py prints the same status line at the end of every pass, so re-running `--status` in a
    second process costs a whole p2w import (~30-40 s on this pod) for a number that was already on
    the wire. Measured 29 Nov: that redundant call is what pushed a 60 s slice past its caller's
    wall and swallowed the completion line. Read the slice's own output first.
    """
    for line in reversed(lines):
        m = REMAIN.search(line)
        if m:
            return int(m.group(1)), int(m.group(2)), int(m.group(3))
    return None


def main(argv):
    # A slice is frequently killed by the caller's own wall (or by the platform at 290 s). Python
    # buffers stdout when it is piped, so every line this tool printed was lost on the kill and the
    # call read as a silent no-op - measured 29 Nov, the first real slice printed nothing at all.
    try:
        sys.stdout.reconfigure(line_buffering=True)
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=int, default=200,
                    help="seconds p2w.py may spend scoring (default 200, leaving room under 300)")
    ap.add_argument("--outer", type=int, default=275,
                    help="hard wall for the whole slice; p2w is killed past it (default 275)")
    ap.add_argument("--status", action="store_true", help="report what is left, cost nothing")
    ap.add_argument("--until-done", action="store_true",
                    help="loop in-process - only when the caller knows it has a big budget")
    a = ap.parse_args(argv)

    st = remaining()
    if st is None:
        print("score-slice: p2w.py --status could not be read - nothing measured")
        return 1
    measured, want, left = st
    if a.status:
        print("  scored %d/%d, %d to go" % (measured, want, left))
        return 0
    if left == 0:
        print("  DONE - %d/%d scored. Next: python3 tools/p2w-bench/rank.py" % (measured, want))
        return 0

    print("  scored %d/%d, %d to go - one slice of %d s" % (measured, want, left, a.budget))
    rounds = 0
    while True:
        rounds += 1
        beat("score-slice: slice %d starting, %d to go" % (rounds, left))
        rc, killed, lines = one_slice(a.budget, a.outer)
        if rc == 3:
            print("  p2w.py ABORTED on its own validate/corpus/engine check - see the lines above")
            return 1
        st = from_lines(lines) or remaining()
        if st is None:
            print("  score-slice: p2w.py printed no status line and --status is unreadable")
            return 1
        measured, want, left = st
        if left == 0:
            print("  DONE - %d/%d scored. Next: python3 tools/p2w-bench/rank.py"
                  % (measured, want))
            return 0
        if killed:
            print("  %d to go - the slice was killed, run this again" % left)
            return 2
        if not a.until_done:
            print("  %d to go - run this again" % left)
            return 0
        print("  %d to go - next slice" % left)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
