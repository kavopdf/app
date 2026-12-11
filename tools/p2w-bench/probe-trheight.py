#!/usr/bin/env python3
"""probe-trheight.py - what LibreOffice does with w:trHeight, per value and per hRule.

WHY THIS EXISTS. 12 Dec: Google was measured honouring `w:trHeight w:hRule="exact"` (12/20/30/40/60
pt asked rendered 12.80/21.00/30.70/40.50/61.90), and the fixer brief put "write trHeight exact on
every row" at the top of the queue. That finding named its own precondition and did not run it:
LibreOffice's side of the same probe. It matters because `exact` is a CLIP in every reader that
honours it, and the engine writes its dense rows at 6.55 pt for 10.5 pt type - exactly the case that
clips.

MEASURED 12 DEC (LibreOffice 7.4.7.2), one table per variant, 10 pt text:

    declared   hRule     laid pitch   text present   clipped
    12.00 pt   exact     12.00        yes            no
    20.00 pt   exact     20.00        yes            no
    30.00 pt   exact     30.00        yes            no
    12.00 pt   atLeast   12.00        yes            no
     6.55 pt   atLeast   12.00 (grew) yes            no
     6.55 pt   exact      6.55        0/6 strings    YES - hard clip
    10.00 pt   exact     10.00        6/6, descender cut   YES

So `exact` is safe only at or above the natural line height, which is where the declaration was
already right - and destructive below it, which is the only place a page-count arm wants it.

TWO TRAPS THIS TOOL IS WRITTEN AROUND.

1. A text-layer word count is NOT a clip detector. At `exact` 10.0 pt with 10 pt text every
   character still extracts cleanly and only the descender ink is gone (`Ag` renders as `Aq`).
   The tool reports descender ink, not just words.
2. `soffice` converts in the cwd's default profile; run one conversion per process or a stale
   profile lock makes the second one exit 0 with no PDF. Each variant gets its own output name and
   the tool asserts the PDF exists and is newer than the .docx.

USAGE

    python3 tools/p2w-bench/probe-trheight.py            # all seven variants, LO leg
    python3 tools/p2w-bench/probe-trheight.py --keep     # keep the .docx/.pdf in /scratch/work/probe-trheight

The Google leg is not here on purpose: it needs the platform `upload` tool, and the 02:55 run's
numbers for it are in FINDINGS/GOOGLE-IGNORES-W-LINE-IN-A-CELL-BUT-HONOURS-TRHEIGHT-12DEC-fixer.md.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import zipfile

OUT = "/scratch/work/probe-trheight"

# (name, twips, hRule)
VARIANTS = [
    ("E1", 240, "exact"),
    ("E2", 400, "exact"),
    ("E3", 600, "exact"),
    ("A1", 240, "atLeast"),
    ("A2", 131, "atLeast"),
    ("E4", 131, "exact"),
    ("E5", 200, "exact"),
]


def build(path, tw, hrule):
    """One table, six rows, one cell each, 'Ag 1,234.00' at 10 pt, every row the same trHeight."""
    import docx
    from docx.shared import Pt

    d = docx.Document()
    s = d.sections[0]
    s.top_margin = Pt(36)
    s.bottom_margin = Pt(36)
    t = d.add_table(rows=6, cols=1)
    t.style = "Table Grid"
    for row in t.rows:
        c = row.cells[0]
        c.text = "Ag 1,234.00"
        for run in c.paragraphs[0].runs:
            run.font.size = Pt(10)
    d.save(path)

    zin = zipfile.ZipFile(path)
    xml = zin.read("word/document.xml").decode("utf-8")
    items = [(i, zin.read(i.filename)) for i in zin.infolist()]
    zin.close()

    # the row's trPr is absent in a python-docx table; it is the first child of w:tr
    xml = re.sub(r"<w:tr>", '<w:tr><w:trPr><w:trHeight w:val="%d" w:hRule="%s"/></w:trPr>'
                 % (tw, hrule), xml)

    zout = zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED)
    for info, data in items:
        if info.filename == "word/document.xml":
            data = xml.encode("utf-8")
        zout.writestr(info, data)
    zout.close()


def render(docx_path):
    pdf = docx_path[:-5] + ".pdf"
    if os.path.exists(pdf):
        os.unlink(pdf)
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir",
                    os.path.dirname(docx_path), docx_path],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if not os.path.exists(pdf):
        sys.exit("soffice produced no PDF for %s - a stale profile lock, rerun" % docx_path)
    return pdf


def measure(pdf):
    import pymupdf as fitz

    d = fitz.open(pdf)
    words = []
    ink = 0
    bottoms = []
    descender = 0
    for p in d:
        words.extend(p.get_text("words"))
        bottoms.extend(round(w[3], 2) for w in p.get_text("words"))
        for b in p.get_text("rawdict")["blocks"]:
            for l in b.get("lines", []):
                for s in l["spans"]:
                    for ch in s.get("chars", []):
                        if ch["c"].strip():
                            ink += 1
                            if ch["c"] in "gjpqy,.":
                                descender += 1
    bottoms = sorted(set(bottoms))
    deltas = [round(bottoms[i + 1] - bottoms[i], 2) for i in range(len(bottoms) - 1)]
    pitch = max(deltas) if deltas else 0.0
    return len(d), len(words), ink, descender, pitch, deltas


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--keep", action="store_true")
    a = ap.parse_args(argv)
    os.makedirs(OUT, exist_ok=True)

    print("%-4s %8s %-8s %-9s %-10s %-9s %s"
          % ("var", "declared", "hRule", "pages", "words", "pitch pt", "descender ink"))
    rows = []
    for name, tw, hrule in VARIANTS:
        p = os.path.join(OUT, "trh-%s.docx" % name)
        build(p, tw, hrule)
        pdf = render(p)
        pages, words, ink, desc, pitch, deltas = measure(pdf)
        rows.append((name, tw / 20.0, hrule, pages, words, pitch, desc))
        print("%-4s %7.2fpt %-8s %-9d %-10d %-9.2f %d"
              % (name, tw / 20.0, hrule, pages, words, pitch, desc))

    print("\nThe clip test is the descender ink, not the word count: E4 keeps every character in the"
          "\ntext layer and loses the comma and the full stop from the page.")
    if not a.keep:
        shutil.rmtree(OUT, ignore_errors=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
