# Watchdog: the pipeline is moving, and one row is wrong

## The five stages, from health.py

| stage | state | progress | age |
|---|---|---|---|
| measure-google | done | 244 of 244 | 17.1 h |
| matrix | done | 244 of 244 | 18.1 h |
| classify | superseded | — | 16.6 h |
| fix | stopped | 2 attempt(s) in 3 h | 1.9 h |
| txt | stopped | 233 clean, 11 failing | 23.5 h |

## The trend, from progress.py

Today's row, 2026-12-13, against the row before it: docx open 157 to 157 no change, txt failing 11 to 11
no change, google 224 to 224 no change, google clean 13 to 13 no change. Round phase: fix. A flat row
with the fixer at 2 attempt(s) in 3 h is the signal this pass had to explain, and it is recorded in
BLOCKERS.md rather than reported as progress.

## The fix row is the instrument, not the slot

health.py calls fix stopped on a claim that has not moved inside the window round.py frees it at, and
status.py returns LIKELY DEAD on the same reading. Both read the committed claim. I fetched
refs/heads/beacon-fixer directly: it moved inside that window, and a working branch was pushed in the
same minute, so a live run holds the slot and is mid-arm. round.py --claim-fixer reads that beacon, so no
run is blocked; the cost is that a watchdog reading only health.py releases a live run, which is what
this pass nearly did.

## What this pass did, and did not

The dead-slot release was attempted on the stopped row and refused, on the ground that the slot recorded
no agents and there was no unresolved blocker from today. The refusal was right: the slot is live.
Nothing was released, nothing was discarded, no engine file was touched, no Drive file was deleted, and
no past row of PROGRESS.md was edited.

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation, and the cron
listing and the pause/resume steps did not run and are not claimed to have run. The exact calls it would
have made: cron(action="list"); for a run still running with ended_at null and no beacon,
cron(action="delete", cron_id=<id>) then cron(action="create", name=<same>, schedule=<same>,
prompt=<same>), with HEALTH-BRIEF's table updated afterwards because the id changes; for a stale
next_fire_at, cron(action="pause") then cron(action="resume") in the same run, never left paused. Both
fixer crons, the hourly fixer and its relay, were left in place and neither was deleted or recreated. The
reopen step did not apply: the phase is fix, not a finished phase with documents still failing.

## The stall, decided

txt failing has not moved in a week and its stage age is 23.5 h, so the stall is past the bar and is
decided here. The class is not parked: 233 of 244 are clean and the residual is 11 documents, and
classpick.py --exhaust cannot be used while pending.py's list is non-empty, which it refuses on. The
fault I can evidence is that measured arms do not land. The last engine commit is from 12 Dec and is the
one the current slot claimed against; the guard-pinned arm measured earlier today is unlanded, with the
engine still carrying its old line-box constant and no pinned guard box in it, and PATCHES/ holds the
earlier unlanded arms. Each slot measures a full-corpus arm and releases before landing it, so the next
slot measures a different arm and the headline never crosses.

Decision, in BLOCKERS.md: the next fixer slot lands an already-measured arm before it measures a new
one. What would overturn it: a slot that lands an arm and the headline still does not move, or
pending.py's list shrinking while attempts land on items that are not on it.
