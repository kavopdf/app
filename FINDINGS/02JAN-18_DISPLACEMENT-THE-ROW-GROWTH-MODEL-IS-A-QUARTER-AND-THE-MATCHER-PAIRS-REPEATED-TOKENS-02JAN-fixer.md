# 18_displacement — three measurements, no engine change (attempt 146, 2 Jan)

Stage C is open: Google refused 0 of 244, LibreOffice refused 0 of 244, `snapshot.py` CLEAR.
Google clean 49 of 244, LibreOffice clean 81 of 244, .txt 243 of 244 (at goal).
43 of the 244 documents fail exactly one check and that check is `18_displacement`
(`benchmarks/gverify/*.json`, `failed == ['18_displacement']`). No other class can make any
document clean, so this class is the whole of the remaining .docx gap.

Nothing was built and no document's bytes changed this run. The three measurements below each
close a lever, and the third opens an instrument question that had never been asked.

---

## A. THE TABLE ROW-GROWTH MODEL IS NOT THE DOMINANT TERM (refuted as the cause)

Model: Google charges a cell paragraph the face's 1.15 em line box whatever `w:lineRule` says,
plus `w:before` 1:1, so `content_tw = w:before + round(1.15 * size_pt * 20)` and
`row_laid = max(w:trHeight, cell margins + max cell content)`. Growth accumulates down a table
because rows stack from row 0.

Run over the 43 documents against the built corpus (`/scratch/work/p2w/out/*.docx`):

    accumulated row growth > 0 on 12 of the 43 documents
      table-with-merged-cells                45.35 pt   med_dy 15.5
      price-list-right-aligned-amounts       31.20 pt   med_dy 15.8
      41_coloured_headings_white_bg          12.00 pt   med_dy 10.0
      25_signature_block_underscores_txtpos  12.00 pt   med_dy  9.8
      22_invoice_four_columns_txtpos          9.70 pt   med_dy 11.8
      374_org_chart                           9.00 pt   med_dy  4.5
      16_right_aligned_amounts_txtpos         7.65 pt   med_dy  8.2
      eway-bill                               6.90 pt   med_dy 27.1
      gst-invoice-3line-items                 6.90 pt   med_dy 23.7
      purchase-order                          5.50 pt   med_dy  9.6
      marksheet-subject-left-marks-right      4.70 pt   med_dy 17.0
      302_radiology_report                    3.00 pt   med_dy 12.6
    ratio accumulated growth / med_dy = 0.25 .. 0.30
    31 of the 43 have NO row growth at all: every row is declaration-governed (w:trHeight present
    and above the content).

So the "rows grow 0.6 pt each" observation that attempt 129 read on insurance-policy-schedule does
not generalise: on this corpus 31 of 43 rows do not grow and on the 12 that do, growth is a quarter
of the displacement. A row-fit construct would clear 0 documents.

## B. THE PARTIAL EXACT-LINE-BOX RAISE IS REFUTED BY CENSUS BEFORE IT IS BUILT

`linebox.py` raises a paragraph's exact box to Google's floor and pays the surplus out of
`w:before`; a paragraph whose `before` cannot pay is skipped entirely (`before >= surplus`).
The untried variant was to pay what `before` CAN pay (line' = line + before, before' = 0,
`before'+line'` still conserved so LibreOffice is untouched).

Census over the built corpus: it would move **13 of 244 documents, 119 paragraphs, and 0 of the
43 solo-18_displacement documents** (eq-matrix-05 54 paragraphs / 253.2 pt, 76_devanagari_table
23 / 195.7, 324_loan_amortisation_schedule 6 / 69.0, Prakashan 6 / 64.9, eq-display-02 8 / 42.2).
A construct that reaches none of the 43 cannot clear one of them. Not built.

## C. 21 OF THE 43 ARE OUT OF REACH OF THE LINE-BOX CONSTRUCT ENTIRELY

Census of the 43 on the built .docx: paragraphs carrying text with `w:lineRule="exact"` and a
box below Google's flat floor (1.15 em) that `w:before` can pay:

    22 of 43 carry at least one   (eway-bill 59, gst-invoice 71, insurance-policy-schedule 63,
                                   price-list-right-aligned 64, table-with-merged-cells 44,
                                   two-tables-stacked 60, purchase-order 76, balance-sheet-and-
                                   profit-loss 75, electricity-bill 36, salary-slip 27, ...)
    21 of 43 carry none           (341_shipping_manifest, 306, 320, 301, 342, marksheet-
                                   university, 303, 381, balance-sheet-two-columns, 302, 325,
                                   393, mobile-bill, 370, invoice-line-items, payslip-label,
                                   table-with-no-header-row, landscape-page-inside-portrait,
                                   bus-timetable, table-inside-two-column-page, 335, report-2col,
                                   365, 316, annual-review, 374, 417)

341_shipping_manifest is the clean example: 300 text paragraphs, every one `w:line="146"
w:lineRule="exact"` on a 6 pt DejaVuSans run, and Google's floor for that face at that size is
1.2153 * 6 * 20 = 145.8 tw — BELOW the declaration, so the floor never fires and the line-box pass
has nothing to raise.

## D. THE 18 MATCHER PAIRS REPEATED TOKENS WITH THE WRONG ROW — 341's worst_dy 328.26 IS AN ARTIFACT

A sub-agent reconstructed the Google render of 341_shipping_manifest from the 40 stored `out_runs`
and the verifier's own assignment code; I verified its inputs on the source PDF myself:

    source PDF   'INNSA' and 'LKCMB' 24 times each, baselines 67.09 .. 366.09, pitch exactly 13.00
                 '20'' 13 times, 'HC' 8, 'Machine parts' 10, 'GP' 9
    .docx        25 rows, w:trHeight w:val="260" w:hRule="atLeast" = 13.00 pt, all 25 identical
                 cell paragraph w:before="55" (2.75 pt) + w:line="146" exact (7.30 pt) = 10.05 pt
                 borders w:sz="3", cell margins 0, page 841.9 x 595.3 = the source page exactly

    the 40 stored out_runs fit ONE grid to 0.00 pt residual:
        Google row pitch 13.5 pt (source 13.0), row 1 at +17.76 pt, row 24 at +29.26 pt
    and the same token carries BOTH SIGNS:  "20'" -> +29.26 and -29.24;  "GP" -> +28.76 and -28.74

`verify_google.py:6260` assigns source runs to render runs greedily by
`abs(dy) + abs(dx)` among the SAME TEXT (`cand.sort()` over every pair). When the render block is
shifted by 17.76 pt — MORE than the 13 pt row pitch — the nearest same-token render row is a
NEIGHBOURING row, so the assignment locks a source row onto the wrong occurrence: the stored
worst_dy 328.26 is source row 1 paired with render row 24 (23 rows apart), 11.2x the true worst
table displacement. Of the 40 stored out_runs, 20 are mispaired.

THE VERDICT DOES NOT MOVE. With an order-preserving pairing on the same reconstructed render:
n_out 304 of 304 (stored 274), worst_dy 29.26, worst_over_tolerance 13.5, page still FAILS
18_displacement. So 341 is genuinely displaced — Google lays each of its 24 rows 0.5 pt taller
than the 13.0 pt the source and the .docx both declare (a `hRule="atLeast"` row the content does
not govern: content is 10.05 pt), and the table's top sits 17.76 pt low.

WHAT THIS COSTS THE PIPELINE. Every attempt on this class has steered by med_dy / worst_dy /
out_runs. On any document whose table text repeats (this corpus: port codes, amounts, "Total",
"0.00", dates), those numbers are not the displacement — worst_dy can be 11x it and can carry the
wrong sign. The instrument fix is an order-preserving pairing (a monotone assignment within one
page), which would make the numbers honest; it is NOT applied here because it changes the stored
verdicts for every document with repeated cell text and the store can only be re-measured through
244 Drive exports. Proposed for the next run, with the re-measurement it needs.

## E. THE 0.5 pt/ROW IS NOT `w:hRule` — MEASURED IN GOOGLE, ONE DOCUMENT

341's 25 rows are `w:trHeight w:val="260" w:hRule="atLeast"`. The row pitch Google lays is 13.5 pt
against that 13.0 pt declaration, and `atLeast` is the one docx property that would let a renderer
grow it. Probe: the same .docx with all 25 rows rewritten `w:hRule="exact"` (nothing else changed),
published as release `p2w-att146-hruleexact-02jan`, measured in Google through `gcheck.py
--suffix att146hr`:

    HEAD                          46/47  fail 18_displacement  med_dy 20.8  worst 328.3  n_out 274
    hRule="exact" on all 25 rows  46/47  fail 18_displacement  med_dy 20.8  worst 328.3  n_out 274

Byte-identical verdict and byte-identical displacement numbers. So the 0.5 pt per row is not the
row-height RULE: Google lays the row from its own content/border arithmetic either way. The store
record for 341 was restored to HEAD's bytes (`benchmarks/gverify/341_shipping_manifest.json` and
the LibreOffice twin), `gverify.py --report` back to 244 verified / 49 clean / 0 refused.

## WHAT IS LEFT

* Google lays a table row 0.5 pt taller than it declares (341: 13.5 vs 13.0) while LibreOffice lays
  it at 13.0 exactly — and it is NOT the row-height rule (section E). A w:trHeight cut that fixed
  Google would break LO, whose table is currently pitch-exact (+3.99 uniform).
* The 17.76 pt constant at the table top is the empty-exact-spacer family, whose scope
  (`SPACER_AUTO_MAX_ANCHORS = 2`, gap > 200 tw) already lands 7 documents and 1 clean
  (attempt 136); widening it to 23 anchors cost 59_shape_anchor on 2 (attempt 141).
* The instrument defect in D is the one open item that no attempt has ever addressed.

Numbers this run, read from the tools: `gverify.py --report` 244 verified, 49 clean,
0 refused (page count); `gverify.py --matrix` LibreOffice 81 of 244; `snapshot.py` CLEAR;
`pending.py` 104 deferred; `.txt` 243 of 244. Two sub-agents deployed (row-growth harness,
which I then ran myself on the corpus; and the 341 reconstruction).
