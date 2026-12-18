#!/usr/bin/env python3
"""pgcharge.py - what Google Docs CHARGES for one paragraph, measured, not modelled.

WHY THIS EXISTS. Every page-count arm in this repository rests on one number: how tall Google
lays a paragraph against what the writer declared. `pgfloor.py` was written to measure it and
nothing did; the engine carries two constants that guess at it (`GOOGLE_LINE_EM = 1.18`, and
`googleLineExcessTw`'s `Math.max(4f, ...)` floor), and three arms on 18 Dec moved line boxes in
both directions and got three different page counts, which is what a guessed charge looks like.

HOW IT MEASURES. A paragraph's advance is not visible on its own; a MARK paragraph's y is. Each
probe is N identical paragraphs followed by one 10 pt `MARK` paragraph, on a page with no margins
and no styles, so the MARK's y IS N x the charge. Two Ns give the charge by subtraction, and the
MARK also proves the probe rendered.

    charge = (y(MARK, N) - y(MARK, 0)) / N

    KEEP N x charge UNDER 842 pt. At N=600 a 2.7466 pt paragraph puts the MARK on page 2 and the
    subtraction reads 1.3458 - half the truth, because a page break is not a paragraph.

MEASURED 18 DEC 2026 on engine 4c4ab5349244b4f2's own carrier paragraph, one Drive round trip
per probe (tags pgprobe-18dec-relay .. pgprobe5-18dec-relay):

    paragraph                                   N=100      N=300     charge
    empty, hairline line, nothing inside       284.37     833.68    2.7466 pt
    engine carrier (one anchored drawing)      284.37     833.68    2.7466 pt
    1 pt text run, hairline line               284.37     833.68    2.7466 pt
    MARK alone (N=0)                             9.71        -          -

    and by run size, hairline line, N=60, page 1 read:
        1 pt -> 2.7466    4 pt -> 4.8828    6 pt -> 7.3242    10 pt -> 12.207   20 pt -> 24.4141
        1 pt + w:before=100 tw (5 pt) -> 7.7466 = 5 + 2.7466

THE LAW. Google's advance is `w:before + 1.2207 * size`, floored at a run of 2.25 pt, and it
IGNORES `w:line` completely. 1.2207 is Calibri's own (ascender + descender + line gap) =
1221/1000. LibreOffice and Word advance `w:before + w:line`.

    Consequence for the writer: `w:line = 1 tw` with the pitch in `w:before` makes Google lay
    every line 2.7466 pt taller than LibreOffice does. A 600-line page is 1648 pt of growth on
    a 842 pt sheet.

    Consequence for the model: `googleLineExcessTw`'s floor of 4 pt is 1.25 pt too high at a 1 pt
    run, and its 1.18 em is 0.04 em too low above 6 pt.

WHAT IT IS NOT. This is the charge for a BODY paragraph. Inside a table cell the row's own
`w:trHeight` governs and the cell paragraph's charge is only visible as row growth - measured
18 Dec: writing 55 tw of `w:line` into cell paragraphs instead of the hairline took the 041122
pair's Google pages 7-10 from 686/434 to 839/696 pt of content, i.e. the same rule is right in
the flow and wrong in a cell. Any arm built on this number must be scoped to the body.

USAGE
    python3 pgcharge.py --build /scratch/work/pgchg          # write the probe .docx set
    gh release create <tag> /scratch/work/pgchg/*.docx
    python3 tools/p2w-bench/gpage.py --tag <tag> --suffix pgc1 --repo kavopdf/app \\
            --stems carr0,carr100,carr300,empt100,empt300,txt100,txt300,sz4,sz6,sz20
    python3 pgcharge.py --read /scratch/work --suffix pgc1
"""
import argparse
import os
import sys
import zipfile

CT = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
      '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
      '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
      '<Default Extension="xml" ContentType="application/xml"/>'
      '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
      '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
      '</Types>')
RELS = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
        '</Relationships>')
DRELS = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
         '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
         '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
         '</Relationships>')
STYLES = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
          '<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
          '<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:cs="Calibri"/>'
          '<w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr></w:rPrDefault>'
          '<w:pPrDefault><w:pPr><w:spacing w:after="0"/></w:pPr></w:pPrDefault></w:docDefaults>'
          '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style>'
          '</w:styles>')
NS = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
      'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
      'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
      'xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture" '
      'xmlns:wps="http://schemas.microsoft.com/office/word/2010/wordprocessingShape" '
      'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
      'xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006"')
SECT = ('<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>'
        '<w:pgMar w:top="0" w:right="0" w:bottom="0" w:left="0" w:header="0" w:footer="0" w:gutter="0"/>'
        '</w:sectPr>')
MARK = ('<w:p><w:pPr><w:snapToGrid w:val="0"/><w:spacing w:beforeAutospacing="0" w:afterAutospacing="0"'
        ' w:before="0" w:after="0" w:line="240" w:lineRule="auto"/></w:pPr>'
        '<w:r><w:rPr><w:sz w:val="20"/></w:rPr><w:t>MARK</w:t></w:r></w:p>')
EMPTY = ('<w:p><w:pPr><w:snapToGrid w:val="0"/><w:spacing w:beforeAutospacing="0" w:afterAutospacing="0"'
         ' w:before="0" w:after="0" w:line="1" w:lineRule="exact"/>'
         '<w:rPr><w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr></w:pPr></w:p>')
# The engine's own carrier prefix, kept in step with DocxWriter.SHAPE_PARA_PPR.
CARR_PPR = ('<w:p><w:pPr><w:snapToGrid w:val="0"/>'
            '<w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="0" w:after="0"'
            ' w:line="1" w:lineRule="exact"/><w:rPr><w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr></w:pPr>')


def text_para(size_half, before_tw=0):
    return ('<w:p><w:pPr><w:snapToGrid w:val="0"/><w:spacing w:beforeAutospacing="0"'
            ' w:afterAutospacing="0" w:before="%d" w:after="0" w:line="1" w:lineRule="exact"/>'
            '</w:pPr><w:r><w:rPr><w:sz w:val="%d"/></w:rPr><w:t>x</w:t></w:r></w:p>'
            % (before_tw, size_half))


def doc(body):
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document %s><w:body>' % NS
            + body + SECT + '</w:body></w:document>')


def write(path, xml):
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", CT)
        z.writestr("_rels/.rels", RELS)
        z.writestr("word/_rels/document.xml.rels", DRELS)
        z.writestr("word/styles.xml", STYLES)
        z.writestr("word/document.xml", xml)


def build(outdir):
    os.makedirs(outdir, exist_ok=True)
    # One carrier paragraph, copied out of a document this engine wrote, so the probe measures
    # the construct the engine actually emits and not a lookalike.
    carrier = None
    for cand in ("/scratch/work/p2w/out/041122-Account_Opening_Form.docx",):
        if not os.path.exists(cand):
            continue
        x = zipfile.ZipFile(cand).read("word/document.xml").decode("utf-8")
        i = x.find(CARR_PPR)
        if i < 0:
            continue
        depth, j = 0, i
        while j < len(x):
            import re as _re
            m = _re.compile(r"<w:p[ >]|</w:p>").search(x, j)
            if not m:
                break
            if m.group(0).startswith("</"):
                depth -= 1
                if depth == 0:
                    carrier = x[i:m.end()]
                    break
            else:
                depth += 1
            j = m.end()
        if carrier:
            break
    write(os.path.join(outdir, "carr0.docx"), doc(MARK))
    if carrier:
        for n in (100, 300):
            write(os.path.join(outdir, "carr%d.docx" % n), doc(carrier * n + MARK))
    for n in (100, 300):
        write(os.path.join(outdir, "empt%d.docx" % n), doc(EMPTY * n + MARK))
        write(os.path.join(outdir, "txt%d.docx" % n), doc(text_para(2) * n + MARK))
    for tag, half in (("sz4", 8), ("sz6", 12), ("sz10", 20), ("sz20", 40)):
        write(os.path.join(outdir, "%s.docx" % tag), doc(text_para(half) * 60 + MARK))
    write(os.path.join(outdir, "bef100.docx"), doc(text_para(2, 100) * 60 + MARK))
    print("wrote the probe set to %s" % outdir)


def read(gdir, suffix):
    import pymupdf
    rows = []
    for n in sorted(os.listdir(gdir)):
        if not (n.startswith("gpage-%s-" % suffix) and n.endswith(".pdf")):
            continue
        stem = n[len("gpage-%s-" % suffix):-4]
        d = pymupdf.open(os.path.join(gdir, n))
        y = None
        for p in d:
            for b in p.get_text("dict")["blocks"]:
                if b["type"] != 0:
                    continue
                for l in b["lines"]:
                    for s in l["spans"]:
                        if "MARK" in s["text"]:
                            y = round(s["origin"][1], 3)
                            break
                    if y is not None:
                        break
                if y is not None:
                    break
            if y is not None:
                break
        rows.append((stem, d.page_count, y))
    base = dict((s, y) for s, _, y in rows).get("carr0")
    print("%-10s %5s %9s %10s" % ("probe", "pages", "MARK y", "per para"))
    for stem, pages, y in rows:
        import re
        m = re.search(r"(\d+)$", stem)
        n = int(m.group(1)) if m and stem.startswith(("carr", "empt", "txt")) else None
        per = ""
        if n and base is not None and y is not None:
            per = "%.4f pt" % ((y - base) / n)
        print("%-10s %5d %9s %10s" % (stem, pages, y if y is not None else "-", per))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--build")
    ap.add_argument("--read")
    ap.add_argument("--suffix", default="pgc1")
    a = ap.parse_args(argv)
    if a.build:
        build(a.build)
        return 0
    if a.read:
        return read(a.read, a.suffix)
    ap.error("give --build or --read")


if __name__ == "__main__":
    sys.exit(main())
