# Watchdog - run report

The pipeline is not moving on the one column it exists to move. The fix slot was held by a run that died
without a single beacon, and no run had fired since to take it back. I freed it. Nothing else is stopped.

## The picture, from health.py

| stage | state | progress | age |
|---|---|---|---|
| measure-google | done | 244 of 244 | 2.1 h |
| matrix | done | 244 of 244 | 3.1 h |
| classify | moving | | 3.1 h |
| fix | stopped | 0 attempt(s) in 3 h | 1.4 h |
| txt | moving | 233 clean, 11 failing | 3.1 h |

Corpus: 244 documents. Round phase, from round.py: fix.

## What was stopped, and what I did

The fix claim was written at 02:39 UTC and never beaconed once. The newest beat on disk is from the
previous claim, four minutes before this one started, so the run announced nothing it did. Its record
shows 0 attempts, 0 kept and no agents. round.py frees a claim only when a later run asks for it and finds
it stale; no fixer run has fired since 02:39, so nothing was going to ask.

I ran round.py --release-fixer --force. It released the slot after 0 attempts on the forced path.
status.py then read IDLE, the slot free. health.py still prints fix as stopped, 0 attempt(s) in 3 h, and
that is now honest rather than stale: it is the absence of output, not a held slot. The last attempt the
fixer recorded today was a rung removal that the gate refused and the run reverted, so it moved nothing.

## The trend, from progress.py

2026-12-08 against 2026-12-07: docx open 116 -> 116, no change. txt failing 18 -> 11. google 53 -> 53, no
change. google clean 0 -> 0, no change.

docx open is flat at 116 for two rows, and the fixer's attempt count over the last 3 hours is 0. That pair
of numbers is the signal: the .txt column repaired 7 documents today, and the .docx column - the one the
whole pipeline is for - did not move while the slot that moves it sat dead.

## Crons

No cron was recreated, deleted or paused. This watchdog has no cron tool, so a paused or zombie cron cannot
be moved by automation: the list and runs steps did not run and are not claimed to have run. The calls I
would have made are a list, then runs on the fixer and on its relay, read from the ids in HEALTH-BRIEF's
table. I would not have deleted either of them. The two share one slot, and the relay takes a wedged fixer
twenty minutes later - deleting one puts the silent-dead failure back. What is missing is a run that fires
at all, and only the platform can answer that.

## Decision

The stall decision is not taken. Nothing older than a day has gone with nothing moved: the .txt column moved 7
documents, an attempt was measured this morning, and measure-google and matrix are both done. What would
overturn that is unchanged and has not fired - docx open 116 on the next two rows with txt failing also
flat and no attempt of either kind recorded. One narrower thing is now one row closer: if the next fixer
slot that does fire also ends with 0 attempts in the attempt ledger while its work sits only in the
regression ledger, then health.py is reading the wrong ledger for that kind of attempt, and the repair is
in the instrument, not in the engine.

Recorded in BLOCKERS.md with the evidence and the overturn condition.
