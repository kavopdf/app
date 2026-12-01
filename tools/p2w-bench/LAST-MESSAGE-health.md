## Watchdog - pipeline is moving except the fix slot, which frees itself before the next fire

Corpus 214 documents.

**The five stages, from health.py.** measure-google is moving, 89 of 214, age 0.1 h. matrix is done,
214 of 214, age 0.2 h, and 81 of those carry the engine in the tree. classify is waiting, 13.6 h,
behind the measurement. txt is moving, 209 clean and 5 failing of 214 measured, age 0.4 h. fix is
stopped, 5 attempts in the last 3 h, age 0.5 h.

**The fix row is a slot, not a dead pipeline.** The run holding it started at 11:21, recorded 2 attempts and kept 0, and has not beaconed for a while.
round.py frees a fixer claim once its stale window runs out, so the slot frees itself before the next
fixer fire takes it. I did not force-release it: a release now would move a clock no run is waiting on, and would
take the slot from a run that wrote to the tree after its last beacon.

**The trend row did not move.** progress.py appended nothing because today already had a row. Today:
docx open 116, txt failing 5 of 214, google 206 scored with 52 clean. Against the previous row:
docx open 116 to 116, txt failing 5 to 5, google 206 to 206, google clean 48 to 52. docx open has now
read 116 on five consecutive rows. Beside those two numbers: 5 fixer attempts in the last 3 h, and 2
attempts with 0 kept in the run that just ended.

**Round state, from round.py --phase.** Round 1 of 3, phase fix.

**The one number that moved moved on measurement, not on an engine change.** google clean went 48 to 52
as the LibreOffice stale backlog closed. The fixer's last attempt built the room-floored spacer spend,
measured it in Google on the engine in the tree, and came out neutral - not landed.

**STEP 5 decision, recorded in BLOCKERS.md.** The magnitude direction the earlier entry named as the
replacement has now been tested and is neutral, so the approach is wrong rather than the class or the
instrument. The next slot on this class should establish what the 18\_displacement check actually
compares, before another gap-carrier variant is built. Not parked: the patch does move the bytes it
claims to, and the sample was small.

**This watchdog has no cron tool.** A paused or zombie cron cannot be moved by automation from this run.
That is a missing tool, not a decision owed by a person. The exact calls, had it existed, are
cron(action="list") and cron(action="runs", cron_id=...) with the id read from the HEALTH-BRIEF table.
No cron was recreated by this run, and this report does not claim one was. STEP 4A and 4B did not run.
STEP 4C does not apply: the round is in phase fix, not done. STEP 4D did not run: the slot frees itself
before the next fire, so no dead run holds it past its window.

Full reasoning, the clock arithmetic and what would overturn the decision are in BLOCKERS.md.
