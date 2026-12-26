# P2W Watchdog — 26 Dec 2026, 06:05 IST

> Nothing is stopped once the classify instrument is corrected: health.py was reading classify stopped on a table a fresh regeneration reproduces row for row. The fixer slot went silent past its stale window and the next cron run takes it over. The clean count reads 28 of 244 on the engine in the tree and is STALE.

## Clean count

truthnow.py: clean 28 of 244, engine 108b18688a15b3fc, newest measurement older than the 180-minute limit - STALE. Do not quote this as the current count; it is the last measurement on this tree, not a fresh one.

## Stages

health.py after the instrument fix, and health.py --stalled exits 0: nothing is stopped.

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 3.9 h |
| matrix | done | 244 of 244 | 3.9 h |
| classify | superseded | | 8.3 h |
| fix | moving | 4 attempt(s) in 3 h | 0.3 h |
| txt | moving | 240 clean, 4 failing | 1.5 h |

## Trend

progress.py appended the 2026-12-26 row (committed): flat against 2026-12-25 on all four columns, the fifth consecutive flat row.

| | 2026-12-25 | 2026-12-26 | |
|:--|--:|--:|:--|
| Google clean | 28 | 28 | no change |
| Google measured | 244 | 244 | no change |
| .docx open | 161 | 161 | no change |
| .txt failing | 4 | 4 | no change |

## What this pass did

- Phase: fix (round.py --phase). round.py --reopen not applicable; it refuses while nothing is done.
- classify read stopped at 8.3 h because the class table was committed at 16:14 UTC on 25 Dec and the newest result it summarises is a fixer gcheck at 20:40 UTC. The classifier cron is alive: its last stand-down commit is 23:16 UTC, and classify_google.py --check prints up to date - a fresh regeneration writes the committed rows exactly. The instrument was wrong, not the stage. health.py now accepts a regeneration that reproduces the committed rows as proof of currency, the same shape as the .txt stamp fix; checked both ways (identical rows -> superseded, one row altered -> stopped). health.py --stalled now exits 0.
- The fixer slot is stale, not live: status.py verdict LIKELY DEAD, the claim from 05:18 IST unrenewed past round.py's stale window, run started 05:01, 1 attempt recorded and nothing kept. round.py --release-fixer --force was NOT called: a stale claim is reaped by the next run's claim(), which round.py notes as a previous run that ended without releasing. Claims have landed about hourly (05:18 IST the last), so the next cron fire takes the slot.
- Wasted slots, RUN-HISTORY.json: the last two closed records both carry produced_nothing - the 01:55 slot, released with no attempt, and the 21:59 slot, 3 attempts and no document improved. Recorded in BLOCKERS.md with the fixer's attempt count beside the flat trend.
- No cron tool in this run: STEP 3 and STEP 4 A/B did not run, and no cron was created, paused or resumed. Recorded in BLOCKERS.md.
