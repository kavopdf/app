# 10 Dec 2026 (fixer, 06:58-08:05 IST) - THE REFUSALS ARE NOT STALE. 15 OF 15 RE-MEASURED ON THIS ENGINE STILL REFUSE, AND THE FOOTER IS THE MESSENGER, NOT THE CAUSE.

Engine in the tree: `1adc038aedfa2e32` (corpus stamp == tree stamp, `tools/p2w-bench/txt/ENGINE-STAMP.json`).

## What the run did

HARD RULE 0 was in force at the start of the run and was still in force at the end. The gate read:

```
start   9 verified | 0 pass | 7 failing |  2 refused (page count) on this engine, 112 more on the previous
        engine 0ef903d28c9bf6dd and queued for re-measure          -> 114 refused in total
end    23 verified | 0 pass | 7 failing | 16 refused (page count) on this engine,  98 still queued
                                                                    -> 114 refused in total
```

So 14 documents moved from "refused on the OLD engine" to "refused on THIS engine", and `mutual-fund-statement`
(already refused on this engine) was re-confirmed. **The refusal count did not fall: 114 before, 114 after.**
What changed is that 14 rows are no longer waiting on a re-measurement that might have cleared them. They were
measured, on the engine in the tree, through a real Drive round trip (upload -> convert to Google Doc -> export
PDF -> 42 checks), and the engine refused every single one of them again.

Files: the 15 records are in `benchmarks/gverify/<name>.json`, engine-stamped `1adc038aedfa2e32`.

## The 15, as measured (page count in Google vs source, and what the extra page carries)

```
07_stamp_over_table                 2 vs 1   page 2: 10 words, 1 drawing, 18 images
08_two_overlapping_stamps           2 vs 1   page 2: 11 words, 1 drawing
14_stamp_chars_positioned_td        2 vs 1   page 2: 11 words, 1 drawing, 2 images
01_stamp_rotated_15deg_upright      2 vs 1   page 2: 16 words, 1 drawing
30_mixed_font_sizes_one_baseline    2 vs 1   page 2: 11 words, 1 drawing
13_stamp_non_english                2 vs 1   page 2: 11 words, 1 drawing
02_stamp_rotated_15deg_upleft       2 vs 1   page 2: 13 words, 1 drawing
04_stamp_180deg_upside_down         2 vs 1   page 2: 13 words, 1 drawing
16_right_aligned_amounts_txtpos     2 vs 1   page 2: 15 words, 1 drawing
17_three_column_widths_txtpos       2 vs 1   page 2: 15 words, 1 drawing
06_rect_paid_stamp_red_transparent  2 vs 1   page 2: 14 words, 1 drawing
325_demat_holdings_statement        2 vs 1   page 2: 19 words, 1 drawing
03_stamp_vertical_90deg             2 vs 1   page 2: 18 words, 1 drawing
21_form_labels_x60_values_x300      2 vs 1   page 2: 17 words, 1 drawing
mutual-fund-statement               3 vs 2   page 3: 18 words, 1 drawing
```

One shape, fifteen times: **the page's footer line plus its rule, alone on a sheet of its own.** Every one of the
15 is a one-page document (mutual-fund has two pages, its second footer does it) whose last text line is thrown
onto a new page. 2 of 2 pages of mutual-fund land their footer on a fresh sheet, so the failure repeats per page.

## The cause, measured on `01_stamp_rotated_15deg_upright`

`01` is one sheet, 841.89 pt tall. Its last body line is "Authorised Signatory" (y1 = 539.7 pt in the source);
its footer "SF/2025-26/0417 • Sunrise Fasteners Pvt Ltd" sits at y0 = 798.8 pt. The source gap is 259.1 pt and
**the engine writes `w:before = 5174 tw = 258.7 pt` - faithful to the source to 0.4 pt.** The writer's arithmetic
is not wrong. It is the height of everything above the footer that is wrong:

```
block (source order)                     src_y1    google_y1   growth
SUNRISE FASTENERS PVT LTD                  67.4       65.3      -2.1
Manufacturers of High Tensile Fasteners   101.7       80.3     -21.4
TAX INVOICE                               138.2      138.1      -0.1
Sl Description of Goods HSN Qty Rate      293.4      349.4      56.0   <- table header row
1 Hex Bolt M10 x 40 mm                    310.4      367.6      57.2
2 Hex Nut M10                             327.4      390.5      63.1
3 Spring Washer M10                       344.4      413.4      69.0
4 Plain Washer M10                        361.4      436.3      74.9
5 Freight and handling                    378.4      459.9      81.5
Amount in words                           397.8      476.4      78.5
For SUNRISE FASTENERS PVT LTD             501.7      582.2      80.5
Authorised Signatory                      539.7      620.2      80.5
```

The header row alone grows 56.0 pt, and **each of the 5 item rows adds 5.9 pt of further growth - 81.5 pt in
total by the last item row.** (Both are measured: matched text blocks, source y1 vs Google y1.) The page's room below "Authorised Signatory" in Google is 842 - 620.2 = 221.8 pt;
the footer asks for 258.7 + one 8 pt line = ~268 pt. **Overflow 47.9 pt -> new sheet -> refused.**

Mechanism (HYPOTHESIS to prove in the next attempt, not proven here): the row height is declared as
`w:trHeight ... atLeast` from the source gap, and Google lays more than that per row. The charge the writer makes
is `spacingTw()`, which accumulates only at table depth 0, and `ctx.googleExtraTw`, which is accumulated only in
`flowRow()` and `flowFromBox()` - never inside a cell. So no cell line charges anything, and the page's height is
under-counted on every page that contains a table. That also explains why the existing page-scoped lever at
`e46dc8b21` never fires on these pages: its trigger requires `googleExtraTw > 0`, and a cell line never adds one.
The next attempt must confirm the mechanism with `-Dp2w.debugFlow` on `01` before it changes the model - the
measured growth is 5.9 pt per item row and 56.0 pt at the header row, and those two numbers are what the model
has to reproduce before the charge is trusted.

**Why this matters for the fix: fixing the footer cannot fix these documents.** The footer is placed faithfully;
it is the only paragraph on the page whose position is absolute (a gap to the bottom) rather than relative (the
line after the last one), which is why it is the one that pays for 80 pt of accumulated growth. Every other
paragraph simply moves down 6 pt per row and nobody notices. Remove the growth and the footer lands where the
source put it with 34 pt to spare.

## The next attempt, specified (page-scoped, no document-wide construct)

1. Charge the in-cell line excess into `ctx.googleExtraTw` when a cell paragraph is written
   (`DocxWriter.table()` `:8124` and `cellParaXml()` `:8414`, the same `googleLineExcessTw(size)` used at `:4198`).
   Pages already inside budget are untouched because the charge only enters the test, not the XML.
2. `writtenTw` already charges the declared `w:trHeight`; the staircase gap `laidTw(d) - d` (`:109-111`) is a
   second, smaller term - add it only if step 1 leaves a residue on the 15 measured here.
3. Neither step changes a byte of any paragraph's spacing. The only emission change is what the existing
   `e46dc8b21` lever already does when a page crosses `pageBudgetTw` - so the LO leg moves only on pages that
   already carry the lever, and the Google leg moves on exactly the pages that refuse today.

`writtenTw`/`googleExtraTw` are per page (reset at `:1358`, `:857`), so all of this is page-scoped, which is the
one rule that matters: `fa45d2bad` (07 Dec) is the price of ignoring it (proxy 38.84 -> 2.36, refusals 8 -> 191),
and it is still in the tree narrowed by `ROW_RUNG_MAX_ROWS = 10` (`:94`) and `rungRepairs()`.

## What was NOT done this run, and why

No code change was made. `regress.py --check` PASSes on the unmodified tree; a lever that is wrong costs a full
corpus reconversion (pod-prep.sh) to find out, and this run's slot was spent establishing whether the 112 stale
refusals were real. They are. Also unlanded: nothing. In hand: nothing.

## A pre-existing gate failure the next run must know about

`bash tools/p2w-bench/txt-gate/regress-txt-gate.sh` **FAILS on the unmodified tree** (exit 1, run twice, both times),
on three documents, over four check rows. Every row still reads pass or abstain in both the baseline and the run -
what shrank is the number of items the check could judge, and the gate treats a shrinking population as a failure
so a patch cannot quietly stop judging what it used to fail:

```
601_fillable_admission_form          t08  18 -> 17   (source 18/txt 18 -> 17/17, pass -> pass)
Account_Opening_Form_Fillable_filled t02 532 -> 527  (source 532/txt 0 -> 527/0, abstain -> abstain)
Account_Opening_Form_Fillable_filled t08 264 -> 261  (source 264/txt 264 -> 261/261, pass -> pass)
checkbox-acroform-08                 t08  10 -> 8    (source 10/txt 10 -> 8/8, pass -> pass)
```

All three are fillable-form documents and every failing metric is `t02` (pairs) or `t08` (lines in order). No engine
source and no txt source was changed by this run - `git status` before the commit carried only measurement records
and run state - and `regress.py --check` (a different checker, run post-commit) prints `txt : no document worse than
baseline`. So the two txt checkers disagree about the same corpus: regress.py says the txt leg is unchanged,
regress-txt-gate.sh says three documents judge fewer items than its baseline. Until that is resolved, the txt gate
will refuse a legitimate docx patch for a reason that predates it, and the next run should compare
`tools/p2w-bench/txt/STATE-TXT.json` and the gate baseline for these three documents BEFORE it starts measuring.

---

# THE ARM THAT PROVES IT: shift ONE number and four of four documents become one page in Google

The theory above (the body above the footer lays taller than the model charges, so a faithful gap overflows) was
tested on copies, not argued. No engine source was touched. For each document the last body paragraph - the footer
- had its `w:before` reduced by exactly the growth measured from that document's own Google render, and the copy
was uploaded to Google, converted, exported and counted. The unmodified documents are the control and all fifteen
of them are 2 pages.

```
document                            rows   growth   before written -> after   Google pages
01_stamp_rotated_15deg_upright         9   80.5 pt   258.7 -> 178.2 pt          2 -> 1
02_stamp_rotated_15deg_upleft         16  132.5 pt   231.7 ->  98.7 pt          2 -> 1  (second arm; 68.8 pt was not enough)
03_stamp_vertical_90deg               19   68.8 pt   364.7 -> 295.9 pt          2 -> 1
04_stamp_180deg_upside_down            9   81.0 pt   326.7 -> 245.7 pt          2 -> 1
```

Growth is measured, not estimated: the same text block's `y1` in the source PDF against its `y1` in Google's own
export (`For SUNRISE FASTENERS PVT LTD` 501.7 -> 582.2 on 01; `For SRI VINAYAKA INSTITUTE OF TECHNOL...`
419.8 -> 500.8 on 04). The last body line's growth and the footer's overflow agree to a point on 01 (80.5 pt grown,
47.9 pt of deficit against a 34 pt slack - the second arm on 02 proves the first was only short by the amount the
first arm did not know).

**What this settles:**
- the refusal has ONE cause on these documents - accumulated table height that the writer does not charge - and it
  is not the stamp image, not the rotated text box, and not the line pitch (all three were blamed in earlier notes);
- the writer's placement of the footer is faithful to 0.4 pt, so nothing in `fitPage` is wrong;
- the fix must change where the footer is PLACED, not how tall the table is declared, and it need not charge a
  guessed row height at all.

**What it does not settle:** that a charge of "the growth" can be computed at write time. It cannot: Google's extra
per row varies (80.5 pt over 9 rows on 01, 132.5 pt over 16 rows on 02, 68.8 pt over 19 rows on 03) and includes
cell wrapping that depends on the substituted face. Any formula fitted to these four is fitted to four documents.

## ATTEMPT SPEC for the next run (this is the one to try first)

Place the page's footer by its position on the sheet instead of by a gap in the flow. The engine already places
absolutely-positioned text with `anchorShape()` - the machinery exists. The last paragraph of a page, when it sits
in the bottom band of the source page (source y > ~0.9 x page height, which is where all fifteen of these sit:
798.8, 807.6, 807.6, 807.6 of 842 pt), should be emitted as a page-anchored frame (`framePr` with `vAnchor="page"`,
`vPos` from the sheet's bottom) at its source y, not as a body paragraph with a large `w:before`.

Why this is the right lever, in numbers: the footer is already placed at an absolute position on the sheet
(798.8 pt from the top) - the `w:before` is only a way of expressing an absolute position through a relative
mechanism, and it is the only paragraph on the page for which that conversion has to carry 80-132 pt of accumulated
error from unrelated content above. A frame carries none. On the LO leg the footer lands where the source drew it,
which is where it lands today on the documents that fit - so pages that fit today should not move.

Both legs must be measured. `regress.py --check` first (LO, full corpus, after a full reconvert), then Google on
these 15 plus the 7 already scored on this engine, plus 041122-Account_Opening_Form - whose extra pages carry 665
images and are a different construct - to see whether the frame also fixes that one.

---

# THE FRAME ARM: LibreOffice honours framePr, GOOGLE DOCS DOES NOT. Refuted as the construct.

The attempt spec above proposed a page-anchored frame. It was probed before porting it into the engine, on the same
document (`01`), by moving the footer paragraph into `w:framePr w:vAnchor="page" w:y="15976"` (798.8 pt from the
sheet top) with the flow spacing zeroed. Two legs, two answers:

```
                          pages   footer y (source: 798.8 - 807.6)
source PDF                  1      798.8 - 807.6
LibreOffice (soffice)       1      797.5 - 808.5      <- framePr honoured, position right to 1.3 pt
Google Docs (Drive)         1      619.9 - 632.6      <- framePr IGNORED, footer dropped at the flow position
```

**Google converts the frame to inline text.** Its y is not an absolute position there; it is simply the next line
after `Authorised Signatory` (620.2). So the frame does remove the refusal - the document is 1 page in Google - but
it puts the footer 180 pt above where the source drew it, on every page of every document, including the 10
documents that render their footer correctly in Google today. Trading a refusal for a 180 pt displacement on the
whole corpus is a document getting worse, and regress would refuse it.

**Refuted, with numbers, at a cost of one local soffice render and one Drive round trip.** Do not port frames.

## What survives, and the next construct to probe

The gap arm stands: the footer's `w:before` minus the growth its own table adds gives 1 page on 4 of 4 documents.
The remaining question is which XML construct can hold an absolute position in BOTH renderers, because the flow
cannot. Frames are out. The next candidate is the construct the corpus already writes for every stamp - an anchored
text box - probed the same way: emit the footer as a text box at its source y, anchored to the last body paragraph,
and check that BOTH legs draw it at 798.8-807.6 pt. Two facts to establish in that probe, both cheap and both
measured the same way as above:

1. Google's y for an anchored text box (the stamps already exercise this path in all 244 documents, and on 01 the
   stamp block `SUNRISE FASTENERS / AUTHORISED SIGNATORY` at source 444.3-518.7 does not appear in Google's blocks
   at all, so this path is not known-good either - check the rendered text list, not just the page count);
2. what Google does when the box's computed y would fall below the sheet (879 pt for a footer anchored to a
   paragraph that itself sits 80 pt lower than the source): clamp, ignore, or push a new page.

Until one of those is settled, the honest state of the fix is: cause proven, gap size measured, no construct yet
that carries the position on both legs.
