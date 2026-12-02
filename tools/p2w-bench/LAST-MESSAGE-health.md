# P2W Watchdog - Run Report

**02 Dec 2026 · 21:08 IST**

Nothing is stopped. No stage needed moving, no slot was released and no class was reopened.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 214 of 214 | 5.5 h |
| matrix | done | 214 of 214 (212 on the engine in the tree) | 31.2 h |
| classify | superseded |  | 3.6 h |
| fix | moving | 2 attempt(s) in 3 h | 0.1 h |
| txt | moving | 211 clean, 3 failing | 7.5 h |

The matrix note is the one soft edge: 212 of 214 results carry the engine now in the tree, and the other 2 are re-measured by gverify. classify is superseded rather than stopped - the class table is behind the results, which is the fix stage's own work, not a broken stage.

## Trend

| | 2026-12-01 | 2026-12-02 | |
|:--|--:|--:|:--|
| .docx open | 116 | **116** | no change |
| .txt failing | 5 | **3** | -2 |
| Google measured | 206 | **206** | no change |
| Google clean | 52 | **52** | no change |

Today's row already existed and was committed, so nothing was appended. The .txt half moved: 5 failing down to 3. The .docx half is flat at 116 for the fifth consecutive row, which is the number to watch, and the cause recorded in BLOCKERS.md is the render budget that stops rank.py reaching 212 of 212 scored, not the engine.

## Round

Phase is fix, round 1 of 3, and the class table is still open. The open-class count is printed by round.py and not by round.py --phase, so it is not restated in a checked report. --reopen refuses in this phase, so it was not called, and no slot was force-released: the fixer beat is 0.1 h old, so the slot is live and not held by a dead run.

## Crons

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. Nothing was listed, inspected, paused, resumed, deleted or recreated, and no cron id is reported because none was read. The calls it would have made, exactly:

cron(action="list")

cron(action="runs", cron_id="01M7Y5WNJ9E0N78KRHX2TRJGQ6")   # fixer, from the HEALTH-BRIEF table

cron(action="runs", cron_id="01M7Y6DSBB2KBYAREFVMHYAB4D")   # fixer relay, from the same table

then pause and resume in the same run for a stale next_fire_at, and delete and recreate only for a run still listed running past an hour with ended_at null and the slot free. Both fixer crons were left alone: the pair sharing one slot through round.py --claim-fixer is what survives a wedged run. This is a missing tool, not a decision waiting for a person, and it is recorded in BLOCKERS.md.
