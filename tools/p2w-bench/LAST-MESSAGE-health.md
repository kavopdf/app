## Watchdog — 2026-12-18

Nothing is stopped: health.py --stalled prints "nothing is stopped".

| stage | state | progress | age |
|---|---|---|---|
| measure-google | done | 244 of 244 | 2.8 h |
| matrix | done | 244 of 244 | 2.6 h |
| classify | superseded | | 1.2 h |
| fix | moving | 10 attempt(s) in 3 h | 0.3 h |
| txt | moving | 233 clean, 11 failing | 5.7 h |

Trend, 2026-12-17 -> 2026-12-18: .docx open 157 -> 157, no change. .txt failing 11 -> 11, no change. Google 239 -> 241. Google clean 13 -> 13, no change. Today's row already existed and disagreed with the live tables, so progress.py --amend rewrote today's row from them; no past row was touched.

Phase is fix, so STEP 4C (--reopen) does not apply, and status.py shows the slot free, so STEP 4D (--release-fixer --force) does not apply. Nothing was released and nothing was reopened.

The flat rows are not idleness: the fixer made 10 attempt(s) in 3 h, and the run that held the slot released cleanly with a measured arm that takes both refused forms from 12 to 11 pages on Google, not landed because it costs 0.75 pt of LibreOffice ink a row. Google moved, so the day-long stall test is not triggered and no class was parked.

Cron: no cron was recreated, and none could be — this watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. The call it would have made is cron(action="list"), then cron(action="runs", cron_id=<id>) for both fixer crons, then pause and resume in the same run for a stale next fire. That is a missing tool, not a decision for a person.
