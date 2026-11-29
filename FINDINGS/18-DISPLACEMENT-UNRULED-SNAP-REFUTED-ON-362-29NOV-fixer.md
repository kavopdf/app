# 18_displacement: the unruled 15-twip snap is REFUTED on its own prediction

**29 Nov 2026, fixer slot 11:00 IST.** Engine before and after: `f4ce54f257d15f1c` / `d59155081f7800a2`.
Patch: `tools/p2w-bench/FINDINGS/18-DISPLACEMENT-UNRULED-15TWIP-SNAP-29NOV.patch` (applies clean to HEAD).

## What was already known

Two documents were carried over as 42/42 in Google under this patch:
`16_right_aligned_amounts_txtpos` and `22_invoice_four_columns_txtpos`, at engine `d5915508`.
Those two verdicts are **carried over, not re-measured by this run**.

## The prediction this run tested

A census of the class on this pod (agent, `census.py` over `benchmarks/gverify/*.json` + the emitted
`.docx`) put **26 documents failing `18_displacement` and nothing else**. Of those 26, **10 are the
unruled carrier** the patch addresses; 16 are not (ruled 8, both-off-grid 4, spacer 2, multi-page 1,
no-table 1).

`362_price_list_dense` was chosen as the falsification target because it is:
- **solo** — fails `18_displacement` and nothing else (41/42),
- **unruled** — the patch's own `!ruledTable` arm,
- **the highest off-grid fraction in the class** — 28 of 29 declared rows off the 15-twip ladder,
- **not one of the two documents the patch was fitted on** — so it is a genuine prediction.

## Measurement, before and after, in Google

| | engine | passed | failed | med_dy | worst_dy |
|---|---|---|---|---|---|
| before | `f4ce54f2` | 41/42 | `18_displacement` | −5.3 | 7.6 |
| after the patch | `d5915508` | **41/42** | **`18_displacement`** | **+4.9** | **13.3** |

Procedure, all of it run in this slot:
`git apply …SNAP-29NOV.patch` → `bash tools/p2w-bench/build-engine.sh` (43 s) →
`engine_fingerprint('docx')` = `d59155081f7800a2` (matches the claimed engine, so the patch really was
in the tree) → `ConvertOne` → `bash tools/p2w-bench/probe-docx.sh 362_price_list_dense --docx …`
(17 s, publish-to-`probe-docx`-branch → Drive import → PDF export → `verify_google.py`).

## Verdict: refuted, and it is worse than inert

The check does not clear. The residual **changes sign** (−5.3 → +4.9) and the **worst run gets worse**
(7.6 → 13.3 pt). A construct that flips the error rather than removing it is not a rounding fix; on this
document it overshoots by roughly the amount it previously undershot.

Two documents fitted to a construct and a third that the construct predicts and misses is the ordinary
outcome of fitting, not evidence against the two measurements. But it does mean the patch may not be
landed as a class fix: **the two 42/42 documents are not a licence to ship it to the other 24.**

The patch was reverted (`git checkout -- app/`, rebuilt, fingerprint back to `f4ce54f257d15f1c`).
Nothing was committed.

## What this does NOT refute

The class-wide drift law. The same census measured it and it holds up as a *partial* explanation only:
applying `laid = 15·round(d/15) [+15 if ruled]` to every declared `w:trHeight` and accumulating the
residual gives **sign agreement with the measured `med_dy` on 40 of 76** documents where it predicts
≥1.5 pt of drift. A law that gets the direction wrong on half its population is one carrier among
several. The class is **not one mechanism**, and the next run should not treat it as one.

## The next measurement to make

The **ruled** arm (32 documents, 8 of them solo) is twice the unruled prize and has never been landed.
It was refuted once on `320` because a shortened row strands its rule (`46_text_crossing_rule`,
`59_shape_anchor`), so it needs a per-row border construct, not a height constant. It should be
falsified on a solo ruled document — `330_cad_drawing_sheet` (43/47) or `64_newspaper_uneven_columns_ad_boxes`
(39/42) — before any code is written.
