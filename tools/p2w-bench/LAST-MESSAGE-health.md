## Watchdog - 2 December, 00:00 IST

**The pipeline is moving. Nothing is stopped, and I changed no cron, no slot and no engine file.**

### The five stages

- **measure-google** - done, 214 of 214, age 2.7 h.
- **matrix** - done, 214 of 214, age 10.1 h; 212 of 214 results carry the engine in the tree.
- **classify** - superseded, age 1.4 h.
- **fix** - moving, 4 attempts in 3 h, age 0.1 h.
- **txt** - moving, 211 clean and 3 failing, age 0.1 h.

health.py --stalled exits 0 and its blocker list is empty.

### The trend

Today's row already existed, so progress.py appended nothing. It reads docx open 116, google 206 with 52 clean, and the change against 2026-11-30 as: docx open 116 to 116 (no change), txt failing 5 to 5 (no change), google 206 to 206, google clean 48 to 52.

So the docx leg has now read 116 for five rows running, while the txt leg is ahead of its stored row: the live read is 3 failing against the 5 in the row, because progress.py does not rewrite a row it already has. The fixer attempt count beside that flat row is 4 attempts in 3 h.

### The round

round.py --phase prints fix, round 1 of 3, with classes still open. That is the correct phase while classes are open, so --reopen was not called and had nothing to do.

### What I did not do, and why

The fixer slot is free, not wedged: ROUND.json carries fixer_started 0 with the last beat 0.23 h ago, so no dead run is holding it and --release-fixer --force was not called.

**This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation.** Nothing was listed, paused, resumed, deleted or recreated, and no cron id is reported because none was read. The calls it would have made: cron(action="list"), then cron(action="runs") on the fixer and its relay, then pause and resume for a stale fire time, or delete and recreate for a run listed running past an hour with no end time. Both fixer crons were left alone - the pair sharing one slot is what survives a wedged run.

### The stalled leg, decided on the evidence

docx open has not moved for more than a day, and I am not parking the class. The txt leg is moving, with 211 clean against the 5 in the stored row, and google clean rose 48 to 52 on the same day, so declaring docx unwinnable would assert a wall the evidence does not show. The redirect to the txt leg keeps paying. That flips if a docx row moves below 116, or the txt leg stops moving while the attempt count climbs.

Full record, including the exact cron calls I could not make, is in tools/p2w-bench/BLOCKERS.md.
