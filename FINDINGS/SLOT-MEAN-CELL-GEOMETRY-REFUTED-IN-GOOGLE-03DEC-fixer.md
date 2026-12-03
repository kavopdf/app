# The slot mean is not the fix either: `pointKey` quantisation, built and refuted in Google

**03 Dec 2026 · fixer · engine `e2e92d44fae74de4` (control) · two documents measured through Google Docs this run**

## What was tested

`FINDINGS/18-DISPLACEMENT-13-REACHABLE-AND-THE-VERDICT-HID-TWO-FAULTS-03DEC-fixer.md` closed with a root
cause and a proposed repair: `pointKey` (`PdfToWord.java:7803`) rounds x and y to whole points, `keyX`/`keyY`
(`7806`, `7808`) decode those integers back out, and `intersectionsToCells` (`7859`, `7873`) builds every
cell rectangle from the rounded values — so `rowEdge` (`8063`) and `colX` (`8068`) alternate 18.0/19.0 on a
page whose rules and baselines are both a uniform 18.40. The repair was: emit the **slot mean** — the mean of
the edges that landed in each key — instead of `keyX`/`keyY`.

That is what was built, in one function and one call site:

```java
private static float[] slotMean(Map<Long, List<Edge>[]> isect, long key)  // mean of slot[0].x0 / slot[1].top
...
float[] a0 = slotMean(isect, pt), a1 = slotMean(isect, rp), a2 = slotMean(isect, bp);
cells.add(new float[]{a0[0], a0[1], a1[0], a2[1]});
```

Key comparisons inside `intersectionsToCells` are unchanged (they compare keys, which is correct); only the
emitted rectangle changes. Patch kept as `patches/slot-mean-cell-geometry-REFUTED-03DEC.patch`.

## It does what it claims at the XML level

Read out of the shipped `.docx`, `w:trHeight` before and after, same document:

| document | control | slot mean |
|:--|:--|:--|
| `table-with-no-header-row` | 350 × 16, 370 × 10 | **358 × 26** |
| `mobile-bill` | 350 × 15, 370 × 9 | **358 × 24** |
| `two-tables-stacked-with-no-gap` | 350 × 7, 370 × 5, 390 × 1 | 358 × 11, 378 × 2 |

The alternation is gone, exactly as the root cause predicted. **358, not 368:** the page's pitch is now read
correctly as 18.40 pt = 368 tw, and then `DocxWriter.java:6599` subtracts `ROW_RUNG_UNDER_TW` (10) from it.
So the slot mean repairs the input and the rung still takes 10 twips off it.

## Google says no. Both documents are worse.

`verify_google.py` against the corpus source, Google Docs export, same slot, same instrument. Control numbers
are the ones this class recorded earlier today on the same engine.

| document | arm | verdict | `n_out` | budget | worst pt | med_dy |
|:--|:--|:--|--:|--:|--:|--:|
| `table-with-no-header-row` | control | 46/47 | **28** | 11 | 3.99 | 0.7 |
| `table-with-no-header-row` | **slot mean** | 46/47 | **108** | 11 | **8.15** | **2.8** |
| `mobile-bill` | control | **47/47 CLEAN** | — | — | — | — |
| `mobile-bill` | **slot mean** | **46/47** | **45** | 6 | **7.4** | **1.9** |

`mobile-bill` is the decisive one: it is clean on the control engine and the patch breaks it. That is a Google
regression on a clean document — the one thing a change may never do — so the patch was reverted without any
further arm. `app/` is clean, the engine is rebuilt at `e2e92d44fae74de4`, the three affected documents are
re-converted on it, and `regress.py --check` passes.

## Why it cannot work, stated as the next run needs it

The XML output of this patch on `table-with-no-header-row` — **358 tw × 26 rows** — is byte-identical in the
row-height dimension to **arm A** in
`FINDINGS/18-DISPLACEMENT-13-REACHABLE-AND-THE-VERDICT-HID-TWO-FAULTS-03DEC-fixer.md`, which was measured in
Google at `n_out` 116. Two independent builds now land on 358 and both are worse than the alternating 350/370.
The mechanism is in that finding's own calibration table: Google lays a declared 350 at 18.40 pt and a
declared 360 at 19.15, so a declaration of 358 lays ~19.0 where the page draws 18.40. **The row's rendered
height is not a function of the declaration alone, and a uniform declaration of any value is worse than the
alternating pair on these documents** (arms A 358 and B 350 both worse, this run's 358 worse again).

So the quantisation is real — the input genuinely alternates — but repairing the input does not repair the
render, because `DocxWriter`'s declaration was calibrated against the dithered input, not the true one.
**Correcting the input requires re-calibrating `ROW_RUNG_UNDER_TW` against it in the same change**, and this
run measured the input half alone.

## What would overturn this

A build that emits the slot mean **and** changes the rung so the declaration for an 18.40 pt page is 350 tw —
the value the file's own calibration (`DocxWriter.java:6557`) records as reproducing 18.40 — measured on
`table-with-no-header-row` and `mobile-bill` in Google, both no worse than control. The two halves were never
measured together and they must be.

## Recorded because it closes a line

This is the fourth measurement today saying a row-height declaration cannot close `18_displacement`:
`18D-ROW-PITCH-NO-DECLARATION-SATISFIES-BOTH-RENDERERS-01DEC`, `TABLE-ROW-PITCH-IS-FLOORED-BY-GOOGLE-8-VARIANTS-28NOV`,
arms A and B, and now the slot mean. The next run should not spend its first twenty minutes on
`rowEdge`/`trHeight` again.

---

# SECOND ARM, SAME SLOT: slot mean **plus** the rung recalibrated. Worse again, and it replicates arm B.

The section above ends by saying the two halves were never measured together. They were, immediately after.

**The build:** the same slot-mean cell geometry, plus `ROW_RUNG_UNDER_TW` changed 10 → 18
(`DocxWriter.java:54`), so a pitch-bound row on an 18.40 pt page declares `368 − 18 = 350` tw — the value
`DocxWriter.java:6557` records as the one Google lays at 18.40 pt. The XML is exactly the intent:

```
table-with-no-header-row   350 × 26   (was 350 × 16, 370 × 10)
mobile-bill                350 × 24   (was 350 × 15, 370 × 9)
```

**The measurement, Google Docs, same instrument, same slot:**

| document | arm | verdict | `n_out` | budget | worst pt | med_dy |
|:--|:--|:--|--:|--:|--:|--:|
| `table-with-no-header-row` | control | 46/47 | 28 | 11 | 3.99 | 0.7 |
| `table-with-no-header-row` | slot mean | 46/47 | 108 | 11 | 8.15 | 2.8 |
| `table-with-no-header-row` | **slot mean + rung 18** | 46/47 | **188** | 11 | **155.7** | −6.1 |
| `mobile-bill` | control | **47/47 CLEAN** | — | — | — | — |
| `mobile-bill` | slot mean | 46/47 | 45 | 6 | 7.4 | 1.9 |
| `mobile-bill` | **slot mean + rung 18** | 46/47 | **96** | 6 | **27.0** | −5.0 |

**188 is arm B's number.** Arm B in
`FINDINGS/18-DISPLACEMENT-13-REACHABLE-AND-THE-VERDICT-HID-TWO-FAULTS-03DEC-fixer.md` was "uniform rows take
the table's minimum pitch", declared 350 × 26, measured `n_out` 188 with worst 137.62. A different build, a
different route to the same declaration, the same 188. That is an independent replication, and it says the
declaration is what decides this — not how the engine arrived at it.

## What this settles

**On these documents the alternating 350/370 pair is better than every uniform declaration tried, at every
rung.** Six declarations have now been measured in Google on `table-with-no-header-row` (350/370 control,
358, 350, and arm A 358, arm B 350, arm C 350-with-true-input) and the control is the best of them at 28.
The reason is in the numbers above: `med_dy` goes **negative** (−6.1, −5.0) as the declaration shrinks, so
the rows move the *other* way — the row is laid by its cell content, and a shorter declaration does not
shorten it, it lets the content drive it and the page collapses upward. `DocxWriter.java:6974` already says
Google lays the row at the content's height; these two arms are the measurement of what happens when you
fight it.

So the input quantisation is real and repairing it is not the lever, and the rung is not the lever either.
**The lever is the cell's content height**, which is the only thing Google is honouring.

Reverted: `app/` clean, engine `e2e92d44fae74de4`, both documents re-converted on it, `regress.py --check`
PASS. Nothing landed.
