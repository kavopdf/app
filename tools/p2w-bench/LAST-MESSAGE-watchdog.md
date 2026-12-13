# P2W Watchdog - Run Report

**13 Dec 2026 · 21:10 IST**

> **1 stage(s) stopped: txt**

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 8.6 h |
| matrix | done | 244 of 244 | 14.5 h |
| classify | superseded |  | 7.7 h |
| fix | moving | 1 attempt(s) in 3 h | 1.6 h |
| txt | **stopped** | 233 clean, 11 failing | 13.8 h |

## Trend

| | 2026-12-12 | 2026-12-13 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 224 | **228** | +4 |
| .docx open | 157 | **158** | +1 |
| .txt failing | 11 | **11** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **A stage is stopped** - see BLOCKERS.md.


## What this pass did about it

The one stopped stage is txt: 233 clean, 11 failing, table age 13.8 h. Its only feeder is the
gverify cron at twenty past the hour, which runs the txt gate beside the Google pass, and the newest
commit under `benchmarks/gverify/` is 8.5 h old, so the feeder has stopped committing while the table
it alone regenerates aged past its threshold. `health.py` prints `current: true` for the row, so the 11
is an old measurement, not a stale number about a changed engine.

Nothing was reopened and nothing was released: `round.py --reopen` refused (the phase is fix, not
done), and `status.py` reads IDLE - no fixer claim, the slot free. The fixer that held it committed an
attempt at 14:58 and released at 15:26, so the next claim is due at the relay ten minutes past the hour and
`--release-fixer --force` would have taken a free slot.

The one power a watchdog has over a stopped stage - pause then resume the cron that feeds it - needs
the `cron` tool, and this run has none: a search for a scheduler returns Hugging Face, Netlify and
Sheets operations and nothing that lists or fires a cron. So STEP 3 and STEP 4 A and B did not run, and
neither fixer cron was deleted or recreated. The exact calls it would have made, with the ids read from
HEALTH-BRIEF's table, are written into BLOCKERS.md.

## STEP 5 - the week-flat column, decided

The .txt column has read 11 on every row for a week and Google clean 13 for four rows, so the bar is
cleared and the decision is taken here, on this pass's evidence. Not parked: `pending.py` still lists
rows a patch can close, so `classpick.py --exhaust` cannot be used, and the class is winnable - this
afternoon's attempt measured the box-charge arm through LibreOffice, took refusals from seven to three,
fixed four documents and broke none, and the page-top-before arm cures the one check that refused it.
Not a wrong approach: that arm is refused by the scoring sequence, not by a defect - `RANKING.csv` and
`RANKING-TXT.csv` are not scored on these engines, so the gate is blind rather than failing, and
closing it is more work than one slot. Not a lying instrument, a coarse one: the trend counts documents
that pass every check, so a cleared refusal shows there only once the next failure behind it is
cleared too. What would overturn it: rows in which Google clean stays 13 while `gverify.py --report`'s
refusal count falls.
