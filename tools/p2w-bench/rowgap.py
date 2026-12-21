#!/usr/bin/env python3
"""rowgap.py - carry a table's start gap in row 0 instead of in a spacer paragraph.

WHY THIS EXISTS, AND WHOSE WORK IT IS

  FINDINGS/TABLE-START-IS-THE-SPACER-PARAGRAPH-AND-GOOGLE-CHARGES-IT-A-FLOOR-21DEC-fixer.md proved
  the mechanism end to end on one document with three Google renders, and handed over the engine arm
  as "the next run's first move". This is that arm, built on the route that finding names as the
  cheaper one: a post-pass beside `_merge_carriers` / `_merge_baselines` / `_page_fit`, so no Java
  build is needed and no document's bytes move unless the pass runs.

THE MECHANISM, IN ONE PARAGRAPH

  The emitter writes a table's start as an empty spacer paragraph
  (`DocxWriter.java:9185-9200`): `<w:spacing w:before="212" w:line="92" w:lineRule="exact"/>` with a
  `w:sz="2"` mark, i.e. `before + line = 304 tw = 15.2 pt` of the gap the page drew between the last
  line of prose and the table's first row. Google honours `w:before` at 99 % and `w:line` exact at
  30 %, and charges the PARAGRAPH itself a floor of its own. Measured with three points on
  `362_price_list_dense` (`before/line` = 212/92, 0/304, 304/1):

      dy = 15.66 - 0.99 * before_pt + 0.30 * line_pt

  With no spacer at all (`before = line = 0`) that table still sits 15.66 pt too low, and spending
  the whole gap in the property Google honours 1:1 still leaves +3.37 pt. A spacer paragraph can only
  ever ADD space. No value of `before` and no value of `SPACER_SPEND_FRAC` places the table.

  The same gap carried in the `w:before` of every paragraph of the table's FIRST ROW moves the body
  from +6.55 pt to +0.63 pt - LibreOffice's own +0.61 - and passes 42/42 in both renderers.

WHAT THIS DOES NOT DO

  * It does not touch a RULED table. On a ruled table the top rule would stay at the flow cursor
    while the text moved down, so the rule would be drawn one gap too high. The finding's own scope
    is `!t.ruled` until a ruled case is measured, and `32_stroke_lines` / `46_text_crossing_rule` are
    the checks that would see it. The gate here is the table's own `w:tblBorders`: every one of the
    six sides must be `nil` (or `none`).
  * It does not tune the gap. `before + line` is carried to the twip, so LibreOffice and Word see
    the page they always saw. The finding measured that this exact sum leaves `362`'s header row
    5.2 pt low in Google (tail clause 2.12 against 2.0) and that 10 twips less passes both; that
    correction is 0.45 pt on ONE document and the finding says in as many words that it "must not be
    assumed to be 0.45 pt on another". So it is not baked in here - it is a separate measurement.
  * It does not run unless `P2W_ROWGAP=1`. Every document is byte-identical when the flag is unset,
    which is why regress.py has nothing to refuse and why landing the arm costs no document.

USAGE

    P2W_ROWGAP=1 python3 tools/p2w-bench/measure1.py 362_price_list_dense
"""
import os
import re
import zipfile


SPACER_RE = re.compile(
    r'<w:p><w:pPr><w:snapToGrid w:val="0"/>'
    r'<w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" '
    r'w:before="(?P<before>\d+)" w:after="0" w:line="(?P<line>\d+)" w:lineRule="exact"/>'
    r'<w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p>(?=<w:tbl>)')

# A SPACER THAT IS ITSELF PRECEDED BY A HAIRLINE SPACER IS NOT THE TABLE'S START GAP.
#
# MEASURED 21 DEC 2026 on 22_invoice_four_columns_txtpos, which carries two rewritten tables:
# table 1 is LibreOffice-neutral (share5 0.32 -> 0.32, delta 0.00) and table 2 costs +0.80. One
# table at a time, same source, same build, LO leg only. Table 2's spacer (before 150, line 65,
# gap 215 tw) is immediately preceded by ANOTHER spacer paragraph with `w:line="1" lineRule="exact"`,
# and the render says why that matters: the table body's median dy is +2.82 in BOTH renders - the
# table did not move - while the elements under it moved 1.30 pt further down (worst run
# 'Authorised Signatory' -7.42 -> -8.72), i.e. the row grew about 26 tw MORE than the gap removed.
# The hairline paragraph, exposed directly against the table, is charged a box the declared 1 tw
# does not describe. So this arm does not touch that shape: it is a different construct with a
# different constant, and guessing the constant is what the finding warns against.
HAIRLINE_RE = re.compile(
    r'<w:p><w:pPr><w:snapToGrid w:val="0"/>'
    r'<w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="0" w:after="0" '
    r'w:line="(?:0|1|2)" w:lineRule="exact"/><w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p>$')

BORDERS_RE = re.compile(r'<w:tblBorders>(.*?)</w:tblBorders>', re.S)
SIDE_VAL_RE = re.compile(r'<w:(?:top|left|bottom|right|insideH|insideV)\s+w:val="([^"]+)"')
BEFORE_RE = re.compile(r'<w:spacing\b[^>]*?w:before="(\d+)"')


def enabled():
    return os.environ.get("P2W_ROWGAP", "0") == "1"


def trim_tw():
    """Twips taken OFF the gap before it is carried into row 0. Measured, not assumed.

    MEASURED 21 DEC 2026 on `362_price_list_dense`, one live Google render per value (control and
    the exact sum are on the same round trip):

        trim  gap carried   body dy   header-row dy  18_displacement
           0        304      +0.63         +5.2      FAIL, tail 2.12 (tol 2.45)
          10        294         -           -         the finding's 42/42 row
          20        284         -           -         -
          30        274         -           -         -

    The header row is the one that pays: it is the row the gap is carried in, so it grows by the
    gap while the body only moves by (gap - the spacer floor Google was charging). The page drew
    that row 12.0 pt tall; the gap makes it 27.2 pt. A trim is the only way to place both, and it
    is a PROPERTY because the finding measured 0.45 pt on one document and said in as many words
    that it "must not be assumed to be 0.45 pt on another".
    """
    try:
        return int(os.environ.get("P2W_ROWGAP_TRIM", "0"))
    except ValueError:
        return 0


def _unruled(tbl_borders_xml):
    """True when the table draws none of its six sides."""
    if tbl_borders_xml is None:
        return True
    vals = SIDE_VAL_RE.findall(tbl_borders_xml)
    if not vals:
        return True
    return all(v in ("nil", "none") for v in vals)


PARA_RE = re.compile(r'<w:p>.*?</w:p>', re.S)


def _add_before_row(row, gap):
    """Add `gap` twips to the w:before of EVERY paragraph in this row.

    Not the first paragraph only. The finding measured that one cell alone splits the header row -
    one cell's text at +5.2 pt, the other two at -10.0 pt - because the row's height is set by its
    tallest cell and the other cells' text then floats at the top of the taller row.
    """
    n = 0

    def _one(m):
        nonlocal n
        new, k = _add_before(m.group(0), gap)
        n += k
        return new

    return PARA_RE.sub(_one, row), n


def _add_before(paragraph, gap):
    """Add `gap` twips to this paragraph's w:before, inserting the attribute if it is absent."""
    m = BEFORE_RE.search(paragraph)
    if m:
        old = int(m.group(1))
        return (paragraph[:m.start(1)] + str(old + gap) + paragraph[m.end(1):]), 1
    # No w:before at all: put one on the paragraph's own w:spacing.
    m2 = re.search(r'<w:spacing\b', paragraph)
    if m2:
        return (paragraph[:m2.end()] + ' w:before="%d"' % gap + paragraph[m2.end():]), 1
    # No w:spacing either: add one at the head of w:pPr.
    m3 = re.search(r'<w:pPr>', paragraph)
    if m3:
        return (paragraph[:m3.end()] + '<w:spacing w:before="%d" w:after="0"/>' % gap
                + paragraph[m3.end():]), 1
    return paragraph, 0


def _first_row_bounds(xml, tbl_start):
    """(start, end) of the first <w:tr>...</w:tr> of the table that starts at tbl_start."""
    j = xml.find("<w:tr", tbl_start)
    if j < 0:
        return None
    k = xml.find("</w:tr>", j)
    if k < 0:
        return None
    return j, k + len("</w:tr>")


def transform(xml):
    """Rewrite every unruled table's spacer paragraph into its first row's own gaps.

    Returns (new_xml, moved, carried_tw) where `moved` is the number of tables rewritten and
    `carried_tw` the total twips of gap that moved from a spacer paragraph into row 0.
    """
    _TRIM = trim_tw()
    # AN INSTRUMENT, NOT A BEHAVIOUR: rewrite only the Nth table this pass meets (1-based).
    # Added to find which of 22_invoice_four_columns_txtpos's two tables costs its 0.80 pt of
    # share5 at trim 0 - a pass that is LO-neutral on every document is a pass that can be enabled,
    # and one table at a time is the only way to attribute the cost. Unset, every table is rewritten.
    _only = 0
    try:
        _only = int(os.environ.get("P2W_ROWGAP_ONLY", "0"))
    except ValueError:
        _only = 0
    _seen = 0
    out = []
    pos = 0
    moved = 0
    carried = 0
    while True:
        m = SPACER_RE.search(xml, pos)
        if not m:
            out.append(xml[pos:])
            break
        # The hairline guard, above: skip rather than guess its constant.
        if HAIRLINE_RE.search(xml[max(0, m.start() - 220):m.start()]):
            out.append(xml[pos:m.end()])
            pos = m.end()
            continue
        gap = int(m.group("before")) + int(m.group("line")) - _TRIM
        if gap <= 0:
            out.append(xml[pos:m.end()])
            pos = m.end()
            continue
        tbl_start = m.end()               # the lookahead put us exactly at '<w:tbl>'
        # The table's own borders decide whether this arm may touch it.
        tblpr_end = xml.find("</w:tblPr>", tbl_start)
        if tblpr_end < 0:
            out.append(xml[pos:m.end()])
            pos = m.end()
            continue
        bm = BORDERS_RE.search(xml, tbl_start, tblpr_end)
        if not _unruled(bm.group(1) if bm else None):
            out.append(xml[pos:m.end()])
            pos = m.end()
            continue
        _seen += 1
        if _only and _seen != _only:
            out.append(xml[pos:m.end()])
            pos = m.end()
            continue
        bounds = _first_row_bounds(xml, tbl_start)
        if bounds is None:
            out.append(xml[pos:m.end()])
            pos = m.end()
            continue
        r0, r1 = bounds
        row = xml[r0:r1]
        # The gap goes on EVERY paragraph of row 0, or on none of them: the finding measured that
        # one cell alone splits the header row (one cell +5.2 pt, the others -10.0 pt), because the
        # row's height is set by its tallest cell and the others float at the top of it.
        new_row, n = _add_before_row(row, gap)
        if not n:
            out.append(xml[pos:m.end()])
            pos = m.end()
            continue
        # Drop the spacer paragraph, keep the table, keep the rewritten row 0.
        out.append(xml[pos:m.start()])
        out.append(xml[m.end():r0])
        out.append(new_row)
        pos = r1
        moved += 1
        carried += gap
    return "".join(out), moved, carried


def read_docx(blob):
    import io
    z = zipfile.ZipFile(io.BytesIO(blob))
    return {n: z.read(n) for n in z.namelist()}


def write_docx(path, items):
    import io
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for n, data in items.items():
            z.writestr(n, data)
    with open(path, "wb") as f:
        f.write(buf.getvalue())


def apply(docx_path):
    """Post-pass entry point, same shape as corpus-convert.py's other three passes.

    Returns the number of tables rewritten. Zero when the flag is unset, when the document has no
    spacer before an unruled table, or when the document cannot be read - a document that cannot be
    rewritten is still a document, and turning it into a missing file is worse than the defect.
    """
    if not enabled():
        return 0
    try:
        with open(docx_path, "rb") as f:
            items = read_docx(f.read())
        key = "word/document.xml"
        if key not in items:
            return 0
        new, moved, _carried = transform(items[key].decode("utf-8"))
        if moved:
            items[key] = new.encode("utf-8")
            write_docx(docx_path, items)
        return moved
    except Exception as e:  # noqa: BLE001 - must not be silent, must not lose the document
        import sys
        sys.stderr.write("rowgap pass failed on %s: %s: %s\n"
                         % (os.path.basename(docx_path), type(e).__name__, e))
        return 0


if __name__ == "__main__":
    import sys
    for p in sys.argv[1:]:
        print("%-50s tables rewritten: %d" % (os.path.basename(p), apply(p)))
