#!/usr/bin/env python3
"""probe_spacer_auto.py - what does GOOGLE charge an EMPTY spacer paragraph whose w:line is
carried by lineRule=auto instead of lineRule=exact?

Attempt 94's synthetic probe measured the exact-line charge as max(2.65 pt, 2.29 x declared)
(240 tw -> 2.65, 200 tw -> 2.21 for an auto line). The 2.65 pt FLOOR is what the table spacer
pays today: the spacer is before=G-line, line=L exact, so before+line = G (LO-neutral) but
Google is charged before + max(2.65, 2.29 L) = G + 2.65 - L, i.e. at least 2.6 pt over.

If an AUTO line is charged (w:line/240) x 2.65 with no floor, then declaring the remainder in
w:line with lineRule=auto and w:line=1 charges ~0.011 pt, and before = G - 1 tw makes Google's
total exactly G with before+line still equal to G to the twip (LibreOffice-neutral).

This builds ONE document with five blocks. Each block is: a marker paragraph, a spacer (or
none), a one-row table. The distance from the marker's baseline to the table cell's baseline is
read off the Google export; the control block (no spacer) is the baseline that everything is
compared against.

USAGE  python3 probe_spacer_auto.py --out /scratch/work/probe-spacer/SPACERPROBE.docx
"""
import argparse
import os
import zipfile

HEAD = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        '<w:body>')
TAIL = ('<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>'
        '<w:pgMar w:top="550" w:right="0" w:bottom="0" w:left="0" w:header="0" w:footer="0" '
        'w:gutter="0"/><w:cols w:space="0"/></w:sectPr></w:body></w:document>')

CT = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
      '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
      '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
      '<Default Extension="xml" ContentType="application/xml"/>'
      '<Override PartName="/word/document.xml" '
      'ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
      '</Types>')
RELS = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '<Relationship Id="rId1" '
        'Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" '
        'Target="word/document.xml"/></Relationships>')


def para(text, before=0, line=240, rule="auto", sz=20):
    return ('<w:p><w:pPr><w:snapToGrid w:val="0"/>'
            '<w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" '
            'w:before="%d" w:after="0" w:line="%d" w:lineRule="%s"/>'
            '<w:ind w:left="0" w:right="0" w:firstLine="0"/></w:pPr>'
            '<w:r><w:rPr><w:rFonts w:ascii="DejaVuSans" w:hAnsi="DejaVuSans" w:cs="DejaVuSans"/>'
            '<w:sz w:val="%d"/><w:szCs w:val="%d"/></w:rPr>'
            '<w:t xml:space="preserve">%s</w:t></w:r></w:p>' % (before, line, rule, sz, sz, text))


def spacer(before, line, rule):
    return ('<w:p><w:pPr><w:snapToGrid w:val="0"/>'
            '<w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" '
            'w:before="%d" w:after="0" w:line="%d" w:lineRule="%s"/>'
            '<w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p>' % (before, line, rule))


def table(text):
    return ('<w:tbl><w:tblPr><w:tblW w:w="4000" w:type="dxa"/><w:tblInd w:w="0" w:type="dxa"/>'
            '<w:tblBorders><w:top w:val="nil"/><w:left w:val="nil"/><w:bottom w:val="nil"/>'
            '<w:right w:val="nil"/><w:insideH w:val="nil"/><w:insideV w:val="nil"/></w:tblBorders>'
            '<w:tblLayout w:type="fixed"/>'
            '<w:tblCellMar><w:top w:w="0" w:type="dxa"/><w:left w:w="0" w:type="dxa"/>'
            '<w:bottom w:w="0" w:type="dxa"/><w:right w:w="0" w:type="dxa"/></w:tblCellMar>'
            '</w:tblPr><w:tblGrid><w:gridCol w:w="4000"/></w:tblGrid>'
            '<w:tr><w:trPr><w:trHeight w:val="240" w:hRule="atLeast"/><w:cantSplit/></w:trPr>'
            '<w:tc><w:tcPr><w:tcW w:w="4000" w:type="dxa"/></w:tcPr>'
            '<w:p><w:pPr><w:snapToGrid w:val="0"/>'
            '<w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" '
            'w:before="75" w:after="0" w:line="165" w:lineRule="exact"/></w:pPr>'
            '<w:r><w:rPr><w:rFonts w:ascii="DejaVuSans" w:hAnsi="DejaVuSans" w:cs="DejaVuSans"/>'
            '<w:sz w:val="14"/><w:szCs w:val="14"/></w:rPr>'
            '<w:t xml:space="preserve">%s</w:t></w:r></w:p></w:tc></w:tr></w:tbl>' % text)


# (marker, spacer-or-None)
BLOCKS = [
    ("M0", None),                       # control: no spacer at all
    ("M1", (303, 1, "exact")),          # HEAD's form: whole gap in before, hairline exact
    ("M2", (303, 1, "auto")),           # the same numbers, lineRule=auto
    ("M3", (283, 21, "auto")),          # before+line still 304, auto line
    ("M4", (283, 21, "exact")),         # attempt 99's knee: 21 tw exact (floor 2.65)
    ("M5", (251, 53, "exact")),         # knee at 2.65 pt declared
]


def build(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    parts = [HEAD]
    for i, (m, sp) in enumerate(BLOCKS):
        parts.append(para("A%s" % m, before=400 if i else 0))
        if sp:
            parts.append(spacer(*sp))
        parts.append(table("B%s" % m))
    parts.append(TAIL)
    doc = "".join(parts)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", CT)
        z.writestr("_rels/.rels", RELS)
        z.writestr("word/document.xml", doc)
    return path


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/scratch/work/probe-spacer/SPACERPROBE.docx")
    a = ap.parse_args()
    print("wrote", build(a.out))
