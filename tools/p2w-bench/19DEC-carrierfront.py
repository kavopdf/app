#!/usr/bin/env python3
"""carrierfront.py - a page-relative anchor carrier belongs at the TOP of its page, not after the
content that can overrun the sheet.

MEASURED 19 Dec 2026 on 041122-Account_Opening_Form (two independent sub-agents, one from the Google
export PDF alone and one from the .docx alone, agreeing to the point):

  Google's page 7 holds the Annexure table's 20 row rules; Google's page 8 holds NO text and NO page
  number but 26 rasterised images at their original page-7 coordinates - the frame rectangles, the 14
  one-pixel column verticals and the 9 header marks. All 26 anchors live in ONE body-level paragraph,
  seg7[2], the second paragraph AFTER the Annexure table. That segment's flow is table 17010 tw +
  spacer 80 tw + carrier 1 tw = 17091 tw against an A4 box of 16838 tw, so the carrier starts 252 tw
  (12.6 pt) below the foot of the sheet. A 1-twip exact line box with no text cannot be compressed,
  so Google starts a new sheet for it - and because its anchors are `relativeFrom="page"`, they are
  drawn on that new sheet.

  Segment 7 is the ONLY segment in the document where the carrier is not first: in segs 1, 2, 4, 5, 6,
  8 and 9 the page-relative carrier is at flow offset 0. Segs 5 and 6 are also overfull (18511 and
  18241 tw) and do not displace, because a carrier at offset 0 is on the sheet before the overflow.

THE REPAIR is the order of two things that draw in the same place. The anchors are `behindDoc="1"` and
`wrapNone`, so they take no flow space and draw behind the text wherever their anchor paragraph is; the
paragraph's own line box is what moves. Moving the carrier to the front of its segment changes no
coordinate, no z-order and no text - it only stops the carrier being the thing that spills.

    python3 carrierfront.py --in a.docx --out b.docx [--dry]
"""
import argparse, zipfile
from lxml import etree

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
WP = "{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}"
DOCXML = "word/document.xml"


def page_relative_carrier(p):
    """A body-level paragraph whose content is anchored drawings positioned relative to the page."""
    if etree.QName(p).localname != "p":
        return False
    if p.find(".//" + W + "t") is not None or p.find(".//" + W + "br") is not None:
        return False
    anchors = list(p.iter(WP + "anchor"))
    if not anchors:
        return False
    for a in anchors:
        v = a.find(WP + "positionV")
        if v is None or v.get("relativeFrom") != "page":
            return False
    return True


def move(body):
    kids = list(body)
    segs, cur = [], []
    for el in kids:
        cur.append(el)
        if etree.QName(el).localname == "p" and any(
                b.get(W + "type") == "page" for b in el.iter(W + "br")):
            segs.append(cur)
            cur = []
    if cur:
        segs.append(cur)
    moved = 0
    for seg in segs:
        carriers = [el for el in seg if page_relative_carrier(el)]
        if not carriers:
            continue
        first = seg[0]
        if carriers[0] is first:
            continue
        for c in carriers:
            body.remove(c)
        at = list(body).index(first)
        for i, c in enumerate(carriers):
            body.insert(at + i, c)
            moved += 1
    return moved


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="src", required=True)
    ap.add_argument("--out", dest="dst", required=True)
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args()
    zin = zipfile.ZipFile(a.src)
    root = etree.fromstring(zin.read(DOCXML))
    n = move(root.find(W + "body"))
    if a.dry:
        print("%s: would move %d page-relative carrier(s) to the top of their page" % (a.src, n))
        return
    xml = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
    with zipfile.ZipFile(a.dst, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            zout.writestr(item, xml if item.filename == DOCXML else zin.read(item.filename))
    zin.close()
    print("%s: moved %d page-relative carrier(s) to the top of their page" % (a.src, n))


if __name__ == "__main__":
    main()
