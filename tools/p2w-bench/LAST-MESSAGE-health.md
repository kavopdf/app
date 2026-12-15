# Watchdog — 15 Dec, 21:01 IST

**The pipeline is moving. Nothing is stopped, nothing was paused, no cron was touched.**

## The five stages, from health.py

- measure-google — moving, 0 of 244, age 0.1 h
- matrix — done, 244 of 244, age 2.1 h; 0 of 244 LibreOffice results carry the engine in the tree
- classify — waiting, age 0.2 h
- fix — moving, 2 attempt(s) in 3 h, age 0.0 h
- txt — moving, 233 clean, 11 failing, age 1.3 h

## The round, from round.py --phase

Round 1 of 3, phase fix.

## Today's row against yesterday's, from progress.py

docx open 158 -> 157 (-1). txt failing 11 -> 11 (no change). google 229 -> 235 (+6). google clean 13 -> 13 (no change).

## What moved, and what did not

The fixer recorded an attempt one minute before this pass and it was kept, moving one document: that is the -1 in docx open, and the tip commit is that keep. So the slot is live, not wedged, and I did not release it — status.py says SILENT only because the run has been inside one step it did not announce.

txt failing has now printed 11 on ten consecutive rows, and it is flat by order rather than by neglect: while either refusal count is above zero the only legal row is page-count, and the Google refusal count is above zero. I did not park it.

## The number that matters is measured on an engine that no longer exists

google clean has printed 13 for seven consecutive rows while google measured climbed. The cause is in the store, not in the class. The Google store was complete on the previous engine minutes before this pass; the newest engine commit landed after it, so the engine-aware count is now 0 of 244 and every result in it is one engine old. progress.py counts files rather than engine-stamped results, so it keeps printing 235 and 13 — correctly, about an engine that has been replaced. I have not edited it.

That is the decision this pass records: the approach is wrong in one respect. A keep lands faster than the Google evidence that would confirm it, because the engine moves several times a day and a full Google pass takes hours. The replacement is a Google twin of the LibreOffice stale re-measure, so a construct's keep is checked through Google on the documents it touched before the next engine commit lands. Recorded in BLOCKERS.md with what would overturn it.

## Crons

I have no cron tool. A paused or zombie cron cannot be moved by automation from here, and that is a missing tool, not a decision waiting for a person. No cron was recreated, so there is no new id to report, and the id table in HEALTH-BRIEF.md is unchanged. The exact calls I would have made are in BLOCKERS.md.
