# P2W Watchdog - Run Report

**19 Dec 2026 · 09:06 IST**

> **1 stage(s) stopped: txt**

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 1.0 h |
| matrix | done | 244 of 244 (233 on the engine in the tree) | 0.5 h |
| classify | superseded |  | 1.0 h |
| fix | moving | 8 attempt(s) in 3 h | 0.9 h |
| txt | **stopped** | 233 clean, 11 failing | 21.2 h |

## Trend

| | 2026-12-18 | 2026-12-19 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 241 | **241** | no change |
| .docx open | 157 | **161** | +4 |
| .txt failing | 11 | **11** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **A stage is stopped** - see BLOCKERS.md.


## The round

`round.py --phase` reads **fix**, so the pipeline is in a fixing round and not finished; `round.py
--reopen` was run and refused, which is the guard working - there is nothing to reopen while the phase
is fix. The fixer slot was free at the time of this pass, and the fix stage shows attempts inside the
last three hours with an engine arm landed, so the engine side is moving.

## The one thing this run cannot do

**This watchdog has no cron tool.** I checked my own tool list, not the brief: no cron operation is
declared, and a search for one returned nothing. So a paused cron and a zombie run - the two failures
this pass exists to clear - cannot be cleared by automation here. No cron was recreated by this run,
so no id changed and the table in HEALTH-BRIEF.md is still correct. The exact calls I would have made
are written into BLOCKERS.md. `status.py` shows a fixer run started before the last release that is
still unaccounted for, which is the shape of a zombie; the relay cron takes the slot twenty minutes later without
needing that run to exit, so the work is delayed, not stopped.

## Decided, not deferred

The `txt` row is stopped by a clock and not by a moved engine: the .txt engine fingerprint in
`txt/ENGINE-STAMP.json` and the one `regress.engine_fingerprint("txt")` returns for this tree are the
same string, so the committed table is still the score this engine produces. It reads stopped because
the stamp's second test compares its commit against the newest commit anywhere under the engine
directory, and today's page-fit commits reset that clock without moving the .txt fingerprint. Under a
day old, so no instrument was changed this pass; if it survives past a day with the fingerprint still
equal, the fix is one condition in `_txt_stamp()`, written into BLOCKERS.md with what would overturn
it.

What moved today: `docx open` is up from yesterday's row, which is the fixer's last-sheet spacer floor
landing in the count. Today's trend row was written by `progress.py` and corrected with its own
`--amend` because the stored row disagreed with the live tables; no past row was touched.
