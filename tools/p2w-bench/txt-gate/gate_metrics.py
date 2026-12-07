#!/usr/bin/env python3
"""gate_metrics.py - one document in, one record out: the five quantities the gate compares.

The record holds exactly what a writer change can make worse in this area, and nothing
else:

    rows_intact / rows_total   ROW INTEGRITY, measured exactly as tools/p2w-bench/
                               txt-rows.py measures it (see _rows(): the words sharing a
                               baseline are one row; the row is intact when its words, in
                               x order, appear contiguously inside one .txt line). That
                               definition is used verbatim rather than re-invented, so
                               this gate's number is comparable with the one the project
                               already records: 8,465 of 9,572 rows (88.4 %), 132 documents
                               fully intact on the engine this baseline was taken on.
    t02_position               the official check: pairs / share / verdict
    t13_amount_columns         the official check: source / preserved / verdict
    t08_line_order             the official check: partners / in_order / verdict
    pushed / pushed_bad        cells the writer placed RIGHT of the column the page drew

The three official checks are taken from verify_txt.compare() itself, not re-derived:
the numbers this gate has to agree with (229 pass on t02, 0 fail) are that function's
numbers, and a second implementation of them would be a second opinion about the same
page rather than a regression check.

PUSHED CELLS. TxtWriter.forwardRow places a cell one column past the end of the cell
before it (`if (col <= end && k > 0) col = end + 1`). When a cell's TEXT overruns the
x-extent the page gave it, the next cell is therefore placed right of the column the
page drew it at - the known remaining fault in this area (105 of 213 bad t02 pairs).
`pushed` counts cells placed 1+ columns right of their own column; `pushed_bad` counts
those beyond t02's own tolerance, i.e. the subset that is also a bad t02 pair. Both are
recorded per cell, so the gate can name the cell that moved and by how many columns.

WHY THE ROW METRIC IS NOT MY OWN. A row metric invented here would be a second ruler:
the other agents' patches are judged against 88.4 %, and a gate that reports 66 % for
the same engine would be measuring a different object (a stricter one, which counts a
column displacement inside a row that did arrive as one line - that is t02's and
`pushed`'s question, and counting it twice would double-charge one fault).

USAGE
    python3 gate_metrics.py --pdf DIR --txt DIR --out baseline.json [--jobs 2]
    python3 gate_metrics.py --one <pdf> <txt>
"""
import argparse
import concurrent.futures as cf
import json
import os
import re
import sys
import traceback

HERE = os.path.dirname(os.path.abspath(__file__))
# Where verify_txt.py and txt-rows.py live: the tree's own bench directory, or $P2W_BENCH.
#
# THE DEFAULT WAS A GUESS AND IT WAS WRONG FOR EVERY CALLER. It said /scratch/work/repo, and no
# clone lives there - the fixer clones to /scratch/work/CS, the relay to /scratch/work/RG. Measured
# 07 Dec: `bash tools/p2w-bench/txt-gate/regress-txt-gate.sh` converted the corpus twice (82 + 81
# files, 0 failed) and then died on `ModuleNotFoundError: No module named 'verify_txt'`, and with
# PYTHONPATH set to the tree it died again on
# `FileNotFoundError: /scratch/work/repo/tools/p2w-bench/txt-rows.py`. A gate that cannot start
# reads exactly like a gate that refused, which is the failure regress-txt-gate.sh's own header
# already records for the shell half of the same bug - the shell half was fixed and this half was
# not.
#
# This file sits at <repo>/tools/p2w-bench/txt-gate/, so the bench directory is its PARENT and does
# not need to be guessed at all. P2W_BENCH still overrides, for a bench tree checked out elsewhere.
BENCH = os.environ.get("P2W_BENCH") or os.path.dirname(HERE)
sys.path.insert(0, BENCH)

import fitz                     # noqa: E402  (the row reader needs the page, not the model)
import verify_txt as V          # noqa: E402

# The project's own row-integrity reader, imported rather than re-implemented: its
# `_norm` and its intact test are the ones the recorded 88.4 % was measured with. The
# module is named with a hyphen, so it is loaded by path.
import importlib.util           # noqa: E402
_spec = importlib.util.spec_from_file_location(
    "txt_rows", os.path.join(BENCH, "txt-rows.py"))
R = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(R)

# The writer's row tolerance, from TxtWriter.java:77 (`ROW_TOL = 0.5f`), applied the way
# TxtWriter.java:851 applies it: |by - rowBy| <= ROW_TOL * max(rowSize, lineSize).
ROW_TOL = 0.5
SEP = re.compile(r"(?: {2,})")


def _tol(col):
    """t02's tolerance, verbatim: max(POS_TOLERANCE, POS_DRIFT * column)."""
    return max(V.POS_TOLERANCE, V.POS_DRIFT * col)


# --------------------------------------------------------------------------- rows
def _rows(path):
    """[(page, baseline, text)] - every row the page drew, with its identity.

    txt-rows.py's pdf_rows(), line for line: the words that share a baseline are one
    row, joined in x order and whitespace-normalised, and the baseline is
    spans[].origin[1] and not the bbox top (txt-rows.py records why: a 15 pt caps line
    and a 1 pt invisible duplicate share a baseline and sit 12.5 pt apart by bbox top).
    The page and baseline are carried out as well, so a regression can name the row
    instead of a percentage. Same rows, same order, same normalisation.
    """
    rows = []
    d = fitz.open(path)
    for pg in d:
        byy = {}
        for blk in pg.get_text("dict")["blocks"]:
            if blk.get("type") != 0:
                continue
            for ln in blk.get("lines", []):
                spans = ln.get("spans", [])
                if not spans:
                    continue
                base = spans[0].get("origin", (0, ln["bbox"][3]))[1]
                txt = R._norm("".join(sp.get("text", "") for sp in spans))
                if not txt:
                    continue
                byy.setdefault(round(base, 1), []).append((ln["bbox"][0], txt))
        for k in sorted(byy):
            parts = [t for _x, t in sorted(byy[k], key=lambda p: p[0])]
            t = R._norm(" ".join(parts))
            if t:
                rows.append((pg.number, k, t))
    d.close()
    return rows


def _row_integrity(pdf, txt):
    """(total, intact, [broken rows]) using txt-rows.py's own intact test."""
    rows = _rows(pdf)
    with open(txt, encoding="utf-8", errors="replace") as f:
        blob = "\n".join(R._norm(l) for l in f.read().splitlines())
    broken = [{"page": p, "y": y, "row": t[:160]}
              for (p, y, t) in rows if t not in blob]
    return len(rows), len(rows) - len(broken), broken


# ------------------------------------------------------------------- pushed cells
def _place(line, cells):
    """[(col, gap)] if every cell text occurs on `line` in order, else None.

    The cells are placed by ORDERED SUBSTRING SEARCH, not by splitting on whitespace:
    the writer pads a cell only as far as the column it wants, so a cell that lands
    immediately after the one before it is separated by ONE space (forwardRow's
    minimum). Splitting on 2+ spaces merges them and reports a faithful row as welded -
    measured on 360_restaurant_menu, whose rows read
    "Paneer Tikka ......................................................... 320".
    `gap` is the distance from the end of the previous cell; 0 means welded.
    """
    cols, end = [], 0
    for k, c in enumerate(cells):
        at = line.find(c, end)
        if at < 0:
            return None
        cols.append((at, at - end if k else 1))
        end = at + len(c)
    return cols


def _line_index(lines):
    """(stripped line, index) sorted - a row's candidate lines are found by prefix.

    A row is written left to right, so the .txt line that carries it begins with the
    row's first cell once the padding in front of it is stripped.
    """
    return sorted((ln.strip(), i) for i, ln in enumerate(lines) if ln.strip())


def _cands(ents, prefix):
    import bisect
    lo = bisect.bisect_left(ents, (prefix, -1))
    out = []
    while lo < len(ents) and ents[lo][0].startswith(prefix):
        out.append(ents[lo][1])
        lo += 1
    return out


def _cell_rows(pages):
    """[(page, baseline, [cells])] - drawn cells grouped into rows the writer's way.

    The writer's own rule (TxtWriter.java:851): a line joins the open row when its
    baseline is within ROW_TOL * max(size) of the row's. Cells of a printing annotation
    are excluded (verify_txt's `ann` flag): the writer does not place their text at the
    annotation's rect, so they carry no evidence about placement.
    """
    rows = []
    for pg in pages:
        cells = [l for l in pg["lines"] if l["text"].strip() and not l.get("ann")]
        cells.sort(key=lambda l: (l["by"], l["x"]))
        cur, cur_by, cur_size = [], None, 0.0
        for l in cells:
            size = l.get("size") or 0.0
            if cur and abs(l["by"] - cur_by) <= ROW_TOL * max(cur_size, size):
                cur.append(l)
                cur_size = max(cur_size, size)
            else:
                if cur:
                    rows.append((pg["number"], round(cur_by, 2), cur))
                cur, cur_by, cur_size = [l], l["by"], size
        if cur:
            rows.append((pg["number"], round(cur_by, 2), cur))
    return rows


def _pushed(pages, lines, mid):
    """([pushed cell detail], pushed_bad) - cells placed right of their own column."""
    if not mid:
        return [], 0
    index = _line_index(lines)
    used = set()
    pushed, bad = [], 0
    for pno, by, cs in _cell_rows(pages):
        if len(cs) < 2:
            continue
        texts = [c["text"].strip() for c in cs]
        cols = None
        for li in _cands(index, texts[0]):
            if li in used:
                continue
            cols = _place(lines[li], texts)
            if cols is not None:
                used.add(li)
                break
        if cols is None:
            continue                 # the row did not arrive as one line: rows own it
        if any(g == 0 for _c, g in cols[1:]):
            continue                 # welded: no placement to read
        want = [round(c["x"] / mid) for c in cs]
        if any(b <= a for a, b in zip(want, want[1:])):
            continue                 # the page's own x order is not increasing
        for c, w, (col, _g) in zip(cs, want, cols):
            d = col - w
            if d >= 1:
                pushed.append({"page": pno, "y": by, "text": c["text"][:40],
                               "want": w, "got": col, "by": d})
                if d > _tol(w):
                    bad += 1
    return pushed, bad


# ------------------------------------------------------------------------ measure
def measure(pdf, txt):
    checks = V.compare(pdf, txt)          # the three official checks, verbatim

    def verdict(cid):
        s, t, ok, app = checks[cid]
        return {"source": s, "txt": t,
                "verdict": "abstain" if not app else ("pass" if ok else "fail")}

    total, intact, broken = _row_integrity(pdf, txt)

    pages = V._src_pages(pdf)
    lines = V._txt_lines(txt)
    mid, _pairs = V._ruler(V._src_cells(pages), lines)
    pushed, bad = _pushed(pages, lines, mid)

    return {"document": os.path.splitext(os.path.basename(pdf))[0],
            "rows_total": total, "rows_intact": intact,
            "rows_intact_pct": round(100.0 * intact / total, 1) if total else 100.0,
            "rows_broken": broken,
            "t02": verdict("t02_position"),
            "t13": verdict("t13_amount_columns"),
            "t08": verdict("t08_line_order"),
            "pushed": len(pushed), "pushed_bad": bad, "pushed_detail": pushed}


def _job(args):
    pdf, txt = args
    try:
        return measure(pdf, txt), None
    except Exception:
        return None, {"document": os.path.splitext(os.path.basename(pdf))[0],
                      "error": traceback.format_exc(limit=2)}


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf")
    ap.add_argument("--txt")
    ap.add_argument("--out")
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--one", nargs=2, metavar=("PDF", "TXT"))
    a = ap.parse_args(argv[1:])

    if a.one:
        print(json.dumps(measure(a.one[0], a.one[1]), indent=2))
        return 0

    pdfs = sorted(os.path.join(a.pdf, f) for f in os.listdir(a.pdf)
                  if f.lower().endswith(".pdf"))
    work = []
    for p in pdfs:
        base = os.path.splitext(os.path.basename(p))[0]
        t = os.path.join(a.txt, base + ".txt")
        if not os.path.isfile(t):
            print("!! no .txt for %s - not measured" % base, file=sys.stderr)
            continue
        work.append((p, t))
    print("measuring %d documents, %d jobs" % (len(work), a.jobs), file=sys.stderr)
    recs, errors = [], []
    with cf.ProcessPoolExecutor(max_workers=a.jobs) as ex:
        for i, (r, e) in enumerate(ex.map(_job, work), 1):
            if r is not None:
                recs.append(r)
            if e is not None:
                errors.append(e)
            if i % 25 == 0:
                print("  %d/%d" % (i, len(work)), file=sys.stderr)
    recs.sort(key=lambda r: r["document"])
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump({"documents": recs, "errors": errors,
                   "measured": len(recs), "requested": len(work)}, f,
                  indent=1, sort_keys=True)
    print("wrote %s: %d documents, %d errors" % (a.out, len(recs), len(errors)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
