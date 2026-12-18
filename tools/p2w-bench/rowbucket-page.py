#!/usr/bin/env python3
"""rowbucket-page.py - the 0.75 pt row bucket, SCOPED to the page that overflows.

WHY THE SCOPE. Google lays a declared `w:trHeight` one 0.75 pt bucket ABOVE the declaration
(measured 04 Dec, four tables, exact to 0.00 pt; `DocxWriter.laidTw()`). Declaring one bucket
under makes Google lay the declaration, which recovers 0.75 pt a row - measured on 18 Dec as one
page on two of the three Stage A refusals (`rowbucket.py`, release `rowbucket-18dec-relay`).
Applied to every document it also moves LibreOffice ink 0.75 pt a row, which passes the 5 pt
tolerance on row 1 and fails it from about row 8 down - the cost `ROW_RUNG_MAX_ROWS = 10` exists
for. So it is taken ONLY on a page whose Google laid height exceeds the sheet, and only on enough
rows to cover that excess. A document whose pages fit is not touched at all.

THE LAW, and its one parameter. `w:before + 1.2207 * max(2.25, size)` for a paragraph (pgcharge.py,
measured 18 Dec, tags pgprobe-18dec-relay); a table row is `max(laid(w:trHeight), the tallest
cell's sum of paragraph advances)`. Text boxes (`w:txbxContent`) are excluded, which is the
engine's own rule for flow (`spacingTw()` skips them).

    python3 rowbucket-page.py --in <dir> --out <dir> [--dry] [--only NAME]
"""
import argparse, os, zipfile
from lxml import etree

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
TW = 20.0
EM = 1.2207
FLOOR = 2.25
BUCKET_TW = 15          # 0.75 pt, one pixel
DOCXML = "word/document.xml"


def _i(el, attr):
    try:
        return int(el.get(W + attr) or 0)
    except ValueError:
        return 0


def laid_tw(declared_tw):
    """Google's laid height for a declared w:trHeight: one 0.75 pt bucket above it."""
    pt = declared_tw / TW
    return (round(pt / 0.75) + 1) * 0.75 * TW


def para_advance_tw(p):
    """Google's advance for one paragraph, in twips."""
    sp = p.find(W + "pPr/" + W + "spacing")
    before = _i(sp, "before") if sp is not None else 0
    sizes = []
    for sz in p.iter(W + "sz"):
        # a text box is placed at a y, not flowed: the engine's own rule
        anc = sz
        inside = False
        while anc is not None:
            if etree.QName(anc).localname == "txbxContent":
                inside = True
                break
            anc = anc.getparent()
        if not inside:
            v = sz.get(W + "val") or ""
            if v.isdigit():
                sizes.append(int(v) / 2.0)
    size = max(sizes) if sizes else 10.0
    return before + EM * max(FLOOR, size) * TW


def row_height_tw(tr):
    trh = tr.find(W + "trPr/" + W + "trHeight")
    declared = _i(trh, "val") if trh is not None else 0
    best = 0
    for tc in tr.findall(W + "tc"):
        h = 0
        for p in tc.findall(W + "p"):
            h += para_advance_tw(p)
        best = max(best, h)
    return max(laid_tw(declared) if declared else 0, best), declared, best


def cell_content_tw(tr):
    best = 0
    for tc in tr.findall(W + "tc"):
        h = 0
        for p in tc.findall(W + "p"):
            sp = p.find(W + "pPr/" + W + "spacing")
            h += (_i(sp, "before") if sp is not None else 0) + (_i(sp, "line") if sp is not None else 0)
        best = max(best, h)
    return best


def sheet_tw(body):
    sect = body.find(W + "sectPr")
    if sect is None:
        return 16838
    pgsz = sect.find(W + "pgSz")
    pgmar = sect.find(W + "pgMar")
    h = _i(pgsz, "h") if pgsz is not None else 16838
    top = _i(pgmar, "top") if pgmar is not None else 0
    bot = _i(pgmar, "bottom") if pgmar is not None else 0
    return h - top - bot


def pages_of(body):
    pages, cur = [], []
    for k in body:
        if etree.QName(k).localname == "sectPr":
            continue
        cur.append(k)
        if k.find(".//" + W + "br[@" + W + "type='page']") is not None:
            pages.append(cur)
            cur = []
    if cur:
        pages.append(cur)
    return pages


def transform(path, out_path, dry=False, full=False):
    zin = zipfile.ZipFile(path)
    root = etree.fromstring(zin.read(DOCXML))
    body = root.find(W + "body")
    sheet = sheet_tw(body)
    lowered = over = 0
    for kids in pages_of(body):
        h = 0.0
        for k in kids:
            name = etree.QName(k).localname
            if name == "p":
                h += para_advance_tw(k)
            elif name == "tbl":
                for tr in k.findall(W + "tr"):
                    h += row_height_tw(tr)[0]
        if h <= sheet:
            continue
        over += 1
        excess = h - sheet
        if full:
            excess = 1e9          # --full: every eligible row on a flagged page, not just the excess
        saved = 0.0
        for k in kids:
            if etree.QName(k).localname != "tbl":
                continue
            for tr in k.findall(W + "tr"):
                if saved >= excess:
                    break
                trh = tr.find(W + "trPr/" + W + "trHeight")
                if trh is None:
                    continue
                if (trh.get(W + "hRule") or "atLeast") != "atLeast":
                    continue
                cur = _i(trh, "val")
                if cur <= BUCKET_TW:
                    continue
                if cur - BUCKET_TW < cell_content_tw(tr):
                    continue
                trh.set(W + "val", str(cur - BUCKET_TW))
                lowered += 1
                saved += laid_tw(cur) - laid_tw(cur - BUCKET_TW)
    if dry or not lowered:
        zin.close()
        return over, lowered
    new_xml = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = new_xml if item.filename == DOCXML else zin.read(item.filename)
            zout.writestr(item, data)
    zin.close()
    return over, lowered


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="indir", required=True)
    ap.add_argument("--out", dest="outdir", required=True)
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--only", default="")
    ap.add_argument("--full", action="store_true",
                    help="lower EVERY eligible row on a flagged page, not only up to the modelled excess")
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    docs = 0
    rows = 0
    touched = []
    for name in sorted(os.listdir(a.indir)):
        if not name.endswith(".docx"):
            continue
        if a.only and a.only not in name:
            continue
        o, n = transform(os.path.join(a.indir, name), os.path.join(a.outdir, name), a.dry, a.full)
        if n:
            touched.append((name, o, n))
            rows += n
        docs += 1
    for name, o, n in touched:
        print("%-55s pages over %2d  rows lowered %4d" % (name, o, n))
    print("documents %d, documents touched %d, rows lowered %d" % (docs, len(touched), rows))


if __name__ == "__main__":
    main()
