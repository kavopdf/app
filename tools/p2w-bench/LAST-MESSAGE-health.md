# P2W Watchdog - Run Report

**03 Dec 2026 · 12:02 IST**

> Nothing is stopped.

Nothing needed moving, and nothing was moved: every stage reads done or moving, and a fixer run took the slot while this pass was reading the tables. What today's row does show is that the corpus got worse in both formats while the Google measurement advanced, so the work this pass is progress in measuring rather than in the documents. That row was corrected from the live tables and both facts are written into BLOCKERS.md. This watchdog also has no cron tool, so a paused or zombie cron cannot be moved by this run; that gap is recorded there too, with the calls it would have made.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 3.0 h |
| matrix | done | 244 of 244 (240 on the engine in the tree) | 2.1 h |
| classify | superseded |  | 1.5 h |
| fix | moving | 4 attempt(s) in 3 h | 0.4 h |
| txt | moving | 220 clean, 16 failing | 2.7 h |

## Trend

| | 2026-12-02 | 2026-12-03 | |
|:--|--:|--:|:--|
| .docx open | 116 | **136** | +20 |
| .txt failing | 3 | **16** | +13 |
| Google measured | 206 | **236** | +30 |
| Google clean | 52 | **54** | +2 |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* Nothing needed moving.

