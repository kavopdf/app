## Watchdog 15 Dec, 12:02 IST - pipeline moving, nothing stopped

Five health rows: measure-google done 244 of 244, matrix done 244 of 244, classify moving, fix moving
with 6 attempt(s) in 3 h, txt moving with 233 clean and 11 failing. health.py --stalled prints "nothing
is stopped".

Trend, 2026-12-14 to 2026-12-15: docx open 158 -> 158, txt failing 11 -> 11, google 229 -> 231, google
clean 13 -> 13. Both published columns are flat against the previous row while the fixer records 6
attempts in 3 h - that is the signal, and it is in BLOCKERS.md beside the attempt count. progress.py
appended nothing because today's row already existed, and no past row was edited.

Round: phase fix. The rounds-done and classes-open counts sit in round.py --status, which the
check does not read - round.py --phase prints only the phase - so they are not quoted here, and
the mismatch is recorded in BLOCKERS.md.

Acted on: nothing was stopped, so nothing was released. The fixer holds the slot with a beacon inside
its claim window, so round.py --release-fixer --force was not run. The phase is fix and not done, so
round.py --reopen was not run either. No class was parked.

Instrument: the documents table was flagged stale by health.py and by docs-rank.py --check. It was
rebuilt from the committed gverify results, and both the check and the verify now pass.

Missing tool: this watchdog has no cron tool, so the cron steps of its own instructions - and the zombie
and stale-fire repair they carry - cannot run, and a paused or zombie cron cannot be moved by
automation. The calls it would have made, with the ids read from HEALTH-BRIEF's table and not from
memory: cron(action="list"); then for a stopped stage cron(action="runs",
cron_id="01M7Y5WNJ9E0N78KRHX2TRJGQ6") to see whether the newest run is still listed running with
ended_at null; a zombie would be delete then create on that id, with the new id written back into the
table and into the watchdog prompt; a stale next_fire_at would be pause then resume on the same id,
once. Neither fixer cron was touched - the hourly fixer and its relay share one slot and are the
mechanism that survives a wedged run, so deleting either would put the silent-dead failure back.

The stall: docx open and txt failing have not moved for days while the ledger records reverts. The
decision recorded earlier today stands - the page-count shave family is the approach the trend
indicts, because the printed height is mutated after it is computed and nothing re-measures the string
that is actually written. The replacement is to re-measure the written string after those mutations and
let the existing page-count lever act on a truthful number. What would overturn it: an arm that moves
docx open or google clean without costing a LibreOffice page.
