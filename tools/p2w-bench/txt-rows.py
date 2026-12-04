#!/usr/bin/env python3
"""Does a PDF's row survive as ONE line in the .txt?

WHY THIS EXISTS. Every .txt check in verify_txt.py asks a question about a LINE: t02_position
asks whether a line's x survived as its leading spaces, t08_line_order whether the lines arrive
in order. None of them asks whether the CELLS THAT SHARE A BASELINE STILL SHARE A LINE. So a
writer that puts each cell on its own line passes all of them.

Measured 04 Dec on the five most complex documents that the pipeline calls CLEAN (11-12 checks
applicable, 0 failing):

    document                                  pdf_rows  txt_lines  rows_intact  missing
    balance-sheet-and-profit-loss                   64        173           22       42
    bank-statement-5-pages                         175        585           30      145
    form16-part-b                                   59        114           22       37
    gst-invoice-multipage-item-table                 87        373           31       56
    table-across-page-break-repeated-header          60        468           12       48

A row like "(a) Equity share capital 3 180.00 180.00" becomes four lines, and t02_position is
happy with every one of them because each carries the right leading spaces. The row is gone and
nothing says so.

HOW A ROW IS DEFINED. The words that share a baseline, grouped the way _src_line_count groups
them: cells drawn across one baseline are ONE row. That is the unit the .txt spec promises to
keep on one line ("rows on one line, columns aligned by spaces").

WHAT COUNTS AS INTACT. The row's words, in x order, with whitespace collapsed, appear contiguously
inside a single .txt line. Nothing about the spacing is judged here - t02_position does that. This
check asks one question only: did the row stay together.
"""
import fitz, json, os, sys, glob

CORPUS = "/scratch/work/p2w/corpus"
OUT = "/scratch/work/p2w/out"
MANIFEST = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..",
                        "benchmarks", "corpus-manifest.txt")


def _norm(s):
    return " ".join(s.split())


def pdf_rows(path):
    """Every baseline's words, x-ordered, as one string. Cells on a baseline are one row."""
    rows = []
    d = fitz.open(path)
    for pg in d:
        byy = {}
        for w in pg.get_text("words"):
            byy.setdefault(round(w[1] / 3.0), []).append(w)
        for k in sorted(byy):
            ws = sorted(byy[k], key=lambda w: w[0])
            t = _norm(" ".join(w[4] for w in ws))
            if t:
                rows.append(t)
    d.close()
    return rows


def score(doc):
    pdf = os.path.join(CORPUS, doc + ".pdf")
    txt = os.path.join(OUT, doc + ".txt")
    if not os.path.exists(pdf) or not os.path.exists(txt):
        return None
    rows = pdf_rows(pdf)
    if not rows:
        return None
    blob = "\n".join(_norm(l) for l in open(txt, encoding="utf-8", errors="replace").read().splitlines())
    intact = sum(1 for r in rows if r in blob)
    return {"rows": len(rows), "intact": intact,
            "pct": round(100.0 * intact / len(rows), 1)}


def main(argv):
    names = [l.strip() for l in open(MANIFEST, encoding="utf-8") if l.strip()]
    if len(argv) and argv[0].startswith("--doc="):
        names = [argv[0].split("=", 1)[1]]
    out = {}
    for n in names:
        r = score(n)
        if r:
            out[n] = r
    if "--json" in argv:
        print(json.dumps(out, indent=1, sort_keys=True))
        return 0
    if not out:
        print("no document could be scored - the corpus or the output is not in place")
        return 3
    rows = sum(v["rows"] for v in out.values())
    intact = sum(v["intact"] for v in out.values())
    print("TXT ROW INTEGRITY: %d of %d rows survive as one line (%.1f%%)"
          % (intact, rows, 100.0 * intact / rows))
    print("  documents scored: %d" % len(out))
    full = [d for d, v in out.items() if v["intact"] == v["rows"]]
    print("  documents where EVERY row survived: %d" % len(full))
    print("")
    print("  worst 10:")
    for d, v in sorted(out.items(), key=lambda kv: kv[1]["pct"])[:10]:
        print("    %-44s %d/%d  %.1f%%" % (d[:44], v["intact"], v["rows"], v["pct"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
