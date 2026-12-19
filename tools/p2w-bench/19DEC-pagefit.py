#!/usr/bin/env python3
"""pagefit.py - the three-construct page fit, applied to a .docx, for measurement.

1. MARGIN DROP   the duplicated 1 pt right-margin paragraphs (a cell whose left edge is at or
                 past 560 pt and whose width is under 30 pt, every run at w:sz<=4). Google
                 lays each of them as its own ~2.2 pt line; LibreOffice lays the collapsed
                 exact box. Measured on 041122: 12 -> 12 pages, but the Annexure table's spill
                 onto the next page disappears.
2. ROW DIFFUSE   every w:trHeight declared on Google's 15-tw lattice with the rounding error
                 diffused down the table (laidTw(d) = (round(d/15)+1)*15), the cell's own
                 before/line shortened by the same delta. Measured: 12 -> 11, LibreOffice 9.
3. PAGE FIT      a page segment may not be laid taller than the sheet: 842 pt page, Google's
                 own rules stop at 820. Shave the slack rows (declaration above the cell's own
                 content) of the segment's multi-row tables until it fits. Measured: 11 -> 10
                 (Annexure, 24 rows, -63 pt) and 10 -> 9 (Instruction, 33 rows, -25 pt).

    python3 pagefit.py --in a.docx --out b.docx [--budget-tw 16398] [--reserve-tw 280] [-v]
"""
import argparse, os, sys, zipfile
from lxml import etree

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
DOCXML = "word/document.xml"
BUCKET = 15
FLOOR_LINE = 20
MARGIN_LEFT_TW = 11200        # 560 pt - the phantom column's left edge
MARGIN_W_TW = 600             # 30 pt


def tw(el, attr):
    v = el.get(W + attr) if el is not None else None
    try:
        return int(v)
    except (TypeError, ValueError):
        return 0


def laid(d):
    return (int(round(d / 15.0)) + 1) * BUCKET


def para_tw(p):
    sp = p.find(W + "pPr/" + W + "spacing")
    return tw(sp, "before") + tw(sp, "line")


def cell_content(tc):
    return max([sum(para_tw(p) for p in tc.findall(W + "p"))] or [0])


def margin_drop(body):
    dropped = 0
    for tbl in body.iter(W + "tbl"):
        pr = tbl.find(W + "tblPr")
        ind = tw(pr.find(W + "tblInd"), "w") if pr is not None else 0
        for tr in tbl.findall(W + "tr"):
            left = ind
            for tc in tr.findall(W + "tc"):
                w = tw(tc.find(W + "tcPr/" + W + "tcW"), "w")
                if left >= MARGIN_LEFT_TW and w <= MARGIN_W_TW:
                    for p in tc.findall(W + "p"):
                        txt = "".join(t.text or "" for t in p.iter(W + "t"))
                        szs = set()
                        for r in p.iter(W + "r"):
                            szs.add(tw(r.find(W + "rPr/" + W + "sz"), "val"))
                        if txt.strip() and szs <= {0, 2, 4} and not txt.strip().isdigit():
                            tc.remove(p)
                            dropped += 1
                left += w
    return dropped


def shrink_cell(tc, delta):
    used = 0
    for p in tc.findall(W + "p"):
        sp = p.find(W + "pPr/" + W + "spacing")
        if sp is None:
            continue
        if used < delta:
            b = tw(sp, "before")
            take = min(b, delta - used)
            if take:
                sp.set(W + "before", str(b - take))
                used += take
        if used < delta:
            ln = tw(sp, "line")
            take = min(max(0, ln - FLOOR_LINE), delta - used)
            if take:
                sp.set(W + "line", str(ln - take))
                used += take
        if used >= delta:
            break


def row_diffuse(body):
    moved = 0
    for tbl in body.iter(W + "tbl"):
        err = 0
        for tr in tbl.findall(W + "tr"):
            trh = tr.find(W + "trPr/" + W + "trHeight")
            if trh is None or (trh.get(W + "hRule") or "atLeast") != "atLeast":
                continue
            cur = tw(trh, "val")
            if cur <= 0:
                continue
            target = cur + err
            new = max(1, max(1, int(round(target / float(BUCKET)))) * BUCKET - 8)
            err += cur - laid(new)
            if new != cur:
                trh.set(W + "val", str(new))
                for tc in tr.findall(W + "tc"):
                    shrink_cell(tc, cur - new)
                moved += 1
    return moved


def segments(body):
    out, cur = [], []
    for el in body:
        cur.append(el)
        if etree.QName(el).localname == "p":
            if any(b.get(W + "type") == "page" for b in el.iter(W + "br")):
                out.append(cur)
                cur = []
    if cur:
        out.append(cur)
    return out


def elem_tw(el, reserve):
    name = etree.QName(el).localname
    if name == "tbl":
        return sum(laid(tw(t, "val")) for t in el.findall(W + "tr/" + W + "trPr/" + W + "trHeight"))
    if el.find(".//" + W + "br") is not None:
        return reserve
    return para_tw(el)


def shave_table(tbl, need):
    rows = tbl.findall(W + "tr")
    slack, decl = [], []
    for tr in rows:
        trh = tr.find(W + "trPr/" + W + "trHeight")
        d = tw(trh, "val") if trh is not None else -1
        decl.append(d)
        if d <= 0:
            slack.append(0)
            continue
        slack.append(max(0, d - max([cell_content(tc) for tc in tr.findall(W + "tc")] or [0])))
    total = sum(slack)
    if total <= 0:
        return 0
    given = 0
    for i, tr in enumerate(rows):
        if slack[i] <= 0:
            continue
        cut = min(slack[i], int(round(need * slack[i] / float(total))))
        if cut <= 0:
            continue
        tr.find(W + "trPr/" + W + "trHeight").set(W + "val", str(decl[i] - cut))
        for tc in tr.findall(W + "tc"):
            shrink_cell(tc, cut)
        given += cut
    return given


def page_fit(body, budget, reserve, verbose=False):
    shaved = 0
    for seg in segments(body):
        for _ in range(6):
            h = sum(elem_tw(el, reserve) for el in seg)
            need = h - budget
            if need <= 0:
                break
            tables = [el for el in seg if etree.QName(el).localname == "tbl"]
            tables.sort(key=lambda t: -len(t.findall(W + "tr")))
            moved = 0
            for tbl in tables:
                if need <= 0:
                    break
                before = elem_tw(tbl, reserve)
                g = shave_table(tbl, need)
                after = elem_tw(tbl, reserve)
                moved += g
                need -= (before - after)
            if verbose:
                sys.stderr.write("  seg h=%d need=%d gave=%d\n" % (h, h - budget, moved))
            if moved == 0:
                break
            shaved += moved
    return shaved


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="src", required=True)
    ap.add_argument("--out", dest="dst", required=True)
    ap.add_argument("--budget-tw", type=int, default=16398)
    ap.add_argument("--reserve-tw", type=int, default=280)
    ap.add_argument("-v", "--verbose", action="store_true")
    a = ap.parse_args()
    zin = zipfile.ZipFile(a.src)
    root = etree.fromstring(zin.read(DOCXML))
    body = root.find(W + "body")
    d = margin_drop(body)
    r = row_diffuse(body)
    f = page_fit(body, a.budget_tw, a.reserve_tw, a.verbose)
    xml = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
    with zipfile.ZipFile(a.dst, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            zout.writestr(item, xml if item.filename == DOCXML else zin.read(item.filename))
    zin.close()
    print("%s: margin paras %d, rows diffused %d, twips shaved %d"
          % (os.path.basename(a.src), d, r, f))


if __name__ == "__main__":
    main()
