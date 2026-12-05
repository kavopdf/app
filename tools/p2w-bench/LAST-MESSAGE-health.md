# P2W Watchdog - Run Report

**05 Dec 2026 · 12:09 IST**

> **1 stage(s) stopped: fix**

## Stages

> **Today's row is stale** - txt_failing: committed row says 19, the data says 17. The trend below is the committed row; the data has moved.


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | moving | 148 of 244 | 0.1 h |
| matrix | done | 244 of 244 (141 on the engine in the tree) | 0.2 h |
| classify | waiting |  | 5.0 h |
| fix | **stopped** | 0 attempt(s) in 3 h | 0.4 h |
| txt | moving | 219 clean, 17 failing | 3.4 h |

## Trend

| | 2026-12-04 | 2026-12-05 | |
|:--|--:|--:|:--|
| .docx open | 136 | **134** | -2 |
| .txt failing | 16 | **19** | +3 |
| Google measured | 236 | **236** | no change |
| Google clean | 60 | **71** | +11 |

## The stopped row is fix, and the ledger is what is wrong with it

One stage is stopped and it is fix, on one number: no attempt in the last 3 hours. The rest of the
pipeline is producing. measure-google is moving at 148 of 244, matrix is done at 244 of 244 with 141 on
the engine in the tree, and txt is moving at 219 clean and 17 failing. classify is waiting on Google,
which is the correct state and not a fault.

The ledger is the honest source and it is also the incomplete one. ATTEMPTS.json holds one record - D2,
attempts 1, last attempt 11:51 - written by hand in a shape attempt.py never writes: no outcome, no
moved and total, no history row. health.py counts history rows, so it counts 0. Both facts are in
BLOCKERS.md: no ledgered attempt in 3 h, and an attempt that did happen and could not be counted.

The 3 fixer runs before it recorded 0 attempts each, started 08:01, 08:56 and 10:25, and none of them
ended its own RUN.json. The slot was released at 11:54 after a last beacon at 11:14. A run that claims,
works, releases and leaves no ledger row behind is a recording defect, not a dead converter, and that is
the thing to watch on the next slot.

## What this pass did

* Read health.py, health.py --stalled, progress.py, round.py --phase, status.py, RUN.json, ROUND.json,
  RUN-HISTORY.json and ATTEMPTS.json.
* Nothing was forced. status.py verdict is IDLE - no fixer claim, the slot is free - so
  round.py --release-fixer --force was not called; forcing a free slot is what produced the phantom
  stall of 3 Dec. Phase is fix, not done, so round.py --reopen does not apply. The engine was not
  touched.
* progress.py appended nothing - today already has a row - and printed the delta above. No past row was
  edited.
* The documents table was stale again; docs-rank.py rebuilt it and docs-rank.py --check now exits 0.
* BLOCKERS.md carries the entry, the evidence and what would overturn it.

## No cron tool

This watchdog has no cron tool, so a paused, zombie or stale cron cannot be moved from this slot. Neither
of the two slot actions that need no cron applied. The exact calls I would have made, with the ids from
the brief's table, are written into BLOCKERS.md.
