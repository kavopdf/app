# Half the runs produce zero attempts, and burn twenty-seven hours doing it

Measured 13 Dec from TIMELINE.jsonl over 11-13 Dec. Not from a report's prose.

## The number

    59 runs
    29 of them recorded ZERO attempts          49%
    1,612 minutes burned inside those runs     26.9 hours
    78 minutes of run time per attempt          (3,879 min / 50 attempts)

Half of every run the fixer takes produces nothing that can be counted. The run is alive, it is
beating, it holds the slot for one to two and a half hours, and it never records a single
measured attempt. Then it releases and the next run does the same.

Recent examples, straight from the timeline:

    12 Dec 22:53   143 min   0 attempts
    12 Dec 23:17   118 min   0 attempts
    13 Dec 01:16    63 min   0 attempts
    13 Dec 03:52    83 min   0 attempts
    13 Dec 10:55    69 min   0 attempts

## This is why clean stopped moving

Clean has been 13 for thirty-two hours (13 of 221 at 11 Dec 18:44, 13 of 228 at 13 Dec 02:15)
while scored rose by seven. Attempts fell 16 -> 14 -> 6 across those three days. The runs are
not short - the median is 55 minutes and recent ones reach 145 - so the time is going somewhere
inside the run that is not an attempt.

The beats say where it is not: 668 beats on 13 Dec against 6 attempts. The run is alive the whole
time. It is reading, measuring, re-reading its own state, or waiting on something, and the
attempt never happens.

## The three problems, all verified

1. **Half the runs attempt nothing.** 29 of 59. This is the first thing to fix, because every
   other number is downstream of it. A run that makes no attempt cannot move a document.
2. **Keep rate is 19 percent.** 36 attempts over three days: 7 kept, 21 reverted, 8 lead. And a
   kept change is not a cleared refusal - today's four cleared refusals all came back failing,
   because clearing a refusal only makes a document measurable, not clean.
3. **Clean cannot rise during Stage A.** A refused document is never scored. Clearing its
   refusal moves it from "unmeasurable" to "scored and failing". So the clean count staying at
   13 is the expected shape of this stage, not a fault. Judge Stage A by the refusal count
   (20 -> 16) and by attempts made, not by clean.

## What the fixer should take from this

1. **Find what eats the run before anything else.** Take one zero-attempt run - 13 Dec 10:55,
   69 minutes, no attempt - and read its own timeline. Something between the claim and the
   first attempt is consuming an hour. That is the single highest-value investigation available,
   because it is half the total capacity.
2. **Do not accept a run that ends without an attempt.** If a run is about to release and has
   made none, the release is the failure, not the attempt that did not land.
3. **Stop measuring what does not change the answer.** If the run re-measures before it attempts,
   and the store is already current on the engine in the tree (it is: 244 of 244, 0 stale), that
   measurement buys nothing. Check `gverify.py --report | head -2` first; if it says all
   measured, skip straight to an attempt.
4. **Count attempts made, not commits landed.** Seven kept changes and zero refusals cleared in
   the first days of this stage is the number that matters. 29 empty runs is the number that
   explains it.

Do not lower any bar to make a run look productive. An empty run is an empty run.
