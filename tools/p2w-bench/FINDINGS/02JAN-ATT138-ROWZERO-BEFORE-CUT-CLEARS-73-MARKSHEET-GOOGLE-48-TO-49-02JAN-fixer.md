# Attempt 138 (2 Jan, fixer) — the row-0 cell `w:before` cut: 73_marksheet CLEAN in Google AND LibreOffice

**Stage C, class `18_displacement`. Google 48 → 49 of 244, LibreOffice 81 → 81, refused 0/0,
snapshot CLEAR. Outcome: LANDED.**

## One line

`73_marksheet_subject_marks_grade` was the class's nearest document (41/42, `18_displacement`,
n_out 6 against a budget of 4, all six out-runs in the table HEADER row at +4.3 pt). Its six
header cells carried `w:before="200"` (10.00 pt) and Google charges a cell's line box at the face's
own 1.15 em whatever `w:lineRule="exact"` declares, so the row was laid 20.35 pt = 10.00 + 10.35
against a 20.25 pt `w:trHeight` floor. Cutting the row-0 cell `w:before` by 80 twips (4.000 pt)
moves the header baseline up exactly 4.000 pt and the document scores **42/42 in Google and 42/42
in LibreOffice**.

## The change (DocxWriter.java only)

    rowZeroBeforeOk = rowZeroBeforeScope(documentXml)     // doc scope, read off the bytes
    if (rowZeroBeforeOk && r == 0 && !cell.isEmpty() && cellBeforeTw >= 200)
        cellBeforeTw = max(0, cellBeforeTw - 80);

`rowZeroBeforeScope` — a docx-visible predicate over the FIRST table's FIRST row, every cell of it:

    w:before >= 200 tw   AND   w:before + round(1.15 * w:sz/2 * 20) > w:trHeight
                         AND   (w:before + box) - w:trHeight <= 18 tw   (0.9 pt)

It admits **3 of 244** documents: `36_embedded_subset_font`, `42_table_coloured_header_alternating_rows`,
`73_marksheet_subject_marks_grade`. The 18-tw excess bound is not decoration — it is a measured
exclusion, below.

## Measurement, both renderers, all 3 moved documents

Release `p2w-att138-rowzero-02jan`, suffix `att138rz`, `gcheck.py --jobs 3`:

| document | Google before | Google after | LibreOffice after |
|---|---|---|---|
| 73_marksheet_subject_marks_grade | 41/42, 18_displacement, n_out 6 | **42/42 CLEAN** | **42/42** |
| 36_embedded_subset_font | 40/42 (18_displacement, 59_shape_anchor) | 40/42, same two | 42/42 |
| 42_table_coloured_header_alternating_rows | 40/42 (18_displacement, 59_shape_anchor) | 40/42, same two | 42/42 |

| | before | after |
|---|---:|---:|
| Google clean, every check | 48 | **49** of 244 |
| LibreOffice clean, every check | 81 | 81 of 244 |
| Google / LibreOffice page-count refused | 0 / 0 | 0 / 0 |
| documents moved | — | 3 of 244 |
| checks lost | — | 0 |

LibreOffice table (RANKING.csv, 243/243 measured on the engine in the tree): `73_marksheet`
share5 0.42 → **0.01** (rank 180 → 209), 36 share1 17.32 → 17.09, 42 share1 11.15 → 11.01 — all
three improved, no document worse.

Gates: `regress.py --check` PASS, `txt-gate/regress-txt-gate.sh` PASS (2 improved, 0 worse),
debt ratchet: no document joined or deepened the debt, google-safe clean.

## The wider scope, measured and refused — the 18-tw bound is that measurement

The first build of this arm had no excess bound: 6 documents moved (the three above plus
`79_inr_indian_digit_grouping_table` before 240 / excess 24 tw, `legal-lineno-table-04` 280 / 112,
`600_reviewed_invoice_with_annotations` 269 / 173). LibreOffice went the WRONG way on exactly
those three:

    79_inr_indian_digit_grouping_table   share5 2.12 -> 5.29   share1 27.40 -> 33.49
    legal-lineno-table-04                share5 1.58 -> 2.09   share1 18.14 -> 19.29
    600_reviewed_invoice_with_annotations share5 38.53 -> 39.11

The three that improved are the rows whose content sits within 18 tw (0.9 pt) of its `w:trHeight`
floor. A row whose content is genuinely taller than its declaration is content-governed and the cut
shortens a row the page drew tall. The bound is empirical and recorded as one — like
`SPACER_AUTO_MAX_ANCHORS = 2` and `SPACER_AUTO_MIN_GAP_TW = 200` beside it.

## Sub-agents deployed (2) and what each found

* `18_dcompen-02` — **the compensation ceiling is 2 of 44** (`303_discharge_summary`,
  `73_marksheet_subject_marks_grade`) if every measured Google vertical law were compensated
  exactly; L1 alone 0, L2 alone 1 (73), L3 alone 0, L4 alone 0; L4 (`w:trHeight` bucket) is the
  largest term (359.8 pt of 977.5) and clears nothing. It is why this run went after 73 and not
  after another construct. `FINDINGS/18_dcompen-02-COMPENSATION-CEILING-2OF44-02JAN-agent.md`
* `18_d413-01` — 413/414/415 are ALREADY clean at HEAD (the 21 Dec overshoot CSV is stale): their
  hairline exact line box was the mechanism and the engine already writes the Arial auto box.
  It also measured the blast radius of that construct: the predicate touches 68 of 244 and 21-28
  of them get worse in LibreOffice, so the Arial scope must not be widened.
  `FINDINGS/18_d413-01-THE-TWO-LINE-DISPLACEMENT-OF-413-414-415-02JAN-agent.md`

## What is left

Google 49 of 244, LibreOffice 81 of 244. The class still holds 43 solo documents; the next
nearest is `417_rotate180_and_mirrored` (n_out 8, budget 2). The compensation ceiling says at most
one more document (`303_discharge_summary`) is reachable by any exact compensation of the measured
Google laws.
