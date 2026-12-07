# P2W Watchdog - 08 Dec 2026, 00:25 IST

## The answer

Nothing is stopped. health.py --stalled exits 0 and all five stages read done or moving, so the pipeline is moving. What did not move is the Google score: it lost 183 measured documents and every clean one since the last pass. That is what this report is about.

## The five stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 0.3 h |
| matrix | done | 244 of 244, 5 on the engine in the tree | 2.2 h |
| classify | moving | | 3.0 h |
| fix | moving | 1 attempt in 3 h | 2.2 h |
| txt | moving | 233 clean, 11 failing | 11.3 h |

## The trend

| | 2026-12-06 | 2026-12-07 | |
|:--|--:|--:|:--|
| .docx open | 134 | **116** | -18 |
| .txt failing | 11 | **11** | no change |
| Google measured | 236 | **53** | -183 |
| Google clean | 62 | **0** | -62 |

Today's row was amended to the live tables, because progress.py reported it disagreeing with them. Today's row only; no past row was touched. The LibreOffice side genuinely improved by 18 documents. The Google side is the fall.

## What the fall is

The result store says it, not a report. Of the 244 result files, 53 carry a Google verdict and the rest carry a page-count refusal. 183 of those refusals were written today on one engine, replacing verdicts that had passed on the same documents. Every refusal records more pages than the document wants, and the great majority are over by exactly one page: the document wants 1 page and Google renders 2, with the trailing page holding a stamp drawing and its images.

So this is one construct with one signature, not a corpus of separate defects. A stamp is landing outside the page box.

I did not revert it. The engine in the tree is not the engine that built those bytes, so a revert would be a guess between two engines. The fixer's next measurement on the current tree is what decides it.

## What this pass did

- health.py and health.py --stalled: nothing stopped, so nothing to release
- progress.py: today's row amended to the live tables and committed
- docs-rank.py: rebuilt the documents table health.py had been warning was stale; it now reads up to date
- round.py --reopen: refused, because the phase is fix and not done

## The round

round.py --phase prints fix, round 1 of 3.

## The fixer

status.py reads SILENT. The run holding the slot has recorded 0 attempts, and its last beacon is a corpus conversion. That beacon is inside round.py's stale window, so I did not release the slot: round.py's own ledger records that none of the last sixty fixer runs ended on its own terms and that most were killed by a force release, and doubling a run that is still beating is the move that has hurt.

This is the third slot in a row spent before an attempt. If the next one ends the same way, the conversion step is what has to change.

## The cron platform

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation, and I am not claiming otherwise. Nothing was created, deleted or paused. The calls I would have made are cron list, then cron runs for the two fixer ids in HEALTH-BRIEF's table.

## Step 5

Not taken. No stage has gone a day with nothing moving: the newest stage is a few hours old and the fixer is in a slot now.
