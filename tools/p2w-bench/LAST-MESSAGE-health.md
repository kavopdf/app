# P2W Watchdog - Run Report

**29 Nov 2026 · 21:07 IST**

> Nothing is stopped. The pipeline is moving; the headline number is not.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 214 of 214 | 10.4 h |
| matrix | done | 214 of 214 (213 on the engine in the tree) | 8.3 h |
| classify | superseded |  | 4.4 h |
| fix | moving | 4 attempt(s) in 3 h | 0.6 h |
| txt | moving | 209 clean, 5 failing | 8.2 h |

## Trend

| | 2026-11-28 | 2026-11-29 | |
|:--|--:|--:|:--|
| .docx open | 116 | **116** | no change |
| .txt failing | 5 | **5** | no change |
| Google measured | 206 | **206** | no change |
| Google clean | 50 | **48** | -2 |

## What this pass did

- health.py --stalled exited 0 and printed nothing is stopped, so there was no stage for a pause, a resume or a zombie recreation to act on.
- The fixer slot is free, not held by a dead run. ROUND.json carries fixer_started at 0 and the newest commit is release: fixer frees the slot, landed half an hour before this pass. round.py --release-fixer --force was not run: there was nothing to release, and forcing it on a live claim would hand one slot to two runs.
- round.py --phase prints fix, so round.py --reopen had nothing to reopen.
- progress.py appended nothing, because today already has a row.

## The flat row, and what is behind it

docx open has read 116 on 28 Nov and 29 Nov, and on the day before them, and txt failing has read 5 on 28 and 29. The fix stage is not idle - health reports 4 attempt(s) in 3 h - but no attempt today is recorded as kept, so the work is landing as leads and reverts rather than as documents.

## The wall moved: it is the instrument now, not the commit gate

The pass at 15:05 IST, reaffirmed at 18:11, decided the wall was the commit gate. The fixer's own measurement at 20:31 overtakes that reading and this pass adopts the newer evidence:

- The gate has a producer. The P-A patch was converted across the whole corpus in fourteen minutes and scored across most of the 213-document table in forty-three minutes, and rank.py and the gate.py extractions were driven with real dist2 output for the first time.
- The patch lost and was reverted. More scored documents got worse than got better, with a median delta of zero, which is a working measurement refusing a bad change - what the gate exists for.
- What is left is ten documents that soffice will not render. Two never start at all: one batch logged no render in 0 s, which is a wedged soffice process and not a slow document. After two failures p2w.py retires a document permanently.

Decision: the instrument is the wall. The class work is not exhausted and the approach is not wrong. The gate cannot be earned while a launch failure is recorded as a document that can never render, so the next fixer slot belongs to the retirement rule in p2w.py and the soffice launch, not to another construct. The fixer's own finding supports that order: the same documents render by hand in seconds, and six of six in one batch, so the paper is fine and the launch is not.

What would overturn it: the ten documents rendering in a clean batch while the gate stays red would put the wall back at the gate. A construct change landing a kept attempt before the launch is fixed would say the launch was never the wall.

## No cron tool in this pass

This watchdog's declared tool list carries no cron operation, so no cron was listed, inspected, paused, resumed, deleted or recreated, and no cron id is reported because none was read. The calls it would have made: cron(action=list), then cron(action=runs, cron_id=...) for the fixer and the fixer relay, and pause followed by resume only for a stale next_fire_at.

A paused or zombie cron cannot be moved by automation from this pass, and nothing else in the system reports a paused cron. This is a missing tool, not a decision waiting for a person. Both fixer crons were left alone: the pair sharing one slot through round.py --claim-fixer is what survives a wedged run.
