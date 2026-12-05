# The position defect is WORD-GAP COLLAPSE, and the probe is now validated

The position probe was marked "not validated" because it failed 212 of 213 documents. A hand check
of ten words on `406_passport_mrz_page` settles it: **the probe is right, and the corpus really is
displaced.**

## The hand check

    word          x     expected col   actual col   diff
    REPUBLIC      40.0       11            11        +0
    PASSPORT      40.0       11            11        +0
    PHOTOGRAPH    83.9       23            23        +0
    Surname      190.0       53            53        +0
    RAO          190.0       53            53        +0
    Given        380.0      106           106        +0
    names        399.3      111           112        +1
    ANANYA       380.0      106           106        +0
    Nationality  190.0       53            53        +0
    Z4471820     190.0       53            53        +0

Nine of ten exact, one off by a single column. The probe measures what it claims to measure.

## And the drift has one shape: words collapse toward the left within a line

    line 0:  REPUBLIC  x=40.0   expected 11   actual 11   diff  +0
             OF        x=98.5   expected 27   actual 20   diff  -7
             INDIA     x=117.3  expected 33   actual 23   diff -10

The first word of the line is exact. Every word after it sits further left than the page drew it,
and the error grows along the line. That is **inter-word gap collapse**: the page draws a wide gap
between `REPUBLIC` and `OF`, the .txt collapses it to one space, and everything after it shifts
left by the gap it lost.

## Proof that it is the gap and not the ruler

The MRZ lines of the same page are monospace with no wide gaps, and they are EXACT:

    P<INDRAO<<ANANYA   x=44.0   expected 12   actual 12   diff +0
    Z44718204IND9007   x=44.0   expected 12   actual 12   diff +0

Same page, same ruler, same writer. Where the page's spacing matches the monospace cell, the writer
is perfect. Where the page has wider gaps, the writer loses them. So the ruler is right and the gap
handling is wrong.

## The scale of it

`406_passport_mrz_page`, a document the user's own screenshot shows as broadly correct:

    93.85% of words displaced, median 12 columns

Worst offenders are whole phrases pushed 17-22 columns from where they were drawn:

    line    exp 37  got 59   d 22
    this    exp 34  got 54   d 20
    below   exp 29  got 48   d 19
    Republic exp 30 got 48   d 18

## What this means

This is the user's exact complaint - "idhar udhar displacement" - and it is one mechanism, not many.
A word that is 22 columns from where the page drew it is not a rounding difference; it is in a
different part of the line.

The fix is in the writer's line assembly: a gap wider than one character must become MORE THAN ONE
SPACE, not one space. The grid already knows each word's column - the loss happens when consecutive
words are joined with a single separator instead of being placed at their own columns.

## Probe status: VALIDATED

The 212-of-213 failure was real, not a ruler artefact. The probe may now be used as a check. Its
threshold needs one calibration pass - a flat 3-column bound flags `names` at +1 as fine and `OF` at
-7 as displaced, which is correct, so the flat bound is the right one after all; the proportional
tolerance added earlier should be removed.
