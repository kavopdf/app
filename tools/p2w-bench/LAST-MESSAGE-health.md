## Pipeline: measurement moved hard, two stages stopped, neither is code

Measurement is not the wall today. measure-google is done at 244 of 244, 0.2 h old, and google now scores 236 with 54 clean, up from 206 and 52 on the last row. txt is moving, 211 clean and 3 failing out of 214.

| stage | state | evidence |
|---|---|---|
| measure-google | done | 244 of 244, 0.2 h |
| matrix | done | 244 of 244, 0.2 h, 191 carrying the engine in the tree |
| classify | stopped | 15.6 h |
| fix | stopped | 4 attempts in 3 h, 0.4 h |
| txt | moving | 211 clean, 3 failing, 4.9 h |

## The trend row, amended not left stale

progress.py had already written today's row from the 06:05 tables and refused to append a second. The live tables had moved, so I ran progress.py --amend, which rewrote today's row from them and named the old values: docx open 136 of 244, txt failing 3 of the txt corpus, google 236, clean 54. Against 2026-12-02 that is 116 -> 136, 3 -> 3, 206 -> 236, 52 -> 54. The flat 116 streak that five earlier blockers recorded is over, but not because a construct was kept: 30 more documents were measured, so open rose with the corpus and clean rose 2.

## classify is a real stop

The class table is 15.6 h old while the results feeding it are 0.2 h old. This is not the fix-phase stand-down earlier runs described: the phase is fix and the picker still has a table, but that table predates today's measurement. The classifier cron has produced nothing in 15.6 h.

## fix is a platform stop, not a held slot

The newest fixer run ended having landed one attempt and kept none. status.py prints IDLE, the slot is free, so round.py --release-fixer has nothing to release and I did not force one. health.py reads the beacon, older than its silence threshold, as a run still marked running; that is the platform record, not the slot. The relay slot after it produced no run and no claim, so the fixer pair has not fired since that run ended. RUN-HISTORY shows the same shape all morning: runs recorded as killed, never releasing the slot, or found dead with no beat.

## What I could not do, and why

This watchdog has no cron tool. A paused, zombie or unfired cron cannot be moved by automation from here, and no cron was recreated, so there is no id to report. The calls it would have made, against the ids in HEALTH-BRIEF's table:

cron(action="list")

cron(action="runs", cron_id="01M7Y5WNJ9E0N78KRHX2TRJGQ6") for the fixer

cron(action="runs", cron_id="01M7Y6DSBB2KBYAREFVMHYAB4D") for the relay

then pause and resume in one run for a stale next_fire_at, and delete and recreate only for a run still listed running past an hour with ended_at null and the slot free. Both fixer crons were left alone: the pair sharing one slot through --claim-fixer is what survives a wedged run, and deleting one puts the silent-dead failure back. This is a missing tool, not a decision waiting for a person.

Nothing under the engine was read or changed; no instrument was edited; stage.py --set was not called; no past row was edited; no Drive file was touched; no cron was paused; no slot was force-released. Both stops and the amended row are written into BLOCKERS.md and committed.
