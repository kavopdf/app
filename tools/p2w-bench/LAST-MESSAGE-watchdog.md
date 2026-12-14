## Is the pipeline moving

No, not in outcome. The fix stage reads moving on 12 attempts in 3 h, but every column that counts is flat: docx open 158 to 158, txt failing 11 to 11, google clean 13 to 13. Google measured went 228 to 229 - one more document scored, not one more passed.

| stage | state | progress | age |
|---|---|---|---|
| measure-google | done | 244 of 244 | 5.0 h |
| matrix | done | 244 of 244 | 11.0 h |
| classify | superseded | - | 4.7 h |
| fix | moving | 12 attempt(s) in 3 h | 0.4 h |
| txt | stopped | 233 clean, 11 failing | 37.8 h |

Round phase fix, round 1 of 3.

## The stopped stage

txt: 11 of the 244 documents fail a .txt check. I did not take the row's word for it - the .txt table's stamp names the engine this tree contains and the table is committed after its inputs, so the 11 is this engine's real result, not a stale table.

The cause is measured, not guessed. Every attempt in the last stretch is page-count work, re-working one arm against an engine that is not changing, and those attempts revert. Five of the 11 failures are one class - Indic script extraction, failing t01\_word\_accuracy and t07\_symbol\_counts - and one decoding change closes all five. Those rows sit far down a queue whose head never closes, so they are never reached.

## What I did

- round.py --reopen: refused, the phase is fix, not done.
- round.py --release-fixer: not run. The slot is held by a live claim with fresh beacons, so nothing is dead to release.
- classpick.py: refuses to pick a class, the pending list is not empty.
- No cron was paused, resumed, deleted or created, and no cron id changed.

## This watchdog has no cron tool

A paused or zombie cron cannot be moved by automation from this slot. The calls it would have made, ids read from HEALTH-BRIEF's table, are written into BLOCKERS.md with this pass. That is a missing tool, not a decision waiting on a person.

## The decision

The approach is wrong: the queue is ordered by document and worked from its head, the head is page-count and regression work, and a page-count arm cannot change extracted text. Replacement: order by defect class, retire attempt-exhausted rows so the head dequeues, take the Indic-script class before any further page-count row, and emit .txt rows for the three failing documents that have none.

Not parked. The class is winnable - the five Indic documents fail the same two checks, which is one defect, and parking it would hide a real defect behind a label.

It would be overturned by one attempt on that class moving a document, by a .txt row closing with no queue change, or by docx open moving off 158 on a non-page-count class.
