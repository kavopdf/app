# Pipeline watchdog, 22 Dec

Nothing is stopped. health.py --stalled exits 0 and the round phase is fix.

## The five stages

measure-google: unreadable, 28 of 244, age 0.5 h. most verdicts hash a word/document.xml whose .docx is not built on this pod, so the row cannot be compared to the engine here. That is an unbuilt corpus, not a stopped stage.

matrix: done, 244 of 244, age 0.5 h. 234 of 244 carry the engine in the tree.

classify: waiting, 5.2 h. It waits on the matrix, which is correct.

fix: moving, 7 attempt(s) in 3 h, age 0.3 h.

txt: moving, 233 clean of 244, 11 failing, age 0.5 h.

## The trend, the only thing that says whether the work is landing

Today's row: docx open 161, txt failing 11 of 244, google 244 with 21 clean. Against yesterday every column is unchanged: 161 to 161, 11 to 11, 21 to 21. The row is committed.

## The round

round.py --phase prints fix, the first of three rounds. No slot was force-released, and none needed to be: the fixer's claim and beacon both sit well inside the stale window, so the slot is held by a live run.

## The cron layer

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. The calls I would have made are cron(action="list"), then cron(action="runs", cron_id=...) against the fixer and its relay. None was made, and nothing was paused, resumed, deleted or recreated. The exact ids and call shape are in BLOCKERS.md. That is a missing tool, not a decision a person has to make, and a wedged cron would stay invisible to me.

## The decision

The flat row is recorded in BLOCKERS.md with the fixer's attempt count beside it. I did not park the class: the fixer is working a named class with a written-out arm and an attempt clock that is alive. What would overturn that, and what the next watchdog does when it does, is written there too.
