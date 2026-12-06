# 59_shape_anchor: the one-check document the 06 Dec finding asked for is NOT the box-in-place class - measured in Google, patch not landed

**07 Dec 2026 · relay fixer slot 01:29 IST · engine `00af61aaa2cdc786` (no engine change) · 1 document
measured in Google with the `_box_in_place` change in the checker · NOT LANDED, REVERTED**

## Why this was tried

`FINDINGS/59-SHAPE-ANCHOR-BOX-IN-PLACE-FALSE-POSITIVE-06DEC-subagent.md` wrote a 42-line acquittal
(`_box_in_place`, called first inside `_box_moved`) and did not land it, because by its own test it made
**no document CLEAN**: the two documents it acquits (`324_loan_amortisation_schedule`,
`bank-statement-5-pages`) fail other checks anyway. It ended with the condition that would change the
answer:

> A document that fails `59_shape_anchor` and nothing else. ... if one of them is a 59, this patch
> finishes it outright, and then it is a fix rather than a charge removed from a document that fails
> anyway.

That document exists. `benchmarks/gverify/` has exactly one: **`79_inr_indian_digit_grouping_table`,
41/42, failing `59_shape_anchor` alone** (measured 06 Dec 19:34 UTC on this engine).

## What was done

The acquittal was re-written from the 06 Dec finding's description (`_same_box` against the render's
shapes first, then the existing size-class test), applied to `verify_google.py` only, and the document
was published and scored in Google with `probe-docx.sh --docx` on the corpus `.docx` this engine already
produced - no rebuild, 19 s end to end.

    GOOGLE   41/42 FAIL
        59_shape_anchor              source=35       render=26

## What it measured

**The patch does not acquit it.** `79`'s conviction is not a source box sitting in its own place: the
page's size-class population falls from **35 shapes on the source to 26 on the render**, which is the
check's real signal - the outline was re-drawn with fewer primitives of that size, not left standing.
`_box_in_place` finds no shape within `ANCHOR_RECT_TOL` of the source's corners, so it changes nothing
here.

That is the answer to the 06 Dec finding's own closing question, and it is negative: **the acquittal is
still worth 0 documents**, and the one 59-only document in the store is a genuine conviction, not the
false positive. The change is reverted; `verify_google.py` is untouched in the tree.

## What the next attempt on this document needs

Not an acquittal. `79_inr_indian_digit_grouping_table` is a table of figures whose Google render draws
**nine fewer shapes of the measured size class** than the PDF - the same "re-primitivised table" shape
`_box_moved` was built to convict, and the engine change it points at is the table-drawing path, not the
check. A candidate must hold both `79` (convicted, correctly) and `324`/`bank-statement-5-pages`
(acquitted) - and only then is a `_box_in_place`-style rule more than a charge removed from documents
that fail anyway.

## Reproduce

    bash tools/p2w-bench/probe-docx.sh 79_inr_indian_digit_grouping_table \
        --docx /scratch/work/p2w/out/79_inr_indian_digit_grouping_table.docx
