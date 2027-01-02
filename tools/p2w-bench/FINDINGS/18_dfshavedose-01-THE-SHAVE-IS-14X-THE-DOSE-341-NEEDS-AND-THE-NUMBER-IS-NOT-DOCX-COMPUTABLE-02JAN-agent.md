# 18_displacement: the footer-gap shave is 14x the dose the page needs, and the dose is not docx-computable (2 Jan)

**Claim: 341_shipping_manifest stays one page at a 221-twip shave against the 3 450 the engine takes
(measured: 190 tw -> 2 pages, 250 tw -> 1 page); the docx-only height test says "0 tw needed" on 27 of
the 29 shaved documents and is refuted on 341, so the minimum needs a Google render.**

Stage C, no engine change, nothing committed. Table: `tools/p2w-bench/02JAN-DFSHAVE-DOSE-44.csv`.

## 1. What I measured

Five Google renders (`gone.py --allow-foreign --no-collect`, one release tag per dose, the dose applied
to the emitted `.docx` by adding `gave - D` twips back to the last depth-0 `w:before`; nothing else in
the file changes):

| stem | dose D | pages | last baseline |
|---|---:|---:|---:|
| 341_shipping_manifest | 0 | **2** | 604.88 pt (spilled to p2, y=6.03) |
| 341_shipping_manifest | 190 | **2** | spilled |
| 341_shipping_manifest | 250 | **1** | 592.38 pt of a 595.28 pt sheet |
| 320_balance_sheet_statutory | 0 | **1** | 815.54 pt of 842 |
| mobile-bill | 0 | **1** | 836.76 pt of 842 |

The dose is 1:1 in Google's flow: 250 tw of restored gap moved 341's trailing line from 592.38 to
604.88 pt, which is exactly the 604.88 the sub-agent measured with the shave block removed — the two
constructions agree. **Minimum shave for 341 = 190 < D <= 250 tw; the last line's box bottom clears
the sheet at D = 250 - (595.28 - 592.38 - 1.44) x 20 = ~221 tw**, 6.4% of the 3 450 the engine
shaves. 320 and mobile-bill need **0**.

## 2. The 44

29 of the 44 are shaved (65 750 tw = 3 287.5 pt; the 65 613 / 3 280.7 pt of attempt 133 is the same
shave with page 2 of `balance-sheet-and-profit-loss` — 137 tw — left out). 15 are not shaved at all:
their minimum is **0** by construction.

For the 29: `gave` is an upper bound (all 44 are at their source page count today). The lower bound
is 0 on the 27 single-page ones — the file's own box sum (my Python reimplementation of
`spacingTw` over `word/document.xml` + the footer part, which equals the engine's `AUTOPAGE-FINAL`
on all 41 single-page documents) is **under the paper on every one of them even with the shave put
back**, slack 151 to 9 058 tw. Measured minimum: **0** on 320 and mobile-bill, **~221** on 341.
The other 24 shaved documents are bounded only, [0, gave]; `balance-sheet-and-profit-loss` (2 pp,
1 314 tw) and `landscape-page-inside-portrait-document` (3 pp, 1 804 tw) cannot even be bounded from
the docx, because a whole-body box sum says nothing about one page.

## 3. Is the number docx-computable? No.

The docx-visible quantity exists and is exact as a docx function: sum `w:before` + `w:line` +
`w:trHeight` at table depth 0, against `w:pgSz/@w:h`. It answers "0 tw" for **27 of the 29** shaved
documents. The render refutes it on 341: docx slack 151 tw (model slack 149), Google overflow
~221 tw — the docx is short by ~70 tw there. Two further errors go the other way: 320 has 1 380 tw
of docx slack against 530 tw of real Google slack, mobile-bill 832 tw against 105. The residual is
Google's own line/row layout (on 341 the +0.5 pt/row ruled-row pitch the attempt-133 finding names),
which no docx sum contains. **A render is required; the docx only says "0 needed", and that is wrong
on at least one of the three shaved documents I put through Google.**

## 4. What this leaves open

A single global dose cannot be given: the per-document minimum is >= 190 tw somewhere in the 44 and
the other 26 shaved documents were not rendered. The safe docx-visible move is to gate the shave on
the docx's own sum and re-measure the 27 in Google for page count, which is where 341 will bite.
