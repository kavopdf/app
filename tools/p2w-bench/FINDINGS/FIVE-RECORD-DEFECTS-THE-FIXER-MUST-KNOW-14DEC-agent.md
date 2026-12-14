# Five record defects the fixer must know

Measured 14 Dec from TIMELINE.jsonl, RUN-HISTORY.json, pending.py and the attempt rows. None of
these is an engine fault. Every one of them makes the record lie about work that was done, which is
why three days of reports read as "nothing happened" while 15 attempts a day were being made.

## 1. Attempts are recorded with no document in their name

    attempt 00_page_count -> reverted
    attempt 00_page_count -> lead

`00_page_count` is not a document. The correct shape is in the same timeline a few lines away:

    attempt page-count:59_landscape_mixed_portrait -> reverted

So some writer stamps the class label into the document slot. The cost is not cosmetic: from the
record nobody can tell which document an attempt touched, so the next run cannot avoid repeating it
and the report cannot say what improved. **Fix the writer, and never pass `--class 00_page_count`.**
If a class has no document, the attempt is not an attempt - it is a probe, and it belongs in the
finding, not in ATTEMPTS.json.

## 2. The archive is five runs behind

    claims on TIMELINE.jsonl for 14 Dec     9
    runs in RUN-HISTORY.json for 14 Dec     4

Five occupancies ended and were never archived. Yesterday the same file held one run seven times,
which is the opposite fault and was fixed in `256126fc1`; this is the mirror - a run that ends
without being written at all. A run that is not archived cannot be counted, so every "runs today"
number is low.

## 3. A twelve-second run recorded two attempts

    14 Dec 06:22 -> 06:23   dur 0.2 min   attempts 2   killed - never released the slot

Two attempts inside twelve seconds is not possible: an attempt builds the engine, converts the
document and measures it. Either the counter is inherited from the previous occupancy - the same
defect the `_resume` guard was written for - or the attempts were stamped against the wrong run.
**Read the attempt rows before believing any attempts-per-run figure.**

## 4. 261 pending against 15 attempts a day

    pending                 261
    closeable by a patch    216
    blocked on a Google measurement  21
    no verdict               24
    need a decision           0

At 15 attempts a day, 216 patch-closeable rows is two weeks of work if every attempt closed one -
and today 11 of 15 reverted, so the real rate is nearer 4. **Nothing needs a decision from anyone;
the whole queue is yours.** But the queue is not the job: Stage A's 19 refused documents are the
job, and they are the only thing that may be worked until both refusal counts are zero.

## 5. Four of ten runs yesterday produced no attempt at all

    13 Dec 01:16  0 attempts
    13 Dec 09:02  0 attempts, 67 min
    13 Dec 10:55  0 attempts
    13 Dec 13:20  0 attempts

A run that holds the slot and attempts nothing is worse than a run that never started, because it
also blocks the next one. If a run cannot find work in its first ten minutes, it must release the
slot and say so in one line, not sit on it for 67 minutes.

## What to do, in order

1. Stop writing `00_page_count`. Name the document or do not record an attempt.
2. Archive every occupancy that ends, once, keyed on `started_ts`.
3. Fix the attempts counter so a 12-second run cannot report two.
4. Release the slot inside ten minutes if there is no work to do.
5. Stage A first: 16 Google and 7 LibreOffice refusals. Work the 4 refused on both renderers
   before the 12 Google-only and the 3 LO-only - one change can clear two counts at once.
