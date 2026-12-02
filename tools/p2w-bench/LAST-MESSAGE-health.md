## Pipeline moving — nothing stopped

`health.py --stalled` exits clean and its blocker list is empty. No stage is stopped, so there is nothing to
unstick and no cron was touched.

| stage | state | progress | age |
|---|---|---|---|
| measure-google | done | 214 of 214 | 11.8 h |
| matrix | done | 214 of 214 | 19.2 h |
| classify | superseded | — | 10.5 h |
| fix | moving | 2 attempts in 3 h | 0.5 h |
| txt | moving | 211 clean, 3 failing | 7.1 h |

matrix still carries its standing note: 212 of the 214 results hold the engine in the tree, the rest are
re-measured by gverify.py --lo-stale. That is the designed gap, not a stall. `round.py --phase` reads phase
fix, round 1 of 3.

**Trend row.** Today's row already existed and `progress.py` appended nothing, so no past row was touched.
2026-12-02 reads docx open 116, txt failing 3 of 214, google 206 with 52 clean. Against 2026-12-01: docx
open 116 to 116, txt failing 5 to 3, google 206 to 206, google clean 52 to 52. txt moved, the other three
did not.

**The one thing worth saying.** docx open has read 116 on six consecutive rows, and google clean has read 52
for two. Beside that the fixer's counter reads 2 attempts in the last 3 h, 0 kept, 0 partial, and
`status.py` puts its rate at 1.1 attempts per hour against its own stated floor of 1.5. The new evidence
this pass is where those attempts go: in the last day ATTEMPTS.json records 11 entries on
18\_displacement and every one moved 0, while what did land in that window was txt - a
60\_text\_column\_right\_edge lead that moved 5 and a t01\_word\_accuracy attempt kept that moved 1. So the
fixer is running and choosing the same expensive docx class over and over, which is why docx stays pinned
while txt clears. Recorded in BLOCKERS.md with the attempt count beside it.

**The redirect stands.** The docx stall is past a day and the decision is the same one, restated on today's
evidence: flowing text, no class parked, no rewrite. txt is still clearing documents, so one construct at a
time still produces results, and `classpick.py` has rotated off 18\_displacement - it now suggests
t12\_word\_invention on an open lead. Parking the class would assert it is not winnable, and 11 zero-moved
attempts prove it is expensive, not impossible. What would overturn this is docx open rising with google
clean falling, or txt attempts that stop landing while the attempts keep coming.

**Slot.** `status.py` reads the claim sixteen minutes old, the last beacon sixteen minutes ago, the run
started at 07:20 and carrying 2 attempts recorded. A run that beaconed sixteen minutes ago is
alive inside a step it did not announce, and an attempt costs about seven minutes. No force release, and no
reopen - the phase is fix, so reopen would refuse.

**No cron tool in this run.** A paused or zombie cron cannot be moved by automation here. Nothing was
listed, paused, resumed, deleted or recreated, and no cron id is reported because none was read. The calls
it would have made: cron(action="list"), then cron(action="runs") on the fixer and on its relay from the
HEALTH-BRIEF table, then pause and resume in the same run for a stale next\_fire\_at, or delete and recreate
for a run still listed running past an hour with the slot free. This is a missing tool, not a decision
waiting for a person. Both fixer crons were left alone - the pair sharing one slot is what survives a wedged
run.
