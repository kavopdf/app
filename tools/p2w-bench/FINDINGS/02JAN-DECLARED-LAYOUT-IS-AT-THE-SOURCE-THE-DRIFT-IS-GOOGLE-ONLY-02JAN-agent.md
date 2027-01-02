# Does the ENGINE'S OWN DECLARED layout drift from the source PDF on the 44 documents whose only failing Google check is `18_displacement`?

Read-only analysis, 02 Jan 2027. Repo cloned to `/scratch/work/CS` at `8c6cda587ddf448ed41bfee1247d8be25582c206`.
No tracked repo file was modified, committed or pushed (`git diff --stat` empty; only untracked build output
`tools/engine-verify/out/` and `tools/engine-verify/libs/` were created to build the engine).

**Population measured: 44 of 44.** Every one of the 44 documents whose `failed` list is exactly
`["18_displacement"]` was built from its own source PDF and measured. Nothing was sampled.

---

## 0. The answer in one line

**The engine's declared layout does NOT drift by +11 pt.** Over the 44 documents the declared baseline sits
**1.7 pt above** the source baseline (pooled median **−1.72 pt**, IQR −3.05 … 0.00, n = 44 document medians),
while Google's render of the same bytes sits **+10.95 pt** away (the stored `med_dy`). **The ~+11 pt displacement
is a Google rendering difference, not an engine pitch error** — a docx-side pitch fix would move the declaration
that is already right, not the render that is wrong.

One document is the exception and it is worth naming: **`table-with-merged-cells`** — its declared layout is
itself **+14.28 pt** below source, and its Google `med_dy` is +15.5. On that one document the declaration is
already the error.

---

## 1. What was built, and the proof it is the same document the store measured

The corpus was fetched with the repo's own driver (`bash tools/p2w-bench/corpus-fetch.sh` → 244 PDFs, 244 scored,
0 missing) and the 44 target PDFs converted with the repo's own engine and converter
(`tools/engine-verify/ConvertOne.java`, which calls `PdfToWord.convert` + `DocxWriter.write`):

```
python3 -c "import jdk4py;print(jdk4py.JAVA_HOME)"        # JDK via pip (no system java, adoptium blocked)
# ecj (Eclipse compiler) from Maven Central compiles the tree on that JRE:
java -jar libs/ecj.jar -nowarn -17 -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
     -d out $(find ../../app/src/main/java -name '*.java') ConvertOne.java
java -cp "$CP" ConvertOne /scratch/work/p2w/corpus/<doc>.pdf /scratch/work/p2w/out   # x44, all exit 0
```

`sha256(word/document.xml)` of the built `.docx` equals the `docxml` field of `benchmarks/gverify/<doc>.json`
for **42 of the 44** (the two that differ, `303_discharge_summary` and `417_rotate180_and_mirrored`, were
stored on an earlier engine hash). So the declaration measured here is the declaration the stored verdicts
describe, on 42 documents byte-for-byte and on 2 documents as built by HEAD.

## 2. The declared-layout model (the engine's own semantics, no Google modelling)

A flow walk over `word/document.xml` (`/scratch/work/declared_vs_source.py`):

* `y` starts at `w:pgMar/@w:top` (twips ÷ 20).
* per paragraph: `y += w:before`; then
  * `w:lineRule="exact"` → box = `w:line/20` pt, **baseline = 0.8 × box**;
  * `w:lineRule="auto"` → box = `w:line/240 × 1.15 × size`, **baseline = 0.936 × size**;
  * advance `y += box + w:after`.
* tables: row height = `max(w:trHeight, tallest cell content)` for `atLeast`, `w:trHeight` for `exact`
  (the 44 carry 644 `atLeast` and 4 `exact` row heights, `w:tblCellMar` top/bottom = 0 everywhere, and
  `w:vAlign` is `top` on all 14 occurrences, so no vertical centring to model); `vMerge` continuation
  cells contribute nothing.
* `pStyle`/`docDefaults` fallbacks from `word/styles.xml` (docDefaults sz 22, after 120; `TableText` sz 20).

This is the engine's own declared pitch, not a guess: `DocxWriter.java` states it —
"Word (and LibreOffice) advance by `w:before + w:line/20`" (line 259) and the baseline term it quotes for
LibreOffice is `0.2 × (lineTw − r_g×size)`, i.e. a baseline at 0.8 × the box (line 599).

Source side: `page.get_text("dict")` span `origin[1]`, matched to the declared paragraph by
NFKC + whitespace-stripped text, in order, first unused span of that text. **3,554 of 3,736 declared
paragraphs with text matched (95.1%)**; 3,368 of them on source page 1, which is the only page whose y is
comparable to the flow (the engine emits no page breaks — see §5).

## 3. The measurement

`python3 /scratch/work/declared_vs_source.py` → `/scratch/work/declared_vs_source.json`;
then the aggregation printed below.

| quantity | value |
|---|---:|
| **pooled median of the 44 per-document medians** | **−1.72 pt** |
| Q1 / Q3 (IQR) | −3.05 / 0.00 (**3.05 pt**) |
| min / max | −122.74 / +14.28 |
| documents with \|median\| ≤ 2 pt | **24 of 44** |
| documents with \|median\| ≤ 1 pt | 13 of 44 |
| documents with \|median\| ≤ 2 pt, excluding the 2 whose flow walk is invalid (§5) | 23 of 42 |
| pooled over all 3,368 matched runs on page 1 | median −1.34, Q1 −3.29, Q3 +0.03 |
| median \|dy\| per run | 2.29 pt (Q1 0.47, Q3 3.72) |
| runs inside the check's own tolerance `clamp(0.35×size, 1.5, 4.5)` | 1,782 of 3,368 = **52.9 %** |
| documents where **every** matched run is inside tolerance | 11 of 44 |
| **for comparison: stored Google `med_dy`, median over the 44** | **+10.95 pt** |
| corr(declared median, Google `med_dy`), n = 44 | **+0.183** |

Robustness: re-matching with the source size constrained to ±1 pt of the declared size gives a pooled median
of **−1.68 pt**, 23 of 44 with |median| ≤ 2 — the result does not depend on how the text is matched.

**The two numbers do not correlate (r = 0.18).** The documents whose declared layout is best
(`301_lab_report_panel` −0.01, `table-with-no-header-row` −0.02, `402_calendar_month_grid` 0.00) are among
Google's worst (+17.6, +11.1, +9.1), and the document whose declaration is worst
(`table-with-merged-cells`, +14.28) has a Google offset of almost the same size (+15.5). The declared
pitch does not carry the Google displacement.

## 4. Per-document numbers (all 44)

`dy` = declared baseline y − source baseline y, median over the matched runs on source page 1.
`Google` = the stored `med_dy` in `benchmarks/gverify/<doc>.json`.

| document | runs matched | median dy (pt) | Q1 | Q3 | Google med_dy (pt) |
|---|---:|---:|---:|---:|---:|
| table-inside-two-column-page † | 36 | −122.74 | −128.35 | −5.72 | +2.5 |
| table-with-merged-cells | 83 | +14.28 | +13.08 | +15.28 | +15.5 |
| marksheet-subject-left-marks-right | 84 | −7.06 | −8.56 | −5.06 | +17.0 |
| purchase-order | 92 | −5.71 | −5.71 | −5.71 | +9.6 |
| electricity-bill | 119 | −5.09 | −5.09 | −3.27 | +11.5 |
| marksheet-university-consolidated | 162 | −4.79 | −7.24 | −2.29 | +15.6 |
| mobile-bill | 106 | −4.72 | −6.04 | −2.60 | +10.4 |
| salary-slip-corporate | 112 | −4.65 | −6.15 | −3.74 | +10.8 |
| annual-review-2col-uneven-columns | 42 | −4.14 | −4.14 | −4.14 | −4.2 |
| report-2col-table-spanning-both-columns | 82 | −3.71 | −4.85 | −2.25 | +1.7 |
| gst-invoice-3line-items | 92 | −3.25 | −4.25 | −2.25 | +23.7 |
| payslip-label-left-amount-right | 60 | −3.07 | −5.38 | −2.42 | +7.3 |
| 365_recipe_card | 34 | −3.01 | −4.71 | −1.55 | +1.2 |
| invoice-line-items-qty-rate-amount | 67 | −2.92 | −2.92 | −2.92 | +8.0 |
| price-list-right-aligned-amounts | 117 | −2.88 | −2.89 | −1.34 | +15.8 |
| 325_demat_holdings_statement | 75 | −2.63 | −3.55 | −1.53 | +12.1 |
| 41_coloured_headings_white_bg | 34 | −2.62 | −4.08 | −1.54 | +10.0 |
| insurance-policy-schedule | 101 | −2.47 | −2.47 | −2.47 | +19.0 |
| 374_org_chart | 16 | −2.26 | −2.31 | −0.06 | +4.5 |
| 25_signature_block_underscores_txtpos | 35 | −1.98 | −2.04 | −1.50 | +9.8 |
| landscape-page-inside-portrait-document † | 13 | −1.83 | −1.83 | −1.83 | +6.3 |
| 370_offer_letter | 37 | −1.81 | −2.41 | −0.81 | +9.1 |
| 306_clinical_protocol_synopsis | 75 | −1.72 | −1.72 | −1.72 | +20.0 |
| 393_spectrum_peak_table | 24 | −1.72 | −1.72 | −1.72 | +12.1 |
| 335_msds_safety_data_sheet | 43 | −1.65 | −1.82 | −1.65 | +2.3 |
| 303_discharge_summary | 37 | −1.36 | −1.66 | −0.86 | +15.0 |
| 302_radiology_report | 33 | −1.13 | −1.43 | +0.33 | +12.6 |
| balance-sheet-and-profit-loss † | 82 | −1.12 | −1.62 | −1.12 | −11.9 |
| eway-bill | 123 | −0.80 | −2.29 | −0.47 | +27.1 |
| balance-sheet-two-columns-of-figures | 88 | −0.32 | −0.67 | −0.27 | +13.0 |
| 320_balance_sheet_statutory | 69 | −0.02 | −0.02 | −0.02 | +18.3 |
| 417_rotate180_and_mirrored † | 4 | −0.02 | −0.02 | −0.02 | +2.3 |
| table-with-no-header-row | 211 | −0.02 | −0.27 | −0.02 | +11.1 |
| 301_lab_report_panel | 72 | −0.01 | −0.01 | −0.01 | +17.6 |
| 402_calendar_month_grid | 38 | +0.00 | +0.00 | +0.02 | +9.1 |
| two-tables-stacked-with-no-gap | 68 | +0.00 | −0.02 | +0.01 | +14.5 |
| 342_packing_list | 50 | +0.03 | −1.35 | +0.03 | +17.4 |
| 73_marksheet_subject_marks_grade | 60 | +0.03 | +0.03 | +0.03 | +4.1 |
| bus-timetable-station-left-times-right | 168 | +0.10 | +0.10 | +0.10 | +4.8 |
| 316_contract_with_schedules | 42 | +0.70 | −0.60 | +3.44 | +1.1 |
| 381_incident_report_timeline | 58 | +0.76 | −0.44 | +2.04 | +13.5 |
| 16_right_aligned_amounts_txtpos | 55 | +1.95 | +0.03 | +1.95 | +8.2 |
| 22_invoice_four_columns_txtpos | 65 | +1.95 | +0.03 | +1.95 | +11.8 |
| 341_shipping_manifest | 304 | +3.44 | +3.44 | +3.44 | +20.8 |

† the single-flow walk does not describe the document (see §5); the number is reported as measured, not
corrected.

### The 5 worst documents

| rank | document | median dy (pt) | Q1 | Q3 | runs | Google med_dy (pt) | note |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | table-inside-two-column-page | −122.74 | −128.35 | −5.72 | 36 | +2.5 | **model invalid** — 2-column page |
| 2 | table-with-merged-cells | +14.28 | +13.08 | +15.28 | 83 | +15.5 | **real declared error**, see §6 |
| 3 | marksheet-subject-left-marks-right | −7.06 | −8.56 | −5.06 | 84 | +17.0 | ~0.5 pt per row |
| 4 | purchase-order | −5.71 | −5.71 | −5.71 | 92 | +9.6 | constant inside the body table |
| 5 | electricity-bill | −5.09 | −5.09 | −3.27 | 119 | +11.5 | constant inside the body table |

Excluding the invalid rank-1, the worst valid document is **+14.28 pt** and the next is **−7.06 pt**; the
remaining 42 sit between −5.71 and +3.44 pt.

## 5. Where the model does not hold (stated, not hidden)

* **Multi-column and rotated pages.** `table-inside-two-column-page` (−122.74) is a two-column page: the
  declaration flows column 1 then column 2 while the source puts both at the same y, so the walk cannot
  describe it. `417_rotate180_and_mirrored` measures −0.02 on page 1 and +138.03 on its rotated page 2.
  These 2 of 44 are reported as measured and flagged; the pooled figures are given both with and without them
  and do not change (−1.72 either way).
* **Page 2 onwards.** The engine emits no page break (2 `w:br` in the whole 44, 46 `w:sectPr` for 44 files),
  so the declared flow is one continuous column. On source page 2 the declared y is ~+754 pt
  (`balance-sheet-and-profit-loss`) or ~+138 pt (`417_rotate180_and_mirrored`) simply because the flow has not
  been reset — an artefact of the comparison, not a finding. Only source page 1 is compared. 3 documents are
  multi-page (41 are single page); their page-1 numbers are in the table and are all within −1.83 … −1.12 pt.
* **Repeated text.** Matching consumes source spans in order; where a string repeats at the same size the
  pairing can be off by a row, which is why a few documents carry a bimodal Q1/Q3 (e.g.
  `marksheet-university-consolidated` Q1 −7.24, Q3 −2.29).
* **Text that does not appear in the source at all** (4.9 % of declared paragraphs) is dropped, not guessed.

## 6. The one document where the declaration is the error

`table-with-merged-cells` starts correct and accrues the offset in steps:

| source y | declared y | dy | declared box |
|---:|---:|---:|---|
| 100.92 | 100.90 | −0.02 | 9.00 exact |
| 119.32 | 122.20 | +2.88 | 8.50 exact |
| 137.72 | 140.60 | +2.88 | 0.50 exact (hairline) |
| 156.12 | 169.20 | +13.08 | 8.50 exact |

The steps sit on the hairline-exact paragraphs (`w:line` = 10 tw = 0.50 pt) and on the merged-cell rows,
whose declared height exceeds the source row pitch. On this document Google's +15.5 pt is largely explained
by the declaration, so a docx-side fix would help both renderers — on this one document.

## 7. What this means for the 44

* Declared − source: **−1.72 pt** pooled median, IQR 3.05 pt, 24 of 44 within ±2 pt. Google − source on the
  same 44: **+10.95 pt**. The declared pitch model is not the carrier of the displacement.
* The residual declared error is small and negative (the declaration is a touch HIGH, consistent with the
  prior `dy_first` = −2.2 … −4.8 pt), and it does not correlate with `med_dy` (r = 0.18).
* A docx-side pitch fix is therefore the wrong lever for the class: it would move a declaration that is
  already at the source position. The one document where the reverse is true is `table-with-merged-cells`.

**Not measured / not claimed**
* The Google render's own y (this analysis models only the DECLARED layout; the Google column in §4 is the
  stored `med_dy`, quoted, not recomputed).
* Whether the declared layout would *pass* `18_displacement` if a renderer honoured it exactly — the 52.9 %
  in-tolerance figure is a per-run count with the check's own tolerance, not the check's page-budget rule.
* Pages 2 and 3 of the 3 multi-page documents.
* Documents outside the 44 (the other 200 of 244).
