#!/usr/bin/env python3
"""measure-moved.py - measure ONLY the documents whose .docx bytes moved, on both legs' instrument.

WHY THIS EXISTS
  p2w.py measures the whole corpus, because an engine change invalidates every row. But a change
  that moves 26 of 244 documents does not need 218 renders re-learned: grestamp.py's byte proof
  says those 218 .docx are identical, so their numbers are true of this engine too. This tool
  measures the 26, side by side with the row each one carries in benchmarks/RANKING.csv, and says
  per document whether it got better, worse or stayed.

  It changes nothing. It writes no table. Its output is the evidence a run needs to decide whether
  a change may land, and it is deliberately separate from p2w.py so that "the instrument" is one
  code path (measure_doc) and not a second implementation of it.

USAGE
  python3 tools/p2w-bench/measure-moved.py --list 20_numbered_list_separate_column_txtpos ...
  python3 tools/p2w-bench/measure-moved.py --from-json /scratch/work/moved.json --out /scratch/work/moved-result.json
"""
import argparse, csv, json, os, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "benchmarks"))
sys.path.insert(0, HERE)

PDF_DIRS = ("/scratch/work/p2w/corpus",
            "/scratch/work/CORP/pdf-to-word-test-corpus-v3/pdf-to-word-test-corpus-v3/pdfs",
            "/scratch/work/CORP/pdfs")
DOCX = "/scratch/work/p2w/out"


def pdf_of(stem):
    for d in PDF_DIRS:
        p = os.path.join(d, stem + ".pdf")
        if os.path.exists(p):
            return p
    return None


def old_rows():
    out = {}
    path = os.path.join(ROOT, "benchmarks", "RANKING.csv")
    if not os.path.exists(path):
        return out
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            k = (r.get("document") or r.get("doc") or "").replace(".docx", "")
            out[k] = r
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", nargs="*", default=[])
    ap.add_argument("--from-json", default="")
    ap.add_argument("--out", default="")
    a = ap.parse_args()

    stems = list(a.list)
    if a.from_json:
        stems += [x for x in json.load(open(a.from_json)) if x not in stems]
    stems = [s.replace(".docx", "") for s in stems]
    if not stems:
        print("nothing named - pass --list or --from-json", file=sys.stderr)
        return 2

    import p2w  # noqa: E402  - the instrument, not a copy of it
    before = old_rows()
    res, worse, better, same, failed = [], [], [], [], []
    for stem in stems:
        pdf = pdf_of(stem)
        dx = os.path.join(DOCX, stem + ".docx")
        if pdf is None or not os.path.exists(dx):
            failed.append({"doc": stem, "why": "no pdf" if pdf is None else "no docx"})
            print("  SKIP  %-46s %s" % (stem[:46], "no pdf" if pdf is None else "no docx"), flush=True)
            continue
        t0 = time.time()
        try:
            m = p2w.measure_doc(pdf, dx)
        except Exception as e:  # noqa: BLE001
            failed.append({"doc": stem, "why": repr(e)})
            print("  ERR   %-46s %r" % (stem[:46], e), flush=True)
            continue
        old = before.get(stem, {}).get("share5")
        try:
            old = float(old)
        except (TypeError, ValueError):
            old = None
        new = float(m.get("share5") or 0.0)
        d = None if old is None else new - old
        if d is None:
            verdict = "NEW"
        elif d > 0.05:
            verdict, _ = "WORSE", worse.append(stem)
        elif d < -0.05:
            verdict, _ = "BETTER", better.append(stem)
        else:
            verdict, _ = "SAME", same.append(stem)
        row = {"doc": stem, "old_share5": old, "new_share5": new, "delta": d,
               "verdict": verdict, "pages_src": m.get("pages_src"),
               "pages_ours": m.get("pages_ours"), "text_recall": m.get("text_recall"),
               "chars_missing": m.get("chars_missing"), "secs": round(time.time() - t0, 1)}
        res.append(row)
        print("  %-6s %-46s %s -> %s (%s) pages %s/%s  %.0fs"
              % (verdict, stem[:46], "?" if old is None else "%.2f" % old, "%.2f" % new,
                 "?" if d is None else "%+.2f" % d, m.get("pages_ours"), m.get("pages_src"),
                 time.time() - t0), flush=True)

    print("\nWORSE %d  BETTER %d  SAME %d  SKIP/ERR %d" % (len(worse), len(better), len(same), len(failed)))
    if worse:
        print("  worse: " + ", ".join(worse))
    if a.out:
        json.dump({"rows": res, "failed": failed, "worse": worse, "better": better},
                  open(a.out, "w"), indent=1)
        print("  written to " + a.out)
    return 1 if worse else 0


if __name__ == "__main__":
    sys.exit(main())
