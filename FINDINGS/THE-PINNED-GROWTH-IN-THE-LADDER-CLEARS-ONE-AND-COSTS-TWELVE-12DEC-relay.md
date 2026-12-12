# The pinned table growth in the ladder's budget: one refusal cleared, twelve clean documents damaged

**12 Dec 2026 · relay slot 16:13 IST · STAGE A · attempt on `page-count:price-list-right-aligned-amounts`**
**Engine measured `0ea782fb08588fb4` against HEAD `30b5fab92ee3657c` · reverted · Google 20, LibreOffice 7, unchanged**

## What was built

The 14:54 finding's own recommendation, in its own words:

> "on a page the ladder has ALREADY decided to rewrite, charge the table growth the rewrite does not
> pay (`cellGrowTw - gaveTw`) to the rewrite's own sum, so the squeeze factor is computed against
> what Google lays."

Built with `cellUnpaidTw` (`= max(0, cellGrowPinnedTw - cellPaidTw)`), not `cellGrowTw`: `cellGrowTw`
invents 6191 twips on `324_loan_amortisation_schedule`, whose pinned growth is 0 and which Google
renders at its source page count. One new page-scoped number, `ladderBudgetTw =
pageBudgetTw - (autoRewrote ? cellUnpaidTw : 0)`, used by the three places the squeeze ladder reads a
budget, plus the ladder's own `writtenTw >` entry test.

The premise, verified on the tree engine before the change (`-Dp2w.debugBudget=1 -Dp2w.debugFlow=1`),
`320_balance_sheet_statutory`:

```
BUDGET   written=15640 flow=15808 extra=1271 pinned=1814 cellGrow=3507 budget=16836
FOOTERGAP grow=3507 gave=199 auto=15809 budget=16836
AUTOPAGE exact=15640 google=16911 extra=1271 budget=16836 auto=15809
LADDER   budget=16836 unpaid=1814 ladder=15022 auto=15809      <- after the change
```

The rewrite lands the page 1027 twips UNDER the paper, so the ladder never ran at all. That part is
exactly as the finding said.

## What it did, measured through Drive, one round trip per document

| document | unpaid tw | Google before | Google after | verdict |
|:--|--:|--:|--:|:--|
| `price-list-right-aligned-amounts` | 6128 | 2 | **1** | **CLEARED** |
| `bus-timetable-station-left-times-right` | 4224 | 2 | 2 | unchanged |
| `price-list-2col-dense-right-aligned` | 5561 | 2 | 2 | unchanged |
| `itr-computation-with-slab-table` | 1657 | 2 | 2 | unchanged, but page 1 moved 38 -> 43 of the source's 46 lines |
| `320_balance_sheet_statutory` | 1814 | 2 | 2 | unchanged |

The mechanism is real: on `itr` the squeeze returned five of the eight lines that had spilled, and on
`price-list-right` it was enough. It is not enough for three of the four.

## Why it was reverted: the full-corpus measurement, not the page counts

`python3 benchmarks/p2w.py --budget 250` on the changed engine, **82 of 243 documents measured**
(enough to decide; the run was stopped there rather than spend 20 more minutes on a change that was
already refuted). Against the committed table: **17 documents rose, and 12 of them are not refused in
Google at all** - a document Google renders at its source page count is judged on its pixel score, so
those 12 are straight regressions.

| document | share@5 before | after | refused? |
|:--|--:|--:|:--|
| `29_dot_leaders_txtpos` | 0.00 | **43.80** | no |
| `36_embedded_subset_font` | 0.01 | **30.11** | no |
| `13_stamp_non_english` | 0.01 | **27.90** | no |
| `302_radiology_report` | 1.75 | **26.81** | no |
| `10_stamp_as_image` | 15.76 | 40.42 | no |
| `08_two_overlapping_stamps` | 0.90 | 11.24 | no |
| `365_recipe_card` | 14.75 | 23.71 | no |
| `14_stamp_chars_positioned_td` | 6.84 | 14.30 | no |
| `35_four_typefaces_one_page` | 9.53 | 15.97 | no |
| `332_bom_on_drawing` | 10.67 | 14.84 | no |
| `340_bill_of_lading` | 27.66 | 30.19 | no |
| `343_air_waybill` | 5.95 | 7.81 | no |
| `320_balance_sheet_statutory` | 0.00 | 22.27 | yes |
| `330_cad_drawing_sheet` | 7.08 | 12.03 | yes |
| `363_warranty_card` | 7.63 | 10.52 | yes |
| `341_shipping_manifest` | 4.35 | 5.67 | yes |
| `300_prescription_rx` | 4.76 | 5.10 | yes |

One refusal cleared for twelve clean documents damaged, three of them from a clean 0.00-0.01 to 28-44.
That is the trade the user's rule forbids, and it is refused by the gate on its own terms.

**The scope cannot be tightened from inside the writer.** A census with `-Dp2w.debugFlow=1` over all
244 documents shows the change fires on **42 of 244**, and 22 of those are not refused. The set "a
page the ladder rewrote" is not the set "a document Google refuses": a page can overrun in the
writer's model and still be absorbed by a document with slack elsewhere. Any threshold on `unpaid`
that excludes the 22 also excludes four of the five refusals this arm can reach - `300` 927, `330`
654, `341` 1300, `363` 927, `320` 1814 against `29_dot_leaders` (which rose 0 -> 43.80) in the same
range. There is no separating number, so there is no narrower version of this arm to land.

## The premise is also wrong for the document it was built on

`320_balance_sheet_statutory` is not a page that is too tall. Google's page 1 ends at **y = 528.6
with 314 pt of the 842 pt sheet still free**, and page 2 carries 39 words at y = 23.0-70.6: the
signature block. The source places that block at y = 746 by a fixed ~347 pt gap. Google lays the
table **130 pt taller** (528.6 against the source's 399), so the same fixed gap lands the signature
at 875 - past the bottom edge - and it becomes sheet 2. Shrinking line boxes by 5 percent cannot pay
130 pt of table growth, and paying it is not a height problem at all: the block is placed by a
distance from the table, not from the page. **The arm for this document is gap placement: a block
that the source put at the bottom of the sheet should be placed from the bottom of the sheet.**

That is the next lead, and it is a different function from this one.

## What is NOT claimed

No refusal moved: Google **20**, LibreOffice **7**, before and after. Nothing is kept. The tree is
HEAD's, the corpus was reconverted on `30b5fab92ee3657c`, and `regress.py --check` prints PASS.

## The structural finding, which is worth more than the arm

**Every height-compensation arm in this class has the same defect, and it is not the constant it
charges.** The writer cannot tell a document Google refuses from one it does not: the only signals it
has are its own model (`written + extra + pinned` against the paper), and the model is wrong in both
directions. Measured here on 82 of 243 documents: the set of pages the rewrite rewrites is 42
documents wide, and 22 of those documents Google renders at their source page count today. Any arm
that pays Google's extra height - a squeeze, a gap shave, a foot-row shave, a cell-gap shave - moves
ink on those 22 as well, and their pixel score is what the commit gate judges, because they are not
refused.

So the arms that can land in this class are not the ones that compensate height. They are the ones
whose effect on a document that already fits is **zero by construction**:

1. **A construct Google and LibreOffice lay at the same height** - the `lineRule="exact"` defect in
   the other direction. The engine already knows the direction that costs: Google ignores `exact` and
   charges a full line box. The arm that pays nothing on a clean document is one that emits a height
   both renderers agree on, so the model is right for both and nothing has to be compensated.
2. **A block placed from the page edge instead of from the flow** - `320`'s signature block. That is
   a placement defect, and it is only visible once the table above it is the wrong height in Google.
3. **A trailing element with no ink** - an empty paragraph or an empty table row at a page end that
   Google counts as content and LibreOffice does not. Removing it moves no ink in either renderer.

The next run should measure which of the twenty refusals has an empty trailing element before it
builds another height arm, because that is the only one of the three that is free.

## Files

The reverted engine diff is kept at `/scratch/work/DocxWriter-ladder-budget-REFUTED.java` in the run
that measured it; it is three lines against `pageBudgetTw` in the squeeze ladder, and the numbers
above are what it did.
