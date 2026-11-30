# P2W Watchdog - Run Report

**30 Nov 2026 · 12:22 IST**

> Fix was stopped when this pass opened and is moving now. Nothing is stopped at the end of it.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 214 of 214 | 10.8 h |
| matrix | done | 214 of 214 (213 on the engine in the tree) | 23.6 h |
| classify | superseded |  | 10.7 h |
| fix | moving | 1 attempt(s) in 3 h | 1.0 h |
| txt | moving | 209 clean, 5 failing | 2.7 h |

## Trend

| | 2026-11-29 | 2026-11-30 | |
|:--|--:|--:|:--|
| .docx open | 116 | **116** | no change |
| .txt failing | 5 | **5** | no change |
| Google measured | 206 | **206** | no change |
| Google clean | 48 | **48** | no change |

Today's row is identical to yesterday's on all four columns, and progress.py appended nothing because today already has one. Beside it sits the fixer's count: 2 attempt(s) in 3 h, none kept. docx open has read 116 since 27 Nov and txt failing has read 5 since 28 Nov.

## What this pass found and did

At 12:04 IST health.py --stalled printed STOPPED: fix. A fixer run had claimed the slot at 11:16 IST, set its doing string to corpus prep, and never beaconed again; status.py returned LIKELY DEAD, with the claim past the stale window and the doing string frozen for the whole hour.

I did not force-release it. round.py frees a fixer claim on its own well before this pass read it, so the slot was already resolving itself, and RUN-HISTORY.json records that force release is what has been ending runs: the great majority of recent fixer runs were reaped by it and none ended on their own terms.

I watched instead, and it paid. At 12:12 IST a fresh fixer beacon landed on origin with the doing string restarted at corpus prep from the first slice; at 12:15 IST a claim commit appeared, and at 12:16 IST the fixer took the slot. health.py now prints fix moving with 1 attempt(s) in 3 h, health.py --stalled exits clean, and round.py --phase prints fix. The dead-run takeover works, and it worked without a force release.

The cost is worth naming: the run that died did so inside corpus prep, and the run that took over restarts the same prep from the first slice, so one slot was spent twice on the same work before either could make an attempt. If the next pass finds another run dead inside prep with no attempt recorded, the decision to take is about the prep, not about the class. That reasoning and its evidence are in BLOCKERS.md from this pass.

## Cron

No cron tool in this pass's tool list, so the cron steps did not run: no cron was listed, inspected, paused, resumed, deleted or recreated, and no cron id is reported because none was read. This watchdog cannot move a paused or zombie cron by automation; that is a missing tool, not a decision waiting for a person. The calls it would have made, exactly:

cron(action="list")
cron(action="runs", cron_id="01M7Y5WNJ9E0N78KRHX2TRJGQ6")
cron(action="runs", cron_id="01M7Y6DSBB2KBYAREFVMHYAB4D")

and pause then resume, only for a stale next_fire_at. Both fixer crons were left alone: the pair sharing one slot through the claim is what survives a wedged run.
