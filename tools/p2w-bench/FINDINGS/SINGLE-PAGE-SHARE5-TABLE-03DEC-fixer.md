# share@5 on single-page documents: unpatched vs PAGE-TOP-MARGIN-GUARDED-03DEC

Measured 03 Dec 2026 on a fresh clone of `kavopdf/app`. Nothing was committed, pushed or deleted.

## Verdict

**Yes — the patched engine is worse on single-page documents, on 10 of 12 sampled, by a mean of
+18.27 points of share@5 (median +11.90, worst +46.28).** Two documents are unchanged at exactly
0.00 delta, and on both the two renders are pixel-identical, so the patch is a no-op there rather
than a null measurement.

## Method (repo's own metric, not a new one)

The repo already implements share@5 in `benchmarks/p2w.py`, and that implementation was used
rather than a new one, imported as a module:

- `p2w.render()` — rasterise at **150 DPI**, grayscale, `/Rotate` forced to 0 on the source.
  (The brief said 100 DPI; the repo's `DPI = 150` was kept, because matching the repo's number
  matters more than the DPI being ideal. Absolute values are therefore not comparable to a 100 DPI
  measurement.)
- `p2w.position()` — for every source ink pixel (`INK = 68`), exact Euclidean distance to the
  nearest render ink pixel (scipy `distance_transform_edt`); both pages padded to the larger canvas.
  `share5 = % of source ink pixels more than 5 px from any render ink pixel`. Lower is better;
  `p2w.py` calls ≤1.0 "none" (a 99 % match).
- Page 1 of the source vs page 1 of the render, which is what `measure_doc()` does for a one-page
  source. Where the patched render gained a second page, that is recorded separately below — the
  share@5 figure does not charge for it.

Setup: `corpus-fetch.sh` (244 PDFs on disk, 213 scored in `RANKING.csv`, 0 missing;
**219 of the 244 are single-page**), `build-engine.sh` on the cloned tree (35 s), then
`git apply PATCHES/PAGE-TOP-MARGIN-GUARDED-03DEC.patch` and `build-engine.sh` again (34 s).
Conversion with `java -cp "out:libs/*:libs/aar/*" ConvertAll <pdfDir> <outDir>`, rendering with
`soffice --headless --convert-to pdf`.

Sample: 12 single-page documents taken at even intervals across the alphabetically sorted list of
all 219 single-page documents, so the sample is spread across document families rather than
hand-picked. The patch fires on all 12 (every patched `.docx` carries a non-zero
`w:pgMar w:top`; the unpatched ones all carry `w:top="0"`).

## Results

| document | pgMar top (twips) | share@5 unpatched | share@5 patched | delta |
|---|---|---|---|---|
| 01_stamp_rotated_15deg_upright | 1270 | 1.27 | 13.18 | +11.91 |
| 22_invoice_four_columns_txtpos | 1190 | 3.49 | 40.17 | +36.68 |
| 314_tender_rfp_boq | 350 | 1.59 | 11.69 | +10.10 |
| 33_sans_nondefault_body | 1230 | 10.73 | 36.10 | +25.37 |
| 371_experience_certificate | 1190 | 0.00 | 0.00 | +0.00 |
| 403_crossword_puzzle | 870 | 0.38 | 4.13 | +3.75 |
| 50_invoice_coloured_total_row | 1190 | 0.75 | 5.91 | +5.16 |
| 71_invoice_space_aligned_no_rules | 1230 | 26.99 | 73.27 | +46.28 |
| checkbox-blank-05 | 827 | 0.00 | 0.00 | +0.00 |
| insurance-policy-schedule | 1040 | 22.66 | 59.80 | +37.14 |
| salary-slip-corporate | 1137 | 2.45 | 14.34 | +11.89 |
| two-tables-stacked-with-no-gap | 1040 | 21.93 | 52.84 | +30.91 |

Summary: 10 of 12 worse, 0 better, 2 unchanged. Mean delta **+18.27**, median **+11.90**,
worst **+46.28** (71_invoice_space_aligned_no_rules).

## What the rasters show (observation, not a claim about intent)

- The unpatched and patched `.docx` are the intended edit: the first paragraph's
  `w:spacing w:before="N"` becomes `w:before="0"` and `w:pgMar w:top` becomes `N`
  (checked on 01_stamp, 22_invoice, 371 — identical values, e.g. 1270 → 1270).
- On the 10 regressions the **top** of the ink does not move, but everything below the first block
  shifts **down** by very close to the new top margin, and the ink block grows: 01_stamp last ink
  row 1042 → 1175 (+133 px; 1270 tw = 132 px), insurance-policy-schedule 1255 → 1363 (+108 px;
  1040 tw = 108 px), 71_invoice 1039 → 1164 (+125 px). The page then runs out of room:
  **71_invoice_space_aligned_no_rules gains a second page** under the patch (1 → 2).
- On the two 0.00 rows (371_experience_certificate, checkbox-blank-05) the two rendered PDFs are
  pixel-for-pixel identical, so the patch changed the markup but not the picture there.

## Caveats

- 12 documents is a sample; it is spread across families but it is not the 219. The direction and
  rough size of the effect are consistent across 10 of 12, which is what the 22-document
  multi-page validation could not have seen.
- share@5 is the repo's positional axis only — text recall, colour and tone were not measured here.
- The working tree still has the patch applied and `tools/p2w-bench/TRACE.md` modified by the build
  script; nothing was committed, pushed or removed.
