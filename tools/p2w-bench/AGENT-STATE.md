# Agent state - what is verified, what is fixed, what is next

Updated 09 Dec. Keep this file short: it is the handoff across context resets.

## Fixed and pushed

- `91a52fa5d` - STAGE.json held measured 0 / scored 0 / refused 0 while gverify._done()
  returned 80. Refreshed with stage.py. DOCS-RANKING-GOOGLE.md rebuilt with docs-rank.py.
- `d7050eea5` - FIXER-BRIEF: the agent id goes in the FINDINGS filename. report.py's
  self-check asks for it and the rule existed only as its error message.
- `69556fa67` - CLASSPICK: the rotation asked `_classes("docx")`, a function that does not
  exist, so the except always fired and `next` was always "docx" - the .txt half could not be
  picked for as long as one .docx class had a document, which is always. Newest TXT_ attempt was
  2026-12-06 23:24 while .docx ran to 2026-12-09 06:44. Now `ranking()` answers it, and every
  fourth slot goes to the .txt. DORMANT UNTIL PENDING IS ZERO: decide() returns
  "PENDING FIRST" before it reaches the rotation, so no class is picked at all while
  pending.py has rows. The fix is correct and will fire the first time pending prints
  zero - it does not make the .txt move today.
- `9d31e7e83` - ROUND: --release-fixer compared engine_id() with STATE.json's engine and
  they are taken at different moments (uncommitted vs committed), so a measured,
  committed, passing fix read as unmeasured. Proved both ways: True on the measured
  tree, False after one line appended to PdfToWord.java.

## Verified, not fixed

- ATTEMPTS.json.bak is NOT junk: it holds a measurement dropped from ATTEMPTS.json and a
  findings file cites it. Do not delete.
- lastmessage.py's "N clean" guard was already fixed before 09 Dec 03:26; the report that
  says otherwise predates the fix.
- pending total rose 270 -> 271 -> 282 while page-count fell 223 -> 190. GATE-SNAPSHOT
  freezes 68 rows, so the gate is not held shut by the rise. Worth watching.
- Google leg: 80 of 244 on the current engine, 164 on older ones. The :20 cron re-measures
  60 a run and only counts a result carrying the current stamp, so it self-heals.

## How to check state cheaply

    python3 tools/p2w-bench/measure_gate.py     # READY / engine vs tree
    python3 tools/p2w-bench/stage.py            # the file every cron reads first
    python3 tools/p2w-bench/round.py --help     # round, phase, open classes

Do not run a full corpus convert or measurement to answer a question a stamp answers.
