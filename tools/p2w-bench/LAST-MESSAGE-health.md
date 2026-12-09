# P2W Watchdog - Run Report

**09 Dec 2026 · 15:03 IST**

> Nothing is stopped.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 4.4 h |
| matrix | done | 244 of 244 (241 on the engine in the tree) | 3.6 h |
| classify | superseded |  | 2.2 h |
| fix | moving | 0 attempt(s) in 3 h | 3.6 h |
| txt | moving | 233 clean, 11 failing | 8.7 h |

## Trend

| | 2026-12-08 | 2026-12-09 | |
|:--|--:|--:|:--|
| Google clean | 0 | **0** | no change |
| Google measured | 54 | **54** | no change |
| .docx open | 100 | **96** | -4 |
| .txt failing | 11 | **11** | no change |

## What this pass decided

* The reopen check does not apply. The phase reads fix and documents still fail, so there is nothing for it to refuse.
* The slot release does not apply. ROUND.json holds a fixer claim committed today at 09:25Z, younger than the stale window, so it reads as a live run. The force release was not run: releasing a live claim hands the slot to a second run while the first is still working. If that holder is dead, the stale window frees the slot and the later relay takes it, which is what the pair is for.
* classpick.py refuses to start a new class until its pending list prints zero. The fixer's 0 attempt(s) in 3 h is therefore a queue being worked, not an idle fixer.

## The .txt column

.txt failing has read 11 on every row this week, while .docx open moved 100 to 96 on today's row. Decision: not parked, and not a coordination failure, because the fixer cannot start a new class until the pending list empties. What would overturn this: a pass where the pending list prints zero and .txt failing is still 11 with the fixer choosing non-TXT classes. Then the chooser is the defect and a TXT class has to be forced.

## Crons

No cron was listed, paused, resumed, deleted or recreated. This watchdog has no cron tool, so a paused or zombie cron cannot be moved by any run of this cron. The calls it would have made: cron(action="list"), then cron(action="runs", cron_id=...) for a stopped stage, and cron(action="delete", cron_id=...) followed by cron(action="create", name=same, schedule=same, prompt=same) for a zombie. That is a missing tool, not a decision for a person.
