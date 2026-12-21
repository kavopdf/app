## Watchdog - 21 Dec, 06:09 IST

**Nothing is stopped.** Five rows from health.py:

| stage | state | progress | age |
|---|---|---|---|
| measure-google | unreadable | 26 of 244 | 0.7 h |
| matrix | done | 244 of 244 | 0.7 h |
| classify | waiting | - | 0.3 h |
| fix | moving | attempts in the last three hours | 0.5 h |
| txt | moving | 233 clean, 11 failing | 0.7 h |

The trend, from progress.py, today against the previous row: docx open 161 to 161, txt failing 11 to
11, google 244 to 244, google clean 21 to 21. Round phase is fix. The row is committed.

**No cron was recreated and no id changed, because this watchdog has no cron tool.** A paused cron, a
zombie run or a fire time stuck in the past cannot be moved from this pod, and nothing here pretended
otherwise. The calls that would have been made, had the tool existed: cron list, cron runs on the fixer
and on the relay, then pause and resume on whichever was stalled. None of those conditions is present
this run - the newest fixer claim is live, not dead - but that is luck, not coverage.

**The score is flat while the fixer works.** docx open has read 161 on 19 Dec, 20 Dec and 21 Dec; txt
failing has read 11 on every row in December. The fixer is not idle: its own record shows attempts
landing and being reverted on 06\_rect\_paid\_stamp\_red\_transparent, 80\_gstin\_pan\_cin\_ifsc\_table,
very-long-single-column-table and 14\_stamp\_chars\_positioned\_td. Google clean is the one number that
moved inside a day, to 21, which is why no class was parked under a live run.

**measure-google cannot be read from this pod, and that is structural.** 26 of 244 answered. Checked,
not assumed: corpus-convert.py --status reports no corpus PDFs, no cached docx, stamp none. The clone
holds no corpus sources, so the Google leg can only be read across time from the PROGRESS.md columns.

**The live fixer claim was not released.** round.py reads the claim live with a recent beacon, doing
"report: floating-table arm measured and reverted, writing the final message". A run writing its message
is not a dead run, and forcing the slot free would put a second run into the engine beside one that may
still be writing. What would change that: the same claim with no beacon and no commit after the stale
window, and then the release is the correct call.

All of this is in BLOCKERS.md, with the exact cron calls this pod could not make.
