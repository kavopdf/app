# The staircase bucket rule: LibreOffice says better by 8.99, Google says worse — measured, both

**04 Dec 2026 · fixer · engine HEAD `ea8e0248` · one arm, measured in both renderers**

## What was believed

`FINDINGS/18-ROW-RUNG-RUNGS-ARE-COARSE-AND-THE-BOX-IS-LIVE-BUT-NOT-LINEAR-04DEC-fixer.md` measured the
laid-height staircase and closed with: *"the remaining construct is a per-row compensation that ramps
across the table."* `DocxWriter.laidTw()` states the law as
`laid_pt = (round(declared_pt / 0.75) + 1) * 0.75`, i.e. a declaration is a member of a 15-twip bucket.

The engine's `ROW_RUNG_UNDER_TW = 10` is a FIXED subtraction, and 10 twips is the right amount only when
the page's pitch is itself a multiple of the bucket. On `table-with-no-header-row` the page's pitch
**alternates 360 tw and 380 tw** (18.0 / 19.0 pt — the whole-point quantisation the 03 Dec agent finding
named). 360 is a bucket; 380 is not (380 / 15 = 25.33). The staircase offers 375 (−5) and 390 (+10), and
`pitch − 10 = 370` picks **390, the farther one**. So the belief was: pick the bucket at or just under the
pitch instead of subtracting a constant, and the tall rows stop being +10 tw.

## What was measured

The rule built and measured this slot (patch in `BUCKET-RULE-04DEC-REVERTED.patch`):

```java
int bucketJ = (int) Math.floor(rowHeightTw / 15.0) - 1;   // largest laid <= the declaration
if (bucketJ >= 1) rowHeightTw = 15 * bucketJ;
```

Read out of the converted `.docx`, `table-with-no-header-row`'s 26 declared row heights:

| | 350 rows | the ten tall rows |
|:--|:--|:--|
| control (HEAD) | 350 × 16 | 370 × 6, 365 × 4 |
| bucket rule | 345 × 16 | 360 × 8, 355 × 2 |

So the tall rows drop from laying 390 to laying 375 — a 15 twip (0.75 pt) gain per tall row, 8 rows.

**LibreOffice (`screen.py`, the `share5` metric):**

    better  table-with-no-header-row   46.58 -> 37.59   -8.99
    9 measured, 6 same, 0 better, 3 worse   -> SCREEN FAIL on the wider set

**Google (probe-docx.sh, same document, same slot, control and arm both built and exported):**

| arm | Google | 18_displacement |
|:--|:--|:--|
| control, HEAD `ea8e0248` | **47/47 PASS** | — |
| bucket rule | **46/47 FAIL** | source=0, render=1 |

## What is now true

**The two renderers moved in OPPOSITE directions on the same change.** LibreOffice said −8.99
share-points, i.e. clearly better; Google said 47/47 → 46/47, i.e. worse. This is not the usual "the proxy
under-reports a Google win". Here the proxy reports a win where Google has a loss.

That matters beyond this arm, because `regress.py --check` gates every commit on `share5`, and `share5` is
a soffice render. An engine change that helps Google and hurts LibreOffice is refused by the gate, and an
engine change that hurts Google and helps LibreOffice — this one — passes it. **The gate is not a
conservative version of the goal; on this axis it is the wrong direction entirely.**

The mechanism is plain once stated: LibreOffice honours `w:trHeight` **literally**, so shortening a
declaration really shortens the row and really moves the text up. Google applies the staircase, so the
same shortening may or may not change the laid height. A declaration chosen to exploit the staircase is
therefore *invisible* to LibreOffice's optimiser and *destructive* to LibreOffice's geometry.

Also refuted, by the same run: my first version of the rule targeted `pitchTwHere` rather than the row's
own declaration. That RAISED rows wherever the pitch stood above the declaration, and it made three clean
documents dirty in LibreOffice — `30_mixed_font_sizes_one_baseline_txtpos` 0.00 → 4.44,
`306_clinical_protocol_synopsis` 1.11 → 4.87, `342_packing_list` 0.00 → 2.08. Targeting the declaration
removed the raising but **did not** remove those three; the regression is the shortening itself, not the
target. Both versions are in the patch file.

## What would prove this wrong

A Google measurement of the same document on the same engine where the bucket rule scores 47/47 or better.
Two independent exports through Drive, control and arm, in one slot, is what this claim rests on; a third
pair would either confirm or overturn it. It is cheap — 13 s and 16 s a probe.

## What the next run should take from this

Do not spend a slot on a per-row declaration ramp measured in `share5`. The measurement has to be Google
or it is measuring a renderer no user opens, and on this construct the two disagree in sign. The row-height
construct is still open — the 03 Dec finding's "the box is live but not linear" stands, and this arm does
not test the box at all.
