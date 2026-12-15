#!/usr/bin/env python3
"""gink.py - GOOGLE'S OWN INK, per page, beside the engine's judged height.

WHY THIS EXISTS.

FINDINGS/16DEC-PER-PAGE-AUDIT-OF-THE-15-GOOGLE-REFUSALS-41-PAGES-MEASURED-agent.md states, in its
own "UNVERIFIED, and it matters" section, that "Google's own ink is not measurable from this pod",
and every page-count finding since 10 Dec has reasoned from the LibreOffice render for that reason.
It is measurable, and it always was: `gpage.py` exports the Google-rendered PDF to
`/scratch/work/gpage-<suffix>-<stem>.pdf` and keeps it on disk. That export IS Google's layout -
its page count, its per-page ink, its line positions. Fifteen runs have chosen arms from a model
compared against LibreOffice because nobody measured the renderer the refusal is about.

So this tool takes the exports gpage.py leaves behind, measures each page's lowest ink, and prints
it beside the engine's own judged page height from the `-Dp2w.debugBudget=1 -Dp2w.debugFlow=1`
conversion of the same document. What it produces is the number every shave arm has been guessing
at: HOW MANY POINTS OF HEIGHT GOOGLE SPENDS THAT THE MODEL DOES NOT CHARGE.

USAGE

    # 1. the engine's own numbers, one conversion per document
    java -Dp2w.debugBudget=1 -Dp2w.debugFlow=1 -cp out:... ConvertOne <pdf> <dir> 2> <stem>.log

    # 2. Google's render, which leaves its export on disk
    python3 tools/p2w-bench/gpage.py --tag <tag> --suffix arm1 --stems a,b,c

    # 3. this tool
    python3 tools/p2w-bench/gink.py --suffix arm1 --model-dir <dir of ConvertOne logs>
    python3 tools/p2w-bench/gink.py --suffix arm1 --stems a,b --json /scratch/work/gink.json

WHAT THE COLUMNS MEAN

  g_pages    Google's page count for the exported document (this is the refusal).
  src_pages  the source PDF's own page count (the number the document is refused against).
  model_pt   the engine's judged height for the page it rewrote, or for the whole document when it
             rewrote nothing: `AUTOPAGE-FINAL spacing=<tw>` / 20, else the last `BUDGET` line's
             (written + extra) / 20. The engine's own claim about the page.
  ink        the lowest ink on each page, in points from that page's top, measured over text,
             drawings and images. This is Google's own geometry, not a model of it.
  room_pt    page height - model_pt: the slack the model believes it has on the sheet. A page whose
             ink runs past the sheet while the model claims room is a page the model under-charges.
             There is no "total height" column on purpose - see measure_pdf().

WHAT THIS TOOL DOES NOT DO. It does not say which element spends the missing height - that needs
the per-element trace (census stream) against these line positions. It does not decide anything: it
prints a measurement and its arithmetic, and nothing here is a claim about a document this tool was
not given.

NOTHING IS WRITTEN except the optional --json, and no file is deleted.
"""
import argparse
import glob
import json
import os
import re
import sys

PAGE_W_PT = None          # set per page from the PDF; there is no global assumption


def _lowest_ink(page):
    """The lowest ink on a page, in points from its top, or None if nothing is drawn.

    Text, drawings and images, with two exclusions that are measurements rather than preferences:

    * a drawing that covers more than 90 % of the page is a background rect, not content. The
      engine paints a full-page background on the Account forms, and counting it pins "ink" to the
      paper edge on all ten of their sheets (the same exclusion the 16 Dec per-page audit used).
    * a near-white fill with no stroke draws nothing a reader sees, and the page's own background
      is emitted that way.
    """
    import pymupdf
    h = page.rect.height
    w = page.rect.width
    ys = []
    for b in page.get_text("blocks"):
        if b[4].strip():
            ys.append(b[3])
    for dr in page.get_drawings():
        r = dr["rect"]
        if r.width * r.height > 0.90 * w * h:
            continue
        fill = dr.get("fill")
        if fill is not None and dr.get("color") is None and min(fill) > 0.95:
            continue
        ys.append(r.y1)
    for im in page.get_image_info():
        bb = im["bbox"]
        if (bb[2] - bb[0]) * (bb[3] - bb[1]) > 0.90 * w * h:
            continue
        ys.append(bb[3])
    ys = [y for y in ys if y < h - 1]
    return (max(ys) if ys else None), h


def measure_pdf(path):
    """Per-page ink for one Google export."""
    import pymupdf
    d = pymupdf.open(path)
    pages = []
    for pg in d:
        ink, h = _lowest_ink(pg)
        pages.append({"ink_pt": None if ink is None else round(ink, 2), "height_pt": round(h, 2),
                      "words": len(pg.get_text("text").split())})
    n = d.page_count
    d.close()
    # NO SINGLE "TOTAL HEIGHT" IS PRINTED, AND THIS IS WHY.
    #
    # The first two forms of this tool both summed something across pages and both were wrong on
    # a real document. Charging every page but the last its full paper turned a 2-page refusal of
    # a 1-page source into a 1534 pt total for an 842 pt sheet. Summing the per-page ink bottoms
    # instead double-counts an ANCHORED object: on `300_prescription_rx` Google's page 2 carries
    # the two footer lines at y 11.5-31.9 AND a signature image at y 648-692, because the image is
    # placed at its own absolute y and simply travelled with its anchor paragraph - so the sum read
    # 1528.6 pt for a document whose real overflow is two lines of text.
    #
    # A page's ink bottom is a fact. "How much height this document spends" is an interpretation
    # that needs the mechanism of the particular document, so this tool prints the facts and leaves
    # that sentence to the finding that names the mechanism.
    return {"pages": n, "per_page": pages,
            "last_ink_pt": pages[-1]["ink_pt"] if pages else None,
            "height_pt": pages[0]["height_pt"] if pages else None}


def model_height(log_path):
    """The engine's judged height for a document, from its ConvertOne debug log.

    `AUTOPAGE-FINAL spacing=N` is the height the engine believes the FINAL bytes lay at (it is
    computed on the finished page, see DocxWriter's own note), so it wins. Without a rewrite the
    page's own claim is `written + extra` from its last BUDGET line: the exact sum plus the term
    that stands for what Google adds because it has no w:lineRule="exact".
    """
    try:
        txt = open(log_path, encoding="utf-8", errors="replace").read()
    except Exception:
        return None, "no-log"
    m = None
    for m in re.finditer(r"AUTOPAGE-FINAL spacing=(\d+)", txt):
        pass
    if m:
        return round(int(m.group(1)) / 20.0, 2), "AUTOPAGE-FINAL"
    budgets = re.findall(r"BUDGET written=(\d+) flow=(\d+) extra=(\d+)", txt)
    if budgets:
        w, f, e = (int(x) for x in budgets[-1])
        return round((w + e) / 20.0, 2), "BUDGET written+extra"
    return None, "no-number"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--suffix", required=True, help="the arm label gpage.py was run with")
    ap.add_argument("--pdf-dir", default="/scratch/work",
                    help="where gpage.py left gpage-<suffix>-<stem>.pdf (default /scratch/work)")
    ap.add_argument("--model-dir", default="", help="directory of ConvertOne debug logs (<stem>.log)")
    ap.add_argument("--stems", default="", help="comma-separated; default every export found")
    ap.add_argument("--src-dir", default="/scratch/work/p2w/corpus", help="source PDFs, for src_pages")
    ap.add_argument("--json", default="")
    a = ap.parse_args()

    stems = [s for s in a.stems.split(",") if s] or None
    rows = []
    for p in sorted(glob.glob(os.path.join(a.pdf_dir, "gpage-%s-*.pdf" % a.suffix))):
        stem = os.path.basename(p)[len("gpage-%s-" % a.suffix):-4]
        if stems and stem not in stems:
            continue
        g = measure_pdf(p)
        src_pages = None
        sp = os.path.join(a.src_dir, stem + ".pdf")
        if os.path.exists(sp):
            import pymupdf
            d = pymupdf.open(sp)
            src_pages = d.page_count
            d.close()
        m_pt, m_src = (None, "")
        if a.model_dir:
            m_pt, m_src = model_height(os.path.join(a.model_dir, stem + ".log"))
            # THE MODEL NUMBER IS ONE PAGE'S, SO IT IS ONLY COMPARED ON A ONE-PAGE SOURCE.
            #
            # `AUTOPAGE-FINAL spacing=` is computed on the page the rewrite last wrote - measured
            # here on `041122-Account_Opening_Form`, whose 9 pages each claim ~16,000 tw and whose
            # AUTOPAGE-FINAL reads 12,470 tw: that is its LAST page, not the document. Printed
            # beside Google's 14 pages it would read "the model claims 623.5 pt for a 14-sheet
            # document", which is a sentence about nothing. The number is kept in --json with its
            # source named, and left out of the table where it would be misread.
            if src_pages is not None and src_pages != 1:
                m_pt = None
        row = {"stem": stem, "g_pages": g["pages"], "src_pages": src_pages,
               "model_pt": m_pt, "model_from": m_src,
               "last_ink_pt": g["last_ink_pt"], "page_height_pt": g["height_pt"],
               "per_page": g["per_page"], "pdf": p}
        if m_pt is not None:
            row["room_pt"] = round((g["height_pt"] or 0) - m_pt, 2)
        rows.append(row)

    if not rows:
        print("no export found for suffix %r in %s" % (a.suffix, a.pdf_dir), file=sys.stderr)
        return 1

    print("GOOGLE'S OWN RENDER vs THE ENGINE'S JUDGED HEIGHT - suffix %r" % a.suffix)
    print("  %-42s %3s %3s %9s %7s  %s"
          % ("document", "g", "src", "model_pt", "room", "Google ink bottom per page (pt)"))
    print("  (model_pt and room are the engine's own claim for a ONE-PAGE source; a multi-page"
          " source prints '-' - see model_height())")
    for r in rows:
        inks = " ".join("p%d:%s" % (i + 1, "-" if p["ink_pt"] is None else "%.1f" % p["ink_pt"])
                        for i, p in enumerate(r["per_page"]))
        print("  %-42s %3d %3s %9s %7s  %s"
              % (r["stem"][:42], r["g_pages"], r["src_pages"],
                 "-" if r["model_pt"] is None else "%.1f" % r["model_pt"],
                 "-" if "room_pt" not in r else "%+.1f" % r["room_pt"], inks))
    refused = [r for r in rows if r["src_pages"] is not None and r["g_pages"] > r["src_pages"]]
    print("\n  %d document(s) rendered; %d refused (Google pages > source pages)."
          % (len(rows), len(refused)))
    print("  room = page height - model_pt: the slack the model believes it has on the sheet.")
    print("  A page whose Google ink runs past the sheet edge while the model claims room is a")
    print("  page the model under-charges; the per-page ink is the fact, the mechanism is not.")
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(rows, f, indent=1)
        print("  wrote %s" % a.json)
    return 0


if __name__ == "__main__":
    sys.exit(main())
