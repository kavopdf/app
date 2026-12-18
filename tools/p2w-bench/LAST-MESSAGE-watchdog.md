# P2W Watchdog - Run Report

**18 Dec 2026 · 09:07 IST**

> **Nothing is stopped.** Every stage reads done, moving or waiting, and `health.py --stalled` exits 0. measure-google cannot be read on this pod and cannot be made readable here - the corpus is not built and there is no JVM to build it with.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 5 of 244 | 5.4 h |
| matrix | done | 244 of 244 (45 on the engine in the tree) | 4.6 h |
| classify | waiting |  | 4.3 h |
| fix | moving | 9 attempt(s) in 3 h | 0.6 h |
| txt | moving | 233 clean, 11 failing | 4.6 h |

## Trend

| | 2026-12-17 | 2026-12-18 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 239 | **240** | +1 |
| .docx open | 157 | **157** | no change |
| .txt failing | 11 | **11** | no change |

## What this pass did

* Read health.py, health.py --stalled, progress.py, round.py --phase, round.py --status, status.py and corpus-convert.py --status.
* Nothing stopped, so nothing was released, reopened or recreated: no `--reopen` and no `--release-fixer --force`.
* The fixer slot is live, not a dead slot - a claim with a beacon behind it and attempts recorded inside it, so a forced release would only cut into running work.
* **No cron tool exists in this run.** The calls it would have made, in the brief's order: `cron(action="list")`; then `cron(action="runs", cron_id=<id>)` for both fixer crons, ids read from HEALTH-BRIEF's table and never from memory; then `cron(action="pause", cron_id=<id>)` followed by `cron(action="resume", cron_id=<id>)` once per stalled stage for a stale next_fire_at; and `cron(action="delete", cron_id=<id>)` then `cron(action="create", name=<same>, schedule=<same>, prompt=<same>)` only for a zombie run whose newest run is running with ended_at null. No cron state was read and nothing was paused, resumed, deleted or recreated. Whether the fixer cron and the relay cron are enabled and firing is unverified by this pass; the only evidence of a live fixer is the claim and the beacon in the repository.
* **measure-google is blind from here and stays blind.** `corpus-convert.py --status` reports no corpus PDFs on the pod and there is no JVM, so `--ensure` cannot build one. The substitute instrument is the Google count in the trend, and it moved.
* Both flat rows - .docx open and .txt failing - are in BLOCKERS.md with the fixer's attempt count beside them, and the STEP 5 decision recorded there is unchanged: not parked, because the Google refusal gate is still moving.
