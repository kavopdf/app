# share@5px is inverted in both the report and the gate. The "84 regressions" were 84 improvements.

Found 1 Dec while chasing a regression the user reported. **There was no regression.** The report and the
gate both read the metric backwards.

## The proof, from RANKING.csv itself

| rank band | mean share5 |
|---|---:|
| 1-50 (best) | **28.42** |
| 164-213 (worst) | **0.00** |

`041122-Account_Opening_Form` is rank **1** on **98.65**. `412_page_labels_roman` is rank **213** on **0.0**.
`read_rank()` returns the column unchanged. **The best document carries the highest number.**

`share@5px` is the share of ink that lands within 5 px of where it belongs. 100 % means all of it is in the
right place. **So a RISE is an improvement and a DROP is a regression.**

## What both tools did instead

```python
# cronreport.py:364-365, before
improved = ... if v < base[k] - 0.005     # a DROP counted as improved
worse    = ... if v > base[k] + 0.005     # a RISE counted as worse
```

```python
# regress.py:324,326 - still there
if pv is not None and c > pv + 1e-9:      # a RISE flagged as a regression
elif b is not None and c > b + 1e-9 ...   # same
```

**Consequence in the report:** 84 documents that improved were printed under LOOK as *"Regressions are a
defect, not a result"*, headed by `table-with-no-header-row 0.61 -> 47.48` - which is a document going from
0.6 % of its ink in the right place to 47 % of it. The headline said `-23.5% closer` because `gain` was
computed `(base - now)`, negative when the corpus improves.

**Consequence in the gate, and this is the serious one:** the ratchet cannot see a real regression. A
document whose share5 **falls** passes, because the comparison asks whether it rose. Proven on a copy of the
tree: `041122-Account_Opening_Form` set from 98.65 to 2.00 - the worst possible change - and
`regress.py --check` printed PASS with `docx_regressions()` returning `[]` while `cur=2.0`, `base=98.65`,
`prev=98.65` were all correctly in hand.

## What was fixed here, and what was not

**Fixed: `cronreport.py`.** Direction corrected in both comparisons, `gain` corrected to `(now - base)`, the
table's sign corrected with it, and the row label changed from "any fall" to "share@5 rose". The live render
now reads `The corpus is 23.5% closer` against a table that says `+23.48%`, with **84 improved and 47
regressed** instead of the other way round.

**NOT fixed: `regress.py`.** Flipping its ratchet changes which documents the gate considers debt, which
changes whether the tree passes, which is exactly the kind of change that must not land without the
full-corpus check. **It is left for a run that can pay for that measurement.** Until then the gate cannot
refuse a share5 regression.

## What this means for the work in front of the fixer

**The 84-document "regression" in HANDOFF.json is not a regression.** `table-with-no-header-row` at 0.61
means 0.6 % of its ink was in the right place; at 47.48 it means 47 %. **There is nothing to undo.**

**The real question is the 47 documents whose share5 fell**, and the gate has been letting those through for
as long as the comparison has been inverted.
