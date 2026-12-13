#!/usr/bin/env python3
"""probe-cellbox.py - read the natural line height a renderer lays inside a TABLE CELL, per face.

WHY THIS EXISTS
  The scoped auto cell box (FINDINGS/SCOPED-AUTO-CELL-BOX-CLEARS-4-GOOGLE-AND-COSTS-14-LO-13DEC)
  clears four Google page-count refusals and moves LibreOffice ink on fourteen documents. The cause
  was measured on one document: the arm takes `1.18 em` out of `w:before` and LibreOffice lays its
  own natural line instead, so the row is 2 twips short and the ink walks up the page. The fix is
  `before' = before + line - r*size` with the FACE's own `r` - and no tool in this repo can tell a
  run what `r` is. calibrate.py has `r` for five substitute faces and Arial's is size-dependent.

WHAT IT MEASURES
  One table, one row per (face, size). Each row is a single cell whose paragraph is written
  `w:before="0" w:line="240" w:lineRule="auto"` and whose `w:trHeight` is 1 with `hRule="atLeast"`,
  so the row's height IS the renderer's own line height for that face at that size. The rows are
  laid one after another with no spacing, so the row height is the distance between two baselines
  in the render, and `r = rowHeight / size`.

USAGE
    python3 tools/p2w-bench/probe-cellbox.py --lo            # LibreOffice, local, no network
    python3 tools/p2w-bench/probe-cellbox.py --make          # write the .docx and stop
    python3 tools/p2w-bench/probe-cellbox.py --google --tag <release tag> --suffix <label>

  --google uploads the .docx to a GitHub release asset and renders it through Drive with the same
  three calls gpage.py uses, then reads the row pitch off the exported PDF. It deletes what it made.
"""
import argparse, os, subprocess, sys

OUT = "/scratch/work/probe-cellbox"
FACES = ["Times New Roman", "Arial", "DejaVu Sans", "Liberation Serif", "Courier New"]
SIZES = [7, 8, 9, 10, 12]          # points
TEXT = "Agjy"


def build_docx(path):
    """A table of one-line rows, one per (face, size), each row as tall as its own line box."""
    from docx import Document
    from docx.shared import Pt, Twips
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement

    doc = Document()
    sec = doc.sections[0]
    sec.top_margin = sec.bottom_margin = Twips(720)
    doc.add_paragraph("probe-cellbox: one row per (face, size), lineRule=auto, trHeight=1 atLeast")
    tbl = doc.add_table(rows=0, cols=3)
    tbl.style = "Table Grid"
    for face in FACES:
        for size in SIZES:
            row = tbl.add_row()
            # trHeight 1 twip, atLeast: the row is exactly as tall as the renderer's line box
            trPr = row._tr.get_or_add_trPr()
            h = OxmlElement("w:trHeight")
            h.set(qn("w:val"), "1")
            h.set(qn("w:hRule"), "atLeast")
            trPr.append(h)
            cells = row.cells
            for i, txt in enumerate((face, str(size), "Agjy\nBkpz")):
                cell = cells[i]
                for li, line in enumerate(txt.split("\n")):
                    p = cell.paragraphs[0] if li == 0 else cell.add_paragraph()
                    pf = p.paragraph_format
                    pf.space_before = Pt(0)
                    pf.space_after = Pt(0)
                    # w:line="240" w:lineRule="auto" - one whole line, laid by the renderer itself
                    pPr = p._p.get_or_add_pPr()
                    sp = OxmlElement("w:spacing")
                    sp.set(qn("w:before"), "0")
                    sp.set(qn("w:after"), "0")
                    sp.set(qn("w:line"), "240")
                    sp.set(qn("w:lineRule"), "auto")
                    pPr.append(sp)
                    run = p.add_run(line)
                    run.font.size = Pt(size)
                    run.font.name = face
                    rpr = run._element.get_or_add_rPr()
                    rf = rpr.find(qn("w:rFonts"))
                    if rf is None:
                        rf = OxmlElement("w:rFonts")
                        rpr.insert(0, rf)
                    for a in ("w:ascii", "w:hAnsi", "w:cs"):
                        rf.set(qn(a), face)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    doc.save(path)
    return path


def rows_of(pdf):
    """(line_text, y_top) for every line of the probe table, in page order."""
    import pymupdf
    d = pymupdf.open(pdf)
    out = []
    for pg in d:
        lines = {}
        for w in pg.get_text("words"):
            x0, y0, x1, y1, txt = w[0], w[1], w[2], w[3], w[4]
            key = round(y0, 0)
            lines.setdefault(key, []).append((x0, txt))
        for key in sorted(lines):
            parts = [t for _, t in sorted(lines[key])]
            out.append((" ".join(parts), float(key)))
    d.close()
    return out


def measure(pdf, label):
    rows = rows_of(pdf)
    probe = []
    for txt, y in rows:
        for face in FACES:
            if txt.startswith(face + " "):
                rest = txt[len(face) + 1:].split()
                if rest and rest[0].isdigit():
                    probe.append((face, int(rest[0]), y))
                break
        if txt.strip().startswith("Bkpz") and probe:
            probe[-1] = (probe[-1][0], probe[-1][1], probe[-1][2], y)
    print("%s: %d probe rows" % (label, len(probe)))
    print("%-20s %5s %8s %9s %7s" % ("face", "size", "y_top", "row_pt", "r"))
    res = []
    for i, t in enumerate(probe):
        if len(t) < 4:
            continue
        face, size, y, y2 = t
        h = y2 - y
        r = h / size if size else float("nan")
        res.append((face, size, y, h, r))
        print("%-20s %5d %8.2f %9.2f %7.4f" % (face, size, y, h, r))
    return res


def lo(docx):
    os.makedirs(OUT, exist_ok=True)
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", OUT, docx],
                   check=True, capture_output=True, timeout=280)
    pdf = os.path.join(OUT, os.path.basename(docx).replace(".docx", ".pdf"))
    return measure(pdf, "LibreOffice")


def google(docx, tag, suffix, repo, folder):
    import asyncio
    from sarvam_tools import (GOOGLEDRIVE_UPLOAD_FROM_URL, GOOGLEDRIVE_COPY_FILE_ADVANCED,
                              GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE, GOOGLEDRIVE_DELETE_FILE)

    async def run():
        name = "probe-cellbox__%s" % suffix
        url = "https://github.com/%s/releases/download/%s/%s" % (repo, tag, os.path.basename(docx))
        made = []
        up = await GOOGLEDRIVE_UPLOAD_FROM_URL(
            source_url=url, name=name,
            mime_type="application/vnd.google-apps.document", parent_folder_id=folder)
        fid = (up or {}).get("id") or ((up or {}).get("file") or {}).get("id")
        made.append(fid)
        c = await GOOGLEDRIVE_COPY_FILE_ADVANCED(
            fileId=fid, name=name, mimeType="application/vnd.google-apps.document")
        did = (c or {}).get("id")
        made.append(did)
        e = await GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=did, mimeType="application/pdf")
        arts = (e or {}).get("artifacts") or []
        if not arts:
            raise SystemExit("no artifact from Drive")
        p = os.path.join(OUT, "google-%s.pdf" % suffix)
        with open(arts[0]["workspace_path"], "rb") as f:
            open(p, "wb").write(f.read())
        for x in made:
            try:
                await GOOGLEDRIVE_DELETE_FILE(fileId=x)
            except Exception:
                pass
        return p

    return measure(asyncio.run(run()), "Google")


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--make", action="store_true")
    ap.add_argument("--lo", action="store_true")
    ap.add_argument("--google", action="store_true")
    ap.add_argument("--tag", default="")
    ap.add_argument("--suffix", default="r1")
    ap.add_argument("--repo", default="kavopdf/app")
    ap.add_argument("--folder", default="1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA")
    a = ap.parse_args(argv)
    docx = os.path.join(OUT, "probe-cellbox.docx")
    build_docx(docx)
    print("wrote %s" % docx)
    if a.make:
        return 0
    if a.lo:
        lo(docx)
    if a.google:
        if not a.tag:
            raise SystemExit("--google needs --tag")
        google(docx, a.tag, a.suffix, a.repo, a.folder)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
