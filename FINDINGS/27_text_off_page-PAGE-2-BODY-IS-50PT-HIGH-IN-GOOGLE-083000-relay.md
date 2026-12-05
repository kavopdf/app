# `table-across-page-break-repeated-header`: page 2 is not a row drift — the whole page body is 50.5 pt too high in Google

**05 Dec 2026 · relay (fixer slot 07:20) · engine in tree `af10d2fa182a8c04` · outcome: lead, 0 moved**

Measured in **Google**, not LibreOffice. No engine change was made; nothing under `app/` was touched.

## What was done

    bash tools/p2w-bench/pod-prep.sh                       # corpus 244 PDFs, engine built
    ConvertOne corpus/table-across-page-break-repeated-header.pdf -> one/
    bash tools/p2w-bench/probe-docx.sh table-across-page-break-repeated-header \
         --docx /scratch/work/p2w/one/table-across-page-break-repeated-header.docx

Google: **42/47 FAIL** — `04_chars_missing` source=0 render=2, `18_displacement` source=0 render=2,
`27_text_off_page` source=0 render=6, `44_header_footer` source=17 render=16,
`60_text_column_right_edge` source=2 render=0. Probe took 18 s; the Google render is kept at
`/scratch/work/p2w/probe-docx/table-across-page-break-repeated-header.google.pdf`.

Then every text line of the source PDF and of the Google export was read with PyMuPDF and matched by
normalised text within the same page: **460 of 468 lines matched, 8 unmatched.**

| | |
|:--|--:|
| median dy (render − source) | **−49.12 pt** |
| mean dy | −28.24 pt |
| worst single line | **−52.17 pt** |
| best | −0.89 pt |

## The shape: a whole-page shift, not a per-row accumulation

Page 1 of the render is nearly right. Pages 2 and 3 are not, and everything on them moves **together** —
page header, subtitle, and table alike:

| source page 2 (index 1) | source y | Google y | dy |
|:--|--:|--:|--:|
| `NIRVAAN PACKAGING INDUSTRIES` (page header) | 41.15 | **−9.32** | **−50.47** |
| `Page 2 of 3 · continued` | 44.41 | −7.61 | −52.02 |
| `Stock register, April to September 2026` | 61.83 | 10.88 | −50.95 |
| `Continued from the previous page — …` | 78.39 | 26.67 | −51.72 |
| `Sl.` / `Item code` / `Description` (table head) | 96.41 | 44.29 | −52.12 |

Every table row on page 2 sits at **exactly −52.12 pt** — `21 / NPI-1020 / Strapping roll 12 mm / Nos /
1,011` and `22 / NPI-1021 / Void fill paper 70 GSM` both at source 114.81 → render 62.69 and 133.21 → 81.09.
A constant offset on every row is a block shift; a per-row debit would grow down the table and it does not.

The page header lands at **y = −9.32**, i.e. above the top edge of the page. That is what
`27_text_off_page` is reporting (6 runs), and it is why the header is the visible symptom.

## This contradicts the LibreOffice number that named the rung

`FINDINGS/18-ROW-RUNG-DRIFT-ROOT-CAUSED-ON-ONE-DOC-AND-THE-TXT-GATE-RE-SCORED-05DEC-fixer.md`
measured this same document in LibreOffice and reported **−0.50 pt per row, resetting at each page's
header** (row 0 +0.51, row 20 −9.99), and named `ROW_RUNG_UNDER_TW` (`DocxWriter.java:6750`) as the cause.

Google does not show that shape. Google shows **−52.12 pt flat on page 2**, with page 1 at −2.87 to
−3.89. A 0.5 pt-per-row debit over 21 rows is 10.5 pt; the render is out by 52. **The rung cannot be
the whole of this document's displacement, and on the renderer the user opens it is not the shape at all.**

The same file's own caveat applies and is now measured: it said the Google magnitude was unmeasured and
that "no per-row debit measured in any renderer reaches −39 pt". Google's number is −49.12 pt median and
−52.12 pt worst, and it is a block shift.

## Why the rung line is not the place to start

`ROW_RUNG_UNDER_TW = 0` has already been measured on the **full corpus in Google**: **4 better, 63 worse**
(`FINDINGS/18prize-01-18-DISPLACEMENT-PRIZE-CENSUS-28NOV-agent.md`, table `RANKING-rung0-FULL-CORPUS-28NOV.csv`;
`price-list-2col-dense-right-aligned` 2.69 → 27.89). `18D-CENSUS-19-AND-THE-GAP-LAW-AGENT-28NOV.md` and
`61rank-02-SIXTY-ONE-LOSSES-RANKED-BY-CHECK-28NOV-agent.md` record it as closed. It is not re-runnable as a fix.

## What the next run should measure, in order

1. **Where page 2's body y comes from.** Page 1 is −2.87; page 2 is −50.47. Something between the two
   page starts differs by ~48 pt. Read the emitted `sectPr` (`w:pgMar` `w:top`, `w:header`) and the
   `w:br type="page"` / `pageBreakBefore` on the paragraph that starts page 2. A page 2 that begins
   ~50 pt higher than page 1 is a margin or a break defect, not a table defect.
2. **Whether the page header is in the header part or in the body.** The source header at y=41.15 is
   being reproduced as text that lands at −9.32. If the writer emits it as body text with a negative or
   zero space-before, every following element inherits the shift. That single question predicts every
   other document with a repeated page header.
3. **`60_text_column_right_edge` source=2 render=0** on this document is a loss the store does not
   currently list for it — the render has two fewer right edges than the source. Worth its own look.

## What would prove this wrong

A second Google probe of a document that shares this writer path and *passes* `27_text_off_page`, showing
its page-2 body offset is also ~−50 pt. Then the shift is not a defect and the check is measuring a
tolerance. Conversely, if page 2's `w:pgMar w:top` equals page 1's and the break is a plain `w:br`,
the shift must come from the header's own space-before and item 2 is the answer.

## Provenance

Every Google number above is a `probe-docx.sh` run made by this run. Every source and render y is a
PyMuPDF read of `/scratch/work/p2w/corpus/table-across-page-break-repeated-header.pdf` and
`/scratch/work/p2w/probe-docx/table-across-page-break-repeated-header.google.pdf`. No LibreOffice number
is quoted. The 42/47 is this run's probe; the store's record for this document lists 43/47, so the store
row is one check behind this engine.
