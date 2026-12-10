# The foot band as a section footer closes 20 Google refusals — and the gate cannot certify it, for a reason that blocks the whole page-count class

10 Dec 2026 · relay slot, 21:13 IST start · engine in tree at start `807d2127417fe090`

**Stage A.** Google refused **52** of 244 at the start of this run (10 pass every check). LibreOffice
refused 9 (58 pass every check, 50 of 192 scored). Pending 274, of which 86 were blocked on a Google
measurement. Both refusal counts above zero, so Stage A was the only work and `[page-count]` the only
row, exactly as `pending.py` and `classpick.py` said.

## What was measured, in numbers

A `[page-count]` row was taken and the existing footer-part transform (`PATCHES/10DEC-FOOTER-PART-…`)
was carried forward, corrected twice, and measured through Drive on **every document it touches** —
93 documents in Google, 13 to 20 s each, before and after.

| | tree (HEAD) | patch v5 |
|:--|--:|--:|
| Google refusals | 52 | **32** |
| Google: documents that pass every check | 10 | **22** |
| Google: documents that gain a failing check | — | **0** |
| Google: documents whose page count is right but was wrong | — | **20** |
| LibreOffice share@5: documents that move up | — | 2 of 85 (+0.58, +2.03) |

The 20 refusals closed, each measured on its own bytes through Drive:

`08_two_overlapping_stamps`, `10_stamp_as_image`, `17_three_column_widths_txtpos`,
`21_form_labels_x60_values_x300_txtpos`, `29_dot_leaders_txtpos`, `325_demat_holdings_statement`,
`333_datasheet_spec_tables`, `33_sans_nondefault_body`, `343_air_waybill`,
`35_four_typefaces_one_page`, `362_price_list_dense`, `365_recipe_card`,
`36_embedded_subset_font`, `38_faux_bold_italic_synthesised`, `403_crossword_puzzle`,
`48_form_coloured_border_coloured_values`, `68_journal_wide_table_spanning`,
`bank-statement-horizontal-rules-only`, `boq-horizontal-rules-only`,
`question-paper-marks-right-margin`.

The 12 that now pass all 42 checks (each was 41/42 or worse before):
`18_centred_heading_left_body_txtpos`, `19_hanging_indent_txtpos`,
`24_address_block_indents_txtpos`, `32_serif_nondefault_body`,
`37_font_not_embedded_substitution`, `45_coloured_callout_box`, `47_grey_body_black_headings`,
`49_coloured_background_block_paragraph`, `51_two_cm_margins`,
`54_two_column_body_full_width_header_footer`, `62_two_col_newsletter_pull_quote`,
`70_magazine_drop_cap_photo_caption`.

Per-document record: `FINDINGS/10DEC-FOOTER-PART-GOOGLE-MEASUREMENTS-85.csv`.
Patch: `PATCHES/10DEC-FOOTER-PART-V5-20-REFUSALS-MEASURED-GATE-BLOCKED.patch` (applies clean to HEAD).

## Three defects found in the transform, each by measuring it

**1. The foot line was placed by a sum of the XML's own spacing, and that sum is wrong.**
`footBottomTw = spacingTw(...) + before + 240` cannot see a table's real row height or how many lines
a paragraph wrapped to. Measured across the 56 documents the first version touched: the rendered foot
line sat **16.7 to 49.5 pt above** where the page draws it, and `18_displacement` caught it on ten
documents that were not refused — 41/42 became worse for no gain. The fix takes the y from the flow
itself (`recordBaseline` already computes the box bottom of the last line written). After it, 55 of
56 foot lines land within 1.5 pt of the source's own text bottom, and those ten documents went from
41/42 to **42/42**.

**2. `topParas` returned a table cell's paragraph as page furniture.**
It counted `w:p` nesting but not `w:tbl` nesting, so the last paragraph inside a table was eligible.
`annual-review-2col-uneven-columns`: the body's last words are "Chairman, Kaveri Mills Limited"
inside the two-column table; the transform moved them into a footer, emptied the cell, left the row
at its own height, and took the page from **1 to 2 in Google at every footer distance tried** (565,
700, 842, 1000, 1400 twips) while the same bytes with the `footerReference` removed render 1 page.
Fixed by counting table depth.

**3. A footer costs the body its own height, so the body must end above the footer's top.**
The body area ends at `pageHeight − footerDistance − footerHeight`; a footer placed higher shrinks the
body more. `302_radiology_report`: text bottom 773.5 of 842, box bottom 800.9, footer top 765.6 — the
page went 1 → 2. Fixed with a guard that compares the spacing sum (where the box ends) with the flow's
y (where the text sits) and refuses to fire when the footer would sit above the box.

Two further guards, both measured: a foot line that is the **only user of a font face** is not moved
(`53_embedded_faces` 3 → 2 on `340_bill_of_lading` and `40_devanagari_shaping_font`), and a line
**glued to a table** is not moved. The second one was tried and rejected: it costs 14 documents their
footer and buys nothing, because the document it was written for reads worse for a reason that has
nothing to do with the change (see below).

## Why it is not landed: the LibreOffice table cannot be re-certified, and that is the real blocker

`regress.py --check` on the tree with the patch:

    ENGINE CHANGED (docx): table measured on 807d2127417fe090, the tree is 211cbe6b947ba42e
    lo-leg     : BLIND - no LibreOffice result carries the engine in the tree
    docx: 1 REGRESSION(S)
      two-tables-stacked-with-no-gap   0.77 -> 2.80   share@5 up 0.77 -> 2.80 vs the last commit

The whole corpus was then re-measured on the tree's engine (243 of 243 scored, `rank.py` published,
158 documents frozen) and the same single row still refuses the commit.

**That row is not this change.** `two-tables-stacked-with-no-gap`'s `.docx` is **byte-identical** to
HEAD's — every zip entry hashed — and it reads 2.80 in this pod with the change reverted to HEAD
bytes. The previous run, on a different pod, recorded **exactly 0.77 → 2.80** for the same document
and called it one of 11 byte-identical documents that "read worse". Two independent pods read 2.80
for those bytes; the committed 0.77 was measured by a third renderer.

`docx_regressions()` has **no path for that**. It compares this table's share@5 against the last
commit's and fails on any rise, and `DEBT-JUSTIFIED.json` is consulted by `--stamp`/`--freeze-debt`
but not by that comparison. So a document whose bytes did not change, whose number moved only because
the LibreOffice build differs, refuses every commit that touches the docx engine — and the reason the
build cannot be named is `benchmarks/p2w.py:_soffice_stamp()`, which fingerprints
`/usr/bin/soffice`: a **6731-byte shell launcher**, so its size and mtime are the same for every
LibreOffice release. `PRE` and `DIST` are per-pod; the pipeline cannot prove two pods rendered alike.

This is the same wall the previous run hit from the other side ("the LO leg cannot certify an engine
change"). It is not a property of this patch: **no docx engine change can be certified while the
LibreOffice table's baseline is renderer-specific and the ratchet has no renderer term.**

## What the next run must do, in this order

1. **Digest the renderer.** `_soffice_stamp()` must hash `soffice --version` and the bytes of the
   resolved launcher and `soffice.bin` (measured: 0.21 s, deterministic, no profile created). Then
   every stored score names the build that made it.
2. **Give the ratchet a renderer term.** `RANKING.csv` gains a `renderer` column; when this table's
   renderer differs from the last commit's, `docx_regressions()` must say so and treat the share@5
   comparison as not meaningful rather than as a regression — the row still prints, and the re-baseline
   is recorded once, with the reason, in `DEBT-JUSTIFIED.json`. Without this, item 1 changes nothing.
3. **Then land the patch.** `PATCHES/10DEC-FOOTER-PART-V5-…patch` applies clean to HEAD and its
   measurements are in the CSV beside this file. Re-measure the 85 in Google on the tree engine (13 s
   each through `probe-docx.sh`), collect them into `benchmarks/gverify/`, re-stamp the LO leg with
   `gverify.py --lo-stale` in chunks of 100 (≈1.4 s per document, ≈7 min for 244), then `regress.py
   --check`.
4. **Then the remaining 32 refusals.** They are not touched by this transform at all — a different
   mechanism, and `pending.py` order still governs.

## What is NOT claimed

No document became clean in the tree. Google refusals on the tree are **52 → 52**, LibreOffice
**9 → 9**, pending **274 → 274**. The 20 refusals are closed *on the patch*, measured document by
document through Drive, and the patch is not committed because the gate refuses it and the refusal is
correct: the table it would certify was not measured on one renderer.

## One more defect, for the record

`gverify.py --report` printed `page count: 0 of 192 scored carry the numbers; the other 192 record the
match as status ok - a zero read off a missing field is not a failed comparison`, and
`gverify.py --matrix` prints `LibreOffice 50 of 192` against the 58 of 244 in the brief. Both
denominators are honest but they are not the same population, and a report that quotes one against the
other is the "number that does not describe the thing it is printed against" this pipeline keeps
paying for.
