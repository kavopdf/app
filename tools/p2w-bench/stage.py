#!/usr/bin/env python3
"""stage.py - the one file every cron reads to know what to do next.

FIVE CRONS RUN ON THE SAME REPOSITORY and until now each one decided for itself what phase it was in.
The baseline measured with LibreOffice, the classifier classified that table, the fixer fixed against
it, and a fifth cron measures the same documents through Google - and nothing in any of them said
which of those numbers the work should be aimed at. That is how a pipeline spends a month and never
converges.

This is the coordination point. One state file, written by whichever cron finished a stage, read by
every other cron before it does anything:

    python3 tools/p2w-bench/stage.py            # what stage are we in, and what is next
    python3 tools/p2w-bench/stage.py --set <s>  # advance, only if the condition holds

STAGES, in order. A stage is not left until its exit condition is measured, never asserted.

    measure-google   Google has a result for fewer than all documents. gverify.py measures 20 a run.
                     exit: measured == total
    matrix           Both renders must exist for every measured document, so the capability table can
                     say which checks Google fails and LibreOffice passes - the pair that names a
                     construct. gverify.py --lo fills the LibreOffice half.
                     exit: lo == measured
    classify         The classifier groups the Google failures into classes.
                     exit: DEFECT-CLASSES has a row for every failing document
    fix              The fixer takes ONE class at a time, smallest first, and changes the engine only
                     where a measurement says the change helps.
                     exit: no class left with an open document
    ship             Every round is finished and nothing has been published for this corpus.

WHAT THIS DELIBERATELY DOES NOT DO. It does not decide anything a measurement can decide. It does not
carry a list of classes, a list of documents or a list of checks - all three come from the results. It
only records which stage the evidence says we are in, so that five crons do not disagree about it.
"""
import argparse, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
STATE = os.path.join(HERE, "STAGE.json")
GVERIFY = os.path.join(ROOT, "benchmarks", "gverify")
CORPUS = "/scratch/work/p2w/corpus"
RANKING = os.path.join(ROOT, "benchmarks", "RANKING.csv")

ORDER = ["measure-google", "matrix", "classify", "fix", "ship"]


def _json(p, default=None):
    try:
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def _save(d):
    with open(STATE, "w", encoding="utf-8") as f:
        json.dump(d, f, indent=1)


def _corpus_names():
    """The documents that exist. The corpus is whatever is on disk, never a number written down.

    BUT THE DISK IS NOT THE CORPUS ON A FRESH POD. Measured 03 Dec: `/scratch/work/p2w/corpus` held
    213 PDFs because 31 of the 244 are release assets a fresh sandbox has not fetched yet, so this
    printed "corpus: 213 documents" while `benchmarks/corpus-manifest.txt` held 244 and 244 had been
    measured through Google. `done < total` was already false so the stage still read `fix`, but the
    line the gverify report copies its corpus number from said 213 - the same 213/244 contradiction
    this pipeline keeps having to fix, in the one tool every cron reads first.

    The manifest is the single source of truth for the corpus (measure_gate.py already reads it that
    way). Disk is used only to add a document the manifest does not know about yet, never to drop one.
    """
    man = []
    for d in (ROOT, os.path.join(ROOT, "benchmarks"), HERE):
        f = os.path.join(d, "corpus-manifest.txt")
        if os.path.exists(f):
            man = [l.strip() for l in open(f, encoding="utf-8") if l.strip()]
            if man:
                break
    on_disk = []
    if os.path.isdir(CORPUS):
        on_disk = [f[:-4] for f in os.listdir(CORPUS) if f.endswith(".pdf")]
    if man:
        # Union: the manifest decides the population, disk can only add something new.
        return sorted(set(man) | set(on_disk))
    if on_disk:
        return sorted(on_disk)
    # A cron sandbox starts empty; fall back to the committed table, which lists the same documents.
    try:
        import csv
        with open(RANKING, encoding="utf-8") as f:
            return sorted(r["document"] for r in csv.DictReader(f) if r.get("document"))
    except Exception:
        return []


def measured():
    """How many documents have a Google result OF THIS ENGINE, and how many were refused rather than scored.

    A FILE ON DISK IS NOT A MEASUREMENT. This counted every .json in the directory, so once all 213
    existed it reported "measured: 213 through Google" while only 82 carried the engine on HEAD - the
    stage read `fix` on a measurement that was two engine commits old, and the pending list could not
    see the staleness at all because nothing here ever asked which engine a result was taken on.

    `gverify._done()` already answers exactly this question, engine stamp and abbreviation length and
    page_count_refused all handled, and `--plan` has used it since 21 Nov. Two answers to one question
    is how the 22 Nov "0 verified" report happened, so this calls the one that exists.
    """
    if not os.path.isdir(GVERIFY):
        return 0, 0
    try:
        import gverify as _g
        done = _g._done()
    except Exception:
        return 0, 0
    refused = 0
    for name in done:
        d = _json(os.path.join(GVERIFY, name + ".json"), {})
        if d.get("status") == "page_count_refused":
            refused += 1
    return len(done) - refused, refused


def _last_commit(rel):
    """Unix time of the last commit that touched `rel`, or 0 when git cannot say.

    NOT mtime. A fresh clone stamps every file with the checkout time, so on any
    sandbox that starts from `git clone` two files' mtimes differ by whatever order
    tar happened to unpack them in. Measured 21 Nov: benchmarks/DEFECT-CLASSES.md
    read 05:47:52 against gverify's newest 05:47:53 - one second apart, decided by
    extraction order, and therefore a coin flip that landed on `classify` on every
    single run. Three watchdog passes blamed the classifier cron for it.

    A commit timestamp is real history and survives the clone. It is the only clock
    in this repository that means the same thing on every sandbox.
    """
    try:
        out = subprocess.run(["git", "-C", ROOT, "log", "-1", "--format=%ct", "--", rel],
                             capture_output=True, text=True, timeout=30)
        return int((out.stdout or "").strip() or 0)
    except Exception:
        return 0


def failing():
    """Documents with at least one failing check, from the Google results."""
    out = []
    if not os.path.isdir(GVERIFY):
        return out
    for f in sorted(os.listdir(GVERIFY)):
        if not f.endswith(".json"):
            continue
        d = _json(os.path.join(GVERIFY, f), {})
        if d.get("status") == "page_count_refused":
            continue
        if d.get("failed"):
            out.append(f[:-5])
    return out


def compute():
    """Which stage the evidence says we are in. Nothing here is hard-coded except the order."""
    names = _corpus_names()
    total = len(names)
    ok, refused = measured()
    done = ok + refused
    bad = failing()

    if total and done < total:
        return {"stage": "measure-google", "total": total, "measured": done,
                "scored": ok, "refused": refused,
                "next": "measure %d more through Google" % min(20, total - done)}

    # THE SECOND HALF OF EVERY DOCUMENT. A Google number alone says a document fails; only the pair
    # says WHICH CONSTRUCT Google drops, because LibreOffice honours nearly all of them. Measuring both
    # in the same pass is what makes the capability table possible at all.
    # THE COMMITTED DIRECTORY, NOT THE WORK ONE. This read /scratch/work/p2w/lo-res, which does not
    # survive a sandbox - so on any fresh run it counted whatever happened to be left there (90) and
    # reported "measure the LibreOffice side of 102 documents" when all 213 were already committed in
    # benchmarks/gverify-lo/. The gverify cron would have re-measured 102 documents that were done,
    # for ever, and never reached classify.
    #
    # Found 20 Nov by reading what stage.py actually returns instead of trusting it. The same mistake
    # as class_files() looking for the .txt classes in the wrong directory.
    lo_dir = os.path.join(ROOT, "benchmarks", "gverify-lo")
    lo = 0
    if os.path.isdir(lo_dir):
        lo = len([f for f in os.listdir(lo_dir) if f.endswith(".json")])
    if lo < ok:
        return {"stage": "matrix", "total": total, "measured": done,
                "scored": ok, "refused": refused, "libreoffice": lo,
                "next": "measure the LibreOffice side of %d documents - gverify.py --lo <name>"
                        % (ok - lo)}
    if bad:
        # Classification is done when the table names a class for every failing document.
        #
        # TWO DEFECTS FIXED HERE, 21 Nov, and they are why this stage read `classify` for a
        # day while the table was three hours newer than the results it summarises:
        #
        #  1. It compared against benchmarks/DEFECT-CLASSES.md - the PREVIOUS pipeline's ghost
        #     of verify_google check ids, which nothing regenerates. The live table is
        #     DEFECT-CLASSES-GOOGLE.md, written by classify_google.py and read by classpick.py
        #     and the fixer. This comparison could not see the classifier's work at all.
        #  2. It compared filesystem mtimes, which a fresh clone destroys. See _last_commit().
        #
        # Proved on 21 Nov: gverify's last commit 42bdcda 01:44:38, the live table's last
        # commit e86a88a 04:47:32. The table is current; the old code called it stale.
        classes = os.path.join(ROOT, "benchmarks", "DEFECT-CLASSES-GOOGLE.md")
        # A NEWER RESULT IS NOT A CLASSIFIER OWING WORK - THE GATE IS.
        #
        # The test below compared the class table's last COMMIT with the newest commit under
        # benchmarks/gverify. Any measurement commit therefore made the table read as stale, even
        # when it changed no verdict at all, and `stage.py` then printed `classify` while the
        # phase every cron actually obeys (`round.py --phase`, which reads ROUND.json) said `fix`.
        #
        # Measured 20 Dec 01:15 IST, on the tree at 76ea28c21e01ef34: the table's last commit was
        # ff1e9627e 17:22:15Z and gverify's was a7814aa24 19:02:59Z, so `have < newest` and the
        # stage read `classify 231 failing documents`. a7814aa24 touched five files - two Google
        # rows, their two LibreOffice twins and GOOGLE-VS-LIBREOFFICE.md - and changed no class
        # count. Meanwhile round.py's own classify exit condition, `classify_gate.py`, printed
        # `READY - the class file covers the whole measurement` (rc 0), and all 39 signatures in
        # the table equalled the count computed from the store. Two tools, one state, opposite
        # answers, and the wrong one was advisory but printed first in every run's log.
        #
        # So the stage reads the gate instead of a timestamp: a table is stale when the gate that
        # judges it says so, and the timestamp test is kept only as the fallback for a gate that
        # cannot run (no python, no file). This is the same rule OWNERSHIP 4b states one level up:
        # a number is only true for the instrument that owns it.
        _stale = not os.path.exists(classes)
        if not _stale:
            try:
                _gate = subprocess.run([sys.executable, os.path.join(HERE, "classify_gate.py")],
                                       capture_output=True, text=True, timeout=180)
                _stale = _gate.returncode != 0
            except Exception:
                have = _last_commit(os.path.join("benchmarks", "DEFECT-CLASSES-GOOGLE.md"))
                newest = _last_commit(os.path.join("benchmarks", "gverify"))
                _stale = bool(have and have < newest)
        if _stale:
            return {"stage": "classify", "total": total, "measured": done,
                    "scored": ok, "refused": refused,
                    "failing": len(bad),
                    "next": "classify %d failing documents - the table is older than the results"
                            % len(bad)}
        return {"stage": "fix", "total": total, "measured": done,
                "scored": ok, "refused": refused, "failing": len(bad),
                "next": "fix one class at a time; %d documents still fail a check" % len(bad)}
    return {"stage": "ship", "total": total, "measured": done,
            "scored": ok, "refused": refused, "failing": 0,
            "next": "every document passes every check that applies to it - nothing to ship unless a "
                        "release is due"}


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--set")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)

    cur = compute()
    prev = _json(STATE, {}) or {}
    cur["previous"] = prev.get("stage")
    cur["changed"] = prev.get("stage") != cur["stage"]

    if a.set:
        # ADVANCING IS NOT SOMETHING A RUN MAY DO BY SAYING SO. The stage is computed from the
        # results every time; --set only records that this run acted on it, so the next run can say
        # what the one before it did.
        if a.set not in ORDER:
            print("unknown stage: %s (one of %s)" % (a.set, ", ".join(ORDER)))
            return 2
        if a.set != cur["stage"]:
            print("refused: the evidence says %s, not %s. Fix the evidence, not the label."
                  % (cur["stage"], a.set))
            return 1
        cur["acted_by"] = os.environ.get("STAGE_ACTOR", "unknown")
        _save(cur)
        print("%s recorded" % a.set)
        return 0

    _save(cur)
    if a.json:
        print(json.dumps(cur, indent=1))
        return 0

    print("stage   : %s%s" % (cur["stage"], "  (changed from %s)" % cur["previous"]
                              if cur["changed"] and cur["previous"] else ""))
    print("corpus  : %d documents" % cur["total"])
    print("measured: %d through Google (%d scored, %d refused)"
          % (cur["measured"], cur.get("scored", 0), cur.get("refused", 0)))
    if cur.get("failing"):
        print("failing : %d documents" % cur["failing"])
    print("next    : %s" % cur["next"])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
