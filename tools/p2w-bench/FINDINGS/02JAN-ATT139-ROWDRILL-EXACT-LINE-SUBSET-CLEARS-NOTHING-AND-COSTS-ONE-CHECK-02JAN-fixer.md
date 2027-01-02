# Attempt 139 (2 Jan) — the row-driving subset of the exact-line-box pass: measured on all 45 documents, clears nothing, costs one check

**Stage C, class `18_displacement`. Google 49 of 244 -> 49 of 244. LibreOffice unchanged.
Refused 0/0. Snapshot CLEAR. Outcome: REVERTED (refuted).**

## One line

Attempt 129 closed with a named open question: the exact-line-box pass restricted to the
paragraphs **whose box actually drives a row** — a cell paragraph whose cell content exceeds the
row's declared `w:trHeight`. It is the only place a hairline box can move a run. It was built,
published and measured in Google on every document it touches: **45 of 244 documents, 250
paragraphs. No document becomes clean, 18_displacement's verdict moves on none of them, 2 checks
are gained and 1 is lost.** Refuted.

## The construct

`tools/p2w-bench/linebox.py`, new mode `P2W_LINEBOX_ROWD=1` (`rowdrive_edits`, `transform_rowdrive`,
`apply_rowdrive`), dormant by default.

For each `<w:tr>` with a `<w:trHeight w:val>`: for each `<w:tc>`, sum `before + max(line, F)` over
its text paragraphs, where `F` is Google's floor for that paragraph's face and size (`FACE_EM`, the
measured per-face table; `floor_tw` 1.15 em where the face is unmeasured). If the tallest cell's
content exceeds the row's declared `w:trHeight`, the row is content-governed and every paragraph in
that cell with `line < F` is rewritten

    L' = F,   before' = before - (F - L)      (only when before >= F - L)

so `before + line` is conserved to the twip — the same cancellation the pass has always used, which
is why LibreOffice and Word lay the page they always laid. Tier 2 (the top-margin debt) is never
used here. A `<w:tr>` that contains a nested `<w:tbl>` is skipped: the cell content model this pass
reasons about is not the one the file carries there (3 documents, one of them a solo-18 document).

## The build and the measurement

    census: 45 of 244 documents, 250 paragraphs (the unrestricted pass is 112 of 244, 7345)
    arm:    /scratch/work/att139/*.docx  (all 45 rewritten, XML well-formed on all 45,
            sum(before+line) over every w:spacing equal to HEAD on all 45)
    release: p2w-att139-rowdrive-02jan  (45 assets)
    Google:  gcheck.py --tag p2w-att139-rowdrive-02jan --suffix att139rd
                        --build-from /scratch/work/att139   -> 45 of 45 scored, 0 refused

| | before | after |
|---|---:|---:|
| Google clean, every check | 49 | **49** of 244 |
| documents gaining a check | — | 2 |
| documents losing a check | — | 1 |
| documents unchanged | — | 42 of 45 |
| `18_displacement` verdicts moved | — | **0** |

Gained: `20_numbered_list_separate_column_txtpos` 36 -> 37 of 42 (`23_line_pitch`),
`script-gujarati-04` 37 -> 38 of 47 (`59_shape_anchor`).
Lost: `Account_Opening_Form_Fillable_filled` 24 -> 23 of 47 (`46_text_crossing_rule`).

Neither gain is on `18_displacement` — the target check's verdict does not move on a single one of
the 45 documents.

## What it did move

`med_dy` fell on 12 documents and `n_out` did not come inside its budget anywhere:

    price-list-right-aligned-amounts   med 15.8 -> 10.3   n_out 162 -> 181
    404_sudoku_grid                    med 71.9 -> 63.6   n_out 31  -> 31
    41_coloured_headings_white_bg      med 10.0 ->  8.7   n_out 29  -> 28
    80_gstin_pan_cin_ifsc_table        med 33.0 -> 27.8   n_out 58  -> 58
    600_reviewed_invoice_with_annotations  med 97.8 -> 96.4
    legal-lineno-table-04              med 128.2 -> 125.4
    25_signature_block_underscores_txtpos  med 9.8 -> 7.9   n_out 26 -> 25
    72_bank_statement_no_rules_right_amounts  med 13.3 -> 12.7
    74_balance_sheet_indented_subitems med 11.2 -> 10.4
    52_one_cm_margin_wide_body         med 8.0 -> 7.6
    table-with-merged-cells            med 15.5 -> 14.8
    marksheet-subject-left-marks-right med 17.0 -> 16.5   n_out 85 -> 89

The budgets are 2-16 out-runs against 26-162 out; a 1-5 pt median reduction does not approach them.

## The one thing that would have been landable, and why it is not landed

A floor of **>= 200 tw of surplus saved per document** drops the one loser
(`Account_Opening_Form_Fillable_filled`, 145 tw) and keeps both gainers (3472 tw and 558 tw): 17
documents, **2 checks gained, 0 lost**. Measured, and NOT landed: it advances no document to clean
and changes 17 documents' bytes for no clean count. The constant is fitted to three documents and
is recorded as such, beside `SPACER_AUTO_MIN_GAP_TW = 200` and attempt 138's 18-tw bound.

## What this closes

Attempt 129's open question is answered and closed. The row-driving subset of the exact-line-box
pass is **not** where the 44 solo-`18_displacement` documents' residual is: their cell boxes are
already under their row declarations on 34 of the 43 (only 9 solo-18 documents have any driving
row at all, and the largest saving is 173.6 pt on `20_numbered_list_separate_column_txtpos`, which
still fails `18_displacement` with `med_dy` 40.9 and `n_out` 28 of 37). The L4 `w:trHeight` bucket
+ border law (359.8 pt, 0 of 44 cleared alone — `18_dcompen-02`) remains the largest term and the
row height it charges is the declaration, not the cell box.

Store and corpus restored to HEAD: 244 verified, 49 clean in Google, refused 0/0, `regress.py`
untouched (the pass is dormant; no document's bytes change at HEAD).
