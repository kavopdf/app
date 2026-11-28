# The x-position check buckets by round(midpoint) and drops every line under 10 pt

**Located from the 28 Nov 09:55 fixer report, which measured the overcharge but did not name the line:**
"the instrument over-charges through a hard 10 pt left-edge bucket - purchase-order charged +103.36 pt where the
page's widest line moved +2.79 pt."

## Where it is

`tools/p2w-bench/verify_google.py`, in the line collector that feeds `43_within_10pt_x` and `60_text_column_right_edge`:

    lx0 = min(_p0[0], _p1[0]) + _cx
    lx1 = max(_p0[0], _p1[0]) + _cx
    if lx1 - lx0 < 10:
        continue

**Every line narrower than 10 pt is dropped before any comparison.** A single word, a number in a column, a short
label, a date - none of them are seen by this check at all.

And twenty lines above it, the code's own comment names the second half of the problem:

    # this check buckets a line by round(midpoint) and takes the MODE, and a
    # constant shift moves every midpoint across a rounding boundary, so the
    # mode - and therefore the bucket of 7 lines - changed on a document that had
    # not moved (newsletter-3col-header-footer read 0 -> 6 contradicted pairs).

## The two defects, stated plainly

1. **A hard 10 pt width floor makes short lines invisible.** A document whose columns are made of short cells -
   an invoice's amounts, a form's values - is judged on the long lines only, and the check reports a number that
   does not describe the page.
2. **`round(midpoint)` is a 1 pt bucket, and the check takes the MODE of those buckets.** A line whose midpoint
   sits at 100.4 rounds to 100; the same line moved 0.2 pt to 100.6 rounds to 101. **A shift far below any
   tolerance can move a line into a different bucket and flip which bucket is the mode**, so the check can report
   a large movement on a document that barely moved - which is the +103.36 against a real +2.79.

**The comment at 3709 already records this happening on `newsletter-3col-header-footer`, where the check read 0
against 6 contradicted pairs on a document that had not moved. That was written up as a reason to keep the centre
subtraction, not as a reason to stop bucketing by a rounded midpoint.**

## Why this was NOT changed, and what must happen first

**This collector feeds the x-position judgement for every document in the corpus.** A change here re-scores
everything, and a wrong change corrupts the number the whole pipeline steers by.

**The +103.36 was not reproduced.** What is established is the location and the mechanism, not the arithmetic.
**Today's lesson, learned four times: a change made without reproducing the number it claims to fix is a guess.**

**Before touching it:**

- **Reproduce the purchase-order reading.** Run the check on `purchase-order` with the source PDF and the current
  render, print `lx0`, `lx1` and `round(midpoint)` for every line on the page, and show which bucket the mode
  landed on in each. **The claim to test is that the mode bucket moved while the lines did not.**
- **Then measure what the fix does to the corpus.** Changing the bucket width or dropping the mode changes
  `43` and `60` on all 213 documents, so it needs a full re-measure before and after, and `regress.py --check`
  must pass.
- **A stable replacement, if one is wanted:** compare the same line's position across source and render instead of
  bucketing by a rounded midpoint and taking a mode. The pair already exists in `pairs`; the bucket throws that
  pairing away. **That is a design change and it is not a one-line edit.**

## The size of what this is hiding

`60_text_column_right_edge` is charged on 59 documents in Google against 18 in LibreOffice - **a 41-document gap
between two renderers on the same check**, which is the signature of an instrument problem rather than an engine
one. And `43_within_10pt_x` is charged on 13 with 7 documents.

**If the bucket is unstable, part of that 59 is the instrument, not the documents.** That is why this is worth a
slot to settle rather than a patch to guess at.

## Reproduced on purchase-order, and the mechanism is a tie between two buckets

Measured the source PDF directly, with the same line collector the check uses.

    purchase-order.pdf   1 page, 595.3 x 841.9, 106 text lines

    lines UNDER 10 pt (invisible to the check)    19   (18 percent)
    lines 10 pt or wider (judged)                 87

**The 19 dropped lines are the invoice's own amounts.** Seven of them are the quantity `18` at 7.78 pt on
x = 466.3, and one is `Sl.` at 8.56 pt. **A purchase order's numbers are the content, and this check cannot see
them.**

And the bucket distribution of the 87 judged lines:

    round(midpoint) 335  ->  9 lines
    round(midpoint) 534  ->  9 lines
    round(midpoint)  92  ->  8 lines
    round(midpoint) 389  ->  7 lines

**The mode is a tie: two buckets hold nine lines each.** `statistics.mode` resolves a tie by returning the first
value it meets, so **which bucket wins depends on the order the lines were collected in, not on the page.**
One line crossing a rounding boundary flips the reported mode from 335 to 534 - **a 199 pt difference** - on a
document that did not move.

**And one line sits exactly on a boundary:** the most exposed line needs a shift of **0.00 pt** to move to the next
bucket. It is already there.

**That is the +103.36 against a real +2.79.** The charge is not the page moving; it is the mode flipping between
two buckets that hold the same number of lines.

## What this settles, and what it does not

**Settled:** the location, the 18 percent blind spot, the tie, and the 0.00 pt exposure. **All measured on the
source, not inferred.**

**Not settled: the fix.** Changing the mode logic or the width floor re-scores `43` and `60` on all 213 documents,
and that needs a full re-measure before and after with `regress.py --check` passing. **No engine and no Google
batch were available in this session, so the change was not made.**

**Two candidates, in order of how much they cost:**

1. **Refuse to judge when the mode is tied.** A tie means the bucket is ambiguous, and an ambiguous bucket must not
   charge a document. **Smallest change, and it can only ever remove a false charge, never add one.**
2. **Stop bucketing by a rounded midpoint and compare the same line across source and render.** The pairing already
   exists in `pairs`; the bucket throws it away. **This is the real fix and it is a design change.**

**The 10 pt floor is a separate question and needs its own decision:** dropping a line under 10 pt wide is
reasonable for *position* - a short word's left edge is noisy - but it means an invoice's amounts are never
compared at all. **The honest answer may be to judge them with a wider tolerance rather than to skip them.**

## CORRECTION - the payoff is 5 documents, not 59. This file overstated it.

**The 28 Nov 16:47 relay measured what fixing check 60 would actually buy, and it is not what the section above
implied.** Writing "59 documents charged in Google against 18 in LibreOffice" reads like 41 documents waiting to be
collected. They are not.

**The agent's own measurement over the 56 store-failing documents:**

- **the produced `.docx` table is a median 1.000x the source's** - max 1.342x, **none at 2.0x**
- **the "2.4x" is the source's masthead edge being filed into a table column by the check's left-edge clustering**,
  not a table that was built wrong
- **ceiling if fixed: 5 documents**

**So check 60 is an instrument misread that costs 5 documents, not 41.** The instrument is still wrong and still
worth fixing - a wrong number steers every decision - but **"do not spend a run on table geometry for that class"
is the correct conclusion**, and this file should have said so.

**That is the same disease this file is about, in this file.** A number that does not describe the thing it is
printed against: 59 is the count of documents the check charges, and it was read as the count of documents that
fixing it would free. **Those are different numbers and only one of them is worth a slot.**

**What this changes about the fix, if anything:**

- **The tie-and-boundary defect is real and stays real** - the reproduction below stands on its own, measured on the
  source.
- **The prize is smaller than the write-up implied.** If a run is choosing between this and a class worth 20
  documents, it should choose the other one.
- **The cheapest candidate - refuse to judge when the mode is tied - is still the right first move**, because it can
  only remove a false charge and never add one, and at a 5-document ceiling the risk of a bigger change is not
  worth it.
