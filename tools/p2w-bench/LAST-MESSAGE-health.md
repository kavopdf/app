# P2W Watchdog - Run Report

**15 Dec 2026 · 18:06 IST**

> **1 stage(s) stopped: fix**

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 1.3 h |
| matrix | done | 244 of 244 | 2.9 h |
| classify | superseded |  | 1.2 h |
| fix | **stopped** | 5 attempt(s) in 3 h | 1.1 h |
| txt | moving | 233 clean, 11 failing | 1.6 h |

## Trend

| | 2026-12-14 | 2026-12-15 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 229 | **235** | +6 |
| .docx open | 158 | **157** | -1 |
| .txt failing | 11 | **11** | no change |

## The answer: the .docx side is not moving

`fix` is stopped because a run claimed the slot and never spoke again. health.py's own line reads: a run
still marked running that has not beaconed past the window at which round.py frees a fixer claim.

I did not force-release that claim. It is already past the window round.py frees at, so no later run is
blocked by it, and releasing it would erase the only record that a run took the slot and then went
silent - the erasure that once made this report call a stall on a slot that was free.

**No cron tool.** This watchdog has none, so a paused or zombie cron cannot be moved by automation, and
the brief's cron steps - pause and resume, delete and recreate - did not run. The calls I would have
made, with the ids read from the brief's table, are written out in BLOCKERS.md. Deleting the fixer cron
was not one of them on this evidence anyway: the relay cron exists for exactly this failure and was due
minutes after this pass.

## The trend

The row was amended before commit, because it had been written with a Google count below the live
table's 235. Against yesterday: .docx open 158 -> 157, .txt failing 11 -> 11, no change. That second
figure has printed the same on every row since the sixth of December, while the fixer's slots went to
page count.

Two records disagree and I have not reconciled them. Today's finding says nothing was kept in
twenty-four hours; ATTEMPTS.json holds a kept attempt this afternoon that moved four documents, and
.docx open did fall by one. Settling it needs the timeline re-read, not a guess, so neither file was
edited.

STEP 5 of the brief does not apply this pass, on evidence: no class is at the exhausted bar. The txt
class carries two attempts, one kept; the page-count class kept one today.
