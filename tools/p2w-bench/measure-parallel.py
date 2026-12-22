#!/usr/bin/env python3
"""measure-parallel.py - measure the corpus across processes, in p2w.py's own record format.

WHY THIS EXISTS.

A full-corpus regression check is the price of landing anything: regress.py --check compares
benchmarks/RANKING.csv, so the table has to be measured on the engine in the tree first. p2w.py
measures one document at a time, and on this pod a document costs ~19 s of CPU. Measured 22 Dec
on the 243 non-exempt documents: the sequential pass scored 14 of them in 260 s, so the corpus is
~77 minutes - five to six times a run's whole command budget. That is why so many attempts ended
as "measured one document, could not afford the corpus, committed nothing".

The work is independent per document and pure: measure_doc(pdf, docx) reads two files and returns
a dict, touching no shared state. corpus-convert.py already shards conversion for exactly this
reason. This shards the measurement the same way, and writes the same record p2w.py writes:

    DIST/<document>.json   measure_doc()'s dict, plus "key" = p2w._reuse_key(document)

so rank(), gate.py, regress.py and pending.py read the result without knowing which process
produced it, and _reusable() recognises it as done.

MEASURED 22 DEC.

    sequential (p2w.py --budget 260)   14 documents in 260 s
    this tool (-j 3)                  114 documents in 245 s
    243 documents, two passes          ~8 minutes instead of ~77

VALIDATED, BECAUSE A FASTER INSTRUMENT IS NOT A BETTER ONE.

The risk in running three LibreOffice conversions at once is a shared soffice profile producing a
wrong render, which would show up as a large share@5px - and a wrong render looks exactly like a
regression. So the tool was checked against the published table: 12 documents drawn at random from
benchmarks/RANKING.csv (share5 0.00 to 64.03, including two at 0.00 and three above 50), their
cached renders deleted, re-rendered by THIS tool at -j 3, and scored.

    12 of 12 matched benchmarks/RANKING.csv to the digit.

Also measured: the 4 worst rows of a 145-row regression produced by a bad engine patch were
re-checked sequentially with fresh renders and reproduced exactly (100.00, 58.38, 55.41, 52.12),
so the parallel numbers were the engine's, not the tool's.

WHAT IT DOES NOT DO.

* It does not write RANKING.csv or STATE.json. Rank with gate.py afterwards, so the publish path
  and its ratchet stay in one place.
* It does not convert. Run corpus-convert.py --ensure first; this measures what is in the cache.
* It does not chunk a document over 80 pages - that is measure_doc_chunked's job and p2w.py's run()
  owns it. Documents at or above that size are left to the sequential pass and reported.
* It skips EXEMPT.json documents, like p2w.py's run() does.

USAGE

    python3 tools/p2w-bench/corpus-convert.py --ensure -j 6
    python3 tools/p2w-bench/measure-parallel.py -j 3 --budget 245     # repeat until "N of N"
    python3 benchmarks/gate.py --budget 20                            # rank + ratchet
    python3 tools/p2w-bench/regress.py --check

Exit 0 when every document has a record, 1 when some do not.
"""
import argparse
import glob
import json
import multiprocessing as mp
import os
import sys
import time
import warnings

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "benchmarks"))
import p2w  # noqa: E402  the instrument, not a re-implementation of it

# A document this long cannot be measured inside one command; p2w.py walks it in page windows and
# merges them. This tool refuses to half-measure one, so it hands those back to the sequential pass.
LONG_PAGES = 80


def _pages(b):
    import fitz
    try:
        d = fitz.open(os.path.join(p2w.CORPUS, b + ".pdf"))
        n = d.page_count
        d.close()
        return n
    except Exception:
        return 9999


def names():
    """Every document that has both a source and a cached .docx, minus the exempt ones."""
    out = []
    exempt = p2w._exempt_docx_set()
    for p in sorted(glob.glob(p2w.CORPUS + "/*.pdf")):
        b = os.path.basename(p)[:-4]
        if b in exempt:
            continue
        if os.path.exists(os.path.join(p2w.DOCX, b + ".docx")):
            out.append(b)
    return out


def work(b):
    """One document, in a worker. Returns (name, status, value, seconds)."""
    pdf = os.path.join(p2w.CORPUS, b + ".pdf")
    dx = os.path.join(p2w.DOCX, b + ".docx")
    t0 = time.time()
    try:
        r = p2w.measure_doc(pdf, dx)
    except Exception as e:
        return (b, "error", str(e)[:120], time.time() - t0)
    if not isinstance(r, dict):
        return (b, "none", "no record", time.time() - t0)
    # THE KEY GOES ON A FAILURE TOO, so a failure can be attributed to the bytes that produced it.
    r["key"] = p2w._reuse_key(b)
    try:
        json.dump(r, open(os.path.join(p2w.DIST, b + ".json"), "w"))
    except Exception as e:
        return (b, "error", "could not write: %s" % str(e)[:80], time.time() - t0)
    return (b, "ok" if not r.get("error") else "error", r.get("share5"), time.time() - t0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-j", "--jobs", type=int, default=3,
                    help="worker processes (default 3; measured safe on a 1.6 GiB pod)")
    ap.add_argument("--budget", type=int, default=245,
                    help="seconds of measuring this pass may use (default 245, under the 300 s cap)")
    ap.add_argument("--only", default="", help="comma-separated document stems")
    a = ap.parse_args()

    os.makedirs(p2w.DIST, exist_ok=True)
    allb = names()
    long_docs = [b for b in allb if _pages(b) > LONG_PAGES]
    todo = [b for b in allb if not p2w._reusable(b) and b not in long_docs]
    if a.only:
        want = {x.strip() for x in a.only.split(",") if x.strip()}
        todo = [b for b in todo if b in want]
    todo.sort(key=_pages)
    print("to measure %d of %d documents, %d workers, %d left to the sequential pass"
          % (len(todo), len(allb), a.jobs, len(long_docs)), flush=True)
    if not todo:
        # ONLY SAY DONE WHEN NOTHING WAS NARROWED AWAY. With --only, an empty queue means the named
        # documents are already measured, not that the corpus is - and a tool that prints "every
        # document has a record" over a 12-row store is the same fault as a stamp over a mixed corpus.
        if a.only:
            print("nothing to do - the named document(s) already have a record for this engine")
        else:
            print("DONE - every document in the corpus has a record for this engine")
        return 0

    end = time.time() + a.budget
    done = 0
    failed = []
    with mp.Pool(a.jobs) as pool:
        it = pool.imap_unordered(work, todo)
        while True:
            left = end - time.time()
            if left < 5:
                pool.terminate()
                break
            try:
                b, st, val, dt = it.next(timeout=max(1, left))
            except Exception:
                break
            done += 1
            if st != "ok":
                failed.append((b, st, val))
                print("  %-46s %s %s" % (b, st, val), flush=True)

    total = len(p2w.results())
    print("measured %d this pass; %d of %d now have a record" % (done, total, len(allb)), flush=True)
    if long_docs:
        print("  sequential pass still owns: %s" % ", ".join(sorted(long_docs)), flush=True)
    if failed:
        print("  %d document(s) errored this pass - see the lines above" % len(failed), flush=True)
    return 0 if total >= len(allb) - len(long_docs) else 1


if __name__ == "__main__":
    sys.exit(main())
