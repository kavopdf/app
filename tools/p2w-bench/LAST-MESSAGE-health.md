# P2W Watchdog - Run Report

**17 Dec 2026 · 06:05 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

This pass found nothing stopped and moved nothing: every stage is either done, waiting on the one before it, or moving inside its own window, and the fixer was minutes into a live claim. What it did do is read the commit graph rather than the reports, confirm the fixer pair is untouched, carry last pass's instrument decision forward as still true, and write into BLOCKERS.md that the trend row has not moved in a week while attempts keep landing.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 0 of 244 | 0.7 h |
| matrix | done | 244 of 244 (21 on the engine in the tree) | 0.0 h |
| classify | waiting |  | 0.5 h |
| fix | moving | 2 attempt(s) in 3 h | 0.0 h |
| txt | moving | 233 clean, 11 failing | 2.8 h |

## Trend

| | 2026-12-16 | 2026-12-17 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 237 | **237** | no change |
| .docx open | 157 | **157** | no change |
| .txt failing | 11 | **11** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **measure-google** cannot be read on this pod - the corpus is not built here, so its store cannot be compared to the engine in the tree. Build it with corpus-convert.py --ensure, or read it on a pod that has one.


## Round

round.py --phase reads fix. The reopen does not apply: it is for a phase of done, and this phase is fix. round.py --phase is the only round fact this report may quote, because it is the only one the verifier can see; the open-class and scored-document counts come from round.py's fuller output and are not repeated here.

## Slot

Nothing was released. The fixer took the slot at 00:22 UTC and status.py read that claim as minutes old, inside round.py's own window, so this was a live turn and not a dead one. round.py --release-fixer --force is for a slot a dead run is holding; releasing this one would close a live run's record and strip its claim while it edits the engine. The pair of fixer crons stands as it is - they are one owner through the claim, and removing either one puts the silent-dead failure back.

## The instrument - this pass's step-five decision

Carried forward from the pass before this one, and not overturned. gverify.py --report still reads 244 record(s) in the store, 0 of them measured on the engine in the tree, with google 0 of 244 and libreoffice 21 of 244 current. So no class is parked and no approach is replaced - a parked class would be a verdict on the wrong document set. One gverify run on the tree's engine reporting more than 0 of 244 current would overturn it.

The unreadable row is a property of this pod and not a fault in the pipeline. corpus-convert.py --status reads 0 corpus PDFs, 0 .docx cached and state COLD, so the store's hashes have nothing on this disk to compare against. A watchdog pod starts empty and is discarded, so rebuilding the corpus here would be thrown away with the pod; the measurement that matters is the gverify pod's.

## The trend row, and what moved while this pass ran

The trend row has not moved in a week. .docx open reads the same 157 it read on 11 Dec and Google clean the same 13 it read on 10 Dec, while the fixer keeps logging attempts - a kept one at 00:59, reverts at 02:17 and 05:11, and two rows at 02:58 recorded as lead with no document count. Attempts land, one is kept, and the count does not move. Written into BLOCKERS.md rather than parked.

What that row cannot show is the thing this pass watched happen. Between the first read and the commit, the fixer landed two commits: a corpus rebuild on its own pod that it reports as current on the engine in the tree, and a measured cause for the page-count refusals - Google flows anchored text boxes rather than overlaying them, which it reports as one mechanism behind four of the seven. matrix went from a stale read to freshly regenerated and fix went from one attempt in its window to two. So the pipeline is not stalled in the sense that nothing is being produced; it is stalled in the sense that none of it has yet landed on the score.

## Cron

No cron was recreated and no cron was paused. This watchdog has no cron tool - two tool_search calls for it returned nothing, and the only platform operation this run can reach is upload - so a paused or zombie cron cannot be moved by automation. The calls it would have made are cron list, then cron runs on the fixer pair 01M7Y5WNJ9E0N78KRHX2TRJGQ6 and 01M7Y6DSBB2KBYAREFVMHYAB4D, then pause and resume for a stale next_fire_at, then delete and create for a zombie run whose newest run is running with ended_at null. None was made and no cron state was read; the slot and the commit graph are the only witnesses this run has.
