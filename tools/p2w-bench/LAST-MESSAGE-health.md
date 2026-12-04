## Pipeline: moving, with one stage stopped and its owner unable to start it

Corpus 244 documents. From health.py:

- measure-google — done, 244 of 244, 0.3 h
- matrix — done, 244 of 244, 0.5 h
- classify — **stopped, 16.5 h**
- fix — moving, 8 attempt(s) in 3 h, 0.1 h
- txt — moving, 220 clean, 16 failing, 3.4 h

round.py --phase: fix.

## The trend row

progress.py appended nothing today — today already had a row — and the change since yesterday is zero
on every column: docx open 136, txt failing 16, google 236, google clean 60, all unchanged. The fixer
beside that row has 8 attempts in 3 h, so the pipeline is working; it is working on a class table that
nothing has rebuilt since 3 Dec 17:05 UTC.

## What is stopped, and why it is not a person's decision

The classifier's brief gates on round.py --phase and exits "not my turn" while the phase is fix. The
phase has been fix since 1 Dec and stays fix until the round closes, so that gate cannot open again this
round — while gverify keeps adding Google results every hour, which is exactly what makes the class
table stale. stage.py and classify\_google.py --check both call the table stale. The commit that last
regenerated it carries a fixer beacon, so a fixer run was carrying the classify work and stopped
carrying it when it went back to the engine.

This is the hole the baseline brief closed on 24 Nov with its section 0. I added the same section to
the classifier brief: outside classify, check the table, and if it is stale regenerate it, commit the
table alone, release the slot, print not my turn. Committed and pushed as 1379e57e, with the entry in
BLOCKERS.md.

I did not run the generator myself — a watchdog that classifies can no longer see that classification
has stopped.

## The missing tool

This watchdog has no cron tool. A paused, wedged or zombie classifier cron cannot be moved by
automation, and the platform prompt for that cron may still stop the run before it reads the brief: the
brief is now correct, the prompt is not mine to edit. BLOCKERS.md records the exact calls a run with the
tool must make, against classifier 01M733RFR3D71C2E0T2TQ9PW0R, and the rule that a recreated cron
changes its id and the table must be updated in the same run.

No cron was recreated by this pass. The fixer slot was not touched: claimed at 15:00 IST, inside its
stale window, a run inside a long step rather than a dead slot.
