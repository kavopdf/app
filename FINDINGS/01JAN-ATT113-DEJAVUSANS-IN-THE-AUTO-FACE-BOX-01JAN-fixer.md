# Attempt 113 - the auto branch's pitch-exact face box now carries DejaVuSans/Mono 1.215. KEPT.

**1 Jan 2027 · fixer slot 10:03 IST · Stage C · class `18_displacement` · outcome `kept`**

Google refused **0 of 244**, LibreOffice refused **0 of 244**, `snapshot.py` CLEAR - Stage C is open.
`classpick.py` names `18_displacement`: 46 documents fail that check and nothing else.

## The question

`DocxWriter.autoBoxFaceEm()`'s own doc comment says the four faces **already measured on a Google
render** are "Arial/TNR 1.1499, Courier New 1.1328, DejaVuSerif 1.2002, DejaVuSans/Mono 1.215". The
code below it returned a value for **two** of them (Arial, Times New Roman) and 0 for the other two.
So the attempt-104 construct - the auto branch's pitch-exact face box, which writes
`w:before = before + line - r_face*writtenSize` so Google advances the pitch the page drew - never
fired on a DejaVuSans paragraph, and DejaVuSans is the face the `18_displacement` solo documents are
written in (303, 301, 342, 362 ...).

The change is one construct: `autoBoxFaceEm` returns 1.215 for DejaVuSans and DejaVuSansMono.

## What was built and measured

| build | release / suffix | docxml moved | Google | LibreOffice |
|---|---|---:|---|---|
| all three DejaVu faces (Serif 1.2002 too) | `p2w-att113-dejavu-autobox-01jan` / `att113` | 3 of 244 | 46 clean (unchanged) | 80 (unchanged) |
| **DejaVuSans/Mono only** (landed) | `p2w-att113b-dejavusans-autobox-01jan` / `att113b` | 3 of 244 | 46 clean (unchanged) | **80 -> 81** |

The three moved documents, measured in Google through Drive this run (both arms gave the same
verdicts):

| document | Google before | Google after | LO before | LO after |
|---|---|---|---|---|
| 361_product_catalogue_grid | 40/42, med_dy 4.9, n_out 32 | 40/42, **med_dy 3.6, n_out 29** | 41/42 `18_displacement` | **42/42 CLEAN** |
| 315_gazette_notification | 42/42, med_dy 0.6 | 42/42, **med_dy 0.1** | 41/42 | 41/42 |
| 363_warranty_card | 40/42 | 40/42 (identical) | 40/42 | 40/42 |

0 checks lost, 0 page-count refused, Google clean 46 of 244 (unchanged), **LibreOffice clean 80 -> 81
of 244**.

## The debt move and why it is justified

315_gazette_notification's frozen LO pixel score rose share@5 5.21 -> 5.71. Its paragraphs moved by
9 twips (0.45 pt) on three of 34. It is named in `DEBT-JUSTIFIED.json` and the level is frozen with
`--freeze-debt` in the same commit. A sub-agent re-rendered both .docx in LibreOffice and scored
them with `benchmarks/p2w.py measure_doc`: HEAD reproduces 5.21 and ARM 5.71, `share@1` **improves**
44.00 -> 43.86, median/worst dy move -1.0/-4.3 -> -1.2/-4.7 pt, text_recall and font_share are 100
in both, and the largest distance between any HEAD ink pixel and the nearest ARM ink pixel is
2.00 px = 0.96 pt. The +0.50 pp is 104 source ink pixels crossing a truncated integer threshold
(`p2w.edt()` truncates), i.e. a sub-pixel re-rasterisation, not lost content
(`FINDINGS/ATT113-B-315-DEBT-AUDIT-01JAN-agent.md`).

## Why the arm only reaches 3 documents - measured, not guessed

A second sub-agent decomposed all 46 solo documents against the arm's four predicates
(`FINDINGS/ATT113-A-PREDICATE-DECOMPOSITION-01JAN-agent.md`):

* **the document scope excludes 43 of 46**: 40 fail `autoDominant` (they are exact-dominant - 341 is
  auto 4 / exact 301, 362 is auto 2 / exact 261), 4 fail the 18 pt cap;
* of the 3 in scope, 302 and 334 admit **nothing**: their DejaVuSans shifts are **negative**
  (1.215 > AUTO_LINE_EM 1.15) and `faceBoxShiftTw >= 4` is a one-sided test;
* **the ranked next lever: drop `autoDominant`** - 14 of the 46 admitted (126 paragraphs) against at
  most 2 for any other single change. But on the stored records **all 14 would still fail**
  `18_displacement`: `balance-sheet-two-columns-of-figures` carries a one-time 13.0 pt offset, the
  other 13 a drift the arm would fire on for only 1-39 of their 61-163 paragraphs.
* So the next run should NOT expect a clean document from relaxing a predicate alone: the arm's
  reach is 14 documents and its yield in *cleared* documents is 0-1.

## Gates

Corpus re-measured 243/243 on the tree engine (`measure-parallel.py -j 3`, then `rank.py` ->
`benchmarks/RANKING.csv` + `STATE.json`), `regress.py --stamp --only docx`, `regress.py --check`
**PASS** (docx no document worse, txt no document worse, google-safe clean, debt ratchet 2 movements
both justified), `txt-gate/regress-txt-gate.sh` **PASSED**.
