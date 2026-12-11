# P2W Watchdog - Run Report

**11 Dec 2026 · 06:10 IST**

> Nothing is stopped.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 1.4 h |
| matrix | done | 244 of 244 | 1.2 h |
| classify | superseded |  | 0.4 h |
| fix | moving | 5 attempt(s) in 3 h | 0.5 h |
| txt | moving | 233 clean, 11 failing | 1.8 h |

## Trend

| | 2026-12-10 | 2026-12-11 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 222 | **216** | -6 |
| .docx open | 155 | **155** | no change |
| .txt failing | 11 | **11** | no change |

## What moved, and what did not

round.py --phase reads round 1 of 3, phase fix, over a corpus of 244 documents.

Both columns STEP 2 asks me to name when they are flat are flat, with the fixer's attempt count beside
them: docx open 155 to 155 and txt failing 11 to 11, with the fixer at 5 attempt(s) in 3 h and a stage
age of 0.5 h. The txt column has read 11 on four consecutive rows and the table was restamped on the
tree engine in that time with no verdict changed, so refreshing it cannot move it - only a change that
reaches the txt output can, and every attempt in the last day was on page count, a stamp or a
font/text-position check - none on a .txt-output check. Yesterday's decision stands and is not
re-argued: not parked, the wall is the line cut's glyph advance, and the overturn condition is recorded
in BLOCKERS.

The Google column did not improve; it lost coverage. Measured 222 to 216 while clean held at 13, and the
six verdicts went to page-count refusals on this engine, so a document that was scored yesterday is
refused today. A refused document is neither a pass nor a measurement.

## What I did not do, and why

STEP 4 C was not run: the phase is fix, not done, so there is nothing to reopen. STEP 4 D was not run:
the fixer's claim is inside round.py's stale window and a fixer's first minutes are silent by design,
and releasing a run inside its window is the most expensive move this ledger records.

## The finding: the fixer's beacon is another run's

origin/main carries two commits in the window and nothing between them - the fixer's claim at 00:24:20Z
and the baseline's claim at 00:35:14Z. The baseline's claim commit is the one that moved
fixer_last_beat to 00:35:00Z and wrote fixer_doing a corpus-slice conversion that had just finished. A
heartbeat writes only its own sandbox's file and never commits, so no fixer beat could have reached
origin that way. The baseline's own conversion wrote it: corpus-slice.py names the newest claim as the slot to beat,
and before the baseline claims, the newest claim is the fixer's. The repair written there yesterday
covers a baseline that has already claimed, not the window before it does.

That matters because the beacon is what tells a dead fixer from a live one, and this is the exact
signature the ledger already records for a fixer that had been dead a while. I did not release the slot
on it, and I did not patch it: the honest test is the one the claim already uses, and the documented
setup order restores the run's own ledger after the claim, so that test would silence a compliant run's
beacons. It is written up in BLOCKERS with the evidence and the exact fix for the fixer's file.
