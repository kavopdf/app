# The two `18_displacement` patches reach the bytes and are both refused — one by a real regression, one by 6 sub-2% ones

**02 Dec 2026 · relay slot 04:24–06:15 IST · HEAD `521f52a1` · nothing committed to `app/`**

This run finished the measurement the 02:18 slot left at 199 of 213. It did it twice, on two engines, and
the gate refused both. The numbers below are the reason, and they are the whole value of the slot.

## 1. Both patches together — the proof reproduces, and one document is wrecked

    git apply  patches/18-displacement-PGMAR-TOP-GUARDED-AGAINST-DOUBLING-26NOV.patch   (clean)
    git apply  patches/18-displacement-SINGLE-LINE-CELL-BOX-HALF-ROW-02DEC.patch        (clean)
    build-engine.sh                       34 s  -> engine 3ee9ea38920b2eca
    corpus-convert.py --ensure -j 8       65 s  -> 214/214
    pgMar w:top grep                      208 of 214 nonzero; 412=1227, 416=1790, 74=1190, 401=0 (guard fires)
    score-slice.py x 6                   213/213 scored
    rank.py        REFUSED: REGRESSION: 1 document(s) worse than baseline

| document | before | after | what happened |
|:--|--:|--:|:--|
| `newsletter-3col-header-footer` | 0.33 | **86.43** | the full-bleed navy header band (`THE BRIDGE`) is **gone**; the LibreOffice render of the generated `.docx` is **2 pages** where the source is 1 |

The band is not a raster image — the document carries **0** files in `word/media`; it is a vector
`DocxWriter.Shape` filling the page top. The `w:pgMar w:top` claim moves the text area down 60 pt
(1200 tw) and the shape goes with it, off the top of the sheet. **The patch's own guard only checks that
the body opens with `w:p`; it has no coverage for a page-first SHAPE.** That is the defect to fix, and it is
one condition in `sectionTopTw()`: refuse the margin when the page's top gap region is covered by a shape.

Everything else the patch promised it delivered: `412_page_labels_roman` 0.0 (clean), `416_many_tiny_pages`
0.0, `74_balance_sheet_indented_subitems` 0.23, and 6 visual improvements against the ratchet baseline
(`bus-timetable-station-left-times-right` 11.4→0.37, `price-list-right-aligned-amounts` 12.37→3.64,
`73_marksheet_subject_marks_grade` 7.95→0.41, `35_four_typefaces_one_page` 9.1→2.22,
`06_rect_paid_stamp_red_transparent` 6.9→0.03, `price-list-2col-dense-right-aligned` 27.89→13.79).

## 2. The cell-box patch alone — the ratchet passes, the commit gate does not

    git apply -R ...PGMAR...    (kept only SINGLE-LINE-CELL-BOX-HALF-ROW)
    build-engine.sh                       32 s  -> engine ffff788a45e8e14f
    corpus-convert.py --ensure -j 8       63 s  -> 214/214
    w:line proof on 74_balance_sheet      30 x (before=170, line=170) where 10 single-line cells had (328,12)
    score-slice.py x 5                   213/213 scored
    rank.py        OK: no regressions against baseline   (noise floor 6.8)
    regress.py --stamp --only docx ; regress.py --check
                   REFUSED: docx: 6 REGRESSION(S) vs the last commit

| document | last commit | this engine | delta (share@5) |
|:--|--:|--:|--:|
| `71_invoice_space_aligned_no_rules` | 26.99 | 28.70 | +1.71 |
| `salary-slip-corporate` | 2.45 | 3.46 | +1.01 |
| `purchase-order` | 14.34 | 14.97 | +0.63 |
| `600_reviewed_invoice_with_annotations` | 51.25 | 51.71 | +0.46 |
| `itr-computation-with-slab-table` | 38.49 | 38.61 | +0.12 |
| `68_journal_wide_table_spanning` | 5.29 | 5.32 | +0.03 |

All six are table documents, all six move the same way (+), all six are inside the 6.8 noise floor of the
ratchet — and the commit gate has no tolerance, so it refuses. **This is a real, small cost of the half-row
box on documents whose single-line cells were previously hairline-boxed; the patch buys `74_balance_sheet`
42/42 in Google and pays 0.03–1.71 share@5 in LibreOffice on six others.**

## 3. What the next run should do with this (in cost order)

1. **Narrow the half-row condition** so it fires only where the row is taller than the cell's text by more
   than the 3.05 pt Google tolerance — the 74 case is 17.00 pt rows with 8.5 pt text. The six payers are
   listed above; measure the guard on those six only (`corpus-changed.py` + `P2W_CHANGED_ONLY`), ~2 min.
2. **Guard `pgMar` on page-first shapes** (one condition in `sectionTopTw`) and re-land it — it is worth
   3 documents and 6 visual improvements and costs nothing when the guard fires (401 already proves the
   identity path is byte-exact).
3. Do NOT re-run the two together as-is: `newsletter-3col-header-footer` 0.33 → 86.43 is the worst single
   regression any slot has measured this week.

## 4. Instrument note (cost this run ~20 min of wall clock)

`score-slice.py` converts from scratch when the cache is cold and re-writes `.docx` files for documents it
has already scored. `rank.py` then refuses with *"N document(s) carry a score that predates the .docx it
describes"* (6 documents, 404–1951 s). The rows were moved aside to `/scratch/work/stale-scores/` and
re-measured — never deleted — and the second pass ranked cleanly. A run that re-scores those six in place
saves the second full pass.
