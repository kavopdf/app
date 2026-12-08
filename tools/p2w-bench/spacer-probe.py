#!/usr/bin/env python3
"""spacer-probe.py - test the non-displacing payment of a table row's shortfall, on ONE document.

WHY THIS EXISTS

  The single-line cell fill of `33863086` (DocxWriter.java:7631) exists for one reason, stated in
  its own comment: Google drops `w:trHeight` and lays the row at the cell's CONTENT height, so a
  cell written short of its row makes the table ramp. The fill pays that shortfall by moving the
  glyph to the row's foot (`cellBeforeTw = rowHeightTw - cellBoxTw`), which is a move the
  LibreOffice leg sees in full: 43 documents damaged, 9 helped (FINDINGS/CELL-FILL-IS-LOAD-BEARING-
  ON-NINE-AND-DAMAGING-ON-FORTY-THREE-07DEC-fixer.md).

  The same content height can be bought WITHOUT moving the text: append a zero-width trailing
  paragraph whose exact line height is the shortfall. The text keeps the page's own `w:before`;
  the cell's content still sums to the row height, which is all Google needs.

  Measured on 35_four_typefaces_one_page, 08 Dec:

      HEAD (fill)           share5 9.10
      fill off              share5 2.19   (its 15 Nov baseline)
      spacer, no fill       share5 2.22

  So the construct holds the LibreOffice leg at baseline while still paying Google's row height.

WHY IT IS A PROBE AND NOT A PATCH

  In LibreOffice the spacer changes nothing the fill changed - the text goes back to the page's own
  baseline either way - so the corpus table is the fill-deleted table (43 improved, 9 worse) and the
  gate refuses it. The nine documents that prefer the fill do not prefer the row's foot; they carry
  a cumulative vertical DRIFT (326_itr_computation reads median dy -4.02 pt, 68_journal
  -3.09 pt with the fill off, while 362_price_list_dense reads +0.01) and the fill's downward move
  accidentally cancels part of it. Fix the drift and this construct becomes a pure win.

USAGE

    python3 tools/p2w-bench/spacer-probe.py <doc> [--docx PATH]

  Reads a converted .docx (default /scratch/work/p2w/out/<doc>.docx, i.e. the engine's own output),
  appends the spacer to every short table cell, renders it with soffice, and scores it against the
  source PDF with benchmarks/p2w.py. Writes only under /scratch/work/spacer-probe/. Deletes nothing.
"""
import importlib.util
import os
import re
import shutil
import subprocess
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
CORPUS = "/scratch/work/p2w/corpus"
WORK = "/scratch/work/spacer-probe"


def spacer(deficit):
    return ('<w:p><w:pPr><w:spacing w:beforeAutospacing="0" w:afterAutospacing="0"'
            ' w:before="0" w:after="0" w:line="%d" w:lineRule="exact"/>'
            '<w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p>' % deficit)


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    doc = argv[0]
    dx = os.path.join("/scratch/work/p2w/out", doc + ".docx")
    if "--docx" in argv:
        dx = argv[argv.index("--docx") + 1]
    pdf = os.path.join(CORPUS, doc + ".pdf")
    for p in (dx, pdf):
        if not os.path.exists(p):
            print("missing: %s" % p)
            return 2

    src = zipfile.ZipFile(dx)
    xml = src.read("word/document.xml").decode("utf8")

    row_re = re.compile(r'<w:tr>.*?</w:tr>', re.S)

    def fix_row(rm):
        row = rm.group(0)
        h = re.search(r'<w:trHeight w:val="(\d+)"', row)
        if not h:
            return row
        rh = int(h.group(1))

        def fix_cell(cm):
            tc = cm.group(0)
            sp = re.search(r'w:before="(\d+)" w:after="(\d+)" w:line="(\d+)"', tc)
            if not sp:
                return tc
            deficit = rh - int(sp.group(1)) - int(sp.group(3))
            if deficit <= 0:
                return tc
            return tc[:-len("</w:tc>")] + spacer(deficit) + "</w:tc>"

        return re.sub(r'<w:tc>.*?</w:tc>', fix_cell, row, flags=re.S)

    new = re.sub(row_re, fix_row, xml)
    added = new.count('w:lineRule="exact"/><w:rPr><w:sz w:val="2"/>')
    if added == 0:
        print("%-40s no short cell - the fill is not this document's construct" % doc)
        return 1

    os.makedirs(WORK, exist_ok=True)
    out = zipfile.ZipFile(os.path.join(WORK, "x.docx"), "w", zipfile.ZIP_DEFLATED)
    for it in src.infolist():
        out.writestr(it, new if it.filename == "word/document.xml" else src.read(it.filename))
    out.close()

    subprocess.run(["soffice", "--headless", "--convert-to", "pdf",
                    os.path.join(WORK, "x.docx"), "--outdir", WORK],
                   capture_output=True, timeout=250)
    spec = importlib.util.spec_from_file_location("p2w", os.path.join(ROOT, "benchmarks", "p2w.py"))
    p2w = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(p2w)
    m = p2w.measure_doc(pdf, os.path.join(WORK, "x.docx"))
    print("%-40s spacers %3d  share5 %6.2f  share10 %6.2f  median %5.2f  max %6.2f"
          % (doc, added, m["share5"], m["share10"], m["median_pt"], m["max_pt"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
