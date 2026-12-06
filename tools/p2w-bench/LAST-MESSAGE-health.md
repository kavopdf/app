## The pipeline was stopped, and it is moving again

One stage was stopped when this pass began. It is not stopped now: health.py --stalled exited 1 on fix at the start, and after the release below it exits 0 with every stage reading done or moving.

| stage | state | progress | age |
|---|---|---|---|
| measure-google | done | 244 of 244 | 32.0 h |
| matrix | done | 244 of 244, 243 on the engine in the tree | 14.6 h |
| classify | superseded | | 9.1 h |
| fix | moving | 1 attempt in 3 h | 1.3 h |
| txt | moving | 229 clean, 15 failing | 0.0 h |

## What was stopped, and the evidence

The fix row said a run was still marked running but had not beaconed for the best part of an hour. The claim had been taken shortly before eight in the evening and its last beat was at 20:17, in the middle of a corpus slice: the beat stream in TIMELINE.jsonl runs every few seconds up to that minute and then stops dead, and nothing beaconed after it. The stale window the pipeline sets for this slot had long passed, so what held the slot was a corpse.

## What I did

round.py --release-fixer --force at 21:10, reason written into BLOCKERS.md. status.py now reads IDLE, no fixer claim, the slot is free. No engine file was touched, nothing in Drive was deleted, no cron was paused.

The merge that needed care: the baseline cron released its own slot at 21:05 and pushed a ROUND.json that still carried the dead fixer claim. Pushing this pass's file as it stood would have re-stamped a stale baseline claim and blocked that slot for another stale window. The committed ROUND.json carries no fixer claim and no baseline claim, and the baseline run's txt restamp is left exactly as that run committed it.

## The trend

| | 05 Dec | 06 Dec | change |
|---|---:|---:|---:|
| docx open | 134 | 134 | 0 |
| txt failing | 16 | 15 | -1 |
| google | 236 | 236 | 0 |
| google clean | 71 | 71 | 0 |

A row that does not move is the signal, and docx open did not move, with 1 attempt in 3 h beside it. The .docx leg is the one the rotation was changed to favour, so a flat row there is the thing to watch. Today's row was amended with progress.py --amend because the committed one disagreed with the live table; no past row was touched.

## Phase

round 1 of 3, phase fix, 243 of 244 documents scored. The txt table was restamped on the current engine during this pass, which is why its age is under a minute.

## The cron tool

This watchdog has no cron tool. No cron was listed, paused, resumed, deleted or created this pass, and none is claimed to have been. A paused or zombie cron therefore cannot be moved by automation; the calls would have been cron(action="list") and cron(action="runs", cron_id=...), with ids read from the HEALTH-BRIEF table rather than from memory. That is a missing tool, not a decision for a person. The two fixer crons, the fifty-past and the ten-past relay, share one slot through round.py --claim-fixer by design, so a freed slot is taken by whichever fires first; I left that pair alone.
