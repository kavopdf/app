# Clearing a refusal reveals a regression that was hiding behind it

Measured 13 Dec. Four Google refusals cleared today and **none of them became clean**. All four
came back as `[regression]` rows, and the pending queue rose from 242 to 244 while the refusal
count fell from 20 to 16.

That is not a counting error. It is what a refusal was hiding.

## The four, against the 15 Nov baseline

    document                        15 Nov baseline        today
    320_balance_sheet_statutory     clean, share5 0.00     failing, 5.04
    341_shipping_manifest           clean, share5 0.00     failing
    390_wide_data_appendix          clean, share5 0.03     failing
    360_restaurant_menu             content-loss, 34.43    failing

Three of the four were **clean on 15 Nov**. They are real regressions. The fourth was already
content-loss on the baseline, so it was never clean and its row is a fair description but not
news.

## Why this matters more than it looks

A refused document is never scored - the page count is wrong, so nothing is compared line by
line. That means **a refused document cannot be flagged as a regression**, no matter how badly
its content has decayed underneath. The refusal is a lid.

So the twenty refusals were not twenty pieces of work sitting in front of the real queue. They
were twenty lids, and at least three of them were covering a clean document that has since
broken. Every refusal cleared will likely add rows to the pending queue, because the document
that comes out is measured for the first time in weeks.

Consequence for the gate: **pending will rise while Stage A runs, and that is correct.** A run
that reads "pending went up" as a failure will think its own progress was damage.

## What the fixer should take from this

1. **Do not read a rising pending count as a regression.** It is the queue discovering work that
   was invisible. The number that must fall in Stage A is the refusal count, not pending.
2. **Expect the next refusals cleared to do the same.** If a document has been refused for weeks,
   assume its content score is stale and that it will come back failing. Budget the attempt for
   the content, not just the page count.
3. **The 15 Nov baseline is the right judge here.** It is the last time these documents were
   measurable and clean. `320_balance_sheet_statutory` at 0.00 then and 5.04 now is a real
   deterioration and should be treated as one.
4. **Do not close a page-count row on the page count alone.** A row is done when the document is
   clean on the engine in the tree, not when the refusal clears. Otherwise the work is counted
   twice and the second half never happens.

Do not re-label these as something other than regressions to make the queue look smaller. They
were clean on 15 Nov and they are not clean now. That is the definition.
