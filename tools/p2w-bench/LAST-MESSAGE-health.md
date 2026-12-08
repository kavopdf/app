# P2W Watchdog - 09 Dec 2026, 00:04 IST

> Nothing is stopped.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | moving | 100 of 244 | 0.1 h |
| matrix | done | 244 of 244 (160 on the engine in the tree) | 0.5 h |
| classify | waiting |  | 0.8 h |
| fix | moving | 6 attempt(s) in 3 h | 0.8 h |
| txt | moving | 233 clean, 11 failing | 8.8 h |

## Trend

| | 2026-12-07 | 2026-12-08 | |
|:--|--:|--:|:--|
| Google clean | 0 | 0 | no change |
| Google measured | 53 | 54 | +1 |
| .docx open | 116 | 100 | -16 |
| .txt failing | 18 | 11 | -7 |

Round phase is fix, round 1 of 3. Nothing needed moving.

## The one thing that was broken was the instrument, and it is fixed

This is why the trend above differs from every watchdog report since 08 Dec. The row order in
benchmarks/PROGRESS.md was changed on 08 Dec so Google leads it. The data rows and the two writers moved
to the new order; the column header, the explainer, and both readers of that file did not. The readers
therefore named the wrong column for every line.

What the broken reader printed: docx open 0 to 0, no change; txt failing 53 to 54; google 116 to 100;
google clean 18 to 11. Every line was a different quantity from its label. The corrected reading is the
table above: docx open 116 to 100, a fall of 16; txt failing 18 to 11; Google measured 53 to 54; Google
clean 0 to 0. The same fault made the stale-row banner fire over a row that was not stale.

Fixed in progress.py rows(), progress.py _today_row(), the Trend block of cronreport.py, and the header
line and explainer of benchmarks/PROGRESS.md. No data row, no check, no verdict and no engine source was
touched. The direction matters: the broken reader hid a 16-document fall as no change, so the corrected
trend is the worse number, not the better one. Recorded in BLOCKERS.md with what would overturn it.

## What I could not do

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. Step three and
step four A and B did not run and are not claimed to have run. The calls I would have made are recorded in
BLOCKERS.md with the ids from HEALTH-BRIEF. On this evidence I would have made neither runs call: no
stage is stopped and status.py reads the fix slot WORKING, claimed 3 min ago with a beacon 3 min ago.

Step four C did not apply, the phase is fix so the reopen refuses. Step four D did not apply, the slot is alive.
Step five is not owed: nothing has been stopped for a day, and both columns that matter moved.
