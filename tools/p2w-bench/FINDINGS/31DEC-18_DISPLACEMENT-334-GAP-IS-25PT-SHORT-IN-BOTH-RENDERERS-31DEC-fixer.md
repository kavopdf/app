# 18_displacement: 334_patent_document's one failing run is a 25 pt short gap, in BOTH renderers

31 Dec 2026 · fixer run (slot 20:00 IST) · read-only diagnosis, no engine change, no attempt recorded.

## 1. The document is one run from clean

`benchmarks/gverify/334_patent_document.json` (engine 7e2fef3ec862abd5): 41/42, the single failing
check is `18_displacement`. Page 1, 32 matched runs, `n_out` 2 against a budget of 2, so the clause
that fails is clause 3 (one run more than twice its tolerance out):

| run | dy | size | text |
|---|---:|---:|---|
| 1 | **-25.93** | 7.0 | `Dated this 18th day of March 2024.  Appl...` |
| 2 | +2.63 | 7.0 | `FIG. 1` |

Tolerance at 7 pt is 2.45 pt, so -25.93 is 10.58x out. Fix that one run and the document is 42/42.

## 2. What the docx writes

The paragraph is the last one in the body:

    <w:spacing w:before="4938" w:after="0" w:line="240" w:lineRule="auto"/>

`before + line` = 4938 + 240 = 5178 twips = **258.9 pt** of pitch. The source PDF draws the previous
line (`5. A system comprising a memory and a processor...`, 8.5 pt) at y 492.7 and the `Dated` line at
y 776.6: a top-to-top gap of **283.9 pt**. The docx is **25.0 pt short**.

## 3. Both renderers agree — this is the engine's gap model, not a renderer disagreement

| renderer | `Dated` line top (pt) | against the source's 776.6 |
|---|---:|---:|
| source PDF | 776.6 | — |
| LibreOffice (my `soffice` render of the built .docx) | 737.2 | **-39.4** |
| Google Docs (store, dy -25.93) | 750.7 | **-25.93** |

LibreOffice also fails `18_displacement` on this document (40/42, measured this run with
`gverify.py --lo 334_patent_document`), so the 25 pt is written into the .docx, not read by one
renderer.

## 4. How the other large-`w:before` documents compare

16 of the 47 one-check-from-clean documents carry a `w:before` above 1500 twips. For each, the
paragraph carrying the largest `w:before` was located, its text matched to a source PDF line, and the
docx pitch (`(before+line)/20`) compared with the source top-to-top gap:

| document | docx pitch pt | source gap pt | diff pt |
|---|---:|---:|---:|
| `334_patent_document` | 258.9 | 283.9 | **+25.0** |
| `342_packing_list` | 495.2 | 510.6 | +15.4 |
| `301_lab_report_panel` | 305.6 | 318.2 | +12.5 |
| `purchase-order` | 172.6 | 177.4 | +4.8 |
| `393_spectrum_peak_table` | 260.0 | 260.4 | +0.4 |
| `25_signature_block_underscores_txtpos` | 98.7 | 98.1 | -0.6 |
| `302_radiology_report` | 355.3 | 352.9 | -2.4 |
| `303_discharge_summary` | 341.4 | 338.3 | -3.1 |
| `payslip-label-left-amount-right` | 248.2 | 244.5 | -3.7 |
| `374_org_chart` | 460.4 | 456.4 | -3.9 |
| `marksheet-university-consolidated` | 91.3 | 87.1 | -4.2 |
| `balance-sheet-and-profit-loss` | 241.6 | 234.0 | -7.6 |

(4 of the 16 did not line up by text and are not in the table: `annual-review-2col-uneven-columns`,
`gst-invoice-3line-items`, `landscape-page-inside-portrait-document`, `320_balance_sheet_statutory`.)

The other 11 are within 8 pt of the source, so **334 is an outlier, not a class**: there is no
constant cap and no constant fraction to fix.

## 5. What is left to measure

The 25 pt sits between the engine's placement of the two paragraphs and the `w:before` it writes for
the second. Next step is the engine's own gap arithmetic for this one document
(`-Dp2w.debugFlow`, the fitted y of `5. A system...` against the source's 492.7 and of `Dated...`
against 776.6), which this run did not reach.

## 6. State after this run

No engine change, no conversion, no attempt recorded. Engine `7e2fef3ec862abd5`, corpus and store as
at HEAD (one LO record re-measured: `benchmarks/gverify-lo/334_patent_document.json`, same verdict).
Google clean **45** of 244, LibreOffice clean **79** of 244, refused 0/0 on both renderers.
