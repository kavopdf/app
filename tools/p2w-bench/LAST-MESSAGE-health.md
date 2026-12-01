## Pipeline is moving — nothing is stopped

health.py reads all five stages done or moving, and `--stalled` exits 0.

| stage | state | progress | age |
|---|---|---|---|
| measure-google | done | 214 of 214 | 0.6 h |
| matrix | done | 214 of 214 | 4.3 h |
| classify | moving | — | 1.2 h |
| fix | moving | 6 attempts in 3 h | 0.6 h |
| txt | moving | 210 clean, 4 failing | 0.8 h |

matrix carries a note: only 212 of 214 results carry the engine in the tree, the rest are re-measured by gverify.py --lo-stale.

## Trend — today against 2026-11-30

progress.py found today's row already committed and appended nothing. It prints:

- docx open 116 -> 116, no change
- txt failing 5 -> 5, no change
- google 206 -> 206, no change
- google clean 48 -> 52, up 4

docx open has read 116 on every stored row before today's, so this is the fifth flat docx row in a row. The fixer's attempt count sits beside it: health.py reads 6 attempts in 3 h.

The txt column is not flat in the live read. health.py puts txt at 210 clean and 4 failing, while today's stored row still says 5 — the row was written before the last document cleared, and progress.py will not rewrite a row it already has. I did not edit it; tomorrow's row will carry 4.

## Round

round 1 of 3, phase fix. The open class count is in round.py --help; the phase line itself prints only the phase.

## What I did, and did not do

- No cron tool in this run. Nothing was listed, paused, resumed, deleted or recreated, and no cron id is reported because none was read. The exact calls are recorded in BLOCKERS.md. This is a missing tool, not a decision for a person.
- No zombie handling and no force release. The slot is held by a live run with a fresh beacon and the phase reads fix, so round.py --reopen does not apply either.
- BLOCKERS.md carries this pass: the flat docx row with the attempt count, and the STEP 5 decision to keep the redirect to the txt leg, because txt moved from 5 failing to 4 and google clean moved from 48 to 52 in the same pass.

Nothing under the engine directory was touched, and no measurement, verifier or progress script was edited.
