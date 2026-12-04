## Pipeline is moving - nothing stopped

`health.py --stalled` exits 0. Corpus 244 documents.

| stage | state | progress | age |
|---|---|---|---|
| measure-google | moving | 65 of 244 | 0.1 h |
| matrix | done | 244 of 244 | 5.0 h |
| classify | waiting | - | 1.3 h |
| fix | moving | 5 attempt(s) in 3 h | 0.9 h |
| txt | moving | 220 clean, 16 failing | 9.3 h |

## The trend row did not move, and the fixer's attempts sit beside it

`progress.py` appended nothing - today already has a row. Against 03 Dec every column is unchanged:
docx open 136, txt failing 16, google 236, google clean 60. The fixer logged 5 attempts in the last 3 h,
so the slot is working while the two docx-side columns stand still.

The row is not the whole picture. `progress.py --json` reads google clean 71 right now, so eleven
documents have gone clean on the Google side since the 04 Dec row was committed; `progress.py` does not
rewrite a row it already wrote.

## Round

`round.py --phase` prints measure, round 1 of 3. A new round opened
since the previous pass, which is why measure-google reads moving rather than done and classify reads
waiting - the stage machine working, not a stall.

## What I did

Regenerated benchmarks/DOCS-RANKING-GOOGLE.md, which `health.py` flagged STALE and `docs-rank.py --check`
confirmed with exit 1; it now passes that check. It is a build product read from the Google store, and a
stale one is a wrong map for the fixer. Committed.

No slot released, nothing reopened: the phase is measure, not a finished phase, so `--reopen` would be
refused, and the fixer slot shows a beat inside the stale window, so it belongs to a live run.

No cron was recreated or moved. This watchdog has no cron tool in its declared tool list, so a paused or
zombie cron cannot be moved by automation - the calls it would make are cron(action="list"), then pause
and resume on the id in HEALTH-BRIEF's table. Nothing needed them this pass, because no stage is
stopped. It does mean a cron enabled but not firing, or one left paused, stays unobserved by any pass
holding only this tool list.
