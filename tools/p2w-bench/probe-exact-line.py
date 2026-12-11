#!/usr/bin/env python3
"""probe-exact-line.py - what an exact line box ACTUALLY does in LibreOffice.

WHY. The engine writes a pitch as `w:before` plus a hairline `w:line` and `lineRule="exact"`.
Google Docs does not implement `exact`; LibreOffice does. Three arms tried to close that gap on
11 Dec 2026 and all three moved the LibreOffice corpus (24, 38 and 50 documents worse). The reason
is arithmetic and this probe is the measurement behind it:

    pitch          = before + line
    first baseline = before + 0.8 * line      (LINE_BASE, DocxWriter)

and both hold at EVERY height, including boxes far shorter than the em - there is no clamp.

    python3 tools/p2w-bench/probe-exact-line.py            # build, render, print the table
    python3 tools/p2w-bench/probe-exact-line.py --keep     # leave the .docx and .pdf in /tmp

It needs `soffice` and PyMuPDF and nothing else. It writes only under /tmp.
"""
import os, sys, glob, shutil, subprocess
import zipfile
CT='''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
</Types>'''
RELS='''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>'''
def doc(before, line, size_half, n=3):
    ps=[]
    for i in range(n):
        ps.append('<w:p><w:pPr><w:spacing w:before="%d" w:after="0" w:line="%d" w:lineRule="exact"/></w:pPr>'
                  '<w:r><w:rPr><w:sz w:val="%d"/><w:szCs w:val="%d"/></w:rPr>'
                  '<w:t xml:space="preserve">Hg</w:t></w:r></w:p>' % (before, line, size_half, size_half))
    body="".join(ps)
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
            '<w:body>'+body+
            '<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>'
            '<w:pgMar w:top="0" w:right="0" w:bottom="0" w:left="0" w:header="0" w:footer="0" w:gutter="0"/>'
            '</w:sectPr></w:body></w:document>')
def make(path, before, line, size_half):
    with zipfile.ZipFile(path,"w",zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml",CT); z.writestr("_rels/.rels",RELS)
        z.writestr("word/document.xml",doc(before,line,size_half))
def build(d):
    os.makedirs(d, exist_ok=True)
    for line in [1, 5, 11, 20, 40, 80, 120, 160, 208, 240, 300]:
        make(os.path.join(d, "b200_l%d.docx" % line), 200, line, 16)
    for before in [0, 50, 221, 400]:
        make(os.path.join(d, "b%d_l11.docx" % before), before, 11, 16)


def render(d, out):
    os.makedirs(out, exist_ok=True)
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", out]
                   + sorted(glob.glob(os.path.join(d, "*.docx"))),
                   capture_output=True, timeout=280)


def report(d, out):
    import pymupdf, re
    print("%-6s %-6s %-34s %-8s %s" % ("before", "line", "baselines (pt)", "pitch", "first-before"))
    rows = []
    for f in sorted(glob.glob(os.path.join(out, "*.pdf"))):
        m = re.match(r"b(\d+)_l(\d+)", os.path.basename(f))
        b, l = int(m.group(1)), int(m.group(2))
        with pymupdf.open(f) as doc:
            ys = sorted({round(s["origin"][1], 2)
                         for bl in doc[0].get_text("dict")["blocks"]
                         for ln in bl.get("lines", [])
                         for s in ln["spans"]})
        rows.append((b, l, ys))
    for b, l, ys in sorted(rows):
        pitch = round(ys[1] - ys[0], 2) if len(ys) > 1 else 0.0
        first = round(ys[0] - b / 20.0, 2) if ys else 0.0
        print("%-6d %-6d %-34s %-8.2f %.2f" % (b, l, str(ys), pitch, first))
    print()
    print("pitch          = before + line, at every height")
    print("first baseline = before + 0.8 * line, at every height - there is no clamp")


def main(argv):
    keep = "--keep" in argv
    d = "/tmp/probe-exact-line/in" if keep else "/tmp/probe-exact-line/in"
    out = "/tmp/probe-exact-line/out"
    shutil.rmtree("/tmp/probe-exact-line", ignore_errors=True)
    build(d)
    render(d, out)
    if len(glob.glob(os.path.join(out, "*.pdf"))) == 0:
        print("soffice produced nothing - is it on PATH?")
        return 2
    report(d, out)
    if not keep:
        shutil.rmtree("/tmp/probe-exact-line", ignore_errors=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
