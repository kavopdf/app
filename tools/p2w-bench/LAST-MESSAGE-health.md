# P2W Watchdog - Run Report

**28 Dec 2026 · 21:08 IST**

> **1 stage(s) stopped: txt**

The txt stage is stopped: the .txt table was re-scored at 20:18 IST on the live txt fingerprint, then the fixer's kept attempt at 20:34 IST changed DocxWriter.java and health.py refuses the .txt stamp after it, so the age falls back to the table's 26 Dec commit (43.6 h). The fixer slot is live - a claim and beacon 7 min old - so nothing was released. classpick.py refuses (PENDING FIRST: 3 frozen rows carry no attempt record), so the fixer's pick step is blocked. No cron was created, paused or resumed - this watchdog has no cron tool.

## Clean count

truthnow.py: **clean 0 of 244** on engine d18f7d0f42813e8d, **STALE** - 30 row(s) pass every check but were measured on another engine and are not a measurement of the bytes this tree emits.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 13 of 244 | 0.6 h |
| matrix | done | 244 of 244 | 0.6 h |
| classify | waiting | | 0.3 h |
| fix | moving | 5 attempt(s) in 3 h | 0.6 h |
| txt | **stopped** | 242 clean, 2 failing | 43.6 h |

## Trend

| | 2026-12-27 | 2026-12-28 | |
|:--|--:|--:|:--|
| Google clean | 30 | **30** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 160 | **158** | -2 |
| .txt failing | 2 | **2** | no change |

## What this pass did

* Read truthnow.py, health.py, health.py --stalled, progress.py, round.py --phase, status.py, snapshot.py and classpick.py.
* Amended today's trend row to the live tables (it had stored docx open 160 against a live 158).
* A stage is stopped - see BLOCKERS.md.
