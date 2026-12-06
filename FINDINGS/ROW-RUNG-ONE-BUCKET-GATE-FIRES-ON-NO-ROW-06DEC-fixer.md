# THE ROW RUNG'S ONE-BUCKET GATE FIRES ON NO ROW OF THE CORPUS - IT IS IDENTICAL TO SETTING THE RUNG TO 0, AND THE THREE LIBREOFFICE REGRESSIONS SURVIVE

06 Dec, fixer slot 15:57. Engine `ebbffd9f` (HEAD). Measured on this pod, with the corpus
converted and `regress.py --check` PASSing before the change.

## What was measured, and what it says

`FINDINGS/ROW-RUNG-IS-THE-15NOV-REGRESSION-06DEC-fixer.md` measured `ROW_RUNG_UNDER_TW = 10 -> 0`
on all 239 scored documents: **51 better, 166 same, 20 worse**, mean share5 6.55 -> 4.28. The eight
worst 15 Nov regressions return to their baseline values exactly. It could not land because 20 got
worse.

`FINDINGS/ROW-RUNG-ONE-BUCKET-PREDICATE-NOTES-06DEC-agent.md` proposed the narrowing the finding
asked for: take the rung only where the row's declaration sits **one laid bucket** over the page's
own pitch -

    boolean rungOneBucketOver = pitchTwHere > 0
            && laidTw(rowHeightTw) - laidTw(pitchTwHere) == 15;

That patch was applied (`FINDINGS/ROW-RUNG-ONE-BUCKET-PREDICATE-06DEC-agent.patch`, applies clean
at 6747), the engine compiled, and the 11 documents that decide the question were converted on both
arms and scored with `benchmarks/p2w.py`'s own `render()` + `position()` - the same instrument that
produced RANKING.csv. Arm A is the HEAD `.docx` in `/scratch/work/p2w/out`, arm B the patched
`.docx`, both rendered by the same soffice, one document per row below.

    document                                 HEAD_s5  gated_s5    delta   max_pt(B)
    table-with-no-header-row                   46.58      0.61   -45.97     11.5
    boq-tender-bill-of-quantities              41.48      0.63   -40.85     13.0
    very-long-single-column-table              37.08      2.26   -34.82      5.8
    balance-sheet-and-profit-loss              34.66      0.17   -34.49      6.7
    electricity-bill                           36.78      1.33   -35.45     14.4
    salary-slip-factory-wages                  35.15      0.73   -34.42      8.2
    table-across-page-break-repeated-header    22.51      0.29   -22.22     12.0
    mutual-fund-statement                      14.31      0.12   -14.19      5.8
    71_invoice_space_aligned_no_rules          14.32     25.27   +10.95      9.1
    03_stamp_vertical_90deg                    23.28     26.15    +2.87      7.2
    table-inside-two-column-page               30.72     35.87    +5.15     21.6

    compared 11   better 8   same 0   worse 3
    mean share5  30.62 -> 8.49  (-72.3%)

**Those are the zero-rung numbers on every one of the 11 documents, to the second decimal.** The
gate did not release a single regression, because it did not keep a single rung.

## Why: the premise is false on the corpus, measured on the rows themselves

The engine was instrumented at the gate (`-Dp2w.rungdbg=1`) to print, for every table row that
reaches it, `laidTw(decl) - laidTw(pitch)`, and each of the 11 documents was converted on its own so
every line is attributable to one document:

    ALL laidDiff histogram: {0: 365}
    total rows 365

    table-with-no-header-row                 {'0': 26}
    boq-tender-bill-of-quantities            {'0': 26}
    very-long-single-column-table            {'0': 99}
    balance-sheet-and-profit-loss            {'0': 47}
    electricity-bill                         {'0': 23}
    salary-slip-factory-wages                {'0': 23}
    table-across-page-break-repeated-heade   {'0': 45}
    mutual-fund-statement                    {'0': 31}
    71_invoice_space_aligned_no_rules        {'0': 14}
    03_stamp_vertical_90deg                  {'0': 19}
    table-inside-two-column-page             {'0': 12}

**365 rows, 365 of them at `laidDiff = 0`.** Not one row is one bucket over the pitch, so
`rungOneBucketOver` is false on every row of every document, and the gate degenerates to "the rung
never fires" - which is `ROW_RUNG_UNDER_TW = 0`. The notes predicted the gate would be "strictly
weaker than setting the rung to 0"; measured, on this corpus it is not weaker, it is **equal**, and
that is the same 8-better/3-worse trade the zero-rung arm made.

The same histogram explains the regression itself. The rung's own justification is that Google lays
a declaration one bucket above itself, so a row declared at the pitch lays one bucket over and the
rung pulls it back. But **the declaration already sits in the pitch's own bucket on every row we
measured** (`laidDiff = 0`, i.e. the writer declares the height the page drew). There is nothing
for the rung to correct, and its 10 twips come straight out of a row that was already right - which
is exactly the 26 rows x 0.5 pt = 13 pt the finding measured on `table-with-no-header-row`.

So the rung is not mis-gated. **On these documents it is unfounded**: the condition it was written
for does not occur in the corpus, and it fires anyway because its predicate is only
`pitchBinds && footRoom`.

## Why it is not landed

Rule 3, "no document gets worse", is not met: 3 of the 11 regress on the same instrument, by
+2.87 to +10.95 share5 points. That is the identical three the zero-rung arm regressed, so the
gate bought nothing on the other side either. Committing it would be committing a change whose
only difference from a refuted one is a predicate that never fires.

## What the next attempt should attack - the number, not the predicate

The 3 regressions are not rows that need the rung; they are documents where removing 0.5 pt per row
*helps* LibreOffice. The question that decides it is not "which rows take the rung" but **"which
documents does Google lay on the staircase at all"** - the rung exists for Google, and `share5` is a
LibreOffice number that the project's own `FINDINGS/BUCKET-RULE-04DEC-...` records as moving in the
opposite direction on this construct. The measurement that settles it is one Google export of
`71_invoice_space_aligned_no_rules` and `03_stamp_vertical_90deg` on both arms, not another
predicate.

    row-rung attempt 1  the one-bucket gate       0 of 365 rows fire   = zero rung, 3 regress
    row-rung attempt 2  needs Google, not LibreOffice

## Reproduce

    git apply FINDINGS/ROW-RUNG-ONE-BUCKET-PREDICATE-06DEC-agent.patch
    # compile app/src/main/java + tools/engine-verify/{ConvertAll,ConvertOne}.java into out/
    java -cp out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar \
         ConvertAll /scratch/work/target /scratch/work/p2w/out-rung
    python3 /scratch/work/ab.py /scratch/work/p2w/out /scratch/work/p2w/out-rung rung1 <names>

The tree was restored to clean (`git checkout -- app/src/main/java/.../DocxWriter.java`); nothing
engine-side from this attempt is committed.
