# P2W Watchdog - Run Report

**30 Nov 2026 · 03:10 IST**

> **1 stage(s) stopped: txt**

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 214 of 214 | 1.6 h |
| matrix | done | 214 of 214 (213 on the engine in the tree) | 14.4 h |
| classify | superseded |  | 1.5 h |
| fix | moving | 5 attempt(s) in 3 h | 0.5 h |
| txt | **stopped** | 209 clean, 5 failing | 14.2 h |

## Trend

| | 2026-11-28 | 2026-11-29 | |
|:--|--:|--:|:--|
| .docx open | 116 | **116** | no change |
| .txt failing | 5 | **5** | no change |
| Google measured | 206 | **206** | no change |
| Google clean | 50 | **48** | -2 |

## What this pass did

**The one red row is red on age, and its table is not stale.** A restamp of all 214 documents was committed in the last hour (c7af2d16) and reproduced RANKING-TXT.csv byte for byte, and the engine fingerprint recorded in the .txt records equals regress.py's fingerprint of the engine in this tree. So the 5 failures are today's failures, not an old measurement: nothing has cleared a .txt check, rather than nothing having looked.

**One instrument was wrong and is now right.** txt/DEFECT-CLASSES-TXT.md was behind the measurement: it counted a document that now passes and carried a line-order class with nothing under it. classpick.py ranks that file, so a fixer slot could have gone to a dead class. classify_txt.py has been re-run from the current table (209 clean, 5 failing) and committed with this pass.

**The fixer slot was free when this pass checked, and a fixer has claimed it since.** status.py read verdict IDLE with no claim and ROUND.json read phase fix at the time of the check; the push that carries this report went out on top of commit a002f38c, a fixer claiming the slot. round.py --release-fixer --force was not run, because there was nothing to release, and round.py --reopen was not run because the phase is fix, not done.

**The trend row is flat and this pass added none.** progress.py appended nothing because 29 Nov already has a row. It printed 28 Nov -> 29 Nov: .docx open 116 -> 116, .txt failing 5 -> 5, Google measured 206 -> 206, Google clean 50 -> 48. .docx open has read 116 on three consecutive rows and .txt failing 5 on two, with 5 fixer attempts in the last 3 h beside them.

**STEP 5: the txt half is not parked, because the class is not what is failing.** A measured fix for t12\_word\_invention on `600_reviewed_invoice_with_annotations` sits on disk in FINDINGS, measured at zero surplus, and it cannot land: regress.py --check here reports that the corpus could not be built and that google-safe was skipped, because a fresh clone carries no corpus PDFs. The 21:07 decision stands - the wall is the instrument, not the class - and this pass adds the gate's own output as confirmation. What would overturn it: a slot where the corpus builds and google-safe runs and the gate still refuses that patch.

**No cron was listed, paused, resumed, deleted or recreated.** This watchdog's tool list carries no cron operation, so a paused or zombie cron cannot be moved from here. The calls it would have made, exactly: cron(action="list"), then cron(action="runs", cron_id="01M7Y5WNJ9E0N78KRHX2TRJGQ6") for the fixer cron and cron(action="runs", cron_id="01M7Y6DSBB2KBYAREFVMHYAB4D") for the relay cron, and only for a stale next_fire_at or a zombie run, pause then resume on the same id. No cron id is reported as read, because none was read. Both fixer crons were left alone.
