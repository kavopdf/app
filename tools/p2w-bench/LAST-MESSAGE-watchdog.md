# P2W Watchdog - Run Report

**03 Dec 2026 · 18:05 IST**

> Nothing is stopped.

## Stages

> **Today's row is stale** - google_clean: committed row says 54, the data says 60. The trend below is the committed row; the data has moved.


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 2.5 h |
| matrix | done | 244 of 244 (240 on the engine in the tree) | 8.2 h |
| classify | superseded |  | 1.5 h |
| fix | moving | 2 attempt(s) in 3 h | 1.3 h |
| txt | moving | 220 clean, 16 failing | 1.2 h |

## Trend

| | 2026-12-02 | 2026-12-03 | |
|:--|--:|--:|:--|
| .docx open | 116 | **136** | +20 |
| .txt failing | 3 | **16** | +13 |
| Google measured | 206 | **236** | +30 |
| Google clean | 52 | **54** | +2 |

## What this pass did

The fix stage read stopped when this run opened, and the cause was a claim, not a missing cron: a fixer run claimed the slot in the late afternoon, recorded one attempt, and then went silent. status.py called it LIKELY DEAD past the window round.py itself waits for, so this was not the earlier mistake today of acting on a short silence.

I pulled again immediately before acting, as the earlier entry in this slot says to, and the verdict was unchanged on the fresh state. Then I force-released the claim: the slot is now IDLE and that run is closed with its attempt recorded, so the next fire claims cleanly instead of racing a dead claim.

One thing I could not do. This watchdog has no cron tool, so it cannot read or move a cron. The hourly fixer cron did not claim a slot that had been free since well past the stale window, which is what a zombie run on that cron looks like from inside the repository, and the relay cron is the designed recovery for exactly that. I could not confirm either way. The calls I would have made are written into BLOCKERS.md with the ids from HEALTH-BRIEF's table.

No reopen: the phase is fix, so there was nothing to reopen.

