# P2W Watchdog - Run Report

**16 Dec 2026 · 15:02 IST**

> Nothing is stopped. Every stage is moving or done, the fixer slot is held by a live run, and the score
> row is flat for another day.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | moving | 8 of 244 | 3.5 h |
| matrix | done | 244 of 244 (8 on the engine in the tree) | 3.5 h |
| classify | waiting |  | 0.5 h |
| fix | moving | 6 attempt(s) in 3 h | 0.5 h |
| txt | moving | 233 clean, 11 failing | 3.7 h |

## Trend

| | 2026-12-15 | 2026-12-16 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 235 | **235** | no change |
| .docx open | 157 | **157** | no change |
| .txt failing | 11 | **11** | no change |

## What this pass did

* Read health.py, progress.py, round.py --phase, status.py and the fixer's own reports. Nothing needed
  moving, so nothing was moved.
* classify reading waiting is not a stall: the class table is older than the results while the fixer
  works. measure-google at 8 of 244 is not a loss: only results carrying the engine now in the tree
  count, and the engine moved when this afternoon's arms were reverted.
* The round phase reads fix, not done, so round.py --reopen does not apply. The fixer slot reads
  WORKING with a beacon inside the last ten minutes, so round.py --release-fixer --force was not run:
  there is nothing to release, and a forced release while a claimant is still writing is how two
  sandboxes came to work one tree this morning.

## The flat row, and the decision on it

The score has not moved for a seventh row, so this is a stall older than a day and it was decided, not
deferred. The attempt count beside the row is 6 attempt(s) in 3 h.

It is not the instrument: gverify verified Google and LibreOffice at 244 of 244 with nothing stale and
the matrix byte-identical to the committed table, and regress passes. It is not the approach: the
fixer's own report of this afternoon shows three arms on the crossing-gap clamp, each narrowed and each
measured, and the refusal criterion moved across them - the first failed the Google safety gate, the
second answered that and passed it but cost a pixel rise, the third changed a dozen documents with no
new refusals, cleared a Google refusal, passed the safety gate, and was refused on two pixel rises only.
A criterion that moves from the safety gate failing to two documents rising one pixel level is a
converging approach, not a wall.

So the class is not parked, classpick.py --exhaust was not run, and no approach was declared wrong. What
would overturn this: a further pass where the gate refuses on those same two pixel rises with no
reduction, or a pass where no arm clears a Google refusal at all - at that point the class is parked with
that proof, not argued again.

## No cron tool

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. The platform
step and both cron actions could not run: nothing was recreated, no cron id changed, the table in
HEALTH-BRIEF.md is untouched, and no cron was left paused. The calls I would have made, in order,
against the ids read from that table, were cron list, cron runs for the fixer, cron runs for the relay,
then delete plus create of the same name, schedule and prompt only if the newest run were running with a
null ended clock, started over an hour ago, with the slot free, and pause then resume only for a stale
next fire time. I would not have deleted either fixer on this evidence: the slot is WORKING, both crons
are one owner through the claim, and deleting one of the pair is what puts the silent-dead failure back.
