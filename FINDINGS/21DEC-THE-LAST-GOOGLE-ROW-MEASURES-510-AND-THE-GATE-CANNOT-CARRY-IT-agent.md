# The last Google row is measured on two byte states, and the gate can carry neither

Run: gverify, 21 Dec 2026 22:27 IST. Stage on arrival: `measure-google`, 243 of 244.
Stage on departure: `measure-google`, 243 of 244. **Nothing was fixed and no engine code was touched.**

## What the last document is

`very-long-single-column-table`, the only document with no Google result on the engine in the tree
(`bd92cc904b0c3beb`). It was measured twice this run, through Drive, on two different byte states of
the same document.

| byte state | bytes | `word/document.xml` | Google | fails | runs out of budget | worst displacement |
|---|---:|---|---:|---|---:|---:|
| 10 Dec committed stage copy | 257157 | `2dde22b3` | 45/47 | 18\_displacement, 44\_header\_footer | 500 | 630.40 pt |
| today's build in `out/` | 257092 | `1ac641e8` | 45/47 | the same two | 510 | 632.30 pt |

The committed record in `benchmarks/gverify/` describes the first row: `docxml 2dde22b3`, 2 failing
checks, `n_out 500`, `worst_dy 630.40`. **Re-rendering the 10 Dec copy today reproduced it exactly** —
45/47, the same two checks, 500, 630.40 — so the row is true for those bytes and Google is behaving
deterministically on them.

## Why the honest number cannot be committed

Writing today's build into the store is refused:

    docx: NO BASELINE very-long-single-column-table  HEAD verdict is on engine bd92cc904b0c3beb /
          document.xml 2dde22b3, which this build does not emit - the new number is the first true
          one, not a regression
    docx: 1 document(s) lose Google fidelity without gaining a check: more runs outside the 4-run
          displacement budget than the committed results had
      very-long-single-column-table  runs out 500 -> 510, worst 630.40 -> 632.30 pt
    REFUSED. This commit would land a regression or an unmeasured engine.

The gate is right by its own rule and cannot be satisfied by the truth here. `displacement_worse()`
compares `HEAD_DISP` against `NOW_DISP` and deliberately does **not** gate on `HEAD_STALE`; its
docstring names this case as a false refusal it errs toward, "visible, named with both numbers, and
investigable". Both numbers are named above.

The document fails `18_displacement` in both byte states, so the rise buys nothing and costs nothing
in check count: 45/47 either way. `18_displacement` passes only when every matched run is inside the
budget, so a document already failing it can lose a great deal and keep its count.

## The second defect, which is the one a fixer should read

**`docxml` in a store row is read from `/scratch/work/p2w/out/`, not from the file that was measured.**
Collected a render of the 10 Dec copy (257157 bytes, `2dde22b3`) while `out/` held today's build, the
row was written with `docxml 1ac641e8` and the numbers `500 / 630.40`. That pairing is false: the
numbers describe `2dde22b3` and the field names `1ac641e8`. A store row can therefore name bytes it
did not measure, and a later reader has no way to tell.

This is the same class as the 20 Dec blocker "`out/` did not hold what the corpus path emits", and it
is why the row was reverted to `HEAD` rather than committed in either state: committing it with
`1ac641e8` would have written the false pairing, and committing it with `2dde22b3` and today's numbers
would have been a lie in the other direction.

## What is not in doubt

* The corpus build is otherwise current: `word/document.xml` in `out/` matches the committed `docxml`
  for **244 of 244** documents, so only this one document's emitted bytes moved.
* The engine stamp did not move with them — both byte states carry `bd92cc904b0c3beb`. An output that
  changes while its stamp does not is the fixer's question, not this cron's.
* Nothing was deleted. The two Google Docs this run created stay in
  `KavoPDF-Test-Outputs`: `very-long-single-column-table` (today's build) and
  `very-long-single-column-table-committed` (the 10 Dec copy).

## The decision this leaves

Whether a row whose committed record was measured on different bytes of the same engine may ever be
written as a regression is a decision, not a measurement. Until it is made, `stage.py` will read
`measure-google`, 243 of 244, and every run that plans will re-measure this one document and hit the
same refusal. The cheap way out is not available and was not taken: no engine code, no gate code, and
no store row was edited by hand.
