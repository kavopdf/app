# Watchdog — 30 Nov 2026, 09:10 IST

Nothing is stopped. health.py --stalled exits clean and prints "nothing is stopped".

## The five stages

| stage | state | progress | age |
|:--|:--|:--|--:|
| measure-google | done | 214 of 214 | 7.6 h |
| matrix | done | 214 of 214 | 20.4 h |
| classify | superseded | — | 7.5 h |
| fix | moving | 5 attempt(s) in 3 h | 0.2 h |
| txt | moving | 209 clean, 5 failing | 0.2 h |

matrix carries a note: 213 of 214 results carry the engine in the tree, and the rest are re-measured by gverify.py --lo-stale.

## The trend, and it has not moved

Today's row reads docx open 116 of 213, txt failing 5 of 214, google 206 scored with 48 clean. Against 29 Nov all four columns are unchanged. docx open has read 116 since 27 Nov and txt failing has read 5 since 28 Nov. Beside that, the fixer's 5 attempt(s) in 3 h. Attempts without a column moving is the signal, and it is the one thing this run reports.

## Round

round.py --phase prints fix. The round is not done, so STEP 4 C did not apply and round.py --reopen was not run.

## The slot was left alone

status.py prints SILENT: a claim minutes old and a beacon minutes old, doing corpus-slice, every slice converted. The run holding the slot started 08:24 and has 2 attempt(s), 0 kept. STEP 4 D did not fire: the brief's zombie is a run started over an hour ago with the slot free, and this one is younger than an hour with a live claim. Force-releasing it is what killed the runs before it — RUN-HISTORY.json shows the previous three ending "killed - never released the slot" or "killed - slot cleared by a force release", with 0 to 4 attempts each.

## What is in the way, and what I decided

The fixer has a measured win that cannot land: a guarded row-pitch correction takes two documents to a clean sheet in Google and leaves the third with exactly the checks it had, but corpus-changed.py --record needs a verdict on the new engine for every changed document. The restamp is over a hundred documents, and three of them exceed the platform upload tool's size ceiling, so no path on this pod measures them at all.

That is a tool ceiling, not a code problem and not a decision for a person. Decision: land it in slices against the staged verdicts, and record the three over-ceiling documents in EXEMPT.json with their reason — the mechanism already in that file for a document no per-command budget can measure. I did not edit EXEMPT.json: the three names and sizes are the fixer's own restamp measurement, and the corpus .docx are not built on this pod, so I could not check the sizes and will not write an exemption on a number I did not read.

I did not park the class with classpick.py --exhaust: a class with a working, measured patch is not exhausted, and retiring it would be the wrong decision dressed as a tidy one.

What would overturn this: a restamp that completes without the ceiling biting; or the two clean documents turning out to be clean on the engine in the tree already, which would make the win a restamp artefact; or a beacon gap on a run that is not in corpus prep, which would make SILENT a real wedge rather than the prep window.

## No cron tool in this pass

This watchdog's declared tool list carries no cron operation, so STEP 3 and STEP 4 A and B did not run. No cron was listed, inspected, paused, resumed, deleted or recreated, and no cron id is reported because none was read. The exact calls it would have made:

cron(action="list")
cron(action="runs", cron_id="01M7Y5WNJ9E0N78KRHX2TRJGQ6")   # the fixer, from the HEALTH-BRIEF table
cron(action="runs", cron_id="01M7Y6DSBB2KBYAREFVMHYAB4D")   # the fixer relay, from the same table

and then, only for a stale next_fire_at or a zombie run:

cron(action="pause", cron_id="01M7Y5WNJ9E0N78KRHX2TRJGQ6"); cron(action="resume", cron_id="01M7Y5WNJ9E0N78KRHX2TRJGQ6")

This is a missing tool, not a decision waiting for a person. A paused or zombie cron cannot be moved by automation from this run, and nothing else in the system reports a paused cron. Both fixer crons were left alone: the pair sharing one slot through round.py --claim-fixer is what survives a wedged run.

The row is in BLOCKERS.md. No engine file was read or changed, no verify_google.py, verify_txt.py, regress.py or progress.py was edited, stage.py --set was not called, no past PROGRESS.md row was edited and none was appended because today already has one, and no Drive file was read or deleted.
