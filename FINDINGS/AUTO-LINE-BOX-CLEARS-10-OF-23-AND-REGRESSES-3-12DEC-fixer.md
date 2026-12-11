# The auto line box clears 10 of 23 Google page-count refusals and adds 2–6 pages to 3 documents. Not landable as a corpus-wide flag.

**12 Dec 2026, fixer run. Measured on all 23 Google page-count refusals, through Drive, before and after.**

This is the run the 11 Dec relay asked for ("the next run's first job"). Its first blocker is gone
(`engine_props()` now mixes `P2W_PROPS` into `engine_fingerprint()`, so a flagged build can no longer
stamp itself as the default engine). Its second blocker — the google-safe mark — turns out not to be
the thing standing in the way. The construct is.

## What was measured

Engine in the tree: `fd52b32025558764`. Corpus: 244 PDFs, 244 `.docx` in `/scratch/work/p2w/out`,
WARM, 244 of 244 Google and 244 of 244 LibreOffice rows stamped on that engine.

Live numbers at claim (`gverify.py --report`):

    Google      13 pass every check of 244, 208 fail at least one, 23 refused (page count)
    LibreOffice 66 of 221 pairs pass every check offered

Three builds of the 23 refused documents, each converted with `ConvertAll` from
`tools/engine-verify`, each uploaded, converted to a Doc and exported through the experiment folder
`p2w-exp-12dec`:

| build | flag |
|---|---|
| base | default (`lineRule=exact`) — the store's own numbers |
| auto | `-Dp2w.lineRule=auto -Dp2w.autoEm=1.18` (flow **and** cells) |
| autoflow | `-Dp2w.lineRule=autoflow -Dp2w.autoEm=1.18` (flow only) |
| auto128 | `-Dp2w.lineRule=auto -Dp2w.autoEm=1.28` (flow and cells, face-ratio arm) |

`-Dp2w.autoEm=1.18` is the relay's own constant: `before' = before + 0.069*size - 1.18*size`.

## The table

Source pages from the store's `want`. "refused" = Google page count ≠ source page count.

| document | src | base | auto | autoflow | verdict under `auto` |
|---|--:|--:|--:|--:|---|
| `320_balance_sheet_statutory` | 1 | 2 | **1** | – | **CLEARED** |
| `363_warranty_card` | 1 | 2 | **1** | – | **CLEARED** |
| `390_wide_data_appendix` | 1 | 2 | **1** | – | **CLEARED** |
| `59_landscape_mixed_portrait` | 2 | 3 | **2** | – | **CLEARED** |
| `77_arabic_rtl_document` | 1 | 2 | **1** | – | **CLEARED** |
| `bus-timetable-station-left-times-right` | 1 | 2 | **1** | – | **CLEARED** |
| `payslip-label-left-amount-right` | 1 | 2 | **1** | – | **CLEARED** |
| `price-list-2col-dense-right-aligned` | 1 | 2 | **1** | – | **CLEARED** |
| `price-list-right-aligned-amounts` | 1 | 2 | **1** | – | **CLEARED** |
| `script-devanagari-heavy-08` | 1 | 2 | **1** | – | **CLEARED** |
| `406_passport_mrz_page` | 1 | 2 | – | **1** | **CLEARED** (autoflow only) |
| `360_restaurant_menu` | 1 | 2 | 2 | 2 | refused, unchanged |
| `300_prescription_rx` | 1 | 2 | 2 | 2 | refused, unchanged |
| `330_cad_drawing_sheet` | 1 | 2 | 2 | 2 | refused, unchanged |
| `341_shipping_manifest` | 1 | 2 | 2 | 2 | refused, unchanged |
| `401_trifold_brochure` | 1 | 2 | 2 | 2 | refused, unchanged |
| `eq-matrix-05` | 1 | 2 | 2 | 2 | refused, unchanged |
| `itr-computation-with-slab-table` | 1 | 2 | 2 | 2 | refused, unchanged |
| `newsletter-3col-header-footer` | 1 | 2 | 2 | 2 | refused, unchanged |
| `newspaper-2col-fullwidth-headline` | 1 | 2 | 2 | 2 | refused, unchanged |
| `041122-Account_Opening_Form` | 9 | 12 | **14** | **15** | **WORSE** |
| `Account_Opening_Form_Fillable_filled` | 9 | 12 | **14** | **15** | **WORSE** |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 13 | **19** | **19** | **WORSE** |

    11 cleared (10 under auto, 1 more under autoflow), 9 unchanged, 3 worse.
    Refusals would go 23 -> 12 if landed. Three documents get 2 to 6 pages longer. It is not landed.

## The face-ratio explanation is refuted

The obvious account of the three regressions is that `1.18` is the wrong substitute ratio:
Google charges `(line/240) * r * size` with `r` per face (0.958 Arial, 1.170 Times, 1.223 Helvetica,
1.277 Liberation Serif — `calibrate.py`, quoted in `DocxWriter.spacing()`), and `before' = before +
0.069*size - AUTO_LINE_EM*size` only preserves the pitch when `AUTO_LINE_EM` **is** `r`.

Measured, `-Dp2w.autoEm=1.28` against `1.18`, same three documents, same route:

    autoEm 1.18 : 041122 14, Fillable 14, Prakashan 19
    autoEm 1.28 : 041122 14, Fillable 14, Prakashan 19   <- identical

So the excess is not the constant. The three documents are not taller because the line box is
miscalibrated; they are taller because **the construct moves where Google breaks the page**.

## What the three regressions actually are

`gmeasure.py --analyze` on the exported render of `041122-Account_Opening_Form` (autoflow, 15 pages):

    Google page 1  words 681   y 66.4 .. 529.4   (463.0 pt of content)   <- breaks early
    Google page 3  words 15    y  4.9 ..  17.2   ( 12.3 pt)
    Google page 5  EMPTY
    Google page 6  EMPTY
    Google page 7  words 577   y  8.6 .. 813.2

The source draws 796–821 pt of content on every one of its 9 sheets. Google fills page 1 to 463 pt,
emits two empty sheets, and resumes. That is not a height overrun; it is a **hard page break landing
in the wrong place**, on a document that carries 2,653 anchored drawings and 1,452 `w:before` gaps.
The same shape appears on `Account_Opening_Form_Fillable_filled` and `Prakashan_Print_Fidelity_Handbook`
— all three are the multi-sheet documents of the set, and all three were already refused before.

**A construct whose only measured benefit is on single-sheet height overruns must not be applied to
multi-sheet documents, where it changes the break structure and cannot help.** That is the rule this
measurement supports, and it is general: it is about sheet count, not about any one document.

## `360_restaurant_menu` is not a line-box defect at all, and that is new

`gmeasure.py --analyze 360_restaurant_menu` on the `auto` render (still 2 pages):

    source  page 1  words 133  y  41.8 .. 787.5  (745.7 pt)   x 40.0 .. 563.3
    Google  page 1  words 112  y  33.2 .. 840.5  (807.3 pt)   x 39.8 .. 561.5
    Google  page 2  words  21  y  31.8 ..  62.6

    SRC  155.5  Chicken Malai Kebab ..........................
    GOOG 167.2  Chicken Malai ................................
    GOOG 177.4  Kebab

Google **wraps** the leader-dot lines: `Chicken Malai Kebab` becomes two lines. 17 source lines
become 18 Google lines on page 1, and the extra line is what pushes 21 words onto page 2. The
substituted face is wider than the one the dotted leader was solved for, so the line no longer fits
the text column. That is a **width** defect (the class `google_safe.py` already lists as
`w:w` / `w:spacing` — constructs Google ignores), not a line box, and no `lineRule` change can fix
it. `price-list-*` and `payslip-*` carry the same leader-dot construct and *did* clear under `auto`,
so the wrap is not sufficient on its own — but on `360` it is the whole of the extra sheet.

## Why it is not landed

1. **Three documents get worse.** `regress.py --check` and OWNERSHIP §5 both refuse that, and the
   three are 2, 2 and 6 pages longer.
2. **The google-safe ratchet refuses it.** `041122` gains `w:before-any` 1273 → 1452 and
   `w:before-after-pagebreak` 3 → 8 on the `auto` build. Those are real page-top gaps, not a false
   positive, so re-marking would be the bypass OWNERSHIP forbids. It is moot while (1) holds.
3. **The Google evidence for the corpus-wide claim does not exist.** The 11 cleared documents are 11
   of 23; the other 221 were not re-measured, so nothing here says what `auto` does to the 13 that
   currently pass every check or to the 208 that fail on another check. Landing a corpus-wide flag on
   23 documents' evidence is the "0 of 244 measured on the engine in the tree" mistake in the other
   direction.

## What the next run should do, in order

1. **Scope the construct to single-sheet documents.** One sheet has no hard break to displace, and
   that is exactly the population where `auto` measured a win: 10 cleared, 0 worse. Implement it as
   a property of the source (`source pages == 1`), not of a document name. Then the 9 unchanged
   single-sheet refusals (`300`, `330`, `341`, `401`, `eq-matrix`, `itr`, `newsletter`, `newspaper`,
   `360`) are the honest remaining set, and `406` clears on `autoflow` rather than `auto`.
2. **Do not spend a sixth attempt on `360_restaurant_menu`'s page-count row looking for a line-box
   answer** — the row is now at 5/5 and its extra sheet is a wrapped leader-dot line, measured above.
   The fix there belongs to the width class.
3. **`041122`, `Account_Opening_Form_Fillable_filled`, `Prakashan`** are a hard-break-placement class,
   not a page-count-by-height class. Measure where the `w:br w:type="page"` paragraphs land in the
   export before touching `lineRule` again; the empty pages 5–6 are the thing to explain.
4. Before any of that, re-read the 11 cleared rows: they are the evidence that `auto` works, and a
   scoped build must keep them cleared while it re-measures the other 221.

## Reproduction

    # base is the store; the three builds are one ConvertAll call each
    cd tools/engine-verify
    java -Dp2w.lineRule=auto     -Dp2w.autoEm=1.18 -cp "$CP" ConvertAll <shard> /scratch/work/probe/out
    java -Dp2w.lineRule=autoflow -Dp2w.autoEm=1.18 -cp "$CP" ConvertAll <shard> /scratch/work/probe2/out
    java -Dp2w.lineRule=auto     -Dp2w.autoEm=1.28 -cp "$CP" ConvertAll <shard> /scratch/work/probe3/out
    # then upload (platform tool) -> gmeasure.py --drive <docx> <s3key>
    python3 tools/p2w-bench/gmeasure.py --drive <docx> <s3key> ...
    python3 tools/p2w-bench/gmeasure.py --analyze 041122-Account_Opening_Form /scratch/work/exp/041122-Account_Opening_Form.pdf

`<shard>` is a directory holding copies (not symlinks — `ConvertAll` reads `.ocr.json` beside the
PDF) of the 23 refused PDFs from `/scratch/work/p2w/corpus`.

## Addendum, same run: the "one footer gap overflows the sheet" arm is refuted on `300`

`300_prescription_rx` renders 2 pages for 1. Its base `.docx` carries
`w:before="1371"` (68.6 pt) on the paragraph `Not valid for medico-legal purposes…`, and the source's
last ink is at 802.5 pt of 842 — so a gap that overflows at the sheet edge looked like the cause, the
way the 08 Dec finding found it on `10_stamp_as_image`.

Measured: that one attribute zeroed, everything else identical, uploaded and exported.

    before 1371 : Google page 1 ends 832.5, page 2 has 23 words
    before    0 : Google page 1 ends 835.0, page 2 has 23 words   <- unchanged, still 2 pages

So the overflow is **not** one gap at the foot. Page 1 is already full at 835 pt, and Google's total
is 819 + 17 = 836 pt against the source's 784 — **52 pt over, about four lines**, accumulated down the
page. `300` is a height-accumulation document, and `auto` did not clear it either (2 pages, unchanged),
which means its excess is not in the flow line box the `auto` construct moves — the candidates left are
table row heights (`w:trHeight`, which no `lineRule` touches) and the cell paragraphs, and `autoflow`
(flow only, cells exact) did not clear it either.

**Do not spend another upload on the single-gap theory for this class.** The remaining single-sheet
refusals split three ways by their own renders, and that split is the next run's map:

    height accumulation, ~2.4 pt/line, 52 pt over  300
    early break, page 1 short and a small page 2   341 (page 1 465 pt of 842), 330 (562 pt)
    early break with an EMPTY page 2               401 (page 1 301 pt, page 2 EMPTY)
