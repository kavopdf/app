# P2W Watchdog - Run Report

**27 Dec 2026 · 21:12 IST**

> **The fixer slot was held by a dead claim; this pass released it.** The fix stage read stopped before the action and nothing is stopped after it.

## Clean count

truthnow.py: **clean 0 of 244** on engine 60fe837710dee002, newest measurement 125 min ago. 28 rows pass every check but were measured on another engine and are not counted. **STALE** — 28 rows are not a measurement of the bytes this tree emits: do not quote this as the current count.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 6 of 244 | 1.9 h |
| matrix | done | 244 of 244 | 1.9 h |
| classify | waiting |  | 0.4 h |
| fix | moving | 2 attempt(s) in 3 h | 0.1 h |
| txt | moving | 242 clean, 2 failing | 1.6 h |

health.py read fix stopped before the action and health.py --stalled exited 1; after it, health.py --stalled exits 0 and fix reads moving. measure-google is unreadable because the corpus is not built on this pod, so its store cannot be compared to the engine in the tree — that is not a stop. round.py --phase: fix.

## Trend

| | 2026-12-26 | 2026-12-27 | |
|:--|--:|--:|:--|
| Google clean | 28 | **28** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 160 | **160** | no change |
| .txt failing | 2 | **2** | no change |

progress.py found today's row already present and appended nothing. Flat on all four columns; recorded in BLOCKERS.md with the fixer's attempt count beside it.

## What this pass did

**The fixer claim was dead, so it was released.** ROUND.json fixer_started was 20:01 (commit 7957e2dcb) and the last beat 19:02 (origin/beacon-fixer 5700e56cb): the claim was past the stale window with no beat after it. status.py read LIKELY DEAD, health.py read fix stopped, and RUN.json still held the 18:58 run open. I ran round.py --release-dead-fixer --force with the reason recorded in BLOCKERS.md. It freed the slot (fixer_started is now 0) and closed the dead 18:58 run as killed - released by a later run in RUN-HISTORY.json. It warned that the engine moved under the dead run and does not revert it.

**Wasted slots (STEP 2b): the last two closed runs both produced nothing.** RUN-HISTORY.json: 18:18 killed - never released the slot, 0 attempts, 0 docs, produced_nothing true; 18:58 killed - released by a later run, 1 attempt, 0 docs, produced_nothing true. Before them, 17:03 released the slot itself (forced), 1 attempt, 2 docs, produced_nothing false.

## Not available

This watchdog has no cron tool, so STEP 3 and STEP 4 A/B could not run: a paused or zombie cron cannot be moved by automation. No cron was created, paused or resumed. The exact calls that are not available: cron(action="list"); cron(action="runs", cron_id=<fixer id>); for a zombie cron(action="delete", cron_id=...) then cron(action="create", name=<same>, schedule=<same>, prompt=<same>); for a stale next_fire_at cron(action="pause", cron_id=...) then cron(action="resume", cron_id=...).
