# Watchdog - one row is stopped, and it is the engine moving under the results

`health.py --stalled` exits 1 on one row. measure-google is `stopped` at 8 of 244, age 34.9 h. Nothing
was paused, resumed, deleted or recreated, because this slot has no cron tool.

## The five rows

| stage | state | progress | age |
|---|---|---|---|
| measure-google | stopped | 8 of 244 | 34.9 h |
| matrix | done | 244 of 244 | 17.5 h |
| classify | waiting | - | 12.0 h |
| fix | moving | 3 attempt(s) in 3 h | 0.7 h |
| txt | moving | 233 clean, 11 failing | 0.7 h |

The matrix line carries 0 of 244 results on the engine in the tree; the rest are re-measured by
`gverify.py --lo-stale`. Corpus is 244 documents.

## Why the stopped row is not a stalled cron

The 34.9 h is the age of the newest file under `benchmarks/gverify/`, which is the full-corpus pass
committed on 05 Dec. It is not the age of a stalled cron. The 236 scored results in that directory all
carry the engine they were measured on, and the .docx fingerprint in the tree has moved since. While the
two agreed, the stage read `done`, there was nothing to measure, and no new file was written - so the age
kept climbing with no work behind it. The 8 documents that still count are page-count refusals, which
`gverify._done()` treats as a recorded outcome and never expires: 8 of 244 is the floor this row sits at
after every .docx engine commit.

The fingerprint compared is the docx-scope one, which excludes `TxtWriter.java`. Only the docx-scope engine
commits invalidate a Google result, and one landed after the last measurement. That is why the row reads a
day and a half old while the work behind it is one commit old. This is the same false alarm recorded on
04 Dec, with the same test.

**The test for the next pass.** If the next gverify fire leaves the count at 8 and no new result lands
carrying the tree's engine, then the re-measure is not being picked up and measure-google is genuinely
stopped. The next thing to read then is `gverify._reconcile()`, which refuses every verdict when the corpus
was not rebuilt on the engine in the tree.

**The STEP 5 test is not met: nothing has been stopped for a day with nothing moving.** The red state dates from the docx engine commit
after the last measurement, fix and txt are both moving inside their own thresholds, and the trend row
moved. No class was examined and none was exhausted.

## The trend

Today's row was amended from the live tables, not rewritten: it had been written with a stale txt count
and the live recomputation reads 11.

| | from 05 Dec | to 06 Dec |
|---|---|---|
| docx open | 134 | 134 - no change |
| txt failing | 16 | 11 - down 5 |
| google | 236 | 236 - no change |
| google clean | 71 | 71 - no change |

The docx column has not moved. The fixer's attempt count is 3 in 3 h, so the slot is working and the
corpus is not moving - one flat column, not the multi-day signal, and not yet a stall.

## The round

`round.py --phase` prints `fix`: the round is the first of 3, and the phase it wants is the fixer's,
not the gverify cron's.

## What this run did not do

- No cron was touched: this watchdog has no cron tool, so a paused or zombie cron cannot be moved by
  automation from this slot. The calls that would answer whether the gverify cron is firing are
  `cron(action="list")` and `cron(action="runs", cron_id="01M7T6STKQJ2KPZAYFMCZVCG85")`. That is a missing
  tool, not a decision a person has to make.
- No slot was released. `status.py` reads the fixer claim SILENT but young, below its own dead window, and the
  claim committed at 18:27 UTC is younger than the window `round.py` gates a release on. A force
  release would take the slot from a live run.
- No round was reopened: the phase is `fix`, not `done`, so there is nothing to reopen.
- No engine code, no verification script and no past trend row was edited.
