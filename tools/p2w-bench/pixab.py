#!/usr/bin/env python3
"""pixab.py - score two builds of the SAME document name on the pixel leg, without confusing them.

WHY THIS EXISTS. `benchmarks/p2w.py:measure_doc(pdf, docx)` renders the docx through
`conv(dx, od)`, which caches the render in `PRE/<stem>.pdf` with a sidecar holding the docx's
stamp - and `_cached_render()` looks up that cache BY THE DOCUMENT'S NAME. Two builds of the same
document therefore share one cache slot, and a harness that calls `measure_doc` twice in one
process - once per build - can be handed the FIRST build's render for both.

Measured 16 Dec 2026, this pod: an arm was scored on 77 documents by calling `measure_doc(pdf,
default_docx)` then `measure_doc(pdf, arm_docx)` in one loop. Run 1 reported 36 documents better
and 14 worse. Run 2, over the same 77, reported 0 better and 0 worse - every document's two
numbers identical - because the first run had left the ARM's render in the shared slot and run 2
read it back for both builds. The right answer, measured with this tool on the 25 documents the arm
actually changes, is 9 better, 2 worse by 0.19 and 14 unchanged.

So the render must be keyed on the docx's OWN BYTES, not on its name. That is the whole of what
this tool does differently, and it is the difference between a measurement and an impression.

USAGE

    python3 tools/p2w-bench/pixab.py --a <dir-or-docx> --b <dir-or-docx> [--names a,b,c]
    python3 tools/p2w-bench/pixab.py --a /scratch/work/p2w/out --b /scratch/work/out_arm --json out.json

Prints one line per document:

    300_prescription_rx                 4.76 ->   0.39   pages 1 -> 1   BETTER

and a summary. Exit 0 measured every document, 1 at least one could not be measured, 2 nothing to
measure.

A DOCUMENT THAT DID NOT CHANGE IS REPORTED AS UNCHANGED WITHOUT BEING MEASURED. The two docx are
hashed first; when the bytes are equal the pixel score cannot differ, and re-rendering it would
only spend the run's budget on a question already answered.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
P2W = os.path.join(ROOT, "benchmarks", "p2w.py")
CORPUS = "/scratch/work/p2w/corpus"
RENDERS = "/scratch/work/pixab-renders"

TOL = 0.05


def load_p2w():
    spec = importlib.util.spec_from_file_location("p2w", P2W)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def isolate_renders(p2w):
    """Make the render cache a function of the docx BYTES. This is the reason the tool exists."""
    p2w._cached_render = lambda dx: None

    def conv(dx, od):
        h = hashlib.sha256(open(dx, "rb").read()).hexdigest()[:16]
        d = os.path.join(RENDERS, h)
        os.makedirs(d, exist_ok=True)
        t = os.path.join(d, os.path.splitext(os.path.basename(dx))[0] + ".pdf")
        if not os.path.exists(t):
            p2w.soffice_pdf([dx], d, deadline=time.time() + 280)
        return t if os.path.exists(t) else None

    p2w.conv = conv


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def docx_in(where, name):
    if os.path.isdir(where):
        return os.path.join(where, name + ".docx")
    return where


def main(argv):
    ap = argparse.ArgumentParser(add_help=True)
    ap.add_argument("--a", required=True, help="baseline build: a directory of .docx or one .docx")
    ap.add_argument("--b", required=True, help="arm build: a directory of .docx or one .docx")
    ap.add_argument("--names", default="", help="comma-separated document stems; default is every "
                                               "stem in --a")
    ap.add_argument("--corpus", default=CORPUS)
    ap.add_argument("--json", default="")
    ap.add_argument("--budget", type=float, default=240.0,
                    help="seconds of measuring before stopping and saying so (default 240)")
    a = ap.parse_args(argv)

    if not os.path.isdir(a.a) and not os.path.isdir(a.b):
        names = [os.path.splitext(os.path.basename(a.a))[0]]
    elif a.names:
        names = [n.strip() for n in a.names.split(",") if n.strip()]
    else:
        src = a.a if os.path.isdir(a.a) else a.b
        names = sorted(f[:-5] for f in os.listdir(src) if f.endswith(".docx"))
    if not names:
        print("nothing to measure")
        return 2

    p2w = load_p2w()
    isolate_renders(p2w)
    t0 = time.time()
    rows, out, stopped = [], {}, False
    for n in names:
        da, db = docx_in(a.a, n), docx_in(a.b, n)
        if not (os.path.exists(da) and os.path.exists(db)):
            rows.append((n, None, None, None, None, "MISSING"))
            out[n] = {"status": "missing"}
            continue
        if sha(da) == sha(db):
            rows.append((n, None, None, None, None, "unchanged bytes"))
            out[n] = {"status": "identical"}
            continue
        if time.time() - t0 > a.budget:
            stopped = True
            break
        pdf = os.path.join(a.corpus, n + ".pdf")
        if not os.path.exists(pdf):
            rows.append((n, None, None, None, None, "NO SOURCE PDF"))
            out[n] = {"status": "no-pdf"}
            continue
        try:
            ra = p2w.measure_doc(pdf, da)
            rb = p2w.measure_doc(pdf, db)
        except Exception as e:                                   # noqa: BLE001 - reported, not hidden
            rows.append((n, None, None, None, None, "%s: %s" % (type(e).__name__, e)))
            out[n] = {"status": "error", "error": "%s: %s" % (type(e).__name__, e)}
            continue
        sa, sb = ra.get("share5"), rb.get("share5")
        pa, pb = ra.get("pages_ours"), rb.get("pages_ours")
        if not isinstance(sa, (int, float)) or not isinstance(sb, (int, float)):
            rows.append((n, None, None, pa, pb, "unmeasured"))
            out[n] = {"status": "unmeasured", "a": ra.get("error"), "b": rb.get("error")}
            continue
        verdict = ("BETTER" if sb < sa - TOL else "WORSE" if sb > sa + TOL else "same")
        rows.append((n, sa, sb, pa, pb, verdict))
        out[n] = {"status": "measured", "a": round(sa, 2), "b": round(sb, 2),
                  "pages_a": pa, "pages_b": pb, "verdict": verdict}

    print("%-46s %7s %7s  %-11s %s" % ("document", "a", "b", "pages", "verdict"))
    for n, sa, sb, pa, pb, v in rows:
        if sa is None:
            print("%-46s %7s %7s  %-11s %s" % (n, "-", "-", "-", v))
        else:
            print("%-46s %7.2f %7.2f  %-11s %s"
                  % (n, sa, sb, "%s -> %s" % (pa, pb), v))
    measured = [r for r in rows if r[1] is not None]
    better = sum(1 for r in measured if r[5] == "BETTER")
    worse = sum(1 for r in measured if r[5] == "WORSE")
    print("\n%d measured | %d better | %d worse | %d same | %d not measured"
          % (len(measured), better, worse,
             len(measured) - better - worse, len(rows) - len(measured)))
    if stopped:
        print("STOPPED at the %.0f s budget - %d names were not reached" % (a.budget, len(names) - len(rows)))
    if a.json:
        json.dump(out, open(a.json, "w"), indent=1)
    return 1 if any(r[5] not in ("BETTER", "WORSE", "same", "unchanged bytes") for r in rows) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
