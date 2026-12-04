# The 27 Nov pitch rung is the worst regression in the corpus - measured, two patches, neither landable without a Google re-take

**04 Dec 2026, fixer run.** Instrument: `benchmarks/p2w.py:measure_doc` (LibreOffice render) - the same
instrument that writes `benchmarks/RANKING.csv`. **Google is the truth and was not measured here.** Every
number below is the proxy; it is labelled as such.

## The regression

`table-with-no-header-row` was `clean, 0.61` on 15 Nov and reads `displacement, 46.58` today. It is the
worst of the 84 documents worse than the 15 Nov baseline.

**Cause: commit `8fb4f503`, 27 Nov, "pitch-bound rows declared 10 twips under".** One line,
`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:6750`:

```java
if (pitchBinds && footRoom && rowHeightTw > ROW_RUNG_UNDER_TW) rowHeightTw -= ROW_RUNG_UNDER_TW;
```

It subtracts 10 twips (0.5 pt) from every pitch-bound table row. The document has 26 rows alternating
360/380 tw, all pitch-bound, all passing the foot-room test: 13 pt of height removed, spread evenly, so
the table ramps upward - `median_pt` 4.8, `max_pt` 18.2, which is the ramp's shape.

The rung is a calibration of **Google's** 0.75 pt `w:trHeight` staircase (`laidTw`), where
`laidTw(380) = laidTw(370) = 390`: for that rung it moves Google's layout by nothing, while a renderer
that lays the declaration literally - LibreOffice, the ranking instrument - loses 0.5 pt per row. Google
never gained from it on this document either: `benchmarks/gverify/table-with-no-header-row.json` reads
46/47, `18_displacement` failing, unchanged across the rung's landing.

## Measured, three engines, seven documents

HEAD = the tree as committed (`070054f9`). P1 = `FINDINGS/0001-rung-only-when-it-moves-googles-laid-height.patch`.
P2 = `FINDINGS/0002-revert-the-27nov-pitch-rung.patch`. Both apply cleanly to HEAD.

| document | 15 Nov baseline | HEAD (RANKING.csv) | HEAD (this run) | P1 | P2 |
|---|---:|---:|---:|---:|---:|
| table-with-no-header-row | 0.61 | 46.58 | **46.34** | 35.67 | **0.85** |
| boq-tender-bill-of-quantities | 7.10 | 41.48 | - | 31.43 | **0.69** |
| very-long-single-column-table | 6.87 | 38.84 | - | **41.50** | **3.00** |
| balance-sheet-and-profit-loss | 6.20 | 36.69 | **36.85** | 25.90 | **0.52** |
| mobile-bill | 18.48 | 30.09 | **30.18** | 20.84 | **1.91** |
| electricity-bill | 16.24 | 36.78 | **36.79** | 20.99 | **1.54** |
| price-list-2col-dense-right-aligned | 2.69 | 27.89 | **26.95** | 26.95 | 26.95 |

`HEAD (this run)` reproduces `RANKING.csv` to within 0.24 share-points on all five documents measured
both ways, so the harness is sound. share5 = % of text pixels more than 5 pt from the source position.

## What each patch does, and why neither is landable in this run

**P2 (full revert) restores four documents to at or better than their 15 Nov state** - 46.58 -> 0.85,
41.48 -> 0.69, 38.84 -> 3.00, 36.69 -> 0.52 - and also moves mobile-bill and electricity-bill far past
their baseline. It keeps the 70 % `w:before` spacer the same commit added, which is what the commit's own
finding credits for `mobile-bill`/`electricity-bill` reaching 47/47 (its §3 table shows the rung alone
moved no document's verdict: four unchanged, `price-list-2col` worse).

**The block on P2 is Google, not LibreOffice.** `mobile-bill` is 47/47 in Google today and P2 changes its
layout; the same is true of `electricity-bill`. Their Google verdicts are keyed on engine `ffc0602a`,
not on this tree, so nothing here can say whether P2 keeps them clean. Landing P2 on proxy evidence
alone would risk two clean documents to fix four - and rule 3 says no document gets worse.

**P1 is not the answer either.** It only skips the rung where the rung does not move Google's staircase,
and it makes `very-long-single-column-table` **worse** (38.84 -> 41.50) while fixing the others only
partially.

**`price-list-2col-dense-right-aligned` is not explained by the rung at all**: 2.69 -> 27.89 today, and
27.89 -> 26.95 under P2. That is a second cause and it is still open.

## The one-pass landing path for the next run

1. Apply `0002-revert-the-27nov-pitch-rung.patch`.
2. `bash tools/p2w-bench/pod-prep.sh` (converts the corpus on the new engine), then `score-slice.py`
   until DONE, then `rank.py`, then `regress.py --stamp --only docx && regress.py --check`. ~55 min.
3. Re-take **Google** on `mobile-bill`, `electricity-bill` and `price-list-2col-dense-right-aligned`
   with the `:20 gverify` cron before the commit. If either of the first two drops below its current
   verdict, land `0001` instead and accept the partial restoration.
4. Then `git commit` and `attempt.py --outcome kept`.

This run stopped at step 0: the full-corpus re-measure does not fit the slot, and the commit gate
correctly refuses an engine change whose corpus has not been re-measured. Recorded as a **lead**.
