#!/usr/bin/env python3
"""pgcensus.py - per-page census of a .docx's word/document.xml: what the writer DECLARED
on each page, block by block, so an empty or short page can be named instead of guessed.

Read-only. Takes a .docx, never writes to it.

USAGE
    python3 pgcensus.py <file.docx>                 # one line per top-level block
    python3 pgcensus.py <file.docx> --pages         # one line per declared page (totals)
    python3 pgcensus.py <file.docx> --page 10       # only the blocks the writer put on page 10
    python3 pgcensus.py <file.docx> --empty         # only blocks that carry NO words

Columns
    pg     the page the writer put the block on: the number of <w:br w:type="page"/> and
           <w:sectPr><w:type w:val="nextPage"/> seen BEFORE it, plus one. The carrier is
           emitted at the top of the page loop, so it belongs to the page above it in the
           renderer's eyes and to the page below it in the writer's.
    kind   p (top-level paragraph) / tbl (top-level table) / sectPr (final body sectPr)
    words  characters of w:t in the block (0 = no text at all)
    tw     declared height in twips: w:before + w:line for a paragraph; the sum of every
           w:trHeight plus the body gaps for a table; for a paragraph with no w:line, the
           mark's own sz/2*20*1.15 is charged (docDefaults sz=22 -> 11 pt mark)
    h      w:line (twips) and its rule, and the mark size when the pPr carries no sz
    tags   flags: BR (carries a page break), SECT (nextPage section), DRAW (has w:drawing),
           TRH (trHeight), CANT (cantSplit), SZ2 (mark is sz=2), NOPPR (no w:pPr at all)
"""
import re
import sys
import zipfile

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
TW = 20.0


def q(tag):
    return W + tag


def words_of(el):
    return sum(len(t.text or "") for t in el.iter(q("t")))


def intattr(el, name, default=0):
    v = el.get(q(name))
    try:
        return int(v)
    except (TypeError, ValueError):
        return default


def para_height_tw(p):
    """(twips, description) the paragraph declares, as a renderer that IGNORES
    w:lineRule="exact" would charge it."""
    ppr = p.find(q("pPr"))
    sp = ppr.find(q("spacing")) if ppr is not None else None
    before = intattr(sp, "before") if sp is not None else 0
    after = intattr(sp, "after") if sp is not None else 0
    line = intattr(sp, "line") if sp is not None else -1
    rule = sp.get(q("lineRule")) if sp is not None else None
    sz = None
    if ppr is not None:
        rpr = ppr.find(q("rPr"))
        if rpr is not None:
            s = rpr.find(q("sz"))
            if s is not None:
                sz = intattr(s, "val", 22)
    mark = sz if sz is not None else 22          # docDefaults <w:sz w:val="22"/> = 11 pt
    if line < 0:
        # no w:line: the renderer lays the mark's own line box (Google ~1.18 em, Word ~1.15)
        box = int(round(mark / 2.0 * 1.15 * TW))
        desc = "mark sz=%d no-w:line -> %d tw" % (mark, box)
        return before + box + after, desc
    if rule == "exact":
        # a renderer that does not implement "exact" charges the mark's box instead when
        # the declaration is smaller than it
        # Google Docs does not implement lineRule="exact": it bills the paragraph's own
        # mark box (~1.18 em of the mark's sz) whatever w:line asks for. A renderer that
        # honours "exact" bills w:line. Both numbers are printed so the two can be told apart.
        box = max(line, int(round(mark / 2.0 * 1.18 * TW)))
        desc = "before=%d line=%d/%s mark=%d -> %d tw" % (before, line, rule, mark, before + box + after)
        return before + box + after, desc
    desc = "before=%d line=%d/%s -> %d tw" % (before, line, rule, before + line + after)
    return before + line + after, desc


def main():
    args = [a for a in sys.argv[1:]]
    if not args:
        print(__doc__)
        return 1
    path = args[0]
    only_page = None
    if "--page" in args:
        only_page = int(args[args.index("--page") + 1])
    totals_only = "--pages" in args
    empty_only = "--empty" in args

    from lxml import etree
    with zipfile.ZipFile(path) as z:
        root = etree.fromstring(z.read("word/document.xml"))
    body = root.find(q("body"))

    pg = 1
    rows = []
    for el in body:
        if el.tag == q("p"):
            n = words_of(el)
            tw, desc = para_height_tw(el)
            tags = []
            if el.find(".//" + q("br")) is not None and any(
                    b.get(q("type")) == "page" for b in el.iter(q("br"))):
                tags.append("BR")
                pg += 1
            if el.find(".//" + q("sectPr")) is not None:
                sp = el.find(".//" + q("sectPr"))
                t = sp.find(q("type"))
                if t is not None and t.get(q("val")) == "nextPage":
                    tags.append("SECT")
                    pg += 1
            if el.find(".//" + q("drawing")) is not None:
                tags.append("DRAW")
            ppr = el.find(q("pPr"))
            if ppr is None:
                tags.append("NOPPR")
            else:
                rpr = ppr.find(q("rPr"))
                s = rpr.find(q("sz")) if rpr is not None else None
                if s is not None and intattr(s, "val") == 2:
                    tags.append("SZ2")
            rows.append((pg, "p", n, tw, desc, ",".join(tags)))
        elif el.tag == q("tbl"):
            n = words_of(el)
            tw = 0
            nrow = ncant = 0
            for tr in el.findall(q("tr")):
                nrow += 1
                trpr = tr.find(q("trPr"))
                if trpr is not None:
                    if trpr.find(q("cantSplit")) is not None:
                        ncant += 1
                    th = trpr.find(q("trHeight"))
                    if th is not None:
                        tw += intattr(th, "val")
            for p in el.iter(q("p")):
                tw += para_height_tw(p)[0]
            tags = ["TRH", "CANT"] if ncant else ["TRH"]
            rows.append((pg, "tbl", n, tw, "rows=%d cantSplit=%d" % (nrow, ncant),
                         ",".join(tags)))
        elif el.tag == q("sectPr"):
            rows.append((pg, "sectPr", 0, 0, "body-level", ""))

    # the page counter is one past the last break only if a carrier ended the body
    last = max(r[0] for r in rows) if rows else 0

    if totals_only:
        print("pg  blocks  words  declared_tw  declared_pt  empty_blocks")
        for p in range(1, last + 1):
            rs = [r for r in rows if r[0] == p]
            tw = sum(r[3] for r in rs)
            print("%3d %7d %6d %12d %12.1f %13d"
                  % (p, len(rs), sum(r[2] for r in rs), tw, tw / TW,
                     sum(1 for r in rs if r[2] == 0)))
        return 0

    print("pg  kind     words      tw  detail / tags")
    for (p, kind, n, tw, desc, tags) in rows:
        if only_page is not None and p != only_page:
            continue
        if empty_only and n != 0:
            continue
        print("%3d %-7s %6d %7d  %s %s" % (p, kind, n, tw, desc, tags))
    return 0


if __name__ == "__main__":
    sys.exit(main())
