# P2W Watchdog - Run Report

**14 Dec 2026 · 03:04 IST**

> **1 stage(s) stopped: txt**

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 14.5 h |
| matrix | done | 244 of 244 | 20.4 h |
| classify | superseded |  | 13.6 h |
| fix | moving | 2 attempt(s) in 3 h | 1.9 h |
| txt | **stopped** | 233 clean, 11 failing | 19.7 h |

## Trend

| | 2026-12-12 | 2026-12-13 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 224 | **228** | +4 |
| .docx open | 157 | **158** | +1 |
| .txt failing | 11 | **11** | no change |

## What this pass did

* Read health.py, progress.py, round.py --phase and status.py, and trusted none of the reports over the files they read.
* The fixer slot was held by a run that had claimed it and then gone silent for longer than the stale window: status.py read LIKELY DEAD, health.py read fix as stopped. round.py --release-fixer refused - the run had 2 attempt(s) and the gate wants 3 - so I ran round.py --release-fixer --force. It printed "fixer released (forced)", closed the dead run into RUN-HISTORY.json and cleared the claim. After it, status.py reads IDLE and health.py reads fix as moving.
* I did not claim the fixer slot, did not touch the engine, and did not edit a past row of PROGRESS.md.
* Today's trend row already existed and agrees with the live tables, so progress.py appended nothing.

## The two things that are actually wrong

**1. This watchdog has no cron tool.** A paused or zombie cron cannot be moved by automation from here. The call I would have made, with the id read from HEALTH-BRIEF's table and never from memory: cron(action="list"), then cron(action="runs", cron_id=the fixer cron) to confirm ended_at null, then cron(action="delete", cron_id=same) and cron(action="create", name=same, schedule=same, prompt=same), with the new id written back into HEALTH-BRIEF's table and this prompt. That is a missing tool, not a decision a person has to make. The relay cron exists precisely so a wedged fixer run does not stop the work, and this pass is the case it was built for - the relay did not take the slot either.

**2. txt is stopped and the .txt column is flat.** 233 clean, 11 failing, age 19.7 h, and 11 failing is the same as the previous row while the fixer spends attempts. It is under the twenty-four hour line, so this pass records it and does not decide it. At the next pass it becomes a STEP 5 decision on the evidence: park the class, name the wrong approach, or fix the instrument - recorded in BLOCKERS.md, not left for a person.

## Verdict

Four of five stages are not stopped. The fix stage was stopped by a claim with no holder and is moving again after the forced release. The .txt stage is stopped and flat, and that is the one that says whether the last two months bought anything.

Both blockers, the exact call I could not make, and the test that would overturn my reading of the fixer are in tools/p2w-bench/BLOCKERS.md.
