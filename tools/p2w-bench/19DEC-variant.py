#!/usr/bin/env python3
"""19DEC-variant.py - the pagefit arms applied selectively, for measurement.

    python3 19DEC-variant.py --in a.docx --out b.docx --arms marg,fit[,diffuse] [--budget-tw N]

differs from 19DEC-pagefit.py in two ways that matter:
  * each arm can be switched off, so a single arm's effect on the Google page count is measurable
  * the budget is taken from the document's own w:pgSz (A4 portrait 16838 -> 16398), so a landscape
    page is not shaved against a portrait sheet
"""
import argparse, os, sys, zipfile
from lxml import etree

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
DOCXML = "word/document.xml"
BUCKET = 15
FLOOR_LINE = 20
MARGIN_LEFT_TW = 11200
MARGIN_W_TW = 600
RESERVE_TW = 440          # 22 pt: Google's own rules stop 22 pt above the foot of the sheet


def tw(el, attr):
    v = el.get(W + attr) if el is not None else None
    try:
        return int(v)
    except (TypeError, ValueError):
        return 0


def laid(d):
    return (int(round(d / 15.0)) + 1) * BUCKET


LINEBOX_TW = 280          # Google's default 11 pt line box: a paragraph with no declaration
                          # is laid at this, not at zero


def para_tw(p):
    sp = p.find(W + "pPr/" + W + "spacing")
    h = tw(sp, "before") + tw(sp, "line")
    return h if h > 0 else LINEBOX_TW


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


def shrink_cell(tc, delta, floor=FLOOR_LINE):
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
            take = min(max(0, ln - floor), delta - used)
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
    ap.add_argument("--arms", default="marg,fit")
    ap.add_argument("--budget-tw", type=int, default=0)
    ap.add_argument("--reserve-tw", type=int, default=280)
    ap.add_argument("--sheet-reserve-tw", type=int, default=RESERVE_TW)
    ap.add_argument("-v", "--verbose", action="store_true")
    a = ap.parse_args()
    arms = set(a.arms.split(","))
    zin = zipfile.ZipFile(a.src)
    root = etree.fromstring(zin.read(DOCXML))
    body = root.find(W + "body")
    pg = root.find(".//" + W + "pgSz")
    hgt = tw(pg, "h") or 16838
    budget = a.budget_tw or (hgt - a.sheet_reserve_tw)
    d = margin_drop(body) if "marg" in arms else 0
    r = row_diffuse(body) if "diffuse" in arms else 0
    f = page_fit(body, budget, a.reserve_tw, a.verbose) if "fit" in arms else 0
    xml = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
    with zipfile.ZipFile(a.dst, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            zout.writestr(item, xml if item.filename == DOCXML else zin.read(item.filename))
    zin.close()
    print("%s: budget %d margin %d diffused %d shaved %d" % (os.path.basename(a.src), budget, d, r, f))


if __name__ == "__main__":
    main()
