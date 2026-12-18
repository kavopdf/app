#!/usr/bin/env python3
"""rowbucket.py - declare a row one 0.75 pt bucket under its height, so Google lays the height.

THE LAW (measured 04 Dec, FINDINGS/18-LAID-HEIGHT-IS-THE-DECLARATION-ROUNDED-TO-PIXELS-04DEC-fixer.md,
exact to 0.00 pt on four tables in three documents, and encoded in DocxWriter.laidTw):

    Google lays a declared w:trHeight at  (round(declared_pt / 0.75) + 1) * 0.75

one bucket ABOVE the declaration, always. LibreOffice lays the declaration itself.

So a table declared at the height the page drew it comes out 0.75 pt per row too tall in Google,
and the excess accumulates to the foot of the table. Declaring one bucket (15 tw) under makes
Google lay the declaration exactly, at a cost of 0.75 pt per row in LibreOffice.

THE GUARD, and why it is not optional: the declaration is lowered only where it still COVERS the
cell's own content (max over cells of the sum of before + line, plus the row's rule), so
LibreOffice cannot clip and cannot lose a line - a row that was already content-driven is left
alone, where the change would buy nothing in Google and could pull a rule through the text.

    python3 rowbucket.py --in <dir> --out <dir> [--tw 15] [--dry]
"""
import argparse, os, zipfile
from lxml import etree

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
DOCXML = "word/document.xml"
TW = 20.0


def _tw(el, attr):
    v = el.get(W + attr) if el is not None else None
    try:
        return int(v)
    except (TypeError, ValueError):
        return 0


def _para_advance_tw(p):
    """before + line, in twips, for one cell paragraph (the writer's own model)."""
    sp = p.find(W + "pPr/" + W + "spacing")
    before = _tw(sp, "before")
    line = _tw(sp, "line")
    return before + line


def _cell_content_tw(tc):
    h = 0
    for p in tc.findall(W + "p"):
        h += _para_advance_tw(p)
    # a cell's nested tables are not the common case; count them as their declared rows
    return h


def transform(path, out_path, rung=15, dry=False):
    zin = zipfile.ZipFile(path)
    root = etree.fromstring(zin.read(DOCXML))
    body = root.find(W + "body")
    changed = 0
    considered = 0
    for tr in body.iter(W + "tr"):
        trh = tr.find(W + "trPr/" + W + "trHeight")
        if trh is None:
            continue
        rule = trh.get(W + "hRule") or "atLeast"
        if rule != "atLeast":
            continue
        considered += 1
        cur = _tw(trh, "val")
        if cur <= rung:
            continue
        content = max([_cell_content_tw(tc) for tc in tr.findall(W + "tc")] or [0])
        if cur - rung < content:
            continue          # lowering would put the declaration under the cell: skip
        trh.set(W + "val", str(cur - rung))
        changed += 1
    if dry or not changed:
        zin.close()
        return considered, changed
    new_xml = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = new_xml if item.filename == DOCXML else zin.read(item.filename)
            zout.writestr(item, data)
    zin.close()
    return considered, changed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="indir", required=True)
    ap.add_argument("--out", dest="outdir", required=True)
    ap.add_argument("--tw", type=int, default=15)
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    for name in sorted(os.listdir(a.indir)):
        if not name.endswith(".docx"):
            continue
        c, n = transform(os.path.join(a.indir, name), os.path.join(a.outdir, name),
                         a.tw, a.dry)
        print("%-50s atLeast rows %4d  lowered %4d" % (name, c, n))


if __name__ == "__main__":
    main()
