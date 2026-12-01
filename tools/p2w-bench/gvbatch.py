#!/usr/bin/env python3
"""Score a slice of Google renders against their source PDFs and write verdicts.

verify_google.py takes <src.pdf> <google-render.pdf> --docx <docx> --json <out>. This walks a slice in
parallel, skips documents that already have a verdict stamped with THIS engine, and rewrites the json
with the engine hash so the store says which engine it describes.

    gvbatch.py --slice 24 --jobs 6 --renders /scratch/work/renders25
"""
import argparse
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
CORPUS = "/scratch/work/p2w/corpus"
DOCX = "/scratch/work/p2w/out"
RES = os.path.join(ROOT, "benchmarks", "gverify")


def engine_now():
    try:
        return json.load(open("/scratch/work/p2w/.stamp", encoding="utf-8")).get("engine") or ""
    except Exception:
        return ""


def _changed_only_ok():
    """(ok, why) - may the manifest be trusted? Same four doubts as score-slice.py."""
    man = os.path.join(HERE, "..", "..", "benchmarks", "DOCX-CHANGED.json")
    try:
        import importlib.util as _iu
        _spec = _iu.spec_from_file_location("_p2w_probe", os.path.join(HERE, "..", "..",
                                                                       "benchmarks", "p2w.py"))
        _p2w = _iu.module_from_spec(_spec)
        _spec.loader.exec_module(_p2w)
        stamp = os.path.join(os.path.dirname(_p2w.DOCX.rstrip("/")), ".stamp")
    except Exception as _pe:
        return False, "could not read p2w.py's DOCX to find its stamp (%s)" % type(_pe).__name__
    try:
        if not os.path.exists(man):
            return False, "no benchmarks/DOCX-CHANGED.json"
        d = json.load(open(man, encoding="utf-8"))
        if not (d.get("todo") or []):
            return False, "the manifest lists no changed documents"
        if not os.path.exists(stamp):
            return False, "no corpus stamp to compare the manifest against"
        if os.path.getmtime(man) <= os.path.getmtime(stamp):
            return False, ("the manifest is older than the corpus - run corpus-changed.py --record "
                           "after the build")
        return True, "%d of %s documents moved since the last record" % (len(d.get("todo") or []),
                                                                        d.get("of"))
    except Exception as _e:
        return False, "the manifest could not be read (%s)" % type(_e).__name__


def _changed_set():
    man = os.path.join(HERE, "..", "..", "benchmarks", "DOCX-CHANGED.json")
    try:
        return set(json.load(open(man, encoding="utf-8")).get("todo") or [])
    except Exception:
        return set()


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--slice", type=int, default=12)
    ap.add_argument("--renders", required=True)
    ap.add_argument("--engine", default="")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--from-changed", action="store_true",
                    help="only re-score documents whose .docx the last build actually moved "
                         "(benchmarks/DOCX-CHANGED.json). Default is every document on an older "
                         "engine, which is what the headline clean count needs.")
    a = ap.parse_args(argv)

    eng = a.engine or engine_now()
    names = sorted(f[:-4] for f in os.listdir(a.renders) if f.endswith(".pdf"))
    todo = []
    for n in names:
        if not (os.path.exists(os.path.join(CORPUS, n + ".pdf"))
                and os.path.exists(os.path.join(DOCX, n + ".docx"))):
            continue
        out = os.path.join(RES, n + ".json")
        if os.path.exists(out):
            try:
                if (json.load(open(out, encoding="utf-8")).get("engine") or "") == eng:
                    continue
            except Exception:
                pass
        todo.append(n)

    # ONLY THE DOCUMENTS WHOSE .docx MOVED CAN HAVE A DIFFERENT GOOGLE VERDICT.
    #
    # This loop re-scored every document whose stored verdict was on an older engine - 214 of them after
    # any engine change - because that is what the headline clean count needs. But the fixer's restamp
    # is not for the headline; it is for the gate's Google leg, and there the question is narrower: did
    # this change make any document worse? A document whose .docx is byte-identical cannot have moved,
    # which is the same fact that made the 30 Nov measurement legible (91 of 105 byte-identical, and
    # 9 of 9 "regressions" among them).
    #
    # Measured 1 Dec: the restamp is ~27 min, of which gvbatch.py --jobs 8 is ~19. The guarded
    # row-pitch patch moves w:trHeight on 2 documents of 214, so 19 minutes were spent re-asking a
    # question about 212 documents that could not have changed.
    #
    # --from-changed narrows it to the manifest, and is OFF by default: the :20 gverify cron still
    # scores everything, because the clean count has to describe the whole corpus. The guard mirrors
    # score-slice.py - a manifest that cannot be read, is empty, or predates the corpus stamp is not
    # trusted, and the run falls back to the full sweep rather than scoring nothing.
    if a.from_changed:
        _ok, _why = _changed_only_ok()
        if _ok:
            _todo_all = todo
            todo = [n for n in todo if n in _changed_set()]
            print("  from-changed: %s | %d of %d remaining documents moved"
                  % (_why, len(todo), len(_todo_all)))
        else:
            print("  from-changed: %s - scoring every document on an older engine" % _why)

    if not todo:
        print("ALL DONE - %d renders, every verdict is on engine %s" % (len(names), eng[:16]))
        return 0

    def score(n):
        src = os.path.join(CORPUS, n + ".pdf")
        dx = os.path.join(DOCX, n + ".docx")
        rp = os.path.join(a.renders, n + ".pdf")
        out = os.path.join(RES, n + ".json")
        try:
            subprocess.run([sys.executable, os.path.join(HERE, "verify_google.py"),
                            src, rp, "--docx", dx, "--json", out],
                           capture_output=True, text=True, timeout=240)
        except subprocess.TimeoutExpired:
            return 0
        if not os.path.exists(out):
            return 0
        try:
            d = json.load(open(out, encoding="utf-8"))
        except Exception:
            return 0
        d["engine"] = eng
        d["render"] = "google"
        json.dump(d, open(out, "w", encoding="utf-8"), indent=1)
        return 1

    with ThreadPoolExecutor(max_workers=a.jobs) as ex:
        done = sum(ex.map(score, todo[:a.slice]))
    print("scored %d of %d attempted | %d todo remain"
          % (done, min(a.slice, len(todo)), max(0, len(todo) - a.slice)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
