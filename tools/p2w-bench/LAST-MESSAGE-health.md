# Watchdog — 13 Dec 2026, midday pass

## The picture
From health.py, five stages: measure-google done, 244 of 244, age 5.8 h. matrix done, 244 of 244, age 5.4 h. classify superseded, age 5.2 h. txt moving, 233 clean and 11 failing of 244, age 4.7 h. fix moving, 4 attempt(s) in 3 h, age 0.2 h. Phase is fix.

## The trend
Today's progress row against 2026-12-12: docx open 157 -> 158, up 1. txt failing 11 -> 11, no change. google 224 -> 228, up 4. google clean 13 -> 13, no change. txt failing has now sat at 11 with 4 attempt(s) in 3 h beside it, so the fixer is attempting and the .txt leg is not moving.

## What I found
The fix stage came up stopped, not moving. The newest run was still marked running, had not beaconed for well over the stale window, and had already stopped committing while still holding the slot. Nothing claimed after it, so a dead run held the fix slot and every later slot would have stood down behind it.

## What I did
Archived that run to RUN-HISTORY.json as killed, never released the slot, closed it on the timeline, and freed the slot so status.py reads IDLE and the next slot claims immediately. The evidence, the recovery and the reasoning are in BLOCKERS.md against today.

No cron was recreated. This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation here: the call would have been cron delete then cron create on the fixer cron id in HEALTH-BRIEF's table, with the new id written back into HEALTH-BRIEF's table and into the watchdog prompt. That is a missing tool, not a decision waiting on a person.

## Decision
Nothing parked, no class exhausted, no instrument changed. The next fix slot has real work: the open classes are unchanged and the auto-box arm named in the last hand-off is still unlanded. What would overturn this: if the fix slot comes up stopped again with no beacon and no commit after a freed slot, the failure is not the claim protocol but the platform not firing the cron, and only a cron tool can clear that.
