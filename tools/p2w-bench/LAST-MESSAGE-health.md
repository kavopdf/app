# P2W Watchdog - Run Report

**19 Dec 2026 · 03:09 IST**

> No stage is stopped. One fixer slot is held by a run that stopped beating, and it clears on round.py's own window rather than by force.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 8.9 h |
| matrix | done | 244 of 244 (233 on the engine in the tree) | 8.7 h |
| classify | superseded |  | 7.3 h |
| fix | moving | 15 attempt(s) in 3 h | 0.8 h |
| txt | moving | 233 clean, 11 failing | 11.8 h |

## Trend

| | 2026-12-17 | 2026-12-18 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 239 | **241** | +2 |
| .docx open | 157 | **157** | no change |
| .txt failing | 11 | **11** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py, round.py --phase, pending.py and classpick.py.
* Tried the one release the tools allow, and it refused. The refusal is honest, so nothing was forced.
* Wrote the dead claim, the two flat rows and the park decision into BLOCKERS.md, and committed them.
* progress.py appended no row, because 2026-12-18 already had one. Nothing new to commit there.
* This run has no cron tool, so no cron state was read and no cron was paused, resumed, deleted or recreated.

## The slot

The fixer claimed at 02:00 and last beat at 02:29. The beacon branch carries no newer beat, and the run's own report commit is the tip of main. ROUND.json still shows the claim with its end null. round.py's fixer stale window expires that claim at 03:14, and the next fixer claim closes the dead record itself, which is the path RUN-HISTORY already shows working. So the work resumes at the 03:50 slot and not at 03:10: the relay will read the slot as still live and stand down.

Forcing it was tried first and refused: with fewer than two agents, a force release needs a blocker from today matching a fixed set of phrases, and a dead claim is none of them. Writing one of those phrases would have been a false blocker to unlock a tool, so it was not done.

## The two flat rows, with the fixer's attempt count beside them

.docx open has read 157 on every committed row since 11 Dec, Google clean 13 since 10 Dec, .txt failing 11 since 08 Dec. The fixer's count for the same window is 15 attempt(s) in 3 h, up from what the 00:02 pass recorded. Those rows cannot move while 3 Google refusals stand: the ordering rule allows no row but page-count until refusals are zero, and page-count is exactly what the 3 refusals are.

## The park decision, and the evidence

The 02:00 run proved the page count is reachable. An arm that flattens every row floor took the 3 refusals to the source page counts exactly. It then proved that arm must not land, because it deletes the table geometry instead of shaving its floor: the document comes out worst in the corpus, with the table-geometry checks failing, and nothing in the 241 scored corpus sits as low. So the wall is not the page count, it is reaching the page count with the rows keeping their declared heights. Parking a class that has a named, measured next arm would be a park on paperwork, so classpick.py --exhaust was not run.

## No cron tool

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation from here. The calls it would have made, with ids read from HEALTH-BRIEF's table and never from memory: cron action list; cron action runs for both fixer crons; pause then resume once per stalled stage for a stale next fire time; and delete then create only for a zombie whose newest run is running, ended null, and started over an hour ago with the slot free. None of that was possible, so the slot is left to round.py's window.

## What would overturn this

A beat on the fixer slot before 03:14, which would mean the run is alive and this reading was wrong. Or the same claim still held at 03:50 with the slot not reaped, which would make the reap itself the defect. Or a full day in which Google measured, the Google refusal count and .docx open are all unchanged, which would park the class on that evidence.
