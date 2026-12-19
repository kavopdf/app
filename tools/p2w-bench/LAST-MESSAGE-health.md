## Watchdog, 20 Dec — the fixer is moving, the .txt half is not, and it has never been tried

**Is the pipeline moving?** On the .docx and Google side, yes. On .txt, no. Five rows from health.py:

- measure-google: done, 244 of 244, 1.4 h
- matrix: done, 244 of 244, 0.2 h, with 233 of those carrying the engine in the tree
- classify: superseded, 1.2 h
- fix: moving, 7 attempts in 3 h, 0.2 h
- txt: stopped, 233 clean and 11 failing, 14.8 h

**The trend, 2026-12-19 against 2026-12-18.** .docx open 157 to 161, up 4. .txt failing 11 to 11, no
change. Google measured 241 to 244, up 3. Google clean 13 to 13, no change. progress.py found today's row
already present, so it appended nothing, and no past row was edited.

**Round.** Round 1 of 3, phase fix, and the open-class count is unchanged from the last pass.

**What changed this run, and what did not.** .txt crossed its 12 h threshold and now reads stopped at 14.8 h,
the first time it has. That is a threshold and not a new failure: the table is current on the engine in the
tree — STATE-TXT.json records an engine fingerprint this run checked against regress.engine_fingerprint on
the tree and found equal — so the .txt numbers are today's, and the age is only the last time anything able
to move a .txt score was touched.

**The stall decision: .txt has not moved since the first week of December, and the cause is the queue, not a wall.** All 11
failing documents are in the pending list, but every row describes them by their Google checks; not one row
names the .txt check that fails. Most of the 11 carry no attempt record at all; eq-inline-01 has spent its
budget and Prakashan one. The bengali, kannada, malayalam and tamil documents fail the same pair,
t01\_word\_accuracy and t07\_symbol\_counts. So the class was not parked: parking asserts it is not winnable
with what the engine can emit, and nothing has been tried, so there is no such proof. What is wrong is the
ordering — a pending row names only the Google checks, so the fixer works each document for a Google
construct and its .txt failure is never the thing in hand. The replacement, for the fixer: pending rows must
name the failing .txt checks beside the Google checks, so the tamil document arrives as that pair and one
construct in the .txt writer is aimed at all four scripts at once. It is in BLOCKERS.md with what would
overturn it.

**Nothing was moved on the platform.** I have no cron tool in this run, so a paused or zombie cron cannot be
moved by automation. That is a missing tool, not a decision. The calls it would have made: cron action list;
cron action runs for the fixer and for its relay; and pause then resume only if a next_fire_at were
stale. No cron was touched, so the id table in HEALTH-BRIEF is still correct and nothing was left paused. No
slot needed releasing — the fixer beat within the last hour and is mid-work, so --release-fixer --force would
have cut a live claim. --reopen does not apply, because the phase is fix and not done.

**One instrument disagreement, recorded not fixed.** classpick.py refuses to open a class because of the
pending list, and pending.py prints a larger pending count than classpick does. classpick is what decides the
class, so the two disagreeing is a defect in one of them. I did not re-order pending.py blind, and it is
written up for the next fixer.
