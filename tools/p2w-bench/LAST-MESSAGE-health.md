# Watchdog - is the pipeline moving? 14 Dec 00:09 IST

## The picture

measure-google done, 244 of 244, age 11.6 h. matrix done, 244 of 244, age 17.5 h. classify superseded, age 10.7 h. fix moving, 2 attempts in 3 h. txt stopped, 233 clean, 11 failing, age 16.8 h.

Only the .txt stage is stopped. The fixer is alive: status.py reads WORKING, beacon 2 min ago, 1.7 attempts per hour, 0 kept, 0 partial.

## The trend

No new row today - 2026-12-13 already has one and it agrees with the live tables: docx open 158, txt failing 11, google 228, google clean 13. Against the previous row, docx open went 157 to 158 and google measured 224 to 228; txt failing did not move, 11 to 11, with the fixer at 2 attempts in 3 h and 0 kept.

## The round

Phase fix. round.py --reopen refused: the phase is not done, so there is nothing to reopen.

No slot was released. status.py reads WORKING, so round.py --release-fixer --force was not run - the fixer holds its slot with a live run. No cron was recreated, and both fixer crons stay in place.

## Blocker: this watchdog has no cron tool

There is no cron tool in my tool list, so STEP 3 and STEP 4 A and B cannot run. A paused or zombie cron cannot be moved by automation, and the txt stage's only feeder is the gverify cron, which has committed nothing for 11.6 h. The table is current: true, so the 11 is an old measurement, not a stale number about a changed engine.

The exact calls I would have made, with ids read from HEALTH-BRIEF's table: cron list, then cron runs for the stopped txt stage on gverify, then pause followed by resume in this same run and never left paused. The full ids and the delete-and-recreate fallback are in BLOCKERS.md. That is a missing tool, not a decision waiting on a person.

## The stall decision, unchanged

The .txt column has not moved for days. The 13 Dec decision was not to park it, and this pass found no reason to reopen it. The overturn test has its first interval: gverify.py --report still refuses documents on page count and that refusal total is lower than the 11 Dec entry in BLOCKERS.md records, while google clean stayed 13 and txt failing stayed 11. That is one interval, not the two the condition asks for. The decision stands.
