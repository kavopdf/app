# THE EMPTY-CELL MARK SIZE: MEASURED ON GOOGLE, AND IT MOVES NO PAGE — BUT THE PROFILE SAYS WHERE THE PAGES ARE

**16 Dec, fixer, slot 20:58.** Stage A. Google refused 9, LibreOffice refused 0. Row `00_page_count`,
attempt 86 in `ATTEMPTS.json`.

## What was built

Two 16 Dec sub-agent reports on the nine refused documents agreed on one bucket as the payer of the
surplus: a **mark-only `<w:p>` inside a table cell** that declares a one-twip line and inherits a
10 pt mark.

```xml
<w:p><w:pPr><w:pStyle w:val="TableText"/><w:snapToGrid w:val="0"/>
  <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="0" w:after="0"
             w:line="1" w:lineRule="exact"/></w:pPr></w:p>
```

No `<w:rPr>`, so the mark takes `TableText`'s 10 pt. The engine already writes the correct form four
lines away, at `DocxWriter.java:4335`:

```java
.append("<w:rPr><w:sz w:val=\"2\"/></w:rPr></w:pPr></w:p>");
```

The two table emission paths that actually produce these documents did not:
`DocxWriter.java:10098` (the row's trailing cell paragraph) and `cellParaXml` at `:10403`.

Measured on the built corpus: **53 of 244 documents carry 1065 of them.**

    041122-Account_Opening_Form   172     eq-matrix-05                    38
    Account_Opening_Form_Fillable 194     purchase-order                  26
    bank-statement-5-pages        120     itr-computation-with-slab-table 25
    404_sudoku_grid                51     table-with-rotated-header       23
    form16-part-b                  44     Prakashan_Print_Fidelity         9
    balance-sheet-and-profit-loss  36     330_cad_drawing_sheet            8
                                          300_prescription_rx              3

The patch emitted `<w:rPr><w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr>` into `w:pPr` at both sites
when the cell paragraph is empty — the same construct, the same size, as the neighbouring filler.
Under `lineRule="exact"` the size cannot change what Word or LibreOffice draw, because the exact
value overrides it, so the change is LibreOffice-neutral by construction and could only make Google's
charge smaller.

Verified in the bytes after the build: the unsized construct is **0 on 51 of the 53** documents and
3 paragraphs on the 2 that carry a `sectPr` (a deliberate section-carrier site).

## What it measured

**LibreOffice, 25 of the affected documents: page count identical to source on 25 of 25, 0 refusals.**
Including 041122 9, Fillable 9, Prakashan 10, bank-statement-5-pages 5, 300 1, eq-matrix-05 1.

**Google, through `gpage-local.py`, one Drive session, 15 documents** — the nine refused plus the six
unaffected documents with the largest counts, as controls:

    041122-Account_Opening_Form        12   (HEAD 12)   refused
    Account_Opening_Form_Fillable      12   (HEAD 12)   refused
    Prakashan_Print_Fidelity_Handbook  12   (HEAD 12)   refused
    300_prescription_rx                 2   (HEAD  2)   refused
    330_cad_drawing_sheet               2   (HEAD  2)   refused
    eq-matrix-05                        2   (HEAD  2)   refused
    itr-computation-with-slab-table     2   (HEAD  2)   refused
    price-list-right-aligned-amounts    2   (HEAD  2)   refused
    script-devanagari-heavy-08          2   (HEAD  2)   refused
    bank-statement-5-pages              5   (source 5)  control
    404_sudoku_grid                     1   (source 1)  control
    form16-part-b                       2   (source 2)  control
    balance-sheet-and-profit-loss       2   (source 2)  control
    purchase-order                      1   (source 1)  control
    table-with-rotated-header           1   (source 1)  control

**Zero refusals closed, zero added.** The arm is refuted as a page-count lever and it was reverted.

## What it proved, which is the part worth keeping

**1. An empty cell paragraph is NOT charged a full line by Google.** `Account_Opening_Form_Fillable`
carries 194 of them; removing 194 × ~11.65 pt of declared line moves its page count by nothing. Both
16 Dec sub-agent reports nominated this bucket on the arithmetic "184 empty paragraphs × 11.8 pt =
2035 pt = 2.42 sheets". **That arithmetic is wrong, and it is wrong for a reason that generalises: a
row is as tall as its tallest cell, not the sum of its cells.** Summing per-paragraph height over
every cell of a row counts a row's height once per cell in it. Any future run that prices a bucket by
summing over cell paragraphs will overstate it by the row count.

**2. The arm is not a no-op on layout.** `300_prescription_rx` page 1 ink bottom moved
**837.9 → 797.9** — 40 pt of Google flow height recovered from 3 paragraphs. Its footer needs
**76.2 pt** (`w:before` 68.5 + a 7.7 pt line at 6.5 pt) and page 1 has **44.1 pt** free, so it is
**32.1 pt** from closing, not 2.3. It is reverted because it lands no page; it is the baseline the
next arm on this document starts from, and 32 pt is the size of the hole it has to fill.

**3. The payer is a page, and nothing on this row has been aimed at a page.** This is the finding
that matters. `gpage-local.py` reports one number — the total page count — and every arm on this row
for two weeks was chosen from that number: the line-box re-parameterisation, the floored line, the
auto construct, the crossing-gap clamp, the negative `w:before`. Each moved the total. None was aimed
at a page. The per-page profile shows they are different problems:

    300_prescription_rx    src [802.5]           google [797.9, 41.8]   needs 76.2, has 44.1
    price-list-...-amounts src [803.8]           google [740.8, 60.5]   needs 103.2, has 101.2
    330_cad_drawing_sheet  src [582.6]           google [586.0, 106.7]   (landscape, H=595.3)
    itr-computation-...    src [830.0]           google [830.2, 53.6]
    script-devanagari-08   src [641.6]           google [813.0, 83.6]
    eq-matrix-05           src [496.8]           google [801.0, 205.5]

**Two different defects, not one.** Four of the six are a small orphan — a footer line of 41.8, 53.6,
60.5 or 83.6 pt pushed onto a second page. `eq-matrix-05` is not: its source is half a sheet (496.8)
and Google lays 1006 pt of it, twice the height. A construct that clears the orphans does nothing for
eq-matrix, and a construct that halves eq-matrix's height is not what the others need.

**4. AND THE "SHOULD HAVE FITTED" THIS RUN WROTE DOWN FIRST IS WRONG — RETRACTED IN THE SAME RUN.**
The first reading of `price-list-right-aligned-amounts` was: page 1 ends at 740.8 with 101.2 pt free,
the block Google pushed draws only 60.5 pt, so Google pushed a block that fitted by 40.7 pt, which is
a `w:trHeight` problem. **That is refuted by the declaration.** The pushed paragraph carries
`w:before="1898"` — 94.9 pt — plus a 7.7 pt line at `sz=14` (7 pt): it needs **103.2 pt** and page 1
had **101.2 pt**, so it is short by **2.0 pt** and Google was right to push it. The trap is general
and it caught this run: **a paragraph's `w:before` is not drawn at the top of a page**, so the ink on
the pushed page is a lower bound on the block's height, never the height itself. `300_prescription_rx`
is the same trap one document over — 41.8 pt of ink against a 76.2 pt declaration.

The tool this run wrote printed "near miss of 40.7 pt" from the ink alone. It now prints the ink as a
lower bound and says where the requirement actually lives. **Both near misses are 2.0 and 32.1 pt of
real hole, not 40.7 and 2.3 — and the search for a row-height defect on `price-list` is cancelled
before it was built, which is the point of writing it down.**

## The tool this run wrote

`tools/p2w-bench/gprofile.py` — the per-page ink profile above, Google export against source, with the
page where the break moved and the free space on it. `gpage-local.py` reports `lastpage_ink_bottom`,
which on every one of these documents is the *smallest* page: 041122's twelfth page carries 11.2 pt
while pages 3, 5, 6, 8 and 10 are half empty. Read alone it says "a tiny orphan at the end", which is
the one thing 041122 is not.

    python3 tools/p2w-bench/gprofile.py --google /scratch/work/gpage-local-a<tag>.pdf \
                                        --source <corpus>/<document>.pdf
    python3 tools/p2w-bench/gprofile.py --dir /scratch/work --corpus <corpus dir>

## What would overturn this

A Google page count for `price-list-right-aligned-amounts` or `300_prescription_rx` that moves on a
construct the profile says is aimed at the orphan page. The profile is a claim about where the height
is; the page count is the claim about whether it matters. Neither is evidence for the other.

And the retraction in point 4 is itself falsifiable: if a Google render of `price-list` shows its
footer on page 1 after `w:before` is reduced by 2 pt and nothing else moves, then the 103.2 pt
declaration was not the requirement and the row-height reading was right after all.
