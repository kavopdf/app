## Is the pipeline moving? Yes. Nothing is stopped.

health.py --stalled exits 0 and prints "nothing is stopped". The five rows:

- measure-google: unreadable, 1 of 244, age 2.0 h. all but one of the 244 verdicts carry a word/document.xml hash whose .docx is not on this pod. That is this pod having no corpus, not a stage that stopped; it is the same reading recorded on earlier passes.
- matrix: done, 244 of 244, age 1.5 h.
- classify: waiting, age 1.5 h.
- fix: moving, 6 attempts in the 3 h window, age 0.5 h.
- txt: moving, 233 clean and 11 failing of 244, age 1.5 h.

## The trend

2026-12-16 to 2026-12-17: docx open 157 to 157, no change. txt failing 11 to 11, no change. google 237 to 239. google clean 13 to 13.

So the .docx and txt columns are flat, as they have been for several rows, while the Google measurement moved by two. Fixer attempt count beside the flat row: 6 attempts in the 3 h window, and the phase keeps its documents.

The row I read was one short of the live tables, and progress.py itself flagged the disagreement. I ran progress.py --amend, which rewrote today's row only. No past row was touched.

## The round

round 1 of 3, phase fix. Documents are still unscored and classes still stand open, which is why the phase is fix and not a finished round.

## What I acted on

- progress.py --amend: run, because the tool reported today's row disagreeing with the live tables.
- round.py --reopen: not run. It refuses unless the phase is finished with documents still failing; the phase prints fix.
- round.py --release-fixer --force: not run. The fixer slot carries a fresh claim and a live beacon, which is evidence of a live process, not a dead run holding the slot.
- Nothing in engine/, no verify or progress code, no past row, no Drive file was touched.

## Missing tool: cron

This watchdog has no cron operation. It is absent from the tool list, so the platform step and the zombie and stale-schedule repairs cannot run, and I did not pretend they did: no cron state was read, none was paused, resumed, deleted or recreated, and no id changed. The calls it would have made, in the brief's order: cron(action="list"); then cron(action="runs", cron_id=<id>) for both fixer crons, with the ids read from HEALTH-BRIEF's table; then cron(action="pause") followed by cron(action="resume") once per stalled stage; and cron(action="delete") plus cron(action="create") only for a zombie run with a null ended_at and a free slot. Consequence: whether the fixer and its relay cron are enabled and firing is unverified here. The only evidence of a live fixer is the claim and beacon in the repository.

## Standing instrument gap

The trend row counts .docx open over the LibreOffice proxy and carries no Google refusal count, so a day when Google moved reads flat. Today is that case. Fixing it means editing progress.py, which this prompt forbids the watchdog, so it stays named in BLOCKERS.md for the tool's owner.
