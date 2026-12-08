# P2W Watchdog - Run Report

**08 Dec 2026 · 06:10 IST**

> **1 stage(s) stopped: fix**
fix is stopped on the attempt ledger, not on the slot. No class attempt has been recorded inside the 3 h window, while a fixer run holds the slot and is beaconing inside round.py's own stale window, and a patch was built, measured in Google and reverted shortly before this pass under a regression key that the attempt ledger does not count. The .txt column repaired 7 documents since yesterday's row; the .docx column is unchanged at 116 and Google clean is unchanged at 0.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 2.5 h |
| matrix | done | 244 of 244 | 1.7 h |
| classify | superseded |  | 0.6 h |
| fix | **stopped** | 0 attempt(s) in 3 h | 0.7 h |
| txt | moving | 233 clean, 11 failing | 2.4 h |

## Trend

| | 2026-12-07 | 2026-12-08 | |
|:--|--:|--:|:--|
| .docx open | 116 | **116** | no change |
| .txt failing | 18 | **11** | -7 |
| Google measured | 53 | **53** | no change |
| Google clean | 0 | **0** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **A stage is stopped** - see BLOCKERS.md.


## What moved

The .txt column repaired 7 documents: 18 failing on the previous row, 11 now. The .docx column did not move - 116 open on both rows. Google measured is unchanged at 53 and Google clean unchanged at 0, so the Google half of the picture has not been re-measured since yesterday's restamp.

## The stopped stage, and what was done about it

health.py --stalled names one stage: fix, 0 attempt(s) in 3 h. That is the attempt ledger, not the slot. The newest class attempt in the ledger is from yesterday evening; the fixer has since built a patch, measured it in Google, found the corpus worse, reverted it and committed the finding - recorded under a regression key, which the attempt ledger health.py reads does not count. So the stage is attempting and nothing is landing, which is what 0 attempts in 3 h says.

The slot is live: status.py reads WORKING with a beacon inside round.py's stale window, so round.py --release-fixer --force was not run. round.py --phase prints fix, so round.py --reopen has nothing to reopen and was not run. Nothing was parked and no class was exhausted - no class was proved unwinnable this pass.

STEP 5 was not taken. Nothing older than a day has gone with nothing moved: the .txt column moved 7 documents today and the fixer recorded attempts of both kinds inside the day. What would overturn it: .docx open still 116 on the next rows with .txt failing also flat and no attempt of either kind recorded, which would make the .docx column the suspect rather than the engine.

## Cron - this pass has no cron tool

This watchdog has no cron tool, so the zombie and stale-next-fire branches did not run and are not claimed to have run. A paused or zombie cron cannot be moved by automation from here. That is a missing tool, not a decision for a person.

The calls I would have made: cron(action="list"), then cron(action="runs") for the fixer at fifty past the hour and for its relay at ten past, before touching either. The pair shares one slot by design, and deleting one of them puts the silent-dead failure back.

No cron was recreated, deleted or paused this pass, so HEALTH-BRIEF's table still holds its ids.
