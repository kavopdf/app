# The one-sheet auto box is not free on the full corpus: 15 documents worse, up to 92 points

**12 Dec 2026 · relay slot (claim 13:20 IST) · STAGE A · attempt on `page-count:newspaper-2col-fullwidth-headline` · engine reverted**

## Why this run took this row and this arm

Stage A, Google refused = 20, LO refused > 0, so only a `[page-count]` row may be taken. The pending
list's first page-count row with zero attempts is `newspaper-2col-fullwidth-headline` (238), and it is
in the refused set at 2 Google pages for a 1-page source.

The 12 Dec 12:05 finding (`FLOW-ONLY-AUTO-COSTS-LO-NOTHING-AND-THE-CELL-BOX-IS-THE-300-REGRESSION`)
named the next arm in its own words: scope the auto line box to single-sheet sources, flow lines only,
and give the tight-pitch paragraphs a guard so `300_prescription_rx` keeps its LibreOffice page. The
07:28 relay measured that family on the 20 refusals only (Google 6 cleared, 1 worse - newsletter
2 -> 3; LO 19 same, 1 better, 0 worse) and reverted. Neither run measured the arm on the corpus.

This run built it, added a page-level guard for the one document the 07:28 arm lost, and measured the
**full corpus**. That measurement is the finding, and it refutes the arm.

## What was built (engine, now reverted)

1. `ONE_SHEET_AUTO = result.pages.size() == 1` - the construct applies to a one-sheet source, flow
   lines **and** cells, as in the existing patch.
2. A foot-band exclusion: a one-sheet document whose last text line sits in the foot band
   (`inFootBand`'s own 0.90-of-the-sheet test, read off the source's line positions) is left alone.
   Without it six documents lost their section footer and each gained a `w:before`:
   325 80->81, 326 70->71, 333 140->141, 381 63->64, 403 28->29, bank-statement 57->58 - the exact
   defect `footPart` exists to remove, caught by the google-safe ratchet.
3. A page-level tight guard: the floored auto box (`before=0, line=pitch, lineRule=auto`) is flipped
   to `exact` on a page whose flow already fits the paper (`ctx.flowTw <= pageBudgetTw`), which is
   what keeps `300_prescription_rx` at one LibreOffice page while `newsletter-3col` (flow 16846 of
   16836, already over) keeps the construct and therefore its Google page.

## Measured on the full corpus - the number that decides it

`benchmarks/gate.py` over all 243 scored documents on the arm engine, compared to the committed
baseline (`gate.py --ratchet-only`):

    15 document(s) worse than baseline

    script-devanagari-heavy-08                  1.69 ->  93.21
    script-bengali-02                           2.84 ->  78.39
    script-mixed-indian-07                      6.39 ->  74.42
    script-kannada-05                           8.47 ->  75.49
    script-telugu-03                            3.67 ->  70.30
    script-malayalam-06                         5.29 ->  60.32
    76_devanagari_table                        12.47 ->  63.21
    46_chart_coloured_labels_body_text          7.30 ->  46.54
    eq-inline-01                                6.16 ->  30.02
    600_reviewed_invoice_with_annotations       8.22 ->  28.04
    script-gujarati-04                          0.01 ->  14.39
    30_mixed_font_sizes_one_baseline_txtpos     7.13 ->  20.75
    304_package_insert_small_print              2.47 ->  14.10
    411_nested_xobject_transforms               0.00 ->   8.58
    eq-matrix-05                               23.67 ->  32.00

Fourteen of the fifteen were clean documents (share@5px 0.01 to 12.47). That is not a trade, it is
damage, and it is on documents the class never asked about.

## The rendered evidence, and what actually breaks

`script-devanagari-heavy-08`, LibreOffice, page 1: the source and HEAD both draw a three-column table
whose header row carries `शब्द / संयुक्त भाग / अर्थ`. Under the arm the header row's text is **gone**
and the following line (`लिखिए।`) overflows onto the brown band - the row collapsed under the auto
box. Same page count (1), so no page-count check would ever have caught it; the pixel measure did.

Two controls isolate the cause:

* **Cell box removed** (`autoCellBoxes()` left at `LINE_MODE == 2`): identical damage. It is not the
  cell box the 12:05 finding blamed.
* **Exact-flip disabled** (`-Dp2w.unfloor=0`): identical damage. It is not this run's guard either.

So the damage is the **flow auto box itself** on these documents, and it is the same page-1 table
header in each. `76_devanagari_table` is in the list and is the document the 10 Dec finding measured
for the surplus-sheet arm - its table is the same construct.

## What the LibreOffice leg of the refusal set said (still true, and useful)

`soffice --convert-to pdf` + PyMuPDF page count, arm vs source, on all 20 Google refusals:

    newspaper-2col-fullwidth-headline           2 -> 1   BETTER  (the row this run took)
    300_prescription_rx                         1 -> 1   held by the page-level guard
    the other 18                                unchanged

So the page-level guard works and the LO leg of the refusal set is clean. The arm fails on the corpus,
not on the refusals - which is exactly the sample a run must not stop at.

## What this closes, and what it opens

* **Closes**: "apply the one-sheet auto box corpus-wide and measure only the refusals". Three runs
  (02:55, 07:28, this one) measured it on the refused documents; the first full-corpus measurement of
  it says 15 documents worse. Any future arm on this class must carry a full-corpus `gate.py` run
  before it is called a lead, not a sample of the 20.
* **Opens**: the failure is one construct - a table whose header row is a flow paragraph inside the
  auto box. A next arm should exclude a page that carries a table header row from the flow construct
  (a structural test on the source, like the foot-band exclusion above), or apply the construct to
  flow lines that are NOT inside a table band. `newspaper-2col-fullwidth-headline` and
  `76_devanagari_table` are the two documents that name the test.

## State left behind

Engine reverted to `30b5fab92ee3657c`, corpus reconverted against it, `regress.py --check` prints
**PASS** (both formats, no document worse, google-safe clean). Google refused stays **20**, LO
refused unchanged. Nothing was committed except this finding and the attempt record.
