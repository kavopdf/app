#!/usr/bin/env python3
"""probe-cellbox-exact.py - what a renderer charges a TABLE CELL line box written lineRule="exact".

WHY THIS EXISTS
  `probe-cellbox.py` measures the `lineRule="auto"` cell box and finds Google and LibreOffice lay
  the SAME height (14 Dec: r = 1.10-1.29 em, centred on 1.17, every disagreement exactly the probe's
  1 pt quantisation). That kills the `cellGrowTw` family of arms, but it does not answer the case the
  engine actually writes: its dense rows are `w:line="9" w:lineRule="exact"`, and `probe-exact-line.py`
  shows LibreOffice treats `exact` as a hard clamp at every height. Google does not implement `exact`.
  The class inventory names this as the next measurement and nobody had run it.

WHAT IT MEASURES
  One table, one row per asked height, in a single cell of 10 pt Times New Roman, paragraph written
  `w:before="0" w:line="<asked>" w:lineRule="exact"`, `w:trHeight` 1 with `hRule="atLeast"` so the row
  is exactly as tall as the renderer lays. Rows are back to back, so the pitch between two baselines
  IS the height the renderer charged.

  asked 9 twips = 0.45 pt. A renderer that honours `exact` returns 0.45 pt. A renderer that ignores
  it returns its own natural line for 10 pt type, about 11 pt. There is no ambiguity in between.

USAGE
    python3 tools/p2w-bench/probe-cellbox-exact.py --lo
    python3 tools/p2w-bench/probe-cellbox-exact.py --make
    python3 tools/p2w-bench/probe-cellbox-exact.py --google --tag <release tag> --suffix <label>
"""
import argparse
import os
import subprocess
import sys

OUT = "/scratch/work/probe-cellbox-exact"
FACE = "Times New Roman"
SIZE = 10
ASKED = [9, 12, 15, 18, 24, 30, 40]          # twips of w:line


def build_docx(path):
    from docx import Document
    from docx.shared import Pt, Twips
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement

    doc = Document()
    sec = doc.sections[0]
    sec.top_margin = sec.bottom_margin = Twips(720)
    doc.add_paragraph("probe-cellbox-exact: one row per asked w:line, lineRule=exact, %d pt %s"
                      % (SIZE, FACE))
    tbl = doc.add_table(rows=0, cols=2)
    tbl.style = "Table Grid"
    for asked in ASKED:
        row = tbl.add_row()
        trPr = row._tr.get_or_add_trPr()
        h = OxmlElement("w:trHeight")
        h.set(qn("w:val"), "1")
        h.set(qn("w:hRule"), "atLeast")
        trPr.append(h)
        for i, txt in enumerate(("line=%d" % asked, "Agjy")):
            p = row.cells[i].paragraphs[0]
            pf = p.paragraph_format
            pf.space_before = Pt(0)
            pf.space_after = Pt(0)
            pPr = p._p.get_or_add_pPr()
            sp = OxmlElement("w:spacing")
            sp.set(qn("w:before"), "0")
            sp.set(qn("w:after"), "0")
            sp.set(qn("w:line"), str(asked))
            sp.set(qn("w:lineRule"), "exact")
            pPr.append(sp)
            run = p.add_run(txt)
            run.font.size = Pt(SIZE)
            run.font.name = FACE
            rpr = run._element.get_or_add_rPr()
            rf = rpr.find(qn("w:rFonts"))
            if rf is None:
                rf = OxmlElement("w:rFonts")
                rpr.insert(0, rf)
            for a in ("w:ascii", "w:hAnsi", "w:cs"):
                rf.set(qn(a), FACE)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    doc.save(path)
    return path


def read(pdf, label):
    """Row pitch per asked height, from the y of each `line=<n>` label."""
    import pymupdf
    d = pymupdf.open(pdf)
    ys = {}
    for pg in d:
        for w in pg.get_text("words"):
            if w[4].startswith("line="):
                try:
                    ys[int(w[4].split("=")[1])] = float(w[1])
                except ValueError:
                    pass
    d.close()
    print("%s: %d rows" % (label, len(ys)))
    print("%8s %10s %10s %10s" % ("asked_tw", "asked_pt", "laid_pt", "ratio"))
    res = {}
    order = [k for k in ASKED if k in ys]
    for i, asked in enumerate(order):
        if i + 1 < len(order):
            laid = ys[order[i + 1]] - ys[asked]
        else:
            laid = float("nan")
        res[asked] = laid
        print("%8d %10.2f %10.2f %10.3f" % (asked, asked / 20.0, laid, laid / (asked / 20.0)))
    return res


def lo(docx):
    d = "/scratch/work/probe-cellbox-exact-lo"
    os.makedirs(d, exist_ok=True)
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", d, docx],
                   check=True, capture_output=True, timeout=180)
    return read(os.path.join(d, os.path.basename(docx)[:-5] + ".pdf"), "LibreOffice")


def google(docx, tag, suffix, repo, folder):
    import asyncio

    async def run():
        from sarvam_tools import (GOOGLEDRIVE_UPLOAD_FROM_URL, GOOGLEDRIVE_FIND_FILE,
                                  GOOGLEDRIVE_COPY_FILE_ADVANCED,
                                  GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE, GOOGLEDRIVE_DELETE_FILE)
        name = "probe-cellbox-exact__%s" % suffix
        base = "https://github.com/%s/releases/download/%s/" % (repo, tag)
        made = []
        try:
            up = await GOOGLEDRIVE_UPLOAD_FROM_URL(
                source_url=base + os.path.basename(docx), name=name,
                mime_type="application/vnd.google-apps.document", parent_folder_id=folder)
            fid = (up or {}).get("id") or ((up or {}).get("file") or {}).get("id")
            if not fid:
                r = await GOOGLEDRIVE_FIND_FILE(
                    query="name = '%s' and '%s' in parents" % (name, folder), fields="files(id)")
                fs = (r or {}).get("files") or []
                fid = fs[0]["id"] if fs else None
            if not fid:
                raise SystemExit("upload-then-not-found")
            made.append(fid)
            c = await GOOGLEDRIVE_COPY_FILE_ADVANCED(
                fileId=fid, name=name, mimeType="application/vnd.google-apps.document")
            made.append((c or {}).get("id"))
            e = await GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(
                fileId=made[-1], mimeType="application/pdf")
            art = ((e or {}).get("artifacts") or [])[0]["workspace_path"]
            p = "/scratch/work/probe-cellbox-exact-google.pdf"
            with open(art, "rb") as f, open(p, "wb") as g:
                g.write(f.read())
            return read(p, "Google")
        finally:
            for fid in made:
                if fid:
                    try:
                        await GOOGLEDRIVE_DELETE_FILE(fileId=fid)
                    except Exception:
                        pass
    return asyncio.run(run())


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--make", action="store_true")
    ap.add_argument("--lo", action="store_true")
    ap.add_argument("--google", action="store_true")
    ap.add_argument("--tag", default="")
    ap.add_argument("--suffix", default="x1")
    ap.add_argument("--repo", default="kavopdf/app")
    ap.add_argument("--folder", default="1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA")
    a = ap.parse_args(argv)
    docx = os.path.join(OUT, "probe-cellbox-exact.docx")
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
