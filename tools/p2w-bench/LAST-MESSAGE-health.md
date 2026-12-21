# P2W Watchdog - Run Report

**21 Dec 2026 · 09:12 IST**

The question is one: is the pipeline moving? It was not. The fix stage read stopped, and what held it was a dead run inside the slot, not a missing worker. I released the slot, and health.py now reads fix moving.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 26 of 244 | 1.6 h |
| matrix | done | 244 of 244 (234 on the engine in the tree) | 1.6 h |
| classify | waiting |  | 1.3 h |
| fix | moving | 6 attempt(s) in 3 h | 0.5 h |
| txt | moving | 233 clean, 11 failing | 1.6 h |

Round 1 of 3, phase fix: the fixer runs until no class is open.

## Trend

| | 2026-12-20 | 2026-12-21 | |
|:--|--:|--:|:--|
| Google clean | 21 | **21** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 11 | **11** | no change |

progress.py found today's row already written and appended nothing, so nothing was committed for it and no past row was edited. Every counter is unchanged against the previous row.

## What was stopped, and what I did about it

The fix stage read stopped in health.py and in health.py --stalled alike: a run still marked running had not beaconed for longer than round.py's own stale window, and round.py only frees a fixer claim once that window has passed - so a run before it stands down and one after it takes over, and if the platform keeps the old one running, nothing ever takes over.

status.py called the claim LIKELY DEAD: stale, one attempt, none kept, a run that started and then stopped reporting. ROUND.json put the claim at 02:27Z and its last beat at 02:35Z against a pass clock of 03:39Z.

I released it with round.py --release-fixer --force, which printed fixer released (forced). status.py now reads IDLE, no fixer claim - the slot is free, and health.py reads fix moving with 6 attempt(s) in 3 h. RUN-LOG.md carries the release line; the reason for the release is in BLOCKERS.md, because the call itself carried no reason flag.

## The counters are flat, and the attempt rate behind them is falling

.txt failing has read 11 on every row since 10 Dec 2026, and .docx open has not gone below 161 since 19 Dec 2026. Attempts recorded in RUN-LOG.md fell across the last days, and none of today's were kept. That is the number to watch, not the two outcome counters on their own: the counters can stand still while a fixer makes attempts, but they cannot move once it stops making them.

## The stall is past a day, so it is decided here

Decision: do not park a class, do not replace the approach, do not call the instrument lying.

pending.py prints the queue with its head rows as regressions carrying no attempt at all, and flags them in its own words: this document was better on 15 Nov - a commit since then made it worse. classpick.py --exhaust would park a class on the grounds that the engine cannot emit what the class needs, and these documents are the engine's own output scoring better on this same corpus on 15 Nov. So the class is winnable, the loss is a regression to be reverted, and reverting it is the fixer's work rather than a park.

The instrument is not lying either: RANKING-TXT.csv names each failing document with its failing check ids, so .txt failing is counting real, separate failures.

What would overturn this: a pass in which the head rows are attempted and revert with a measurement showing the 15 Nov form is unreachable on this engine, or two consecutive passes recording no attempt at all.

## The cron tool is missing, and that is not a decision

This watchdog has no cron operation in its tool list, and a tool_search for cron list, create, delete and runs returned no cron tool at all. So the platform steps did not run: no cron state was read, nothing was paused, resumed, deleted or recreated, no cron id changed, HEALTH-BRIEF's table is untouched, and no cron was left paused.

Consequence: whether the fixer cron and its relay are enabled, paused or firing is unverified by this pass, and a paused or zombie cron cannot be moved by automation from here. The calls it would have made are named in BLOCKERS.md.

## Two readings this pass could not take

measure-google answers over 26 of 244 because the corpus is not built on this pod, so its store cannot be compared to the engine in the tree. That is a cold pod, not a stopped stage, and it is why stage.py prints measure-google while round.py prints phase fix. classify is waiting on it.
