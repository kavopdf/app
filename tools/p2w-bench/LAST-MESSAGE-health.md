# P2W Watchdog - Run Report

**28 Nov 2026 · 18:02 IST**

> Nothing is stopped.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 214 of 214 | 1.3 h |
| matrix | done | 214 of 214 | 10.6 h |
| classify | superseded |  | 0.6 h |
| fix | moving | 6 attempt(s) in 3 h | 0.4 h |
| txt | moving | 209 clean, 5 failing | 2.1 h |

## Trend

| | 2026-11-27 | 2026-11-28 | |
|:--|--:|--:|:--|
| .docx open | 116 | **116** | no change |
| .txt failing | 6 | **5** | -1 |
| Google measured | 206 | **206** | no change |
| Google clean | 46 | **48** | +2 |

Today already had a row, so nothing was appended and no past row was touched. Round phase is fix, on round 1 of 3.

## What this pass did

* Read health.py, health.py --stalled, progress.py, round.py --phase and status.py. Every stage reads done, superseded or moving; health.py --stalled exits clean with nothing stopped.
* Nothing needed moving. No stage was restarted, no round was reopened and no slot was force-released.
* The reopen check did not fire. round.py --reopen refused because the phase is fix, not done.
* The release check did not fire. status.py reads IDLE with the slot free, so no dead run is holding it.
* No cron was listed, inspected, paused, resumed, deleted or recreated. This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. STEP 3 and STEP 4 A and B did not run, and no cron id is reported because none was read.

The fixer is inside its budget and the txt stage is inside its threshold, so the pipeline is moving on its own. The flat .docx column is the standing signal, not a new stall: docx open has read 116 on both of the last two rows while google clean rose 46 to 48, which says the renderer the settled decision names is producing passes the LibreOffice column does not show. The evidence that would overturn that reading is docx open moving off 116 on a row where the fixer lands one measured construct, or google clean flattening while docx open stays put. Nothing was parked with classpick.py --exhaust: the class table is fresh and the fixer has not exhausted its approach.
