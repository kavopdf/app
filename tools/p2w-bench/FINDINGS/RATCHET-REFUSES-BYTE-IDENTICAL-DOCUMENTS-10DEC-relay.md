# The ratchet refuses documents whose .docx did not change - measured 10 Dec 2026, relay run

## What was done

An engine arm was measured and then reverted (the tree is byte-identical to HEAD). The arm and its
numbers are in `LAST-MESSAGE.md`. This file records the thing found while trying to commit it, because
it blocks **every** engine change in this repository right now and it is not about the arm.

## The measurement

Arm: the 400-twip Google reserve was made to apply to every page the Google rewrite touched, not only
to a rewrite that still overruns the paper (`DocxWriter.java`, the `fitReserveTw` block).

Sequence, exactly as run:

1. `corpus-convert.py --force -j 5` - 244 converted in 1.3 min, engine `eb1b18f0fb548481`.
2. `benchmarks/gate.py --budget 250`, three calls - 243 of 243 measured, RANKING.csv published.
   Verdict: `REGRESSION: 1 document(s) worse than baseline` (`326_itr_computation` 4.03 -> 4.61).
3. `regress.py --check` - **REFUSED**, `docx: 7 REGRESSION(S)`:

```
script-mixed-indian-07                       2.80 -> 6.39
374_org_chart                                5.82 -> 15.51
326_itr_computation                          4.03 -> 4.61
76_devanagari_table                          8.10 -> 12.47
two-tables-stacked-with-no-gap               0.77 -> 2.80
302_radiology_report                         1.75 -> 4.62
script-kannada-05                            5.23 -> 8.47
```

## The proof that the arm did not cause them

The engine was reverted to HEAD, rebuilt (`build-engine.sh`, 7 s), and each of the seven documents was
converted twice - once by HEAD's code, once by the arm's code - and the two `word/document.xml` were
hashed:

```
374_org_chart                          HEAD=337a01a466 NEW=337a01a466 same
script-mixed-indian-07                 HEAD=d43bac8677 NEW=d43bac8677 same
76_devanagari_table                    HEAD=6dcdcd3020 NEW=6dcdcd3020 same
two-tables-stacked-with-no-gap         HEAD=b21fe84596 NEW=b21fe84596 same
326_itr_computation                    HEAD=1ca35179f6 NEW=1ca35179f6 same
302_radiology_report                   HEAD=066cbc5f09 NEW=066cbc5f09 same
script-kannada-05                      HEAD=8e5507c7b2 NEW=8e5507c7b2 same
17_three_column_widths_txtpos          HEAD=d79e96b325 NEW=824239b72a CHANGED   <- the only one the arm moves
```

Seven of seven regressions are on bytes the arm never touched. The one document the arm does change,
`17_three_column_widths_txtpos`, is not in the regression list at all: it is page-count-refused in
Google today, so it scores nothing, and the arm takes it from 2 Google pages to 1.

## What that means

`share@5px` for the same `document.xml` read 5.82 in the committed table and 15.51 in this run for
`374_org_chart`, and 1.75 against 4.62 for `302_radiology_report`. A ratchet that compares two
measurements of the same bytes and calls the difference a regression refuses every engine change,
whatever the change does - and it did: this run's arm is byte-neutral on all seven and was still
refused.

Two candidates, and this run did not have the budget to separate them:

* the measurement is not reproducible run to run (the render, the tolerance sweep, or the pod's
  soffice profile), or
* the committed RANKING.csv rows were produced by a path this pod no longer reproduces.

## What the next run should do first

1. Measure the same .docx twice in one run and compare `share@5px`. `p2w.py` has no single-document
   entry point, which is why this run could not do it in the time left; add one
   (`p2w.py --one <name>`) - a tool this pipeline needs and does not have.
2. If the same bytes score differently twice, the ratchet's baseline is unsound and the fix is in the
   instrument, not in the engine. Prove it before changing either.
3. Do not "fix" it by re-stamping the table over an unmeasured engine. `regress.py --stamp` exists and
   using it here would make the gate pass while measuring nothing.

## Not done, and why

The arm was reverted, not landed. `regress.py --check` refuses, and OWNERSHIP.md says a commit may not
land without it passing. Dropping "the one change responsible" was not possible: the change is
provably not responsible.
