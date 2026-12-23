## Watchdog 24 Dec, 00:06 IST - the pipeline is moving; the primary metric cannot be read

**Clean count.** truthnow prints clean 0 of 244 on engine ded5e02b6021dfbd, measured 12 min ago, with
STALE - 28 rows carry a different engine. The two lines travel together: on the engine in the tree no
document is clean, and every row that passes was measured on another build.

**Stages.** measure-google unreadable 32 of 244, matrix done 244 of 244 with 241 of them on the engine in
the tree, classify waiting, fix moving at 3 attempts in 3 h, txt moving at 240 clean and 4 failing.

**Trend, today against 22 Dec.** docx open 161 -> 161, txt failing 9 -> 4, google 244 -> 244, google
clean 26 -> 28. progress appended nothing - the UTC day already has its row - so no past row was touched.

**Phase.** fix. round.py --phase prints nothing else.

**Slots.** The last two closed slots produced nothing and the one before them did the same: 2 attempts
across the last two, 4 attempts across the 3, 136.4 min of slot, 0 documents improved. That is the stall
condition the brief names and it is written into BLOCKERS.md with the attempts and the minutes.

**The record instrument was lying, and is repaired.** The 22:58 run was sealed dead 10.5 min in at 0
attempts while it was still working; its own RUN.json carried the attempt and it released the slot itself
under an hour in. round.py kept the early seal and threw the run's own record away, and a run that
releases normally wrote no record at all. Both paths now go through one upsert that keeps whichever
record knows more about the run, and the two tests that already failed on the baseline still fail
identically after the change. The false historical record was corrected from the run's own file, with the
old values kept on the record.

**No cron tool, for the second pass running.** STEP 3 and STEP 4 A and B did not run and could not run:
tool_call for cron returns TOOL_NOT_FOUND. Nothing about either fixer cron's platform health is known
from this pass and this report does not clear them. That is a missing tool, not a decision for a person,
and BLOCKERS.md carries the exact calls it would have made.

**STEP 5, decided.** Clean 0 of 244 on the engine in the tree means the google clean figure progress
reports belongs to an older engine, so nobody can say whether this build improves the renderer that
matters. The cause is the pod rather than the pipeline - the corpus is not built here - and building it
is the measure stage's work on a pod that ends with this turn, so the watchdog did not build it. The flat
docx open line stays recorded as a share-at-5px column that cannot see the defects being fixed, while the
txt leg moved and one more class closed. What would overturn it: a pass that finds clean above 0 on the
engine in the tree, which would make the flat line a real stall in the primary metric.

**Done this pass.** docs-rank rebuilt because the table read STALE and health now reads it as up to date;
the false slot record corrected; round.py repaired and tested; BLOCKERS.md written; commit d4afba92f
pushed. Nothing under engine was touched, no verify or progress tool was edited, no cron was paused, and
the fixer slot was left free for the next relay fire.
