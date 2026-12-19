## Pipeline is moving. No stage stopped, no cron touched.

## The five stages (health.py)

| stage | state | progress | age |
|---|---|---|---|
| measure-google | done | 244 of 244 | 0.6 h |
| matrix | done | 244 of 244 | 0.6 h |
| classify | moving | | 4.3 h |
| fix | moving | 5 attempt(s) in 3 h | 0.4 h |
| txt | moving | 233 clean, 11 failing | 0.6 h |

Matrix carries a caveat from the tool: 233 of 244 LibreOffice results have the engine in the tree; the
Google store is counted separately and the rest are re-measured by gverify.py --lo-stale. Corpus is 244
documents. health.py reports no blockers.

## The trend (progress.py)

Today's row against the previous row:

| measure | then | now |
|---|---|---|
| docx open | 157 | 161 |
| google | 241 | 244 |
| google clean | 13 | 13 |
| txt failing | 11 | 11 |

Today's row already existed, so nothing was appended and there was no new row to commit; the tree was
clean after the run. docx open moved by 4, so this is not the flat-row signal. txt failing has read 11 on
every committed row since 2026-12-06, and google clean has read 13 on every row since the count first
reached 13, while the Google store grew by 3 from the previous row: the newly measured documents are all
failing. Recorded in BLOCKERS.md with the fixer's attempt count beside it.

## The round (round.py --phase)

round.py --phase prints fix. The phase is fix and documents are still failing, so the phase is not done
and --reopen does not apply.

## Cron

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. STEP 3 and
STEP 4 A/B could not run and did not run: no cron was listed, recreated or resumed, and no id changed.
The exact calls I would have made are written into BLOCKERS.md. This is a missing tool, not a decision
waiting on a person.

## The slot (round.py state, no cron needed)

The fixer slot was claimed at 03:02 and the last fixer beat was at 02:45, with no agent listed against
it - a live run is inside it now. The 02:18 relay run released with --force at 02:19 and the slot was
re-taken at 03:02, so no dead run is holding it and --release-fixer --force was not run this time.

## What I decided

Nothing was parked and no stage was advanced. The one open question is the ordering defect already in
BLOCKERS.md: a pending row names only the Google checks a document fails, never the .txt check it fails,
so .txt work is never the thing in hand. It stays open because no attempt has yet landed on a named .txt
check. What would overturn it is unchanged: a fixer run that picks one of those documents by name, lands
an attempt on its .txt check, and the count does not move - then the class is a wall.
