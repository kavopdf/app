# Owner instruction, 14 Dec: if the refusals stall, work the pending 54

The owner's words, and they are an instruction, not a suggestion:

> "agar abhi 23 refusal fix nhi ho raha hai toh 54 pending par hee kaam kar lo kam se kam pending
> kaam toh khatam hoga"

This narrows STAGE A. It does not delete it.

## What changes

STAGE A stays first while it is moving. But a run that has spent its slot on the refused documents
and landed nothing must **stop re-attempting them and take the pending list instead**. A run that
records the same four documents reverting for the sixth hour is not doing STAGE A - it is holding
the slot while the queue behind it stands still.

## What to do

1. **Try STAGE A first.** The 16 Google and 7 LibreOffice refusals are still the first job.
2. **If your attempts revert and nothing clears, switch to pending.** Take rows from
   `python3 tools/p2w-bench/pending.py` in the order it prints. The gate's own count is 54 - that is
   the number that blocks, not the 261 the report shows.
3. **Close them properly.** A pending row closes when its check passes on the corpus, or when
   `skip.py` records it as attempted to its limit. Not when a run says it looked at it.
4. **Say which you did.** One line per run: refusals cleared, or pending rows closed. A run that
   did neither says so.

## Why the owner asked

Measured 14 Dec: 23 attempts in the day, 18 reverted, 4 lead, 1 kept, and 0 documents became clean.
Three days at 13 clean. The refused documents have absorbed every attempt and returned nothing,
while 54 actionable rows sit behind them. A queue that cannot move must not block the queue that can.
