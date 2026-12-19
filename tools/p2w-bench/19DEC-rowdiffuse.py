#!/usr/bin/env python3
"""rowdiffuse.py - declare table rows on Google's 0.75 pt lattice, DIFFUSING the rounding
error down the table instead of letting Google charge one bucket per row.

THE LAW (encoded in DocxWriter.laidTw, measured 04 Dec):
    Google lays a declared w:trHeight at  (round(d / 15) + 1) * 15 twips
i.e. always one bucket above the declaration, up to 0.75 pt per row, accumulating to the
foot of the table. LibreOffice lays the declaration itself.

DIFFUSION: keep the running difference between the page's own pitch (sum of desired
declarations) and what Google will lay. For each row pick the lattice height L = 15k nearest
the desired height plus the running error, and declare d = L - 8 (the largest declaration whose
laid height is exactly L). The declaration floor is the cell's own content box, so the cell
paragraph's before+line is shortened by the same delta - otherwise the content holds the row
and nothing moves.

    python3 rowdiffuse.py --in a.docx --out b.docx [--dry] [--verbose]
"""
import argparse, os, sys, zipfile
from lxml import etree

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
DOCXML = "word/document.xml"
BUCKET = 15
FLOOR_LINE = 100          # never shorten a cell line box below 5 pt


def _tw(el, attr):
    v = el.get(W + attr) if el is not None else None
    try:
        return int(v)
    except (TypeError, ValueError):
        return 0


def laid(d):
    return (int(round(d / 15.0)) + 1) * BUCKET


def _cell_content_tw(tc):
    h = 0
    for p in tc.findall(W + "p"):
        sp = p.find(W + "pPr/" + W + "spacing")
        h += _tw(sp, "before") + _tw(sp, "line")
    return h


def _shrink_cell(tc, delta):
    """give up `delta` twips of before, then of line, in the cell's first spacings."""
    used = 0
    for p in tc.findall(W + "p"):
        sp = p.find(W + "pPr/" + W + "spacing")
        if sp is None:
            continue
        if used < delta:
            b = _tw(sp, "before")
            take = min(b, delta - used)
            if take:
                sp.set(W + "before", str(b - take))
                used += take
        if used < delta:
            ln = _tw(sp, "line")
            take = min(max(0, ln - FLOOR_LINE), delta - used)
            if take:
                sp.set(W + "line", str(ln - take))
                used += take
        if used >= delta:
            break
    return used


def transform(src, dst, dry=False, verbose=False):
    zin = zipfile.ZipFile(src)
    root = etree.fromstring(zin.read(DOCXML))
    body = root.find(W + "body")
    changed = 0
    considered = 0
    for tbl in body.iter(W + "tbl"):
        err = 0            # desired-so-far minus laid-so-far, twips
        for tr in tbl.findall(W + "tr"):
            trh = tr.find(W + "trPr/" + W + "trHeight")
            if trh is None:
                continue
            rule = trh.get(W + "hRule") or "atLeast"
            if rule != "atLeast":
                continue
            considered += 1
            cur = _tw(trh, "val")
            if cur <= 0:
                continue
            floor = max([_cell_content_tw(tc) for tc in tr.findall(W + "tc")] or [0])
            target = cur + err
            k = max(1, int(round(target / float(BUCKET))))
            L = k * BUCKET
            new = L - 8
            if new < 1:
                new = 1
            # the cell box follows the declaration down (see _shrink_cell), so the
            # content floor is paid by shortening before/line, not by keeping the row tall
            err += cur - laid(new)
            if new != cur:
                trh.set(W + "val", str(new))
                delta = cur - new
                for tc in tr.findall(W + "tc"):
                    _shrink_cell(tc, delta)
                changed += 1
            if verbose:
                sys.stderr.write("  row d=%d new=%d laid=%d floor=%d err=%d\n"
                                 % (cur, new, laid(new), floor, err))
    if dry or not changed:
        zin.close()
        return considered, changed
    new_xml = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = new_xml if item.filename == DOCXML else zin.read(item.filename)
            zout.writestr(item, data)
    zin.close()
    return considered, changed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="src", required=True)
    ap.add_argument("--out", dest="dst")
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--verbose", action="store_true")
    a = ap.parse_args()
    if not a.dst and not a.dry:
        ap.error("--out is required unless --dry")
    c, n = transform(a.src, a.dst, a.dry, a.verbose)
    print("%s: atLeast rows %d, declarations moved %d" % (os.path.basename(a.src), c, n))


if __name__ == "__main__":
    main()
