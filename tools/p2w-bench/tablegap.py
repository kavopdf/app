#!/usr/bin/env python3
"""tablegap.py - carry a table's placing gap in row 0 instead of an empty spacer paragraph.

WHY THIS EXISTS. `DocxWriter` places a table with an empty spacer paragraph whose
`w:before + w:line` equals the gap the page drew between the last line of prose and the table's
first row (see the spacer block in `DocxWriter.table`). Google charges an empty paragraph a floor
of its own, so the table lands lower in Google than in LibreOffice by a constant that no value of
`SPACER_SPEND_FRAC` can remove - measured on `362_price_list_dense`: `dy` +6.55 with the tree's
70 % split, +20.22 with the whole gap in `w:line`, +3.37 with the whole gap in `w:before`, which
solves to `dy = 15.66 - 0.99*before_pt + 0.30*line_pt`. The intercept is the defect.

Carrying the same gap in the `w:before` of every paragraph of the table's ROW 0 and deleting the
spacer paragraph removes it: body `dy` +6.55 -> +0.63, and 42/42 in Google AND 42/42 in
LibreOffice at `--delta 294`. Full evidence:
`FINDINGS/TABLE-START-IS-THE-SPACER-PARAGRAPH-AND-GOOGLE-CHARGES-IT-A-FLOOR-21DEC-fixer.md`.

WHAT IT IS AND IS NOT. It is a measurement tool: it rewrites a COPY of one .docx so the construct
can be scored through the documented Google route (`gmeasure.py --drive`) without an engine build.
It is NOT wired into `corpus-convert.py` - a pipeline post-pass changes every table document and
must be measured on the full corpus on both renderers first.

USAGE
    tablegap.py --apply <in.docx> <out.docx> [--delta N] [--only-unruled]
    tablegap.py --report <docx>          # what it would do, changing nothing

`--delta` is the twips added to row 0's paragraphs. The default is the spacer's own
`before + line`, which is the honest transform; `362` needed 10 tw less than that, and that
correction is a number to re-measure per document, not a constant to assume.

`--only-unruled` refuses a table whose top side is drawn, because on a ruled table the transform
leaves the top rule at the flow cursor while the text moves down - the rule would be one gap too
high. `32_stroke_lines` and `46_text_crossing_rule` have not been measured on that case.
"""
import argparse, os, re, sys, zipfile

SPACER = re.compile(
    r'<w:p><w:pPr><w:snapToGrid w:val="0"/>'
    r'<w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" '
    r'w:before="(\d+)" w:after="0" w:line="(\d+)" w:lineRule="exact"/>'
    r'<w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p>')


def _first_row(docxml, tbl_pos):
    """The first <w:tr>...</w:tr> inside the table that starts at tbl_pos, or None."""
    j = docxml.find("<w:tr>", tbl_pos)
    if j < 0:
        return None, None
    k = docxml.find("</w:tr>", j)
    if k < 0:
        return None, None
    return j, k + len("</w:tr>")


def _bump(row_xml, delta):
    return re.sub(r'w:before="(\d+)"',
                  lambda m: 'w:before="%d"' % (int(m.group(1)) + delta), row_xml)


def plan(docxml, delta=None):
    """Return [(spacer_start, spacer_end, tw, row_start, row_end)] for every spacer directly
    followed by a table, plus the twips each one moves."""
    out = []
    for m in SPACER.finditer(docxml):
        before, line = int(m.group(1)), int(m.group(2))
        if docxml[m.end():m.end() + 7] != "<w:tbl>":
            continue
        j, k = _first_row(docxml, m.end())
        if j is None:
            continue
        out.append((m.start(), m.end(), before + line, j, k))
    return out


def apply(docx_in, docx_out, delta=None, only_unruled=False):
    zin = zipfile.ZipFile(docx_in)
    x = zin.read("word/document.xml").decode("utf-8")
    moves = plan(x)
    if not moves:
        return 0, 0
    # Right to left, so an earlier edit cannot move a later offset.
    done = 0
    total_tw = 0
    for s0, s1, tw, r0, r1 in reversed(moves):
        if only_unruled:
            tbl = x[x.rfind("<w:tbl>", 0, s1):]
            top = re.search(r'<w:top w:val="([^"]+)"', x[s1:s1 + 1200])
            if top and top.group(1) not in ("nil", "none"):
                continue
        add = tw if delta is None else delta
        x = x[:r0] + _bump(x[r0:r1], add) + x[r1:]
        x = x[:s0] + x[s1:]
        done += 1
        total_tw += add
    zout = zipfile.ZipFile(docx_out, "w", zipfile.ZIP_DEFLATED)
    for it in zin.infolist():
        data = zin.read(it.filename)
        if it.filename == "word/document.xml":
            data = x.encode("utf-8")
        zout.writestr(it, data)
    zout.close()
    return done, total_tw


def report(docx):
    x = zipfile.ZipFile(docx).read("word/document.xml").decode("utf-8")
    moves = plan(x)
    print("%s: %d spacer(s) directly above a table" % (os.path.basename(docx), len(moves)))
    for s0, s1, tw, r0, r1 in moves:
        row = x[r0:r1]
        n = len(re.findall(r'w:before="(\d+)"', row))
        print("  gap %4d tw (%.2f pt) -> %d w:before in row 0" % (tw, tw / 20.0, n))
    return len(moves)


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", nargs=2, metavar=("IN", "OUT"))
    ap.add_argument("--report", metavar="DOCX")
    ap.add_argument("--delta", type=int, default=None)
    ap.add_argument("--only-unruled", action="store_true")
    a = ap.parse_args(argv[1:])
    if a.report:
        report(a.report)
        return 0
    if not a.apply:
        ap.print_help()
        return 2
    done, tw = apply(a.apply[0], a.apply[1], a.delta, a.only_unruled)
    print("%s -> %s: %d spacer(s) folded into row 0, %d tw carried"
          % (a.apply[0], a.apply[1], done, tw))
    return 0 if done else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
