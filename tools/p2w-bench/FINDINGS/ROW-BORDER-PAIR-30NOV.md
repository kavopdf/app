# The ruled row's declared height is a pitch MINUS the border pair, and that is 18_displacement's ruled population

**30 Nov 2026, fixer slot 03:07 IST. Measured in Google Docs, not LibreOffice.**

## The measurement

`probe-docx.sh 303_discharge_summary`, engine at HEAD (`f4ce54f2`), Google export:

    dy per table row: -2.97, -2.22, -1.47, -2.22, -2.97  (step -0.75 pt per row)
    source page row pitch 15.00 pt;  declared w:trHeight 300 twips

0.75 pt = 15 twips. The row is laid 15 twips taller than it is declared, on every row, and the
error accumulates down the table until `n_out` (4) exceeds `max(2, ceil(0.05*45))` and
`18_displacement` fails. The document was 46/47, failing that check alone.

15 twips is exactly the table's horizontal border pair: `w:top`/`w:bottom`/`w:insideH` are all
`w:sz="3"`, and `w:sz` is in EIGHTHS of a point, so the pair is `6/8 pt = 0.75 pt = 15 twips`.
The renderer rounds the declaration to a 15-twip rung and then adds the pair:

    laid_tw = 15 * round(d / 15) + B,   B = (szAbove + szBelow) / 8 pt, in twips

## The change (tools/p2w-bench/PATCHES/ROW-BORDER-PAIR-30NOV.patch)

In the row loop of `DocxWriter`, where `w:trHeight` is decided, the declaration becomes the
pitch **minus the pair**, put back on the renderer's own ladder, and the cell's line is shortened
by the same pair so content+rule cannot exceed the floor:

    int borderPairTw = round((szAbove + szBelow) * 20 / 8.0);
    if (pitchBinds && borderPairTw > 0 && borderPairTw <= 15 && rowHeightTw > borderPairTw) {
        int declTw = max(15, 15 * round((rowHeightTw - borderPairTw) / 15f));
        if (declTw - borderPairTw >= typeOnlyTw) { rowHeightTw = declTw; ... }
    }

It is a statement about the renderer, not about a class: on an unruled table `B = 0` and nothing
moves; on a row whose content binds, `pitchBinds` is false and nothing moves.

## Google, before and after (each document built by this engine, uploaded, converted, exported)

| document | before (f4ce54f2) | after | |
|---|---|---|---|
| `303_discharge_summary` | 46/47, 18_displacement | **47/47 CLEAN** | 5 rows, sz 3 |
| `325_demat_holdings_statement` | 46/47, 18_displacement | **47/47 CLEAN** | 8 rows, sz 3 |
| `341_shipping_manifest` | 46/47, 18_displacement | 46/47, 18_displacement | 25 rows: NOT this construct |
| `electricity-bill` | **47/47 CLEAN** | **47/47 CLEAN** | sz 4 (0.5 pt rules) |

## The refutation that bounds it, and it is the reason for `borderPairTw <= 15`

The first build of this patch applied the full pair to every ruled table. `electricity-bill` has
0.5 pt rules (sz 4, pair 20 twips) and an 18.0/19.0 pt row alternation, and the full-pair
correction took it **47/47 -> 46/47 on 18_displacement**: a clean document made dirty by the
change. So the ladder model does not hold at sz 4 - the same family responds to a declaration
change at about a fifth of it (measured +0.13 pt/row for a 1 pt change, `DocxWriter:6324`), and
the pair is not what that row is paying. The correction is therefore limited to a pair that fits
inside one rung of the ladder it corrects, and a pair of 20 twips falls back to the measured
10-twip rung, unchanged. Re-probed after the scoping: `electricity-bill` 47/47 again.

## Why it is a LEAD and not a kept attempt

The patch builds (36 s) and is proven on two documents in Google, but it changes the engine, and
the commit gate refuses an engine change whose corpus table is not stamped on that engine. The
pod was cold: `corpus-slice.py` converted 55 of 213 in the first 212 s slice and 106 were still to
go when the slot ran out. The patch is in `PATCHES/` and the next run's first two calls are
`corpus-slice.py` twice, then `regress.py --check`, then apply, build, probe the four documents
above, commit.

## What the next run should do with it

1. Apply the patch, `build-engine.sh`, `corpus-slice.py` until DONE.
2. `regress.py --check`, then commit the engine.
3. Re-probe these four and then the rest of `18disp_rank1.py`'s 26 solo documents - every one of
   them is a candidate for the same 0.75 pt/row, and each is a whole document.
4. `341_shipping_manifest` is NOT explained by this and is the honest counter-example: 25 rows,
   sz 3, and the pair correction does not clear it. Its displacement is something else.

## 30 Nov, second run of the slot - four held-out Google probes

The patch in `PATCHES/ROW-BORDER-PAIR-30NOV.patch` was applied to `app/`, built (35 s), and
measured in Google Docs through `probe-docx.sh`, on documents chosen BEFORE the numbers were seen.
Engine of the probe build: `b9b378edc03a1fb7`. Predictions were written first; this table is what
came back.

| document | before (store) | after (probe) | predicted | verdict |
|---|---|---|---|---|
| `303_discharge_summary` | 46/47, `18_displacement` | **47/47 CLEAN** | CLEAN (reproduces the 29 Nov claim) | holds |
| `326_itr_computation` | 43/47, `18` + `59` + `60` + `63` | **44/47**, `18_displacement` GONE, same three others | `18` clears | holds - held-out, not used to fit |
| `324_loan_amortisation_schedule` | 44/47, `18` + `27` + `59` | 44/47, the same three | neutral or worse | neutral - the off-rung tables are untouched in outcome |
| `electricity-bill` | 47/47 CLEAN | **47/47 CLEAN** | CLEAN (the `borderPairTw <= 15` guard excludes its sz-4 pair) | holds - the guard is doing the work |

So the bounded form is safe on four documents and cleans one. It is NOT landed: the commit gate
refuses an engine change whose corpus table is not measured on the new tree, and the measurement
that produces that table (`benchmarks/p2w.py`) stalled in its LibreOffice prerender at "measured 48
of 261" and did not advance between two chunks. The engine was reverted to HEAD; the patch and this
table are what the next run starts from.

### What the next run should do with it

The discriminator the corpus census suggests (`d mod 15 == 0`, i.e. the declaration already on the
renderer's 15-twip rung) was NOT confirmed or refuted by these four - all four happen to sit on the
same side of it. `324` was chosen as the off-rung test and came back neutral rather than worse,
which neither confirms nor kills the condition. The honest state is: the patch is safe on 4/4
probed documents, worth +1 clean and +1 check, and the population it can still reach is bounded by
a measurement, not by an argument.
