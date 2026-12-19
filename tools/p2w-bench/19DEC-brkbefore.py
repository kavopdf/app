#!/usr/bin/env python3
"""19DEC-brkbefore.py - a page break with no paragraph of its own.

A body paragraph whose only content is `<w:r><w:br w:type="page"/></w:r>` costs a line box on the
page it ENDS, and when that page is already at the foot of the sheet the box is pushed onto a sheet
of its own - a blank page. `w:pageBreakBefore` on the paragraph that STARTS the next page costs
nothing on the page it leaves. Same break, no box.

    python3 brkbefore.py --in a.docx --out b.docx
"""
import argparse, zipfile
from lxml import etree

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
DOCXML = "word/document.xml"


def is_pure_break(p):
    if etree.QName(p).localname != "p":
        return False
    for ch in p:
        if etree.QName(ch).localname == "pPr":
            continue
        if etree.QName(ch).localname != "r":
            return False
        for g in ch:
            if etree.QName(g).localname == "rPr":
                continue
            if etree.QName(g).localname != "br" or (g.get(W + "type") or "") != "page":
                return False
    brs = [b for b in p.iter(W + "br") if (b.get(W + "type") or "") == "page"]
    return len(brs) == 1


def move(body):
    kids = list(body)
    moved = 0
    for i, el in enumerate(kids):
        if not is_pure_break(el):
            continue
        nxt = None
        for j in range(i + 1, len(kids)):
            if etree.QName(kids[j]).localname in ("p", "tbl"):
                nxt = kids[j]
                break
        if nxt is None:
            continue
        if etree.QName(nxt).localname == "tbl":
            # A table cannot carry pageBreakBefore, so the break gets a paragraph of its own that
            # STARTS the new page: a 1 twip exact box with pageBreakBefore costs nothing on the
            # page it leaves, where the old break paragraph cost a line box on it.
            tiny = etree.Element(W + "p")
            tp = etree.SubElement(tiny, W + "pPr")
            etree.SubElement(tp, W + "pageBreakBefore")
            sp = etree.SubElement(tp, W + "spacing")
            sp.set(W + "before", "0")
            sp.set(W + "after", "0")
            sp.set(W + "line", "1")
            sp.set(W + "lineRule", "exact")
            tr = etree.SubElement(tp, W + "rPr")
            etree.SubElement(tr, W + "sz").set(W + "val", "2")
            body.insert(list(body).index(nxt), tiny)
            body.remove(el)
            moved += 1
            continue
        if etree.QName(nxt).localname != "p":
            continue
        pPr = nxt.find(W + "pPr")
        if pPr is None:
            pPr = etree.Element(W + "pPr")
            nxt.insert(0, pPr)
        if pPr.find(W + "pageBreakBefore") is None:
            pbb = etree.Element(W + "pageBreakBefore")
            # schema order: pageBreakBefore comes before spacing/ind/jc but after pStyle/keepNext
            pPr.insert(0, pbb)
        body.remove(el)
        moved += 1
    return moved


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="src", required=True)
    ap.add_argument("--out", dest="dst", required=True)
    a = ap.parse_args()
    zin = zipfile.ZipFile(a.src)
    root = etree.fromstring(zin.read(DOCXML))
    n = move(root.find(W + "body"))
    xml = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
    with zipfile.ZipFile(a.dst, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            zout.writestr(item, xml if item.filename == DOCXML else zin.read(item.filename))
    zin.close()
    print("%s: %d break paragraph(s) folded into pageBreakBefore" % (a.src, n))


if __name__ == "__main__":
    main()
