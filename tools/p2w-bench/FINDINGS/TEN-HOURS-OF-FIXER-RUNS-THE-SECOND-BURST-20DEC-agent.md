# Ten hours of fixer runs: five attempts in fifteen seconds, and a kept row reverted four times

Measured 20 Dec from TIMELINE.jsonl, the window being 10:00 to 21:00 IST.

    beats      475
    claims       7
    releases     7
    kills        4
    attempts     6      <- inside the window; 18 across the whole day

## Pattern 1: five attempts recorded 14 to 24 seconds apart

The exact gaps between consecutive attempts today:

    02:44:54 -> 02:45:18    +24.3 s
    04:39:26 -> 04:39:50    +24.2 s
    05:28:52 -> 05:29:16    +23.9 s
    11:51:14 -> 11:51:28    +14.2 s
    11:51:28 -> 11:51:44    +16.2 s

**A build alone is 7-8 seconds. Converting the 244-document corpus is about 90 seconds. Measuring it
is longer still.** An attempt is five things: a change in the tree, a build with the corpus converted,
a measurement before and after, a comparison against HEAD, and one line saying why it failed.

**Fourteen seconds cannot hold any of that.** These five records are one look at a document written
down repeatedly, not five attempts, and they spend the record that the next run reads.

## Pattern 2: the same row attacked four and five times

    payslip-label-left-amount-right                5 attempts
    18_displacement                                5
    mutual-fund-statement                          4
    06_rect_paid_stamp_red_transparent             2
    table-across-page-break-repeated-header        1
    59_landscape_mixed_portrait                    1

Three rows absorbed fourteen of the eighteen attempts. The rule already in the brief - three reverts
on one document means take the next row - is not being followed.

## Pattern 3: a KEPT change that was then reverted four times

    10:04:34  18_displacement -> kept
    11:34:35  18_displacement -> reverted
    11:51:14  18_displacement -> reverted
    11:51:28  18_displacement -> reverted
    11:51:44  18_displacement -> reverted

A row recorded `kept` at 10:04 is recorded `reverted` four times an hour later, on the same row.
**Both cannot be true.** Either the 10:04 record was wrong and something was claimed as landed that
did not land, or the four later records re-attacked a closed row and should have been refused.

This matters more than the burst: `kept` is the only outcome the clean count moves on. A kept record
that is not really kept makes every count built on it wrong.

## Pattern 4: four claims killed at zero minutes

    11:00    0.0 min   killed
    14:49    0.5 min   release
    16:03  121.3 min   release
    18:18   60.8 min   release
    19:59   21.5 min   release

The 121-minute run is healthy. The 0.0-minute kill and the 0.5-minute release are the signature of a
run that claimed the slot and found nothing to do with it - and the brief already says a run that
cannot work releases and says why in one line.

## What the fixer must do

1. **Do not record an attempt that did not build and convert.** If the change was not built and the
   corpus not converted, there is no before-and-after number and the row must not be written. Five
   records inside fifteen seconds is the signature of exactly that mistake.
2. **Answer the contradiction on `18_displacement` first.** One line: was the 10:04 kept real, and if
   so why was the row attacked four more times. Until that is settled, every count that treats it as
   landed is wrong.
3. **Three reverts on one row, then move.** `payslip-label-left-amount-right` took five,
   `mutual-fund-statement` four. The next row is not worse work than the sixth attempt on a row that
   has failed five times.
4. **Report the anchor count on any page-count row.** The three Google refusals cleared, so this is
   no longer the open class - but if a page-count row is taken again, the number that matters is
   `wp:anchor`, not the line height.
