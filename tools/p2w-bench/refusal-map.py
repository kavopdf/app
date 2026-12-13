#!/usr/bin/env python3
"""refusal-map.py - WHY each refused document refuses, measured off the two renders.

WHY THIS EXISTS. `pagecount.py` prints the page delta and a census of the surplus page, but
the census is only as good as the `extra_pages` field in the store, and on 13 Dec every
refused record in `benchmarks/gverify/` had no such field - so the census column was empty
for all 16 and the table said "who is refused" without saying "why". The open question the
12/13 Dec findings leave behind is exactly this one:

    FINDINGS/BANDS-OTHER-TWO-CANNOT-PAY-PARTIAL-PAYMENT-REFUTED-13DEC-fixer.md:46-47
      "Nothing found this run separates them; that is the open question, and it is worth
       more than another gap arm."

This file separates them. It reads the two RENDERS - Google's export of the .docx and
LibreOffice's conversion of the same .docx - and measures, per page, the lowest TEXT ink
(drawings are excluded: a full-page background rule sits at the paper's edge on every page
of every document and would make every page read as "full"), then reports

    LOtot   the content height LibreOffice lays, in points
    Gtot    the content height Google lays, in points
    ratio   Gtot / LOtot
    LOedge  the paper minus LibreOffice's page-1 bottom: how much room the LO page had
    surplus the lowest text ink on Google's LAST page: how much content moved to a new sheet

and names the mechanism:

    tail-spill   LO's page 1 already reaches the paper (LOedge <= EDGE_PT) and the surplus
                 is a short tail. The content is the right height; Google lays it a little
                 lower and the last blocks cross. A gap shave can pay this.
    G-expands    LO's page 1 has room left (LOedge > EDGE_PT) and Google still answers with
                 a second sheet, i.e. Google lays the same content materially taller
                 (ratio >= 1.15). No gap on the page can pay this; only a rewrite that
                 re-lays the line boxes can, and that is what the autoPage arm does.
    equal        neither: the two renderers lay the same height and disagree only on the
                 break. Named, not guessed.

USAGE
    # 1. put the .docx on a release and let gpage.py render them (it saves each export)
    gh release upload <tag> /scratch/work/p2w/out/*.docx
    python3 tools/p2w-bench/gpage.py --tag <tag> --suffix map1 --stems-from refused.txt
    # 2. convert the same .docx with LibreOffice
    soffice --headless --convert-to pdf -outdir /scratch/work/lo /scratch/work/p2w/out/*.docx
    # 3. the map
    python3 tools/p2w-bench/refusal-map.py --google-suffix map1 --lo-dir /scratch/work/lo

Reads nothing from the stores and writes nothing: every number is measured from a render
named on the command line, so a stale store cannot be mistaken for a fresh measurement.
"""
import argparse
import glob
import os
import sys

EDGE_PT = 8.0      # LO's page 1 within this of the paper is "full"
EXPAND_RATIO = 1.15


def text_ink(pdf):
    """The lowest text ink on each page, in points. Drawings are NOT included.

    A background rule spans the sheet on every page of every document, so including
    drawings makes every page read 842.2 of 841.9 and the whole measurement says nothing.
    """
    import pymupdf
    d = pymupdf.open(pdf)
    out = []
    for pg in d:
        b = None
        for blk in pg.get_text("blocks"):
            if not blk[4].strip():
                continue
            r = pymupdf.Rect(blk[:4])
            b = r if b is None else b | r
        out.append(round(b.y1, 1) if b is not None else 0.0)
    h = round(d[0].rect.height, 1) if d.page_count else 0.0
    d.close()
    return out, h


def total(bottoms, h):
    if not bottoms:
        return 0.0
    return round((len(bottoms) - 1) * h + bottoms[-1], 1)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--google-suffix", default="map1",
                    help="the --suffix gpage.py was run with; it saved gpage-<suffix>-<stem>.pdf")
    ap.add_argument("--google-dir", default="/scratch/work")
    ap.add_argument("--lo-dir", default="/scratch/work/lo")
    ap.add_argument("--corpus-dir", default="/scratch/work/p2w/corpus")
    ap.add_argument("--stems-from", default="",
                    help="file of stems; default is every gpage-<suffix>-*.pdf found")
    a = ap.parse_args(argv)

    if a.stems_from:
        stems = [s.strip() for s in open(a.stems_from, encoding="utf-8") if s.strip()]
    else:
        pre = os.path.join(a.google_dir, "gpage-%s-" % a.google_suffix)
        stems = sorted(os.path.basename(p)[len(os.path.basename(pre)):-4]
                       for p in glob.glob(pre + "*.pdf"))

    print("%-40s %4s %4s %4s %8s %8s %6s %7s %7s  %s"
          % ("document", "src", "G", "LO", "Gtot", "LOtot", "ratio", "LOedge", "surplus", "mechanism"))
    print("-" * 118)
    counts = {}
    for n in stems:
        src = os.path.join(a.corpus_dir, n + ".pdf")
        gp = os.path.join(a.google_dir, "gpage-%s-%s.pdf" % (a.google_suffix, n))
        lp = os.path.join(a.lo_dir, n + ".pdf")
        src_pages = text_ink(src)[0] if os.path.exists(src) else []
        g = text_ink(gp) if os.path.exists(gp) else None
        l = text_ink(lp) if os.path.exists(lp) else None
        if g is None or l is None:
            print("%-40s %4s %4s %4s %8s %8s %6s %7s %7s  %s"
                  % (n, len(src_pages), "?" if g is None else len(g[0]),
                     "?" if l is None else len(l[0]), "-", "-", "-", "-", "-",
                     "no render: %s" % ("google" if g is None else "libreoffice")))
            continue
        gb, gh = g
        lb, lh = l
        gtot, ltot = total(gb, gh), total(lb, lh)
        ratio = round(gtot / ltot, 2) if ltot else None
        loedge = round(lh - lb[0], 1)
        surplus = gb[-1] if len(gb) > 1 else 0.0
        if ratio is not None and ratio >= EXPAND_RATIO:
            mech = "G-expands"
        elif loedge <= EDGE_PT:
            mech = "tail-spill"
        else:
            mech = "equal"
        counts[mech] = counts.get(mech, 0) + 1
        print("%-40s %4d %4d %4d %8s %8s %6s %7s %7s  %s"
              % (n, len(src_pages), len(gb), len(lb), gtot, ltot, ratio, loedge, surplus, mech))
    print("-" * 118)
    print("  " + ", ".join("%s %d" % (k, v) for k, v in sorted(counts.items()))
          or "  nothing measured")
    print("  EDGE_PT %.1f pt, EXPAND_RATIO %.2f - a mechanism is named from the renders, never assumed."
          % (EDGE_PT, EXPAND_RATIO))
    return 0


if __name__ == "__main__":
    sys.exit(main())
