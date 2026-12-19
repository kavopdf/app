## Is the pipeline moving? Yes — nothing is stopped

health.py --stalled printed "nothing is stopped" and exited 0. No stage needed a pause, a release, a reopen or a recreation.

| stage | state | progress | age |
| --- | --- | --- | --- |
| measure-google | done | 244 of 244 | 0.6 h |
| matrix | done | 244 of 244 | 0.6 h |
| classify | moving | | 1.7 h |
| fix | moving | 7 attempt(s) in 3 h | 0.7 h |
| txt | moving | 233 clean, 11 failing | 11.9 h |

Only 233 of the 244 LIBREOFFICE results carry the engine in the tree; the rest are re-measured by gverify.py --lo-stale.

## The trend row: the fixer is landing attempts and nothing is moving

progress.py found today's row already present and appended nothing. Against the previous row: docx open 157 -> 161 (+4), txt failing 11 -> 11 no change, Google measured 241 -> 244 (+3), Google clean 13 -> 13 no change.

That flat txt figure is the one that matters. Seven fixer attempts landed in the last 3 hours and the failing count did not move by one, and it has read 11 on every committed row since 2026-12-08. The stage still reads moving because its age is file age, not defect closure.

## Round

round.py --phase prints fix, round 1 of 3.

stage.py disagrees and prints classify, on the rule that the table is older than the results. The cause is commit ordering: the table was regenerated against all 244 documents at 13:57 UTC, then gverify re-measured the same 244 at 15:00 UTC. A classifier run claimed the slot at 15:34 UTC, reached the same conclusion — table current, phase fix — and stood down at 15:35 UTC. I took no action on it.

## Crons

This watchdog has no cron tool. tool_search for cron list, pause, resume and runs returns no cron operation, so a paused or zombie cron cannot be moved by automation. That is a missing tool, not a decision I am handing back. The exact calls I would have made are written in BLOCKERS.md. No cron was touched, so the id table in HEALTH-BRIEF.md is still correct.

The pair is alive by other evidence: a fixer claimed the slot at 15:23 UTC and was inside its stale window when I read it, a classifier claimed and released between 15:34 and 15:36 UTC, and fixer commits landed at 14:49, 14:53, 14:57 and 15:00 UTC.

## What I changed

One entry appended to BLOCKERS.md, committed as 9eda1de6d. No past row of PROGRESS.md was edited, no class was parked, no slot was force-released.

The stall rule was not invoked. txt failing has not moved in eleven days, but the condition the 18:05 entry set for parking the class is not met — it required Google measured and docx open to be flat on the same day, and both moved today. What would overturn this: the same reading on a day when Google measured is flat and docx open is flat while the fixer still lands attempts.
