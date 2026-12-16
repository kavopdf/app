#!/usr/bin/env python3
"""gprofile.py - WHERE the surplus height is, page by page, instead of only that there is one.

WHY THIS EXISTS. `gpage-local.py` answers one question - how many pages did Google make of this
document - and that is the number a refusal is defined by. It is not the number a fix needs. A
refusal of 12 pages for 9 says the document is three pages too long and nothing about which three,
and every arm on `00_page_count` for two weeks has been chosen from that single number: the
line-box re-parameterisation, the floored line, the auto construct, the crossing-gap clamp, the
negative `w:before`. Each one moved the total and none of them was aimed at a page.

The profile aims it. For each page of the Google export and of the source it prints the y of the
lowest ink, so the surplus is localised to a page and priced in points:

    $ gprofile.py --google gpage-local-a300_prescription_rx.pdf \\
                  --source corpus/300_prescription_rx.pdf

    page   google    source   google free   source free
       1    797.9     802.5          44.1           39.4
       2     41.8         -             -              -

    300_prescription_rx  1 source page -> 2 Google pages
    surplus 41.8 pt over 2 pages; the first page where Google breaks and the source does not is 2
    the block Google pushed is 41.8 pt tall and page 1 had 44.1 pt free, so this is a near miss of
    2.3 pt, not a page of extra height

WHY IT IS NOT `lastpage_ink_bottom`. That field is the last page only, and on every document in
this corpus the last page is the SMALLEST page: 041122-Account_Opening_Form's twelfth page carries
11.2 pt of ink while pages 3, 5, 6, 8 and 10 are half empty. Read alone it says "a tiny orphan at
the end", which is the one thing the document is not. The whole profile says the payer is five
half-empty pages, and that is a different search.

WHAT COUNTS AS INK. Text blocks and drawings, with two exclusions, because both are present on
every page of every document here and both make the number constant and useless:

  * a drawing whose height is more than 90 % of the page - a page border or a background panel -
    which is drawn on page 1 and on page 12 alike
  * any element whose bottom is within 2 pt of the page edge, for the same reason

Excluding them is why this tool reports 797.9 for a page whose raw ink bottom is 842.2. The raw
number is printed too, as `raw`, so nothing is hidden from a reader who wants it.

USAGE
    gprofile.py --google <export.pdf> --source <source.pdf> [--json]
    gprofile.py --dir <exports> --corpus <corpus dir>      # every export in a directory

The exports are the ones `gpage-local.py` keeps beside itself (`/scratch/work/gpage-local-<tag>.pdf`).

EXIT 0 profiled | 1 a file could not be read
"""
import argparse
import glob
import json
import os
import sys


def _ink_bottom(page):
    """(ink bottom, raw bottom) of one page, in points, top of page is 0."""
    h = page.rect.height
    raw = 0.0
    ink = 0.0
    for b in page.get_text("blocks"):
        y1 = b[3]
        raw = max(raw, y1)
        if y1 > h - 2:
            continue
        ink = max(ink, y1)
    for d in page.get_drawings():
        r = d["rect"]
        raw = max(raw, r.y1)
        if r.height > h * 0.9:
            continue
        if r.y1 > h - 2:
            continue
        ink = max(ink, r.y1)
    return round(ink, 1), round(raw, 1)


def profile(path):
    import pymupdf
    doc = pymupdf.open(path)
    out = []
    for pg in doc:
        ink, raw = _ink_bottom(pg)
        out.append({"ink": ink, "raw": raw, "height": round(pg.rect.height, 1)})
    return out


def compare(name, g, s):
    """Print the table and the one sentence a fix is chosen from."""
    n = max(len(g), len(s))
    h = g[0]["height"] if g else (s[0]["height"] if s else 0.0)
    print("page   google    source   google free   source free")
    for i in range(n):
        gi = g[i]["ink"] if i < len(g) else None
        si = s[i]["ink"] if i < len(s) else None
        gf = round(h - gi, 1) if gi is not None else None
        sf = round(h - si, 1) if si is not None else None
        print("%4d   %6s    %6s   %11s   %11s"
              % (i + 1, gi if gi is not None else "-", si if si is not None else "-",
                 gf if gf is not None else "-", sf if sf is not None else "-"))
    print()
    if not s:
        print("%s  no source page count - profile printed, no comparison" % name)
        return
    print("%s  %d source page(s) -> %d Google page(s)" % (name, len(s), len(g)))
    if len(g) <= len(s):
        print("  no surplus: Google is not longer than the source on this document")
        return
    # The first page where Google's page ends above the source's page of the same number is where
    # the break moved. That page, not the last one, is where the height went.
    first = None
    for i in range(min(len(g), len(s))):
        if g[i]["ink"] < s[i]["ink"] - 1.0:
            first = i + 1
            break
    tail = g[len(s)]["ink"] if len(g) > len(s) else 0.0
    short = [i + 1 for i in range(min(len(g), len(s))) if g[i]["ink"] < s[i]["ink"] - 1.0]
    print("  surplus %.1f pt of ink on the page after the source's last; the first page Google "
          "breaks early is %s" % (tail, first if first else "none (the surplus is at the end only)"))
    if short:
        print("  pages where Google's ink ends above the source's: %s"
              % ", ".join(str(p) for p in short))
        free = round(h - g[first - 1]["ink"], 1) if first else 0.0
        print("  page %s had %.1f pt free below its lowest ink" % (first, free) if first else "")
    print("  the last page carries %.1f pt of ink%s"
          % (tail, " - an orphan, not a page of extra height" if tail < 120 else ""))
    # WHAT THIS TOOL CANNOT TELL YOU, SAID HERE SO NOBODY READS IT INTO THE NUMBERS.
    #
    # The ink on the pushed page is NOT the space the block needs, and the difference is not small.
    # A paragraph's w:before is not drawn at the top of a page, so a block that needs 76.2 pt
    # (before 68.5 + a 7.7 pt line) can show 41.8 pt of ink when it lands on page 2 - measured 16 Dec
    # on 300_prescription_rx, where this tool first printed "page 1 had 44.1 pt free and the block it
    # pushed is 41.8 pt, so this is a near miss of 2.3 pt" and the declaration says it was 32.1 pt
    # short. price-list-right-aligned-amounts is the same trap: 60.5 pt of ink, 103.2 pt of
    # declaration (before 94.9 + a 7.7 pt line), against 101.2 pt free - short by 2.0 pt, not the
    # 40.7 pt of room the ink alone suggests. So the free space above is real and the ink below is a
    # LOWER BOUND on the requirement; the requirement itself is `w:before + w:line` on the first
    # paragraph of the pushed block, and that is in the docx, not in the render.
    if len(g) > len(s):
        print("  the block's ink on the page it was pushed to is a LOWER BOUND on what it needs: a")
        print("  paragraph's w:before is not drawn at a page top, so read `w:before + w:line` on the")
        print("  first paragraph of the pushed block in the docx before calling this a near miss.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--google", help="a Google export PDF kept by gpage-local.py")
    ap.add_argument("--source", help="the source PDF for the same document")
    ap.add_argument("--dir", help="a directory of gpage-local-*.pdf exports")
    ap.add_argument("--corpus", help="the corpus directory the --dir exports came from")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    pairs = []
    if a.google:
        pairs.append((os.path.basename(a.google), a.google, a.source))
    if a.dir:
        for p in sorted(glob.glob(os.path.join(a.dir, "gpage-local-*.pdf"))):
            tag = os.path.basename(p)[len("gpage-local-"):-4]
            # gpage-local tags carry a per-run prefix; the document name is what follows it, and
            # the caller passes the corpus so the lookup is by suffix, longest match first.
            src = None
            if a.corpus and os.path.isdir(a.corpus):
                cands = sorted(glob.glob(os.path.join(a.corpus, "*.pdf")), key=len, reverse=True)
                for c in cands:
                    stem = os.path.basename(c)[:-4]
                    if tag.endswith(stem):
                        src = c
                        break
            pairs.append((tag, p, src))
    if not pairs:
        ap.error("give --google/--source or --dir/--corpus")

    rc = 0
    results = {}
    for name, gp, sp in pairs:
        try:
            g = profile(gp)
        except Exception as e:
            print("%s: cannot read %s (%s)" % (name, gp, e))
            rc = 1
            continue
        s = []
        if sp and os.path.exists(sp):
            try:
                s = profile(sp)
            except Exception as e:
                print("%s: cannot read source %s (%s)" % (name, sp, e))
                rc = 1
        if a.json:
            results[name] = {"google": g, "source": s}
        else:
            compare(name, g, s)
            print()
    if a.json:
        print(json.dumps(results, indent=1))
    return rc


if __name__ == "__main__":
    sys.exit(main())
