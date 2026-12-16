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
import time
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


def refusal(n, d):
    """The refusal record for a scored document whose render drew the wrong number of pages.

    TWO PATHS, TWO ANSWERS, AND THE REPORT COUNTED THE WRONG ONE. `gverify.py --collect` records a
    page-count mismatch as `status: page_count_refused` and does not score it, because the page count
    is the reason a line-by-line comparison means nothing. This batch path scored it and wrote no
    status at all, so on 10 Dec 2026 `gverify.py --report` printed "0 refused (page count)" over 52
    documents whose Google render carries a different number of pages from the source
    (07_stamp_over_table: source 1, render 2; 041122-Account_Opening_Form: source 9, render 13).
    Zero refusals is the STAGE A gate, so a count that reads 0 while 52 documents are refused is the
    worst number this pipeline can print.

    The rule is the one the check already carries, not a new one: `01_page_count` compares the render's
    page count with the source's. The record keeps the score under `superseded` so nothing is erased.
    """
    # `checks` IS TWO THINGS IN THIS STORE: verify_google.py's dict of check results, and the
    # "size-mtime" fingerprint gverify._write() stamps into the same key when a record has none.
    # Reading the fingerprint as a dict raised AttributeError on the first record restamp touched.
    _ch = d.get("checks")
    c = (_ch.get("01_page_count") or {}) if isinstance(_ch, dict) else {}
    if c.get("ok") is not False:
        return None
    return {"name": n, "status": "page_count_refused", "pages": c.get("render"),
            "want": c.get("source"), "at": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "engine": d.get("engine"), "render": "google", "export": None,
            "superseded": d}


def with_pages(d):
    """Copy the two page numbers out of `checks.01_page_count` onto the record itself.

    WHY THIS IS NOT COSMETIC. `gverify.py --report` counts how many scored records CARRY the two
    page numbers, and on 12 Dec 2026 it printed

        page count: 0 of 223 scored carry the numbers; the other 223 record the match as status ok

    over 223 records that every one of which HAS the numbers, inside
    `checks.01_page_count` as `{source, render, ok}`. The report looked for a top-level `pages` /
    `want` pair and for `status == "ok"`, and this batch path writes neither, so a measurement
    present in every record was reported as absent in every record - the same failure `refusal()`
    already documents: a count taken over a field that is not there.

    It matters beyond the printed line. With `want` and `pages` on the record, the page-count
    refusal is RECOMPUTABLE from the two numbers instead of trusted from a status string:
    `want != pages` must equal the number of `page_count_refused` records, and any run can check
    that. A detector whose verdict can be recomputed from its own evidence is the only kind this
    pipeline can audit.

    `status` is deliberately NOT set here. `gvrecord.scored()` and `charter.py` both already read a
    record with no `status` as scored when it carries a `failed` list, and `reduce-repro.py`
    filters on `status != "ok"` - writing `ok` would silently change what that tool includes.
    """
    _ch = d.get("checks")
    c = (_ch.get("01_page_count") or {}) if isinstance(_ch, dict) else {}
    if c.get("source") is not None and c.get("render") is not None:
        d["want"] = c["source"]
        d["pages"] = c["render"]
    return d


def restamp_pages():
    """Apply `with_pages()` to every verdict already on disk, without re-scoring anything.

    The numbers are already in every record; this only lifts them where the report reads them.
    """
    n = 0
    for f in sorted(os.listdir(RES)):
        if not f.endswith(".json"):
            continue
        p = os.path.join(RES, f)
        try:
            d = json.load(open(p, encoding="utf-8"))
        except Exception:
            continue
        if d.get("status") == "page_count_refused":
            continue
        before = (d.get("want"), d.get("pages"))
        d = with_pages(d)
        if (d.get("want"), d.get("pages")) != before:
            json.dump(d, open(p, "w", encoding="utf-8"), indent=1)
            n += 1
    print("stamped page numbers onto %d record(s) in %s" % (n, RES))
    return 0


def restamp():
    """Apply `refusal()` to every verdict already on disk, without re-scoring anything.

    Needed once, on 10 Dec: 244 documents had been scored by this batch path on engine
    807d2127417fe090 and none of the 52 page-count mismatches among them carried a status, so the
    refusal count read 0. Re-scoring 244 documents to fix a missing field would have cost an hour
    and changed no measurement; the check that decides it is already in every record.
    """
    n = 0
    for f in sorted(os.listdir(RES)):
        if not f.endswith(".json"):
            continue
        p = os.path.join(RES, f)
        try:
            d = json.load(open(p, encoding="utf-8"))
        except Exception:
            continue
        if d.get("status") == "page_count_refused":
            continue
        rec = refusal(f[:-5], d)
        if rec:
            json.dump(rec, open(p, "w", encoding="utf-8"), indent=1)
            n += 1
    print("restamped %d refusal(s) into %s" % (n, RES))
    return 0


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--slice", type=int, default=12)
    ap.add_argument("--restamp", action="store_true",
                    help="apply the page-count refusal rule to verdicts already on disk")
    ap.add_argument("--restamp-pages", action="store_true",
                    help="lift checks.01_page_count onto every verdict's pages/want, no re-scoring")
    ap.add_argument("--renders", default="")
    ap.add_argument("--engine", default="")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--from-changed", action="store_true",
                    help="only re-score documents whose .docx the last build actually moved "
                         "(benchmarks/DOCX-CHANGED.json). Default is every document on an older "
                         "engine, which is what the headline clean count needs.")
    a = ap.parse_args(argv)

    if a.restamp:
        return restamp()

    if a.restamp_pages:
        return restamp_pages()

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
                # A VERDICT IS CURRENT WHEN THE BYTES IT DESCRIBES ARE. Same rule as
                # gverify._record_current: the engine stamp, or the word/document.xml hash the
                # verdict was measured on. See the long note above `_docxml_sha` in gverify.py.
                import gverify as _gv
                if _gv._record_current(n, json.load(open(out, encoding="utf-8"))):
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
        # THE BYTES THIS VERDICT IS ABOUT, RECORDED WITH IT.
        try:
            import gverify as _gv2
            d["docxml"] = _gv2._docxml_sha(n)
        except Exception:
            pass
        d["render"] = "google"
        rec = refusal(n, with_pages(d)) or d
        json.dump(rec, open(out, "w", encoding="utf-8"), indent=1)
        return 1

    with ThreadPoolExecutor(max_workers=a.jobs) as ex:
        done = sum(ex.map(score, todo[:a.slice]))
    print("scored %d of %d attempted | %d todo remain"
          % (done, min(a.slice, len(todo)), max(0, len(todo) - a.slice)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
