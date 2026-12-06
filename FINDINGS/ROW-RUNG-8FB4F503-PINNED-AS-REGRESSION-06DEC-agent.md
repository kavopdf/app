# Engine commit responsible for the two regressions (git archaeology, 15 Nov → 6 Dec)

**Pinned to one commit: `8fb4f503` — "p2w fixer 27nov: table gap spent as w:before (70%), pitch-bound rows declared 10 twips under, gated on 5 pt of room under the row's own text" (27 Nov 2026 02:13 UTC).**

| document | candidate commit | why | revert-clean? |
|---|---|---|---|
| very-long-single-column-table (6.87 → 38.84) | `8fb4f503` | `ROW_RUNG_UNDER_TW = 10` (DocxWriter.java:6750): every pitch-bound row with ≥5 pt foot room declares 10 twips (0.5 pt) under its own pitch. 26 rows × 0.5 pt = 13 pt of upward compression. Dated snapshots bracket it: 26 Nov 2.38 → 27 Nov 41.14, and rung→0 restores 2.36. Google agrees: worst_dy 31.7 → 650.5 pt, 45/47 → 42/47. | No clean form. Rung-only revert fixes this doc (38.84 → 2.36) and leaves the spacer fix alone, but is not gate-clean corpus-wide (51 better / 20 worse) and likely un-earns mobile-bill's Google 47/47. The one-bucket guard is refuted (fires on 0 of 365 rows). |
| balance-sheet-and-profit-loss (6.20 → 36.69) | `8fb4f503` (same line) | Same accumulation: Google worst_dy 12.9 → 160.0 pt, 45/47 → 44/47, med_dy +3.7 → −15.9 (content sits high = rows shortened). Rung→0 restores 0.21. | Same as above: rung-only revert is clean of the `w:before` fix but not gate-clean; no narrow guard survives measurement. |

## Evidence chain (each step is a git artefact, no rebuild performed)

1. **Bracket by dated ranking snapshots** (`share5`, LibreOffice). 15 Nov baseline 6.87 / 6.20 → 26 Nov (`evidence-26NOV`, engine `ee5a00d6`) **2.38 / 0.21** → 27 Nov full corpus on engine `a05b20eb` = `33863086` (`FINDINGS/RANKING-a05b20eb...27NOV.csv`) **41.14 / 36.69** → 30 Nov, 2 Dec unchanged → 4 Dec and HEAD 38.84 / 36.69. The jump is in the 26→27 Nov window.
2. **Only one engine commit in that window.** `git log --since=2026-11-26 --until=2026-11-28 -- .../engine/` gives `ee5a00d6` (26 Nov 17:47, a pure restore of DocxWriter to `9f0a8207`) and `8fb4f503` (27 Nov 02:13). Nothing else touches the engine; `78d0b136` in the same window touches only `tools/p2w-bench/`.
3. **The rung is absent before, present after.** `git show <c>:DocxWriter.java | grep -c ROW_RUNG_UNDER_TW` = 0 for `b9919e00`, `ead0d0e`, `9f0a8207`, `ee5a00d6`; 2 at `8fb4f503`. `git blame` line 54 and line 6750 both → `8fb4f503`. `git log -S ROW_RUNG_UNDER_TW` returns only `8fb4f503` and `accfd263` (4 Dec, which widens the foot-room test).
4. **Google confirms it is not a proxy artefact.** From `git log`/`git show` of `benchmarks/gverify/{very-long-single-column-table,balance-sheet-and-profit-loss}.json`: the last pre-rung pass (26 Nov, 45/47, worst_dy 31.7 and 12.9) is followed by the first post-rung pass (27 Nov, 42/47 worst 650.5; 44/47 worst 160.0), and every later pass keeps those values. Unlike `electricity-bill` (47/47 in Google despite +20.5 share5), these two really lost checks.
5. **The mechanism is the rung, not the other half of the commit.** `8fb4f503` also landed `SPACER_SPEND_FRAC = 0.70` (table gap → `w:before`). The 28 Nov rung→0 arm kept the spacer change and still returned both documents to 2.38 / 0.21; the 6 Dec re-run (`FINDINGS/ROW-RUNG-ZERO-CORPUS-DIFF-06DEC-fixer.csv`) gives 38.84 → 2.36 and 36.69 → 0.21.
6. **The Dec-4 candidates are excluded.** `89263eab` (cumulative row excess, `ROW_RUNG_DOWN_TW = 5`) and `accfd263` (pitch rung table-level) both landed on 4 Dec, when these two documents were already broken (41.14 / 36.69 on 27 Nov); they moved very-long only 41.14 → 38.84. The whole-row-charge patch was therefore not examined further.

## Revert-clean verdict

- **Full revert of `8fb4f503`: not clean.** It carries `SPACER_SPEND_FRAC = 0.70`, the documented Google fix that took `mobile-bill` and `electricity-bill` 46/47 → 47/47 (`FINDINGS/TABLE-GAP-IS-BEFORE-RUNG-IS-10-27NOV-fixer.md`).
- **Rung-only revert (`ROW_RUNG_UNDER_TW = 10 → 0`): clean of other fixes in code, not gate-clean in measurement.** 51 documents better, 20 worse; the three losers are `71_invoice_space_aligned_no_rules` 14.32 → 26.99, `03_stamp_vertical_90deg` 23.28 → 34.38, `table-inside-two-column-page` 30.72 → 35.87. It also risks `mobile-bill`'s Google check: the rung was the row-height half of that fix, and rung-alone was measured FAIL on mobile-bill (0 % gap spent).
- **Narrow guard: refuted.** The proposed `rowHeightTw > pitchTwHere + ROW_RUNG_UNDER_TW` predicate fires on **0 of 365 rows** (`FINDINGS/ROW-RUNG-ONE-BUCKET-GATE-FIRES-ON-NO-ROW-06DEC-fixer.md`): the writer already declares every row at the page's own pitch (`laidDiff = 0`), so the condition the rung was written for never occurs, and the guard degenerates to rung = 0 with the same 3 losers.

**Bottom line:** `8fb4f503` is responsible for both documents; the rung is unfounded on this corpus (nothing for it to correct) but is load-bearing for `mobile-bill`'s Google check, so no form in the tree is both clean and safe. The unmeasured discriminator is per-document Google staircase membership, not another predicate.

## Runners-up, if a single commit is contested

1. `accfd263` (4 Dec) — widens the rung to rows with <5 pt foot room; changes the population, not the mechanism (these docs were already at 41.14 / 36.69 on 27 Nov).
2. `ee5a00d6` (26 Nov) — restore of DocxWriter to `9f0a8207`; cannot explain a rise that appears only after it.
3. `33863086` (27 Nov 11:57) — single-line cell written at its row's height; same day, but the 28 Nov rung→0 arm on top of it already restores both documents.
