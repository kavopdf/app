## Pipeline moving — nothing stopped

health.py --stalled exits clean. No stage is stopped, so there is nothing to unstick and no cron was
touched.

| stage | state | progress | age |
|---|---|---|---|
| measure-google | done | 214 of 214 | 8.9 h |
| matrix | done | 214 of 214 | 16.3 h |
| classify | superseded | — | 7.6 h |
| fix | moving | 3 attempts in 3 h | 1.2 h |
| txt | moving | 211 clean, 3 failing | 4.3 h |

matrix still carries the standing note: 212 of 214 results hold the engine in the tree, the rest are
re-measured by gverify.py --lo-stale. That is the designed gap, not a stall. round.py --phase reads
phase fix, with 3 rounds in the round and no round closed.

**Trend row, appended and committed.** 2026-12-02: docx open 116, txt failing 3 of 214, google 206 with 52
clean.

**The one thing worth saying.** docx open has read 116 on every row since late November, and the fixer is
landing 3 attempts in 3 h with none kept. txt is not flat — it fell from 5 failing to 3 today — and google
clean sits at 52. So the fixer runs, attempts land, and no docx document has moved in days. That is
recorded in BLOCKERS.md with the attempt count beside it, and the flowing-text redirect stands: nothing
measured shows the docx class is unwinnable, and txt is still clearing.

**Slot.** The fixer run's last beacon was 12 minutes old and its claim younger than that, so it is alive,
not a zombie. No force release, and no reopen — the phase is fix, so reopen would refuse.

**No cron tool in this run.** A paused or zombie cron cannot be moved by automation here. Nothing was
listed, paused, resumed, deleted or recreated, and no cron id is reported because none was read. The calls
it would have made: cron(action="list"), then cron(action="runs") on the fixer and on its relay from the
HEALTH-BRIEF table, then pause and resume in the same run for a stale next_fire_at, or delete and recreate
for a run still listed running past an hour with the slot free. This is a missing tool, not a decision
waiting for a person. Both fixer crons were left alone — the pair sharing one slot is what survives a
wedged run.
