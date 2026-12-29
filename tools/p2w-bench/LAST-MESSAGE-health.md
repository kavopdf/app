# P2W Watchdog - Run Report

**29 Dec 2026 · 06:10 IST**

> Nothing is stopped. The fix slot is live and the trend row is flat a third day.

## Clean count

truthnow.py: **clean 30 of 244** on engine d18f7d0f42813e8d, newest measurement 19:43 IST, CURRENT - every row is current against the engine in the tree, so no STALE line applies.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 9.6 h |
| matrix | done | 244 of 244 | 9.6 h |
| classify | superseded |  | 9.3 h |
| fix | moving | 2 attempt(s) in 3 h | 0.8 h |
| txt | moving | 242 clean, 2 failing | 3.6 h |

## Trend

| | 2026-12-28 | 2026-12-29 | |
|:--|--:|--:|:--|
| Google clean | 30 | **30** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 158 | **158** | no change |
| .txt failing | 2 | **2** | no change |

## What this pass did

* Appended the 2026-12-29 row to benchmarks/PROGRESS.md and committed it; no past row was edited.
* Read health.py, health.py --stalled, progress.py, round.py --phase, status.py, classpick.py, snapshot.py --status, docs-rank.py --check and truthnow.py.
* health.py --stalled: nothing is stopped. round.py --phase: fix, so round.py --reopen does not apply.
* status.py: the claim is inside the stale window, so round.py --release-fixer --force was NOT run.
* Wrote this pass into BLOCKERS.md.
* No cron was created, paused or resumed - this watchdog has no cron tool.

## What the evidence says

**Slot.** status.py reads SILENT with the claim inside the stale window, so the slot is held by a live run and nothing was released.

**Wasted slots.** RUN-HISTORY.json: twenty-one closed fixer runs in a row carry produced_nothing since the last run that improved anything (27 Dec 17:03, 2 documents). The last closed run went 04:58 to 05:22 with 1 attempt and 0 documents improved. Attempts are still being made: ATTEMPTS.json records 18\_displacement attempts at 02:27 and 04:41, both reverted, and an instrument fix kept at 05:19 moving 0 documents.

**classpick and snapshot.** classpick no longer refuses and suggests 51\_field\_values; with 18\_displacement skipped no class can raise the clean count past its ceiling, and classpick names reopening a skipped class as the only work that does. snapshot.py reads the snapshot CLEAR. docs-rank.py --check: up to date.

**STEP 5.** Not triggered on the day-long clock: the last document movement is the kept 04\_chars\_missing attempt at 28 Dec 20:34, moving 5 documents. The google clean count has now read 30 on the 27 Dec, 28 Dec and 29 Dec rows, and the only kept attempt since moved 0 documents. Recorded in BLOCKERS.md with what would overturn it: no document movement before 20:34 today.
