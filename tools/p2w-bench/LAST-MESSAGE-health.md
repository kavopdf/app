## Watchdog, 08 Dec 21:03 IST — nothing is stopped; the Google column scores 54 documents and 0 are clean

**The five rows, from health.py.** measure-google done 244 of 244 at 1.3 h; matrix done 244 of 244 at 1.4 h with 244 carrying the engine in the tree; classify superseded at 1.3 h; fix moving, 10 attempt(s) in 3 h, at 0.8 h; txt moving, 233 clean and 11 failing, at 5.8 h. health.py --stalled exits 0: nothing is stopped.

**The trend, and I repaired today's row before reading it.** progress.py refused to append because today already had a row, and warned that row disagreed with the live tables on docx open, google and google clean. progress.py --amend rewrote today's row and named what it used to say; no past row was touched. 2026-12-07 to 2026-12-08: docx open 116 to 100 (-16), txt failing 18 to 11 (-7), google 53 to 54 (+1), google clean 0 to 0.

**The Google column, said plainly so the next pass does not misread it.** google is 54 of 244 and google clean is 0. Every other document in the store carries status page_count_refused, which gverify.py treats as a recorded outcome and never re-measures; of the 54 that are scoreable, none passes every check. measure-google reads done because a refusal is a result, not because 244 documents are scored. That is a coverage fact, not a stopped stage.

**Round and slot.** round.py --phase reads fix: round 1 of 3, and open classes remain, so the round cannot close. status.py reads SILENT with the claim 10 min old and the last beacon 10 min ago, doing "corpus-slice: 16 of 16 converted". Ten minutes is not a dead run, and the fixer and the relay share one slot by design, so I pulled no lever and ran no --release-fixer.

**STEP 4 C and D did not apply.** The phase is fix, not done, so --reopen was not run; no slot was held by a dead run, so --force was not run.

**No cron was recreated, deleted or paused.** This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation: STEP 3 and STEP 4 A/B did not run and are not claimed to have run. The call I would have made, read from HEALTH-BRIEF's table, is cron(action="list"). On this evidence I would have made no other call — no stage is stopped, no run is over an hour old, and the slot is claimed and beating.

**STEP 5 is not owed.** docx open moved 116 to 100, txt failing moved 18 to 11, and attempts were recorded on 00\_page\_count and on 35\_four\_typefaces today, the last one kept. It becomes owed if a further row shows docx open flat with no attempt recorded, or if the round reaches 0 open classes while documents still fail.
