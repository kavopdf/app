# Watchdog — the pipeline is moving, and the score row is flat again

**16 Dec 2026 · 12:08 IST**

## Five stages, from health.py

| stage | state | progress | age |
|---|---|---|---|
| measure-google | moving | 8 of 244 | 0.6 h |
| matrix | done | 244 of 244 | 0.6 h |
| classify | waiting | — | 1.5 h |
| fix | moving | 5 attempt(s) in 3 h | 0.1 h |
| txt | moving | 233 clean, 11 failing | 0.8 h |

health.py --json carries no blockers. Nothing is stopped, so no stage needed unsticking.

classify reading waiting is not a stall. The class table is older than the results while the fixer
works, which is the design. measure-google at 8 of 244 is not a loss either: only the results that
carry the engine now in the tree count, and the engine moved when the fixer's attempts were reverted
this morning. That stage is moving, not regressing.

## The trend row, from progress.py

Today's row already existed, so nothing was appended and there was nothing to commit on
benchmarks/PROGRESS.md. Against the last row:

| | last | today |
|---|---|---|
| docx open | 157 | 157 |
| txt failing | 11 of 244 | 11 of 244 |
| google | 235 | 235 |
| google clean | 13 | 13 |

No movement on any of the four. This is the flat row the brief asks to be named, and the fixer's
attempt count beside it is 5 attempt(s) in 3 h. It has been recorded in BLOCKERS.md.

## Round

round.py --phase reads fix, so round.py --reopen does not apply — that call is for a done phase with
documents still failing, and this phase is not done.

The slot is free. status.py reads IDLE with no fixer claim, so round.py --release-fixer --force was
not run: there is nothing to release, and a forced release while a claimant is still writing is how
two sandboxes came to work one tree this morning.

## STEP 5 — the flat score, decided on the evidence

The score has not moved, and this is still not a coordination problem. The fixer is working: beacons
land every minute, two attempts and a full Google round trip were committed before 12:00 IST, and the
engine is reverted clean with the gate PASS.

The previous pass left the class open on one condition — that both live arms be built and refused with
their numbers. Half of that has now happened. A2, the absolute-gap cap, was built and measured and
refused on its own stated criterion: the property-off build is byte-identical at 244 of 244, and with
it on it changes 2 documents and not 330_cad_drawing_sheet, so the gap is not written where that arm
looks. A1, the anchor-only carriers on eq-matrix-05, is still live and still untried.

So the class is not parked this pass, and classpick.py --exhaust was not run. What would overturn
that: A1 built and refused with its numbers, at which point the class is parked with that proof.

## No cron tool

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. Nothing was
recreated, no cron id changed, the table in HEALTH-BRIEF.md is untouched, and no cron was left paused.
The calls I would have made, against the ids read from that table:

cron(action="list"), then cron(action="runs") for the fixer and for the relay, both of the pair read,
then cron(action="delete") and cron(action="create") only if the newest run is running with a null
ended_at, older than an hour, with the slot free; and cron(action="pause") followed by
cron(action="resume") for a stale next_fire_at.

I would not have deleted either fixer on this evidence: the slot is free, the pair is one owner
through round.py --claim-fixer, and deleting one of them puts the silent-dead failure back.
