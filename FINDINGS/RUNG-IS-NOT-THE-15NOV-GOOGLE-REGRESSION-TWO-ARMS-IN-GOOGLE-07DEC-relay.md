# THE ROW RUNG IS NOT THE 15-NOV GOOGLE REGRESSION. TWO ARMS, MEASURED IN GOOGLE.

**07 Dec 2026 · relay slot 13:12 IST · agent `Onyx-Node`**

## What was asked

`pending.py` row 1 is `[regression] very-long-single-column-table`: share5 6.87 -> 38.84, and in
Google 43/47 failing `04_chars_missing, 18_displacement, 27_text_off_page, 44_header_footer`.
Rows 2, 3, 4, 6, 8 are the same family (balance-sheet-and-profit-loss, table-across-page-break,
mutual-fund-statement, form16-part-b, bank-statement-5-pages). Every one of them is a table
document whose `share5` rose after 27 Nov.

Two commits on 27 Nov are named in `FINDINGS/ROW-RUNG-8FB4F503-PINNED-AS-REGRESSION-06DEC-agent.md`
and in `FINDINGS/07DEC-RUNG-THREE-FORMS-MEASURED-NONE-LANDABLE-fixer.md`:

    `8fb4f503`  ROW_RUNG_UNDER_TW = 10  (DocxWriter.java:54, applied in table())
    `33863086`  the cell-fill block

The 09:12 run measured three conditional forms of the rung in LibreOffice and landed none, and it
wrote down what it could not afford: **"Measure the guard in Google, not in LibreOffice."** This
run is that measurement, and it answers a bigger question than the guard: whether the rung is the
cause of the Google damage at all.

## The two arms, and how each was built

Both arms are the tree at HEAD `6f5f9fda`, one constant or one line apart, built with
`tools/p2w-bench/build-engine.sh`, converted with `ConvertOne` one document at a time, uploaded to
Google Drive, imported as a Google Doc, exported as PDF, and scored by `gverify.py --collect`
against the source PDF. Nothing else differs.

| arm | engine | the change |
|:--|:--|:--|
| HEAD | `fcd536d1c5423b13` | none |
| **A1** | `2b07472a2b9381a7` | `FINDINGS/0001-rung-only-when-it-moves-googles-laid-height.patch`: `rungMovesLaid = laidTw(h-10) < laidTw(h)` |
| **R0** | not recorded* | `ROW_RUNG_UNDER_TW = 10 -> 0`, the 27 Nov commit's own constant set to zero |

\* R0's fingerprint was not captured before the tree was reverted, so it is recorded by its diff
(a single constant, 10 -> 0) and by the arms' scores. Every other number in this file is stored.

`fcd536d1c5423b13` is HEAD's fingerprint, verified by `regress.engine_fingerprint('docx')` on a
stashed and unstashed tree, so the HEAD column below is the same engine every `benchmarks/gverify`
record in the tree was taken on. The comparison is engine-to-engine, not date-to-date.

## The measurement

Google, 47-check set (42 where the table checks are not offered):

| document | pre-rung 26 Nov | HEAD | A1 | R0 (rung = 0) |
|:--|--:|--:|--:|--:|
| very-long-single-column-table | **45/47** worst_dy 31.7 | 43/47 worst 650.5 | 43/47 med -3.0 | **44/47** worst 649.8 |
| table-inside-two-column-page | - | 46/47 | 46/47 | 46/47 |
| balance-sheet-and-profit-loss | **45/47** worst 12.9 | 45/47 | 45/47 | 45/47 |
| table-with-no-header-row | - | **47/47 CLEAN** | 46/47 | 46/47 |

LibreOffice `share@5px`, same documents, same arms (`benchmarks/p2w.py.measure_doc`):

| document | HEAD | A1 | 15 Nov baseline |
|:--|--:|--:|--:|
| very-long-single-column-table | 38.84 | 41.34 | 6.87 |
| table-inside-two-column-page | 30.72 | 36.86 | - |
| balance-sheet-and-profit-loss | 36.69 | 25.74 | 6.20 |
| table-with-no-header-row | 46.58 | 35.87 | 0.61 |

The HEAD and A1 columns reproduce `benchmarks/RANKING.csv` and the 09:12 run's table **to the
digit** (38.84 / 41.34 / 36.86 / 25.74 / 46.58 / 35.87), so the harness measures the same thing the
published table measures.

## What it says

**1. The rung is not the cause of the Google damage.** R0 removes it entirely - the exact constant
the 27 Nov commit introduced, set to zero - and `very-long-single-column-table` still carries
`worst_dy 649.8` and still fails `04_chars_missing, 18_displacement, 27_text_off_page`. It gains
one check, `44_header_footer` (43 -> 44), and that is the whole of the recovery. The pre-rung
verdict was 45/47 with `worst_dy 31.7`; neither arm is near it.

A 650 pt displacement is a page. Whatever moved that text on 26 Nov - 7 Dec, it is not ten twips
per row: 99 rows x 10 twips is 49.5 pt, and R0 with all 49.5 pt given back moves the worst run by
0.7 pt.

**2. The rung is worth exactly one check, and it is on a clean document.**
`table-with-no-header-row` is 47/47 at HEAD and 46/47 with the rung gone, in both arms. That is the
rung's entire Google value on this probe set, and it is charged as a regression the moment it is
removed - correctly, because a clean document must not become unclean.

**3. Both arms are refuted, and neither buys a CLEAN document.** The charter's question - *if this
works, which documents become CLEAN?* - has the answer "none" for A1 and for R0. A1 is Google-inert
on three of four (43/43, 46/46, 45/45 identical) while it moves `share5` by 2.5 to 10.7 points in
LibreOffice; that is the proxy reporting a change Google does not make. R0 trades
`44_header_footer` on one document for `18_displacement` on another and nets zero.

**4. So the LibreOffice rise and the Google loss are two different defects.** `share5` rose because
the rung shortens every pitch-bound row by 10 twips and the rises accumulate - that is real, it is
`8fb4f503`, and the 06 Dec two-arm build (38.84 -> 2.36 with the rung at zero) proves it. The
Google checks fell for some other reason, and the rung's removal does not touch it.

## What this changes for the next run

**Do not spend another arm on the rung for these rows.** The pending rows are genuine - they lost
Google checks - but the loss is not `8fb4f503`, and `pending.py`'s share5 ordering puts them first
because of a number that Google does not reproduce.

The measurement that decides the next step is the one this run could not afford: **bisect
`very-long-single-column-table` in Google on `worst_dy` between `025fe9deda5ac7b1` (26 Nov, 31.7 pt)
and `fcd536d1c5423b13` (7 Dec, 650.5 pt)**, one engine per arm, `gverify.py --collect` per arm. The
document is 3 pages, 12 paragraphs and 6 drawings; a 650 pt displacement is one object placed a
page away, and that is a construct a single arm can name.

## Reproducing this

    python3 tools/p2w-bench/build-engine.sh                       # HEAD
    java -cp out:libs/aar/classes.jar:... ConvertOne <pdf> <dir>  # per document
    cp <dir>/<name>.docx /scratch/output/<name>.docx              # upload only stages saved files
    # upload -> GOOGLEDRIVE_CREATE_FILE(parents=[folder], file_to_upload={...})
    #        -> GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(mimeType='application/pdf')
    python3 tools/p2w-bench/gverify.py --collect <name> <workspace_path of the export>

The store records were restored to HEAD's verdicts after each arm, so `benchmarks/gverify` still
describes the engine in the tree (`fcd536d1c5423b13`). Nothing in `app/` is modified by this
commit.
