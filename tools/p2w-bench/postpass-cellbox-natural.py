#!/usr/bin/env python3
"""postpass-cellbox-natural.py - the repair that lets 59_shape_anchor pass on the un-fitted bytes.

STATUS: PROVEN ON SIX DOCUMENTS IN GOOGLE, NOT LANDED. Read the finding beside it -
FINDINGS/59-IS-REPAIRED-ON-THE-UN-FITTED-BYTES-FOR-ROW-1-20DEC-Onyx-Node.md - before wiring it
into postpass.py. It changes `word/document.xml` on 193 of 244 documents, so landing it costs a
193-document Google re-measurement, and the six-document sample is not that.

THE CONSTRUCT. The writer gives a single-line table cell a COLLAPSED line box - `w:line="9"
w:lineRule="exact"`, 0.45 pt on a 6.5 pt run - and carries the rest of the pitch in `w:before`,
because that pair is what makes LibreOffice and Google agree on the baseline (`DocxWriter.java`
around line 10118: LibreOffice charges 0.8 of the box, Google floors at 0.069 em). Where the
floors and the charges do not line up - a row whose band lands within `ANCHOR_RECT_TOL` of the
source's but whose text sits lower inside it - 59_shape_anchor convicts.

THE RULE. For every paragraph whose `w:spacing` carries `w:lineRule="exact"` with a box SHORTER
than the run's own natural box (1.2 em of its `w:sz`), raise the box to that natural box and take
0.8 of the increase back out of `w:before`:

    box'    = 1.2 * size            (twips)
    before' = before - 0.8 * (box' - box)      clamped at 0

WHY THAT PAIR. LibreOffice's baseline is `before + 0.8 * box`, and the rule holds that sum constant
to within a twip, so the LibreOffice render does not move. Google, which does not honour a box below
the run's natural box, gets a box it will lay at its declared height - so the text inside the band
lands where the page drew it. Measured on `table-across-page-break-repeated-header`: share5 2.01
before and 2.01 after, identical to two decimal places, while 59_shape_anchor went FAIL -> PASS.

WHAT IT COSTS. A paragraph is `before + box` tall, so the row's cell content grows by 0.2 of the
increase - 1.47 pt on a 6.5 pt run. That is absorbed by the row's own `w:trHeight w:hRule="atLeast"`
slack wherever the cell was floating inside its band, which is exactly where this check fails, and
01_page_count did not move on any of the six documents measured.

MEASURED 20 DEC 2026, tree engine 52aee07e3fb0f26f, one Drive render per row, the documented
probe-docx.sh route, control = the shipped .docx in benchmarks/gverify/:

    document                                        store      with the repair   gained
    table-across-page-break-repeated-header       45/47  59 FAIL   45/47  59 PASS     59
    342_packing_list                              46/47  59 FAIL   46/47  59 PASS     59
    10_stamp_as_image                             40/42  59 FAIL   40/42  59 FAIL     -
    42_table_coloured_header_alternating_rows     40/42  59 FAIL   40/42  59 FAIL     -
    56_table_indented_from_margin                 40/42  59 FAIL   40/42  59 FAIL     -
    68_journal_wide_table_spanning                40/42  59 FAIL   40/42  59 FAIL     -

2 gained, 4 unchanged, 0 lost a check, 0 changed page count.

THE ROW-SLACK GUARD, AND WHY IT IS NOT OPTIONAL.

Measured 20 Dec by a second agent on 18 documents: without the guard, `041122-Account_Opening_Form`
and its filled twin grew by one page on a build whose boxes ran 0.2 em taller than HEAD's. Re-verified
on HEAD, both hold at 9 -> 9 - so the movers were a property of that build - but the failure mode is
real: a row with no slack charges the increase to the page. The guard makes it unreachable rather
than unlikely. A row is repaired only when its cell's content plus the increase still fits inside its
own `w:trHeight`, so no repaired row can ever be taller than the row the writer already declared:

    cell_content = sum(before + line) over the cell's paragraphs
    delta        = sum(0.2 * (natural - line)) over its sub-natural exact boxes
    repair the row  <=>  cell_content + delta <= w:trHeight

MEASURED 20 DEC 2026 with the guard on, this pod's HEAD build (52aee07e3fb0f26f):
    document                                   paragraphs repaired / of   pages before -> after
    table-across-page-break-repeated-header           450 / 452                     3 -> 3
    342_packing_list                                   35 /  35                     1 -> 1
    041122-Account_Opening_Form                       388 / 426                     9 -> 9
    Account_Opening_Form_Fillable_filled              360 / 413                     9 -> 9
and in Google, one render each: `table-across-page-break-repeated-header` 45/47 (59 PASS, nothing
lost) and `342_packing_list` 46/47 with 59 gained.

USAGE (as a check, not as a change - it rewrites the file in place):
    python3 tools/p2w-bench/postpass-cellbox-natural.py <docx> [--dry-run]
"""
import re
import sys
import zipfile

SPACING = re.compile(r'(<w:spacing[^>]*w:before=")(\d+)("[^>]*w:line=")(\d+)(" w:lineRule="exact")')
SZ = re.compile(r'<w:sz w:val="(\d+)"/>')
TR = re.compile(r'<w:trHeight w:val="(\d+)"')
ROW = re.compile(r'<w:tr>.*?</w:tr>', re.S)
CELL = re.compile(r'<w:tc>.*?</w:tc>', re.S)
PARA = re.compile(r'<w:p>.*?</w:p>', re.S)


def _natural(sz_halfpoints):
    return int(round(1.2 * (int(sz_halfpoints) / 2.0) * 20))


def _cell_cost(cell):
    """(content_tw, growth_tw) for one cell - what it holds now, and what the repair adds."""
    content = growth = 0
    for p in PARA.findall(cell):
        m = SPACING.search(p)
        if not m:
            content += 240
            continue
        before, line = int(m.group(2)), int(m.group(4))
        content += before + line
        sz = SZ.search(p)
        if sz:
            nat = _natural(sz.group(1))
            if line < nat:
                growth += int(round(0.2 * (nat - line)))
    return content, growth


def _repair_paragraph(para, budget):
    """Floor this paragraph's exact boxes at the run's natural box. Counts against `budget`."""
    sz = SZ.search(para)
    if not sz:
        return para
    nat = _natural(sz.group(1))

    def one(m):
        before, line = int(m.group(2)), int(m.group(4))
        if line >= nat or budget[0] <= 0:
            return m.group(0)
        budget[0] -= 1
        nb = max(0, before - int(round(0.8 * (nat - line))))
        return m.group(1) + str(nb) + m.group(3) + str(nat) + m.group(5)

    return SPACING.sub(one, para)


def _repair_row(row):
    """Repair one <w:tr> only if every cell still fits inside the row's own height."""
    tr = TR.search(row)
    if not tr:
        return row, 0
    rowh = int(tr.group(1))
    need = growth = 0
    for c in CELL.findall(row):
        n, g = _cell_cost(c)
        need = max(need, n)
        growth = max(growth, g)
    if not growth or need + growth > rowh:
        # NO SLACK: the increase would be charged to the page, not absorbed by the row.
        return row, 0
    # count what this row actually changes, by repairing it and diffing the paragraphs touched
    budget = [10 ** 9]
    out = PARA.sub(lambda mm: _repair_paragraph(mm.group(0), budget), row)
    changed = 0 if out == row else sum(
        1 for a, b in zip(PARA.findall(row), PARA.findall(out)) if a != b)
    return out, changed


def repair(docx, dry_run=False):
    zin = zipfile.ZipFile(docx)
    items = {n: zin.read(n) for n in zin.namelist()}
    zin.close()
    s = items["word/document.xml"].decode("utf-8")
    total = [0]

    def row(mm):
        out, n = _repair_row(mm.group(0))
        total[0] += n
        return out

    out = ROW.sub(row, s)
    if not total[0]:
        return 0
    if dry_run:
        return total[0]
    items["word/document.xml"] = out.encode("utf-8")
    # Idempotent: a second pass finds every box already at its natural height and writes nothing.
    zout = zipfile.ZipFile(docx, "w", zipfile.ZIP_DEFLATED)
    for n, b in items.items():
        zout.writestr(n, b)
    zout.close()
    return total[0]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    if not args:
        print(__doc__.split("USAGE")[-1].strip(), file=sys.stderr)
        return 2
    n = repair(args[0], dry_run="--dry-run" in sys.argv)
    print("cellbox-natural: %s %d paragraph(s) %s"
          % (args[0], n, "would change" if "--dry-run" in sys.argv else "repaired"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
