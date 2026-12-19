#!/usr/bin/env python3
"""margin-drop.py - remove the duplicated 1 pt margin-column paragraphs from a .docx.

The writer models a page as a 3-column layout table. The third column (a ~22.8 pt band between
the table's right border and the paper edge) receives a line-by-line COPY of the body column's
text at w:sz=2 (1 pt), one paragraph per source line. LibreOffice honours the collapsed exact
line box and lays 80 lines in ~4 pt. Google lays every one of those paragraphs as its own line
at ~2.2 pt with its own leading, so the copy costs ~220 pt of vertical space on each page it
appears on - and it duplicates text that is already in the body cell.

Kept: a paragraph whose text is only digits (the page number) - it is the only line in that
column that is not a duplicate.

    python3 margin-drop.py --in a.docx --out b.docx [--width 600] [--dry]
"""
import argparse, os, re, sys, zipfile
from lxml import etree

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
DOCXML = "word/document.xml"


def _tw(el, attr):
    v = el.get(W + attr) if el is not None else None
    try:
        return int(v)
    except (TypeError, ValueError):
        return 0


def _szs(p):
    out = set()
    for r in p.iter(W + "r"):
        sz = r.find(W + "rPr/" + W + "sz")
        out.add(_tw(sz, "val") if sz is not None else 0)
    return out


def _text(p):
    return "".join(t.text or "" for t in p.iter(W + "t"))


def transform(src, dst, width=600, dry=False, verbose=False):
    zin = zipfile.ZipFile(src)
    root = etree.fromstring(zin.read(DOCXML))
    body = root.find(W + "body")
    removed = 0
    cells = 0
    for tbl in body.iter(W + "tbl"):
        for tc in tbl.iter(W + "tc"):
            tcw = tc.find(W + "tcPr/" + W + "tcW")
            if tcw is None or _tw(tcw, "w") > width:
                continue
            paras = tc.findall(W + "p")
            if not paras:
                continue
            tiny = [p for p in paras if _szs(p) <= {0, 2, 4}]
            if len(tiny) != len(paras):
                continue          # not a pure 1 pt band
            keep = [p for p in tiny if re.fullmatch(r"[\s0-9]*", _text(p))]
            drop = [p for p in tiny if p not in keep]
            if not drop:
                continue
            cells += 1
            for p in drop:
                tc.remove(p)
                removed += 1
            if verbose:
                sys.stderr.write("  cell w=%d dropped %d kept %d\n"
                                 % (_tw(tcw, "w"), len(drop), len(keep)))
    if dry or not removed:
        zin.close()
        return cells, removed
    new_xml = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = new_xml if item.filename == DOCXML else zin.read(item.filename)
            zout.writestr(item, data)
    zin.close()
    return cells, removed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="src", required=True)
    ap.add_argument("--out", dest="dst")
    ap.add_argument("--width", type=int, default=600)
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--verbose", action="store_true")
    a = ap.parse_args()
    c, n = transform(a.src, a.dst, a.width, a.dry, a.verbose)
    print("%s: margin cells %d, paragraphs dropped %d" % (os.path.basename(a.src), c, n))


if __name__ == "__main__":
    main()
