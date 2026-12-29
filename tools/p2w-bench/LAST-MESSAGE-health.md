## Watchdog pass, 29 Dec 21:05 IST — the fixer slot was held by a dead run and is now free; the clean count on the engine in the tree is 0 and the evidence is STALE; the last closed run is recorded as producing nothing although its kept attempt moved 5 documents; no cron tool

**Clean count.** truthnow.py: TRUTH clean 0 of 244, engine b473a827dfc723e7, measured within the
hour, STALE — 36 row(s) pass every check but were measured on another engine, so they are not a
measurement of the bytes this tree emits. This is the only clean count quoted this pass, and the
STALE line travels with it.

**Stages** (health.py): measure-google unreadable, 12 of 244, 0.5 h — the rest of the 244
verdicts carry a word/document.xml hash whose .docx is not on this pod, so that row cannot answer
over the corpus until corpus-convert.py --ensure builds it. matrix done, 244 of 244, 0.5 h.
classify waiting, 0.3 h. fix moving, 4 attempt(s) in 3 h, 0.5 h. txt moving, 242 clean, 2
failing, 0.5 h. round.py --phase: fix, so round.py --reopen does not apply. health.py --stalled:
nothing is stopped.

**The slot (STEP 4 D).** At the start of this pass health.py reported fix stopped: a fixer run
claimed at 20:02 IST, last beaconed at 20:18 IST, and status.py called it LIKELY DEAD with no
beacon past the stale window. round.py --release-fixer --force refused ("0 agent(s) with --force,
and no unresolved blocker from today"); the tool's own dead-claim path is round.py
--release-dead-fixer, and that released it, saying it was releasing a DEAD claim this sandbox
does not hold. Its warning: the engine moved under the dead run and the release does not revert
it. After the release health.py reads fix moving. The slot is free for the next fixer fire.

**Documents table.** health.py read "documents table: STALE". docs-rank.py rebuilt it: 28 clean,
0 refused, the rest failing or stale; health.py now reads up to date.

**Trend (STEP 2).** progress.py: today already has a row and it matches the live tables, nothing
appended. Against 2026-12-28: docx open 158 -> 157 (-1), txt failing 2 -> 2 no change, google
244 -> 244 no change, google clean 30 -> 36 (+6). The .txt failing count has been 2 on every row
for several days; the fixer's attempt count beside it is 4 attempt(s) in 3 h (health.py).

**Wasted slots (STEP 2b) — the record says stall, the ledger says otherwise.** RUN-HISTORY.json
closes the 20:02 run as "killed - released by a later run", attempts 1, docs_improved 0,
produced_nothing true, why_nothing "1 attempt(s), 0 document(s) improved", and the five runs
before it also carry produced_nothing true. But ATTEMPTS.json records the attempt on
18_displacement as kept, moved 5, at 20:34 — the same run, and the commit "attempt:
18_displacement -> kept (5 of None)" is the run's own. attempt.py commits RUN.json before it
increments kept and docs_improved, and this run died before anything committed the incremented
counters, so the run record closed with the pre-increment values. The instrument is wrong about
the last run, not the work: 5 documents gained a check at 20:34, and google clean 30 -> 36 is the
progress.py row that carries it. Recorded in BLOCKERS.md; the defect is attempt.py's commit
order, not the record.

**STEP 5 stall decision.** Not triggered: a document moved inside the last 24 h (the attempt
KEPT at 20:34 IST, 5 documents, google clean 30 -> 36). What would overturn this: a day-long
window with no kept attempt that moves a document.

**No cron tool.** This watchdog has no cron tool, so a paused or zombie cron cannot be moved by
automation. tool_search for a cron operation returned no cron operation, so STEP 3 and STEP 4
A/B did not run and could not. No cron was created, paused or resumed. The exact calls that are
not available: cron(action="list"); cron(action="runs", cron_id=<fixer id from HEALTH-BRIEF>);
for a zombie cron(action="delete", cron_id=...) then cron(action="create", name=<same>,
schedule=<same>, prompt=<same>); for a stale next_fire_at cron(action="pause", cron_id=...) then
cron(action="resume", cron_id=...).
