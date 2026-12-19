# GOOGLE CHARGES `w:line` EXACT AT 1.7-1.82x ON THE SPACER CONSTRUCT, NOT AT 21.6%

**20 Dec, fixer. Six Google renders, one full corpus pass, one change built and reverted.**
The number this pipeline has been compensating against for three weeks is wrong by an order of
magnitude, and it is wrong in the direction that made every compensation an over-payment.

---

## 1. The claim in the engine, quoted

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, at the spacer emitter:

> Google lays an exact line box at 2.5873 * max(L/240, 0.06) pt for a declaration of L/20 pt -
> **21.6 %** of what is asked, so a gap carried by `w:line` alone is a gap the reader never draws
> and every block under the table sits high by 0.784 * G.

and the constant:

```java
/** The share of a table gap moved from w:line (Google draws 21.6 %) into w:before (1:1). */
private static final float SPACER_SPEND_FRAC = 0.70f;
```

The 21.6 % figure is from `68_journal_wide_table_spanning`, 22 Nov. It is not the spacer's law.

## 2. The measurement that refutes it

Dose-response on `362_price_list_dense`, spacer `w:before=212 w:line=92` (15.2 pt declared), one
Drive render per arm through `probe-docx.sh`, instrument `verify_google.py`:

| arm | bytes changed | med_dy | n_out of 257 | worst_pt |
|---|---|---:|---:|---:|
| HEAD (frac 0.70) | - | **+16.2** | 254 | 16.2 |
| control, re-uploaded unchanged | none | **+16.2** | 254 | 16.2 |
| spacer set to zero (`before=0 line=1`) | spacer only | **-2.2** | 254 | 7.3 |
| all in `w:before` (`before=304 line=1`) | spacer only | **+13.0** | 254 | 13.0 |

The control reproduces the committed store to the decimal, so the instrument is faithful.

Two equations, two unknowns. `before` is honoured 1:1 (the +13.0 was predicted from that before the
render). Then:

* zeroing the spacer moved the table **18.38 pt** for a 15.2 pt declaration;
* `w:before` accounted for 10.6 of it;
* so `w:line` delivered **7.8 pt for a 4.6 pt declaration = 1.70x**.

## 3. The second document agrees to the twip

`59_landscape_mixed_portrait` page 2 (the landscape sheet), spacer `w:before=272 w:line=118`,
19.5 pt declared. Google charges 13.60 (before, 1:1) + 10.76 (line) = **24.36 pt**.

Moving the whole 390 twips into `w:before` raised the table by **4.86 pt** - which is exactly
24.36 - 19.50. Measured through Drive on the hand-edited bytes, then again through the built engine:

| | med_dy | n_out of 39 | worst_over_tolerance |
|---|---:|---:|---:|
| HEAD | 6.1 | 38 | 3.57 |
| hand-edited all-before | 1.3 | 12 | 1.84 |
| built engine, frac 1.00 | **1.2** | **12** | **1.83** |

`10.76 / 5.9 = 1.82x`. Two documents, two different declared values, same law.

## 4. What the law means

Google charge for a spacer = `before + 1.76 * line` (1.70 and 1.82 measured; 1.76 is the midpoint).
Every twip left in `w:line` is **extra** height, 0.76 pt per 20 twips. The old 0.70 left 30 % of
every gap there, so the compensation added space instead of removing it.

**There is no partial fix.** Solving for a split that makes Google charge the declaration while
LibreOffice keeps `before + line` constant:

```
before' + line' = before + line        (reader-neutral)
before' + 1.76 line' = before + line   (Google-neutral)
=> 0.76 line' = 0  =>  line' = 0
```

The fraction is all-or-nothing: 1.00 or the over-charge stays.

## 5. The change was built, measured on the full corpus, and REVERTED

`SPACER_SPEND_FRAC = 1.00f`, built, corpus converted (244), **243 of 243 re-scored on engine
`65f09ffcee4c1ab5`**, `rank.py` published, `regress.py --check` run.

It is a real win. LibreOffice clean count **62 -> 82**. 144 documents carry the construct and the
mean over-charge removed is **9.62 pt**. The row it was taken for improved as measured above.

**It is reverted, and not frozen, justified or paid down later.** One document got worse:

| document | check | before | after |
|---|---|---:|---:|
| `table-across-page-break-repeated-header` | share5 | **2.01** | **32.40** |
| | median_pt | 1.44 | 3.36 |
| | worst page | 3 | 2 |

Cause: **Word and LibreOffice suppress `w:before` at the top of a page; Google honours it.** On a
spacer that starts a page, moving the whole gap into `w:before` removes the gap from the LibreOffice
leg entirely and a block moves up a sheet. That is a real regression of a real user-visible kind.

**The narrowing was attempted and refuted in the same run.** A guard on
`ctx.newPage || ctx.flowY < 0f` in the spacer emitter - "does this spacer start its page" - does not
fire for that document: the emitted bytes for it were **unchanged** (`before=243 line=1`). The page
top is decided by the renderer, not knowable from the writer's model. Combined with §4 (no partial
fraction exists), the change cannot be landed safely from inside the writer.

Tree reverted byte-identical to HEAD, corpus reconverted on `76ea28c21e01ef34`,
`regress.py --check` **PASS**. Patch kept at
`tools/p2w-bench/PATCHES/SPACER-SPEND-FRAC-1.00-20DEC-unlanded.patch` and pushed to branch
`spacer-spend-frac-20dec`.

## 6. What the next run should do with this

* **Do not spend another slot on `SPACER_SPEND_FRAC`.** The value is right; the construct is blocked
  by the page-top asymmetry, not by the constant.
* **The real fix is the asymmetry itself**, and it is now a named, measured target: a spacer that
  starts a page cannot use `w:before`. It needs a construct that both renderers lay identically at a
  page top - and `w:before` is not it. That is one problem, not 144.
* **Correct the 21.6 % figure wherever it is quoted.** It is a different construct's law. Any arm
  built on it has been building on a number 8x too small.
* **`18_displacement` is not one defect.** Of 231 failing documents, 217 fail it and **49 fail only
  it** - the cheapest work on the board. But the offset across those 49 is **not** explained by the
  spacer declaration: regressing med_dy on the first spacer's `before`/`line` across the 33 that
  carry the pattern gives R² **0.006-0.035**, with a **+13 pt intercept**. A ~13 pt page-level
  offset survives after the spacer is accounted for. Find that before fitting another constant.
* **LibreOffice is not a proxy for this class on these documents.** Measured this run on three of
  the 49 through `probe-lo.py`: `362_price_list_dense` share5 **0.07**,
  `325_demat_holdings_statement` **0.55**, `table-with-merged-cells` **0.72**. LibreOffice renders
  them clean while Google offsets the whole page 14-16 pt. An arm tuned on the LibreOffice leg will
  read as perfect and change nothing the user sees.

## 7. The refutation that came with it

The 19 Dec handoff said: *"Fit the charge to benchmarks/gverify/\*.json displacement.med_dy for all
244 before building again."* Done, this run, and **it is a units error**: the "12.3 pt per LINE
against Google's 6.25 pt" comparison puts a per-line charge against a per-document median. Fitting
`med_dy` on line count across 212 documents gives slope **-0.017 +/- 0.016 pt/line, R² 0.0057** -
no relationship. There is no per-line constant to fit, and a fourth constant guessed from that
instruction would have been the fourth to be reverted.

---

**Numbers in this file came from:** `probe-docx.sh` (6 Drive renders), `probe-lo.py`,
`benchmarks/gverify/*.json`, `benchmarks/RANKING.csv` (HEAD and republished),
`regress.py --check`, `rank.py`, `census` in `p2w.py`. The control arm is what makes the first table
usable: the same bytes uploaded twice, the same +16.2 both times.
