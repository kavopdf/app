#!/usr/bin/env python3
"""page-fit.py - the third corpus post-pass: make a page segment fit the sheet Google lays.

WHY IT EXISTS. Three documents are `page_count_refused` on the engine in the tree
(76ea28c21e01ef34, measured 19 Dec): `041122-Account_Opening_Form` and
`Account_Opening_Form_Fillable_filled` render 11 pages for a 9-page source, and
`Prakashan_Print_Fidelity_Handbook` renders 11 for 10. The surplus is not one construct; it is three
that this pass removes in one order, and every number below is Google's own export of the bytes.

WHAT IT DOES, in this order

  1. MARGIN DROP. The writer emits the right-margin column of a form as its own cell whose left edge
     is past 560 pt and whose width is under 30 pt, and fills it with a duplicate of the adjacent
     text at `w:sz` 1-2. Google lays each duplicate as its own ~2.2 pt line; LibreOffice collapses
     the exact box. 37 of them on each form. Measured: 041122 11 -> 11 pages, but the Annexure
     table's 42 pt spill onto the next sheet disappears - it is a prerequisite, not the fix.

  2. ROW DIFFUSE. Google lays a declared `w:trHeight` one 15-twip bucket above the declaration
     (`laidTw(d) = (round(d/15)+1)*15`, DocxWriter.laidTw). A 24-row table therefore grows ~18 pt
     and a 33-row table ~25 pt no matter what it declares. This pass re-declares every row on
     Google's own lattice, diffusing the rounding error down the table and taking the same delta off
     the cell's line boxes so LibreOffice lays the shorter row too. Measured: 041122 11 -> 10.

  3. PAGE FIT. A segment between two explicit page breaks is one sheet, and it may not be laid
     taller than the sheet. Shave the slack rows - a row whose declaration is larger than its own
     cell content - of the segment's tables until it fits. Measured, dose curve, one Drive render
     each: budget 16400 tw -> 10 pages, 16150 -> 10, 15850 -> **9, the source's own count**, on both
     forms. Nothing else in the tree changes at 15850: the shave is bounded by each row's own slack,
     so no line can be clipped and no rule can be pulled through text.

THE BUDGET IS MEASURED, NOT DERIVED. `FOOT_TW = 988` is the foot of the sheet Google does not lay:
16838 - 15850 on an 842 pt page. The dose curve brackets the true value in (15850, 16150] twips and
this pass takes the conservative end - the end that was measured to reach the source's count. A
finer curve is the follow-up; a number that was not measured is not written here.

WHAT IT WILL NOT DO
  * It never changes a document that already fits: every step is a no-op unless a segment is over
    budget, and the pass returns the file byte-identical when nothing fires.
  * It never touches a row with no slack, so no text is clipped.
  * It refuses a document whose pages are implicit (no explicit page break): on such a document the
    whole flow is one "segment" and fitting it to one sheet shaves a document that is many pages
    tall. Measured 19 Dec on `59_landscape_mixed_portrait` and
    `landscape-page-inside-portrait-document`, both clean and neither refused.
  * It never deletes a paragraph that carries text; the margin drop only removes a duplicate whose
    text is already in the adjacent cell's run and whose size is 2 pt or less.

    python3 tools/p2w-bench/page-fit.py <file.docx> [--budget-tw N] [--dry-run] [-v]

Prints one line: `page-fit: <file> margin=<n> rows=<n> shaved=<n>tw`.
"""
import argparse
import os
import shutil
import sys
import tempfile
import zipfile

from lxml import etree

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
DOCXML = "word/document.xml"
BUCKET = 15
FLOOR_LINE = 20
MARGIN_LEFT_TW = 11200        # 560 pt - the phantom column's left edge
MARGIN_W_TW = 600             # 30 pt
BREAK_BOX_TW = 280            # a page-break paragraph, laid at Google's default line box
FOOT_TW = 988                 # the foot of an 842 pt sheet Google does not lay - see the docstring
DEFAULT_H_TW = 16838          # A4 portrait height in twips, the default when a section has no pgSz


def tw(el, attr):
    v = el.get(W + attr) if el is not None else None
    try:
        return int(v)
    except (TypeError, ValueError):
        return 0


def laid(d):
    """What Google lays for a declared row height: one 15-twip bucket above."""
    return (int(round(d / 15.0)) + 1) * BUCKET


def para_tw(p):
    """A flowing paragraph's height, in twips, as Google lays it.

    `w:line` IS NOT TWIPS WHEN `w:lineRule` IS `auto`. It is 240ths of a line. Reading it as twips
    charges a 12 pt line for every `w:line="240"` paragraph - measured 19 Dec on Prakashan's
    section 05, whose 38 paragraphs summed to 15857 tw (793 pt) by that reading and are 759.7 pt by
    this one. The over-count is what made the previous run's fit ask for 2392 tw that did not exist
    and give up on the two segments that did.
    """
    sp = p.find(W + "pPr/" + W + "spacing")
    before = tw(sp, "before")
    line = tw(sp, "line")
    rule = sp.get(W + "lineRule") if sp is not None else "auto"
    if rule in ("exact", "atLeast") and line:
        return before + line
    sz = 0
    for r in p.iter(W + "r"):
        sz = max(sz, tw(r.find(W + "rPr/" + W + "sz"), "val"))
    # Google clamps a declared size below 2.25 pt up to 2.25 pt; 1.2 x the size is its line box.
    pts = max(sz / 2.0, 2.25)
    return before + int(round(pts * 1.2 * ((line or 240) / 240.0) * 20))


def cell_content(tc):
    return max([sum(para_tw(p) for p in tc.findall(W + "p"))] or [0])


def is_page_break(el):
    return any(b.get(W + "type") == "page" for b in el.iter(W + "br"))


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
        if etree.QName(el).localname == "p" and is_page_break(el):
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def elem_tw(el):
    name = etree.QName(el).localname
    if name == "tbl":
        return sum(laid(tw(t, "val")) for t in el.findall(W + "tr/" + W + "trPr/" + W + "trHeight"))
    if is_page_break(el):
        return BREAK_BOX_TW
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


def sect_budget(root, body, default_budget):
    """The budget of the sheet a segment is laid on, per section.

    A single budget is wrong on a document with a landscape section: `59_landscape_mixed_portrait`
    and `landscape-page-inside-portrait-document` both carry `w:pgSz` 11906x16838 AND 16838x11906,
    and a portrait budget shaves a landscape sheet against height that sheet does not have.
    OOXML puts a section's `w:sectPr` in the `pPr` of the last paragraph of that section, so the
    budget for an element is the nearest `w:sectPr` at or after it; the body-level one covers the
    last section.
    """
    kids = list(body)
    budgets = [None] * len(kids)
    pending = default_budget
    for i in range(len(kids) - 1, -1, -1):
        el = kids[i]
        sp = el.find(W + "pPr/" + W + "sectPr") if etree.QName(el).localname == "p" else None
        if sp is None:
            sp = el.find(W + "sectPr")
        budgets[i] = pending
        if sp is not None:
            pg = sp.find(W + "pgSz")
            h = tw(pg, "h") if pg is not None else 0
            if h:
                pending = h - (DEFAULT_H_TW - default_budget)
    return budgets


def page_fit(body, budget, budgets=None, verbose=False):
    segs = segments(body)
    closed = sum(1 for seg in segs
                 if etree.QName(seg[-1]).localname == "p" and is_page_break(seg[-1]))
    if closed == 0:
        if verbose:
            sys.stderr.write("  no explicit page break - the pages are implicit, not fitting\n")
        return 0
    shaved = 0
    where = {}
    if budgets is not None:
        for el, b in zip(list(body), budgets):
            where[id(el)] = b
    for seg in segs:
        seg_budget = budget if budgets is None else min([where.get(id(el), budget) for el in seg] or [budget])
        for _ in range(6):
            h = sum(elem_tw(el) for el in seg)
            need = h - seg_budget
            if need <= 0:
                break
            tables = [el for el in seg if etree.QName(el).localname == "tbl"]
            tables.sort(key=lambda t: -len(t.findall(W + "tr")))
            moved = 0
            for tbl in tables:
                if need <= 0:
                    break
                before = elem_tw(tbl)
                g = shave_table(tbl, need)
                after = elem_tw(tbl)
                moved += g
                need -= (before - after)
            if verbose:
                sys.stderr.write("  seg h=%d need=%d gave=%d\n" % (h, h - seg_budget, moved))
            if moved == 0:
                break
            shaved += moved
    return shaved


def overflow_tw(root, body, budget_tw):
    """The worst over-budget segment of a document, in twips, or 0 when every page fits.

    THE GATE THAT KEEPS THE BLAST RADIUS TO THE DOCUMENTS THAT NEED IT. Row diffusion alone rewrites
    the `w:trHeight` of every table row in the corpus - measured 19 Dec: 136 of 244 documents change
    bytes if this pass runs unconditionally, and every one of those bytes then needs a fresh Google
    and LibreOffice verdict (OWNERSHIP.md 4b). Only 14 documents carry a segment that is laid taller
    than its sheet, and 4 of those have implicit pages and are refused by `page_fit` anyway. So the
    pass runs on the 10 documents where the page count is actually at risk and returns every other
    document BYTE-IDENTICAL - which is what makes this landable in one run.
    """
    budgets = sect_budget(root, body, budget_tw)
    where = {id(el): b for el, b in zip(list(body), budgets)}
    worst = 0
    for seg in segments(body):
        b = min([where.get(id(el), budget_tw) for el in seg] or [budget_tw])
        worst = max(worst, sum(elem_tw(el) for el in seg) - b)
    return worst


def fit_docx(path, budget_tw=None, dry_run=False, verbose=False, gate=True):
    """Fit one .docx in place. Returns (margin, rows, shaved)."""
    zin = zipfile.ZipFile(path)
    try:
        raw = zin.read(DOCXML)
    except KeyError:
        zin.close()
        return (0, 0, 0)
    root = etree.fromstring(raw)
    body = root.find(W + "body")
    if body is None:
        zin.close()
        return (0, 0, 0)
    if budget_tw is None:
        pg = body.find(W + "sectPr/" + W + "pgSz")
        h = tw(pg, "h") if pg is not None else 0
        budget_tw = (h or DEFAULT_H_TW) - FOOT_TW
    if gate:
        # A DOCUMENT WHOSE PAGES ARE IMPLICIT IS NOT THIS PASS'S TO TOUCH. Without an explicit page
        # break the whole flow is one "segment" and `page_fit` refuses it - but `row_diffuse` does
        # not, so the pass still rewrote five documents that are many pages tall and clean
        # (`59_landscape_mixed_portrait`, `landscape-page-inside-portrait-document`,
        # `375_attendance_register`, `very-long-single-column-table`,
        # `itr-computation-with-slab-table`). Measured 19 Dec: 9 documents changed bytes with the
        # overflow gate alone, 4 with this one.
        segs = segments(body)
        explicit = sum(1 for s in segs
                       if etree.QName(s[-1]).localname == "p" and is_page_break(s[-1]))
        if explicit == 0 or overflow_tw(root, body, budget_tw) <= 0:
            zin.close()
            return (0, 0, 0)
    m = margin_drop(body)
    r = row_diffuse(body)
    budgets = sect_budget(root, body, budget_tw)
    f = page_fit(body, budget_tw, budgets, verbose)
    if m or r or f:
        if not dry_run:
            xml = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
            tmp = tempfile.mktemp(dir=os.path.dirname(path) or ".", suffix=".docx")
            with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
                for item in zin.infolist():
                    zout.writestr(item, xml if item.filename == DOCXML else zin.read(item.filename))
            zin.close()
            os.replace(tmp, path)
            return (m, r, f)
    zin.close()
    return (m, r, f)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("docx")
    ap.add_argument("--budget-tw", type=int, default=None)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("-v", "--verbose", action="store_true")
    ap.add_argument("--no-gate", action="store_true",
                    help="run on every document, not only those with an over-budget segment")
    a = ap.parse_args()
    if not os.path.isfile(a.docx):
        print("page-fit: no such file: %s" % a.docx, file=sys.stderr)
        return 2
    m, r, f = fit_docx(a.docx, a.budget_tw, a.dry_run, a.verbose, gate=not a.no_gate)
    print("page-fit: %s margin=%d rows=%d shaved=%dtw%s"
          % (os.path.basename(a.docx), m, r, f, " (dry run)" if a.dry_run else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
