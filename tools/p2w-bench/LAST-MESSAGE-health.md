## Watchdog — 22 Dec, 09:02 IST: nothing stopped, and the headline is flat for a fourth row

Every row below is a tool read on a fresh full clone, not a report repeated.

| stage | state | progress | age |
|---|---|---|---|
| measure-google | unreadable | 29 of 244 | 0.5 h |
| matrix | done | 244 of 244 | 0.5 h |
| classify | waiting | — | 8.2 h |
| fix | moving | 5 attempt(s) in 3 h | 0.8 h |
| txt | moving | 233 clean, 11 failing | 3.5 h |

Nothing is stopped: `health.py --stalled` exits 0, and `round.py --phase` still says fix, in the first
of its three rounds.

**The trend row did not move.** `progress.py` appended nothing because today already carried a row from
the 06:04 pass. Against 2026-12-21 it reads docx open 161 to 161, txt failing 11 to 11, google 244 to
244, google clean 21 to 21. docx open has now read 161 on four consecutive rows.

**I have no `cron` tool**, so STEP 3 and both cron-repair steps, the zombie delete-and-recreate and the pause-and-resume, did
not run, and I am not claiming they did. The
calls I would have made — list, then runs for the fixer, the relay, gverify and the classifier, by the
ids in HEALTH-BRIEF's table — are written out in BLOCKERS.md with the command text. Nothing was paused,
resumed, deleted or created. The slot was not a zombie either: claim and beacon both nine minutes old,
inside the stale window, so the force-release step did not apply and nothing was force-released.

**What I decided about the flat row.** Not parked. `ATTEMPTS.json` over the last day shows the fixer
still recording attempts, a document-level keep yesterday afternoon, instrument fixes kept overnight, and
the newest attempt a lead with a document moved. Those counts are in BLOCKERS.md rather than here
because no watchdog tool prints them. The reading is "slow and mostly reverting", not "not winnable", so
a park would throw away work in flight. The tripwire is recorded as a condition instead: if
tomorrow's row is again 161 with no kept document that day, the next pass parks the class with
`classpick.py --exhaust` and names the replacement approach.

**The instrument, checked rather than assumed.** measure-google reads unreadable, not stopped, because
most verdicts carry a hash whose .docx is not on this pod; `corpus-convert.py --status` here reports no
corpus PDFs at all and a cold cache, so the build has to happen in the gverify slot, not this one. For the
same reason `stage.py` on this pod still asks for the Google measurement while gverify committed 244 of
244 through Google at 03:06 UTC today. That disagreement is pod-local, changes no verdict, and the Google
column above comes from the committed store.
