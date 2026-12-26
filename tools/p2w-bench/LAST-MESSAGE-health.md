# P2W Watchdog - 27 Dec 2026, 00:05 IST

**Nothing is stopped, and a fixer slot is working.** health.py --stalled exits 0 and prints "nothing is stopped". A claim taken 4 minutes ago is live (status.py: WORKING, 2 attempts, 1 kept), so nothing was released or recreated. This watchdog has no cron tool.

## Clean count

truthnow.py: **clean 28 of 244** on engine 658d89848a3cca19. **STALE** - the newest measurement is older than the limit: do not quote this as the current count; measure, then read it again.

## Stages (health.py)

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 44 of 244 | 6.5 h |
| matrix | done | 244 of 244 | 6.5 h |
| classify | waiting |  | 4.6 h |
| fix | moving | 4 attempt(s) in 3 h | 0.8 h |
| txt | moving | 242 clean, 2 failing | 0.4 h |

measure-google reads unreadable, not stopped - the why line says the corpus is not built on this pod.

## Trend (progress.py, 2026-12-25 -> 2026-12-26)

| | 25 Dec | 26 Dec | |
|:--|--:|--:|:--|
| Google clean | 28 | **28** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **160** | -1 |
| .txt failing | 4 | **2** | -2 |

Today's row existed and disagreed with the live tables (txt_failing stored 3, live 2), so it was amended with progress.py --amend. No past row was touched.

## Round and slots

- round.py --phase: **fix**; round 1 of 3, open classes remain.
- The fixer slot is live: a claim 4 minutes old, status.py reads WORKING. No release was called.
- RUN-HISTORY.json: the last two closed records both carry produced_nothing true - 21:55 released the slot itself after 38.0 min, 1 attempt, 0 documents improved; 21:00 released the slot itself after 41.3 min, 1 attempt, 0 documents improved. The 17:44 kept attempt on defect-group-big:column did improve .txt clean by one, so the slot that last moved a number is today's, not two days old.
- snapshot.py: frozen rows still open, not clear.

## Stall decision (STEP 5, stands)

Google clean 28 -> 28 is the second flat day, and the stall test still applies to the Google count: the gate makes the frozen rows the only selectable work while 18_displacement is locked out. Its overturn condition is NOT met - Google clean 28 -> 28, snapshot.py still holds rows open. What would overturn it: a document becoming clean in Google on the engine in the tree through an attempt; a kept attempt on a frozen row that makes a document clean; or snapshot.py closing to no open rows.

## No cron tool

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. tool_search returns no cron operation. The calls that are not available: cron(action="list"); cron(action="runs", cron_id=<id>); for a zombie cron(action="delete", cron_id=<id>) then cron(action="create", name=<same>, schedule=<same>, prompt=<same>); for a stale next_fire_at cron(action="pause", cron_id=<id>) then cron(action="resume", cron_id=<id>). No cron was created, paused or resumed. STEP 3 and STEP 4 A/B did not run.
