# 43 percent of claims die without releasing the slot

Measured 11 Dec from `TIMELINE.jsonl` - 13,183 events, one full day of the pipeline's own record.
Not from a report's prose.

## The count

    beat      12972
    claim        77
    release      63
    killed       33
    attempt      38

77 claims, 63 releases, **33 killed**. A "killed" line is written when a claim is cleared by
force release because the run that held it stopped without releasing. So 33 of 77 claims - 43
percent - ended with the slot abandoned.

The kills are not one bad hour. They are spread across nineteen of the twenty-four hours:

    00:2  01:1  03:3  04:2  06:1  07:2  08:1  09:1  11:2  12:1
    13:1  14:3  15:1  17:2  18:2  19:2  20:2  21:2  23:2

## The second number, which is worse

**38 attempts for 77 claims.** Half the claims produced no attempt at all - the run took the
slot, then stopped before recording a single measured try. Of the 38 attempts that did happen:

    kept      10      reverted  19      lead   6      error  3

Ten changes landed. That is real work and it is not nothing. But 19 reverted attempts and 3
that errored mean the run was working, and the run still died before it could finish the job.

## Why this is the same disease as the window reset

The window-reset finding (`RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`) shows a
run's duration is understated because `round.py` restamps the start when it inherits a dead
record. This finding is the other half: the record it inherits is dead **because the run died**,
and that happens 33 times a day. So the duration looks short for two independent reasons, and
fixing only the timestamp will make a 105-minute run that died at minute 40 read as 105 minutes
of work.

## What is already right

- All eight crons are enabled, `consecutive_failures` is 0 on every one, and the timeline has
  events in every hour of the day. Nothing is silently stopped.
- `report.py`'s self-check detects the window reset and says so.
- Ten changes were kept, so the runs that survive do work.

## The repair, for the fixer to verify and land

1. **Write the kill reason, not just the label.** A killed line says "dead claim cleared by force
   release" and nothing about why the run stopped. Was it the platform taking the slot back, a
   crash, a 300-second bash timeout, or the run choosing to stop? Without that, 33 kills a day
   are indistinguishable from 33 different faults.
2. **Record the last beat before the kill.** The archive branch in `round.py` already reads
   `last_beat_ts` for the ended time. The same number tells the next run how long the dead run
   survived after its last sign of life.
3. **Make the attempt count a first-class number in the report.** "38 attempts for 77 claims" is
   the single most useful line about whether the fixer is working, and today it has to be
   computed by hand from the timeline.
4. **Order the timeline by `t`, not by file position.** 52 steps in the file run backwards,
   because more than one sandbox appends to it. Any tool that reads "the first claim line" -
   including the fix for the window reset - is wrong until this is sorted by epoch.

Do not lower the kill threshold to make the number look better. A run that abandons its slot is
a run that stopped, and the count is the only honest measure of how often that happens.
