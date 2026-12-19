#!/usr/bin/env python3
"""19DEC-breakrpr.py - give the tiny paragraph's RUNS the paragraph mark's own size.

THE DEFECT, measured on 041122-Account_Opening_Form (FINDINGS 19DEC §2): a page-break paragraph
declares

    <w:pPr><w:spacing w:line="1" w:lineRule="exact"/><w:rPr><w:sz w:val="2"/></w:rPr></w:pPr>
    <w:r><w:br w:type="page"/></w:r>

The paragraph MARK is 1 pt and the box is 1 twip exact, but the RUN carries no rPr at all. Word and
LibreOffice lay the exact box (1 twip). Google ignores `lineRule="exact"` when the run declares no
size and lays the run at its own default 11 pt - about 14 pt. So every page break costs ~13 pt that
the writer never charged, and on a page whose content already reaches the foot of the sheet the
break paragraph is pushed to a sheet of its own: a blank page carrying only the page number.

THE REPAIR is the run's own rPr, copied from the paragraph mark. It changes no text, no geometry and
no declaration; it only makes the run agree with the paragraph that holds it.

    python3 breakrpr.py --in a.docx --out b.docx [--dry]
"""
import argparse, zipfile
from lxml import etree

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
DOCXML = "word/document.xml"


def tw(el, attr):
    v = el.get(W + attr) if el is not None else None
    try:
        return int(v)
    except (TypeError, ValueError):
        return 0


def fix(body):
    touched = 0
    for p in body.iter(W + "p"):
        pPr = p.find(W + "pPr")
        if pPr is None:
            continue
        mark = tw(pPr.find(W + "rPr/" + W + "sz"), "val")
        if not (0 < mark <= 4):
            continue
        sp = pPr.find(W + "spacing")
        if sp is None or tw(sp, "line") > 2:
            continue
        if (sp.get(W + "lineRule") or "auto") != "exact":
            continue
        for r in p.findall(W + "r"):
            if r.find(W + "rPr") is not None:
                continue
            rPr = etree.SubElement(r, W + "rPr")
            r.remove(rPr)
            r.insert(0, rPr)
            sz = etree.SubElement(rPr, W + "sz")
            sz.set(W + "val", str(mark))
            szcs = etree.SubElement(rPr, W + "szCs")
            szcs.set(W + "val", str(mark))
            touched += 1
    return touched


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="src", required=True)
    ap.add_argument("--out", dest="dst", required=True)
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    zin = zipfile.ZipFile(a.src)
    root = etree.fromstring(zin.read(DOCXML))
    n = fix(root.find(W + "body"))
    if a.dry:
        print("%s: would give %d run(s) an rPr" % (a.src, n))
        return
    xml = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
    with zipfile.ZipFile(a.dst, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            zout.writestr(item, xml if item.filename == DOCXML else zin.read(item.filename))
    zin.close()
    print("%s: %d run(s) given an rPr" % (a.src, n))


if __name__ == "__main__":
    main()
