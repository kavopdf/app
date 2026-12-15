# 15 DEC (relay, 23:17 slot) — THE PAGE-FIRST SCOPE DOES NOT EXIST, AND THAT IS WHY THE PITCH-IN-LINE ARM CANNOT BE SCOPED BY IT

**Defect class:** the pipeline's own reasoning, not a document's. It is the reason the `[page-count]`
row has been re-attempted without landing: every run that reached the pitch-in-line arm found it
clearing Google refusals and losing LibreOffice pixels, and the scoping condition that would fix
that was assumed rather than read.

**Stage:** A. Google refused 9 of 244, LibreOffice refused 0 of 244 (`gverify.py --report`, engine
`7cef7b3b4a2da27c`). No other row may be taken.

---

## 1. What was measured, and on what

Same 50 documents as the two arms: the 9 Google page-count refusals plus every 5th of the rest
(`tools/p2w-bench/PITCHINLINE-15DEC-50DOC.csv` holds every row).

* HEAD converted with the tree engine, no properties.
* `-Dp2w.pitchinline=1` — the arm as it stands in `DocxWriter.java:304`.
* `-Dp2w.pitchinline=first` — the scoped arm this run wrote, `spacing()` at `DocxWriter.java:285`:
  write the construct on every line EXCEPT one where `pageFirst` is true, which keeps HEAD's form.
* Converted with `ConvertAll` (6 shards, 50 of 50 in 32 s each), rendered with
  `p2w.soffice_pdf()`, scored with `p2w._pix()` + `p2w.position()` at the repo's own `DPI=150`,
  `INK=68`. The metric is **share@5px** on the worst page: the percentage of the source page's ink
  pixels whose distance to the nearest render ink pixel is greater than 5 px. It is the number
  `regress.py --check` refuses a commit on.

## 2. The result: the scoped arm IS the unscoped arm

| | count (of 50) |
|---|---:|
| share@5px improved vs HEAD | **10** |
| share@5px unchanged | **20** |
| share@5px worse | **20** |
| LibreOffice page count changed | **2** — `041122-Account_Opening_Form` 9 -> 10, `Account_Opening_Form_Fillable_filled` 9 -> 10 |

**`pitchinline=first` is byte-identical to `pitchinline=1` on all 50 documents** — same pages, same
share@5px to the last digit. So the arm is not landable, and the scoping condition that was supposed
to make it landable does not fire.

## 3. Why: `pageFirst` is not "the first line of a page"

`spacing(..., boolean pageFirst)` is called with `ctx.newPage` at the two flow sites
(`DocxWriter.java:5914`, `:6873`) and with `false` at the two cell sites (`:10080`, `:10385`).
`ctx.newPage` means "a page break was just emitted", so it is **false for the first paragraph of the
document** — which is exactly the paragraph whose `w:before` is the page's top gap.

`script-devanagari-heavy-08`, HEAD vs `pitchinline=first`, `word/document.xml`:

    HEAD  <w:spacing ... w:before="705"  w:after="0" w:line="13"  w:lineRule="exact"/>
    SCOP  <w:spacing ... w:before="0"    w:after="0" w:line="718" w:lineRule="exact"/>
    HEAD  <w:pgMar w:top="1330" .../>          SCOP  <w:pgMar w:top="0" .../>

The first paragraph was rewritten (its `pageFirst` is false), `pgMar` collapsed from 1330 to 0, and
the page lost its whole top gap — 66.5 pt. That is `share@5px 1.69 -> 50.55` on that document, and
the same shape on `410_form_xobject_reused` 0.00 -> 62.44, `404_sudoku_grid` 0.27 -> 9.19,
`415_inline_images` 0.00 -> 6.70, `65_two_col_full_width_figure_caption` 1.75 -> 19.19 — all
one-page documents, so it is the page top and nothing else.

The coupling is a second function, not a second line:

`foldTopGapIntoMargin()` (`DocxWriter.java:3320`) folds the FIRST body paragraph's `w:before` into
`w:pgMar w:top` and then zeroes it. Its regex is `w:before="([1-9]\d*)"`, so when the construct has
already written `w:before="0"` **the fold silently does not happen**. One attribute decides three
things: the pitch, the page's first baseline (`before + LINE_BASE * line`), and page one's top
margin.

## 4. What the next run must scope on

Not `pageFirst`. The condition is **"this paragraph's `w:before` is being consumed as a page-top
position rather than as a pitch remainder"**, which in this writer is exactly the first body
paragraph `foldTopGapIntoMargin()` folds. A scoped construct therefore has to either

1. keep the fold working while the pitch moves — fold the ORIGINAL `before` into `w:pgMar w:top`
   and subtract it from the `w:line` the construct wrote (`1343 -> 13` on the document above), or
2. leave that one paragraph alone and write the construct on every other paragraph of the document.

Both are general (no document name in either), and neither is measured yet. The arithmetic is
stated here, not proven: `before + line` is preserved by (1) so a reader that honours `exact` lays
the identical page, and the margin takes over the gap the paragraph used to carry.

## 5. Not claimed

* No Google render was done this run, so **no Google number for either arm is new**. The repo's
  record still credits the unscoped arm with clearing `script-devanagari-heavy-08` 2 -> 1 and
  `price-list-right-aligned-amounts` 2 -> 1 in Google; nothing here confirms or contradicts it.
* The 50-document sample is not the full corpus. A full-corpus convert + score (~43 min for the
  score alone, `score-slice.py`) was not run, so neither arm is measured on 244.
* `p2w.pitchinline=first` was **reverted from the tree** in the same run: it is a flag whose only
  claim was that it scopes the arm, and the measurement refutes that claim. Nothing was committed
  that asserts it.
