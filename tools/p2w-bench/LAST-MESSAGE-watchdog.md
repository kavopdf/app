# P2W Watchdog - Run Report

**05 Dec 2026 · 06:09 IST**

> Nothing is stopped.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | moving | 108 of 244 | 0.4 h |
| matrix | done | 244 of 244 (0 on the engine in the tree) | 2.9 h |
| classify | waiting |  | 1.6 h |
| fix | moving | 2 attempt(s) in 3 h | 0.3 h |
| txt | moving | 217 clean, 19 failing | 1.4 h |

## Trend

| | 2026-12-04 | 2026-12-05 | |
|:--|--:|--:|:--|
| .docx open | 136 | **134** | -2 |
| .txt failing | 16 | **19** | +3 |
| Google measured | 236 | **236** | no change |
| Google clean | 60 | **71** | +11 |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* Nothing needed moving.

## What this pass did

* Ran health.py and health.py --stalled: nothing is stopped, so no stage was moved.
* Rebuilt the documents table, which health.py flagged STALE and docs-rank.py --check refused; --check now exits 0. The fixer picks its document from that table, so a stale one aims it at work that is already done.
* Appended today's PROGRESS row and committed it together with the rebuilt table.
* Did not release the fixer slot. ROUND.json shows it claimed by a live run with a heartbeat inside the window, so releasing it would have killed working time, not cleared a dead one.

## The .txt row rose, and the rise is the instrument

Yesterday's 16 was measured with the old .txt verifier. That verifier was corrected later the same day
and the table re-scored; today's 19 is the same corpus on the corrected instrument, and one document came
back clean on the newest re-score. No document got worse - the count got honest. The trend's other
movements are real: .docx open down 2, Google clean up 11.

## The standing caveat health.py prints

matrix reads done at 244 of 244, but 0 of those results carry the engine in the tree. The Google clean
count is therefore measured across engines, and gverify.py --lo-stale is what brings the rest forward.
This is not new and not stopped; it is the reason "clean in Google" and "clean on this engine" are two
different numbers.

## What this pass cannot do

This watchdog has no cron tool. STEP 3 and STEP 4 A and B cannot run here, so a paused, stale or zombie
cron cannot be moved by this automation, and no pass of it should ever claim otherwise. The calls it
would have made, had the tool been present:

`cron(action="list")`, then `cron(action="runs", cron_id=<id from HEALTH-BRIEF's table>)` for a stalled
stage; a zombie is cleared with `cron(action="delete", cron_id=<id>)` followed by `cron(action="create",
name=<same>, schedule=<same>, prompt=<same>)`, and a stale next_fire_at with `cron(action="pause")` then
`cron(action="resume")`. Nothing is stopped right now, so no call was due this pass; the gap is recorded
so a later pass does not find it while a stage is dead.
