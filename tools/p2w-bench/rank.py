#!/usr/bin/env python3
"""rank.py -- publish benchmarks/RANKING.csv and benchmarks/STATE.json from a measured corpus.

THE DEFECT THIS EXISTS FOR
--------------------------
The commit gate (tools/p2w-bench/regress.py) refuses an engine change until the docx table was
measured on the engine in the tree. The table is written in two steps and neither of them could be
run outside a baseline cron:

    benchmarks/p2w.py --budget N     writes /scratch/output/RANKING.csv   (p2w.py rank())
    benchmarks/gate.py --budget N    copies that into benchmarks/RANKING.csv, writes STATE.json

gate.py is not runnable in a fix slot: it owns layer 1 (p2w.py --validate), layer 2 (a full
p2w.py --budget pass over /scratch/work/p2w/dist2), the census, a network ratchet against
raw.githubusercontent.com, and it re-runs corpus-slice.py inside itself (gate.py:654). The 29 Nov
run did the cheap half - it converted all 214 documents on the patched engine in three
corpus-slice.py calls (~9 min) - and there was nothing to turn that conversion into a table.

WHAT THIS TOOL DOES, AND WHAT IT REFUSES
---------------------------------------
It is a PUBLISHER, not a measurer. It never invents a row:

  * the score comes from p2w.py's own rank() - the single implementation of the 21 columns and of
    the sort order - called with an output directory so it writes somewhere this tool controls;
  * the publish is gate.py's own publish_ranking() - the copy plus the EXEMPT.json re-application;
  * STATE.json is written by gate.py's own _write_state(), with gate.py's own engine_id(),
    ratchet() and _expected_docs().

Every check below is a REFUSAL with a named reason and a non-zero exit. There is no placeholder
row, no default score, no "unknown" that reads as a number, and no write to benchmarks/ unless
every check passed.

  R1  no per-document results at all            -> nothing has been measured
  R2  the converted corpus is not this engine's -> corpus-convert.py's .stamp engine fingerprint
                                                   != regress.engine_fingerprint("docx")
  R3  a score predates the .docx it describes   -> the .docx is newer than its result file
  R4  a page window is unfinished               -> pages_done < pages_total
  R5  a document failed to measure              -> p2w.py's own "error" results, unless exempt
  R6  fewer results than the corpus expects     -> gate.py's _expected_docs()
  R7  p2w.py wrote RANKING.partial.csv          -> the measurement did not cover the corpus
  R8  gate.py could not publish                 -> publish_ranking() returned False
  R9  the table cannot be ratcheted             -> no baseline (use --allow-no-baseline)
  R10 STATE.json's engine does not match the tree -> regress.py --stamp could not accept it

USAGE
  python3 benchmarks/p2w.py --budget 250            # as many times as it takes, on THIS tree
  python3 tools/p2w-bench/rank.py --dry-run         # what would be published, writes nothing
  python3 tools/p2w-bench/rank.py                   # publish RANKING.csv + STATE.json
  python3 tools/p2w-bench/measure_gate.py           # the measure gate must now say READY
  python3 tools/p2w-bench/regress.py --stamp --only docx
  git add benchmarks/RANKING.csv benchmarks/STATE.json tools/p2w-bench/txt/ENGINE-STAMP.json

EXIT 0  published (or, with --dry-run, would publish) and the numbers are clean
EXIT 3  refused - nothing was written to benchmarks/
EXIT 4  published, but STATE.json's verdict is a REGRESSION: do not commit, the gate will refuse
EXIT 5  published, but STATE.json's engine does not match the tree, so --stamp cannot be earned
"""
import argparse
import csv
import glob
import importlib.util
import json
import os
import shutil
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
BENCH = os.path.join(ROOT, "benchmarks")
RANK_REPO = os.path.join(BENCH, "RANKING.csv")
STATE_REPO = os.path.join(BENCH, "STATE.json")


def _load(path, name):
    """Import a file by path. gate.py, p2w.py and regress.py are scripts, not a package."""
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m


GATE = P2W = REGRESS = None


def deps():
    """gate.py, p2w.py and regress.py, loaded once. They are scripts, so they are loaded by path."""
    global GATE, P2W, REGRESS
    if GATE is None:
        GATE = _load(os.path.join(BENCH, "gate.py"), "gate")
        P2W = _load(os.path.join(BENCH, "p2w.py"), "p2w")
        REGRESS = _load(os.path.join(HERE, "regress.py"), "regress")
    return GATE, P2W, REGRESS


def refuse(why, detail=None):
    """Say why, and say that nothing was written. Every refusal goes through here."""
    print("REFUSED: %s" % why)
    for line in (detail or []):
        print("         %s" % line)
    print("Nothing was written to benchmarks/. The published table is untouched.")
    return 3


def _mtime(p):
    try:
        return os.path.getmtime(p)
    except OSError:
        return 0.0


def _corpus_stamp(docx_dir):
    """The engine the converted corpus was built by, from corpus-convert.py's own stamp file.

    corpus-convert.py:55 puts it at <dirname(CACHE)>/.stamp, i.e. /scratch/work/p2w/.stamp, and
    corpus-convert.py:183 writes {"engine": <16 hex>, "documents": N, "at": ...} where the hash is
    corpus-convert.py's engine_now() - the same sha256-over-the-engine-.java, same TxtWriter.java
    exclusion, same 16 hex as regress.engine_fingerprint("docx"). That equality is what makes the
    conversion the 29 Nov run paid for checkable: it either belongs to the engine in this tree or
    it does not. The directory is derived from p2w.py's own DOCX constant, never re-typed here.
    """
    p = os.path.join(os.path.dirname(docx_dir.rstrip("/")), ".stamp")
    try:
        return p, json.load(open(p, encoding="utf-8"))
    except Exception:
        return None, {}


def check(p2w, regress, expected, exempt):
    """Every refusal that can be decided before anything is computed. Returns (code, detail)."""
    def stop(why, detail=None):
        return refuse(why, detail), []
    dist = glob.glob(os.path.join(p2w.DIST, "*.json"))
    results = [f for f in dist if not f.endswith(".partial.json")]
    if not results:
        return stop("no per-document measurement in %s - nothing has been measured on this tree"
                      % p2w.DIST,
                      ["run: python3 benchmarks/p2w.py --budget 250 (repeat until it prints "
                       "measured N/N, remaining 0)"])

    # R2 -- the corpus on disk must be THIS tree's conversion, not last engine's.
    stamp_path, stamp = _corpus_stamp(p2w.DOCX)
    live = regress.engine_fingerprint("docx")
    built = (stamp or {}).get("engine")
    if not stamp_path:
        return stop("no corpus stamp - the .docx on disk do not say which engine built them",
                      ["expected %s (corpus-convert.py:55,183)"
                       % os.path.join(os.path.dirname(p2w.DOCX.rstrip("/")), ".stamp")])
    if built != live:
        return stop("the converted corpus was built by engine %s, the tree is %s" % (built, live),
                      ["re-convert on this tree: python3 tools/p2w-bench/corpus-slice.py "
                       "(repeat until DONE)"])

    # R3/R4/R5 -- per document: a score that predates its .docx, an unfinished window, an error.
    docx_dir = p2w.DOCX
    stale, partial, errors = [], [], []
    for f in results:
        name = os.path.basename(f)[:-5]
        try:
            r = json.load(open(f, encoding="utf-8"))
        except Exception as e:
            errors.append("%s (unreadable: %s)" % (name, type(e).__name__))
            continue
        if "error" in r:
            if name not in exempt:
                errors.append("%s (%s)" % (name, str(r.get("error"))[:60]))
            continue
        if r.get("pages_done") is not None and r.get("pages_total") is not None \
                and r["pages_done"] < r["pages_total"]:
            partial.append("%s (%s of %s pages)" % (name, r["pages_done"], r["pages_total"]))
            continue
        d = os.path.join(docx_dir, name + ".docx")
        # A SCORE THAT NAMES THIS EXACT .docx IS NOT STALE, WHATEVER THE CLOCK SAYS.
        #
        # Measured 07 Dec (report 1, second instrument defect): this line compared mtimes and never read
        # the content key sitting in the same record. The store is content-keyed - p2w.py:814 writes
        # r["key"] = {"docx": _docx_key(dx), ...} and _docx_key is a sha256 over every zip entry - so a
        # record that names this byte-identical .docx describes it exactly, and an mtime newer than the
        # score file means a re-conversion, not a different document.
        #
        # Without this, every run that re-converted the corpus stopped with "N document(s) carry a score
        # that predates the .docx it describes" and could not commit.
        #
        # mtime stays as the fallback, and only the fallback: when the record carries no key, or the key
        # does not match, the old test stands. A check that cannot read its second source must not become
        # a check that passes everything.
        _key = r.get("key") if isinstance(r.get("key"), dict) else {}
        _named = _key.get("docx")
        _same = False
        if _named and os.path.exists(d):
            try:
                _same = (_named == p2w._docx_key(d))
            except Exception:
                _same = False
        if not _same and os.path.exists(d) and _mtime(d) > _mtime(f):
            stale.append("%s (.docx newer than its score by %ds)"
                         % (name, int(_mtime(d) - _mtime(f))))
    if errors:
        return stop("%d document(s) could not be measured and are not exempt" % len(errors),
                      errors[:10])
    if partial:
        return stop("%d document(s) have an unfinished page window - their score would be a "
                      "partial one" % len(partial), partial[:10])
    if stale:
        return stop("%d document(s) carry a score that predates the .docx it describes - the "
                      "engine moved after they were measured" % len(stale), stale[:10])

    # R6 -- coverage.
    if len(results) < expected:
        return stop("measured %d document(s), the corpus expects %d"
                      % (len(results), expected),
                      ["run p2w.py --budget 250 again until it prints remaining 0"])
    return 0, []


def build_state(gate, regress, measured, expected, exempted, notes):
    """STATE.json, from gate.py's own parts and in gate.py's own shape (gate.py:231-346)."""
    S = dict(ran_at=time.strftime("%Y-%m-%dT%H:%M:%S"), engine=gate.engine_id(), layers={})
    S["layers"]["ground_truth"] = dict(
        status="not-run",
        reason="rank.py publishes a measurement; it does not re-validate the instrument "
               "(gate.py:241 runs p2w.py --validate). The measurement it publishes was made by "
               "p2w.py, whose ground truth is layer 1 of that run.")
    S["layers"]["measurement"] = dict(status="ok", docs_with_result=measured,
                                      of=expected, complete=(measured >= expected))
    S["layers"]["txt_checks"] = dict(status="not-run",
                                     reason="not a .txt measurement; see regress.py txt_regressions")
    try:
        rp = os.path.join(HERE, "ROUND.json")
        S["round"] = json.load(open(rp, encoding="utf-8")).get("round", 1)
    except Exception:
        S["round"] = None
    S["ratchet"] = gate.ratchet()
    reg = S["ratchet"].get("regressions") or []
    if reg:
        S["verdict"] = "REGRESSION: %d document(s) worse than baseline" % len(reg)
    elif S["ratchet"].get("status") != "compared":
        S["verdict"] = "OK, but no baseline to ratchet against"
    else:
        S["verdict"] = "OK: no regressions against baseline"
    S["published_by"] = "tools/p2w-bench/rank.py"
    S["publish_notes"] = notes
    return S


def summarise(path):
    """Rows, scored rows, and the worst five by share5 - for the operator, not for the gate."""
    try:
        rows = list(csv.DictReader(open(path, encoding="utf-8")))
    except Exception:
        return 0, 0, []
    scored = [(r.get("document"), float(r["share5"])) for r in rows
              if (r.get("share5") or "").strip()]
    scored.sort(key=lambda x: -x[1])
    return len(rows), len(scored), scored[:5]


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true",
                    help="compute and report, write nothing into benchmarks/")
    ap.add_argument("--allow-no-baseline", action="store_true",
                    help="publish even though the baseline table could not be fetched")
    ap.add_argument("--dest", default="", help="write RANKING.csv here instead of benchmarks/")
    a = ap.parse_args(argv)

    gate, p2w, regress = deps()

    expected = gate._expected_docs()
    exempt = regress.exempt_docx()
    print("rank.py: engine docx %s, expecting %d document(s), %d exempt"
          % (regress.engine_fingerprint("docx"), expected, len(exempt)))

    code, _ = check(p2w, regress, expected, exempt)
    if code:
        return code

    # The score, from p2w.py's own writer. rank() decides complete/partial itself from
    # want (corpus minus exempt) and have (results + errors), p2w.py:1764-1772.
    tmp = tempfile.mkdtemp(prefix="rank-")
    try:
        p2w.rank(out_dir=tmp)
        partial = os.path.join(tmp, "RANKING.partial.csv")
        produced = os.path.join(tmp, "RANKING.csv")
        if os.path.exists(partial) or not os.path.exists(produced):
            have = 0
            try:
                have = sum(1 for _ in csv.DictReader(open(partial, encoding="utf-8")))
            except Exception:
                pass
            return refuse("p2w.py rank() wrote RANKING.partial.csv, not RANKING.csv - the "
                          "measurement did not cover the corpus",
                          ["%d row(s) in the partial table; the published table was not replaced"
                           % have])
        rows, scored, worst = summarise(produced)
        if scored < expected:
            return refuse("the table p2w.py produced holds %d score(s), the corpus expects %d"
                          % (scored, expected))
        print("rank.py: %d rows, %d scored; worst: %s"
              % (rows, scored, ", ".join("%s %.2f" % (d, v) for d, v in worst)))

        notes = ["score written by benchmarks/p2w.py rank(); publish by benchmarks/gate.py "
                 "publish_ranking()",
                 "corpus stamp engine %s == tree %s"
                 % ((_corpus_stamp(p2w.DOCX)[1] or {}).get("engine"),
                    regress.engine_fingerprint("docx"))]
        S = build_state(gate, regress, scored, expected, 0, notes)
        if S["ratchet"].get("status") != "compared" and not a.allow_no_baseline:
            return refuse("the baseline table could not be fetched, so the new table cannot be "
                          "ratcheted - publishing it would be a table nobody compared",
                          [str(S["ratchet"].get("reason"))[:100],
                           "re-run with --allow-no-baseline only if that is understood"])

        if a.dry_run:
            dest = os.path.join(tmp, "repo-RANKING.csv")
            state_dest = os.path.join(tmp, "repo-STATE.json")
        else:
            dest = a.dest or RANK_REPO
            state_dest = STATE_REPO

        ok, n_rows, n_ex = gate.publish_ranking(src=produced, dest=dest)
        if not ok:
            return refuse("gate.py publish_ranking() could not publish %s" % produced)
        gate._write_state(S, paths=(state_dest,) if a.dry_run else None)

        # R10 -- the evidence regress.py --stamp actually reads (regress.py:386-423). It reads
        # benchmarks/STATE.json in the repository, so on a --dry-run there is nothing to read yet.
        ev = "skipped (dry run)" if a.dry_run else regress._measured_on_this_tree()
        print("rank.py: published %d rows (%d exempt re-applied) to %s"
              % (n_rows, n_ex, dest))
        print("rank.py: STATE.json engine %s, verdict %r" % (S["engine"], S["verdict"]))
        if a.dry_run:
            print("rank.py: dry run - nothing written to benchmarks/; STATE.json would carry "
                  "engine %r" % S["engine"])
            return 0
        if not ev:
            print("rank.py: the STATE.json just written is NOT accepted by "
                  "regress.py::_measured_on_this_tree() - --stamp will refuse.")
            print("         engine in STATE %r, live %r"
                  % (S["engine"], gate.engine_id()))
            return 5
        print("rank.py: regress.py accepts this STATE.json as evidence (%s) - --stamp can be earned"
              % ev)

        if S["verdict"].startswith("REGRESSION"):
            for r in (S["ratchet"].get("regressions") or [])[:10]:
                print("         %s %.2f -> %.2f" % (r["document"], r["was"], r["now"]))
            print("rank.py: do not commit - the table got worse and the gate will refuse it.")
            return 4
        print("rank.py: next: python3 tools/p2w-bench/measure_gate.py")
        print("rank.py:       python3 tools/p2w-bench/regress.py --stamp --only docx")
        return 0
    finally:
        if not os.environ.get("RANK_KEEP"):
            shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
