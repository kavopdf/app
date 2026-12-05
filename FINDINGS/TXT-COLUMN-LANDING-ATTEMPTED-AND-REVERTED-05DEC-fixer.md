# The column fix was landed, then reverted - and the gate that should have stopped it does not exist

**05 Dec, 19:55 slot.** The queue said *land it*. It was landed as `87aebf72` and reverted as `88a469f6`
forty minutes later, because a measurement the commit gate does not run showed it makes documents worse.

This file exists so the next run does not repeat the landing.

## What the queue said, and what is true

    queue (MASTER-HANDOFF / this slot's prompt)
        FINDINGS/TXT-COLUMN-REORDER-FIXED-05DEC-agent.patch   184 lines, applies clean
        "Land this first. It is finished and measured."
        measured: journal-2col 9,57,9,57 -> 9,9,9,9,9,9,9,9 ; 66_two_col fixed
                  09_stamp diff 0 ; 361_catalogue still a grid ; 30-doc regression 0/29/0

    true, and unchanged
        all of that reproduces exactly. Applied clean, rebuilt in 38 s, and the indent sequences
        are 9,9,9,9,9,9,9,9,9,9,9,9 and 10,10,10,10,10,10,10,10,10,10.

    also true, and the reason it cannot land
        the patch SPLITS A SPANNING RUNNING HEAD on every two-column page that has one.

## The measurement that decides it

`tools/p2w-bench/txt-gate/gate_metrics.py --one <pdf> <txt>` - the row-integrity metric the project
already records (8,465 of 9,572 rows, 88.4 %). Before = HEAD engine, after = patched engine, same
corpus, same day, only these five documents converted on each.

    journal-2col-with-footnotes        rows_intact 45 -> 44   (78.9 % -> 77.2 %)
    66_two_col_footnotes_bottom        rows_intact 13 -> 11   (61.9 % -> 52.4 %)
    61_two_col_abstract_spanning       rows_intact 20 -> 19   (69.0 % -> 65.5 %)
    09_stamp_font_not_embedded         byte-identical
    361_product_catalogue_grid         byte-identical

A row is intact when the words that share a baseline appear contiguously inside one `.txt` line.

## The cause, in the file itself

    BEFORE   line 0   JOURNAL OF DOCUMENT ENGINEERING ... VOL. 41, NO. 2, PP. 118-131, 2026
    AFTER    line 0   JOURNAL OF DOCUMENT ENGINEERING
             line 64                                                          VOL. 41, NO. 2, PP. 118-131, 2026

The running head spans the gutter. `pageOrderByColumn` emits "the whole left column, then the whole
right column", so a line that starts left of the gutter and ends right of it is cut in two and its
right half is pushed 64 lines down the page. The same happens to the footer and signature block on
`66_two_col_footnotes_bottom` (new broken rows at y=740.0 and y=805.9) and to the footer on
`61_two_col_abstract_spanning` (y=805.9).

**This is not a threshold.** No value of the 10-line floor, the 10 % gap test, the prose test or the
modal edge changes it, because every one of those guards admits the page and then the reorder splits
the spanning line. It needs a barrier: a line whose x-extent crosses the gutter must be emitted in
natural order and must terminate the column run on both sides of it.

## Why the commit gate passed a regression

    python3 tools/p2w-bench/regress.py --check
        engine fingerprint : cabd75c541285d19
        txt : no document worse than baseline
        PASS - nothing got worse in the .txt only, and the table matches this engine.

That is not a bug in `regress.py` - it compares `failed_ids` across the twelve `verify_txt` checks,
and **none of the twelve charges row integrity**. The patched and unpatched `.txt` have identical
`failed_ids` on all 244 documents (better 0, same 244, worse 0), so the gate has nothing to object to.

    regress.py --check            charges the 12 checks          -> PASS on this patch
    txt-gate/regress-txt-gate.sh  charges rows_intact, t02, t08, -> the instrument that sees it
                                  t13, pushed

`regress-txt-gate.sh` is documented as "the gate a change to `TxtWriter` must pass" and it is **not
wired into the commit hook**. That is the hole. A `TxtWriter` change can land on `regress.py`'s PASS
while splitting every running head in the corpus.

## What this slot did about it

    committed   87aebf72  txt: column-interleaving fix - gutter needs lines on both sides, floor of 10
    reverted    88a469f6  Revert "txt: column-interleaving fix ..."
    tree        back at HEAD, engine rebuilt, fingerprint ef0f3dc7d378f4bb, regress.py --check PASS
    ATTEMPTS    TXT_COLUMN_REORDER keeps its skipped state; the landing attempt is appended to its
                history with these numbers

## For the next run - the two real items

1. **The barrier.** In `pageOrderByColumn`, before the split: a line whose left edge is left of the
   gutter AND whose right edge is right of it is a spanning line. Emit it in natural order and do not
   let the reorder move it. Then re-measure `rows_intact` on the five documents above - the target is
   45/13/20 back, i.e. no document below its HEAD value.
2. **The gate.** `regress.py --check` cannot see a row regression. Either wire `regress-txt-gate.sh`
   into `postcommit-gate.sh` for `TxtWriter` diffs, or teach `regress.py` to compare `rows_intact`.
   Until one of those exists, every future `TxtWriter` landing is judged by an instrument that is
   blind to the exact defect this patch has.
