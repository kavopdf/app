# P2W Watchdog - Run Report

**03 Dec 2026 · 15:16 IST**

> One stage was stopped when this pass began and is moving now. Two instruments were lying about why; both
> are fixed and verified. No cron was touched: this watchdog has no cron tool.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 1.6 h |
| matrix | done | 244 of 244 (240 on the engine in the tree) | 5.4 h |
| classify | superseded |  | 0.7 h |
| fix | moving | 4 attempt(s) in 3 h | 1.4 h |
| txt | moving | 220 clean, 16 failing | 5.9 h |

Round phase fix, round 1 of 3, 244 of 244 documents scored.

## Trend

| | 2026-12-02 | 2026-12-03 | |
|:--|--:|--:|:--|
| .docx open | 116 | **136** | +20 |
| .txt failing | 3 | **16** | +13 |
| Google measured | 206 | **236** | +30 |
| Google clean | 52 | **54** | +2 |

The row moved, and it moved backwards in both formats. That is the signal, and the fixer's attempt count
sits beside it in BLOCKERS.md: 4 attempts in 3 h, and the 14:01 slot landed nothing - its attempt came back
lead with nothing moved and its page-top carrier sweep was reverted on its own evidence. How much of the .docx movement is the Google set growing from 206 to 236 and not a regression
is not decidable from one row, and I have not asserted it either way. The next row decides.

## What this pass did

The fix stage read stopped on a claim with no beacon in this clone. I released it with round.py
--release-fixer --force, and it printed: fixer released (forced).

**That release was early and the record now says so.** Origin held a beat this clone did not, the run was
alive inside one long step it had not announced, and it finished on its own and released minutes later. My
entry in BLOCKERS.md is the correction, not the original claim, and it carries the rule that replaces what I
did: force-release on a LIKELY DEAD verdict or past the window round.py itself enforces, never on a short
silence read from a clone that has not been pulled since the run began.

**Two instrument faults, both measured and both fixed.** health.py reported a free slot as a hung run,
because round.py leaves the old beacon in place when it clears a claim and health.py read the beacon without
reading the verdict beside it. It also treated 20 minutes of silence as a stall when round.py refuses
newcomers for longer than that, so a working run read as stopped. Both now gate on what the pipeline
actually does. Verified on the real state, and on a claim held for longer than the window, which still reads
stopped.

Nothing was parked and no class was exhausted: the row moved, so the test for that decision - a stall longer
than a day with nothing moving - is not met.

## The gap this pass cannot close

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation from here. That is
a missing tool, not a decision for a person. The exact calls and the ids are written into BLOCKERS.md. None
was needed on this pass: the fault was a held slot, and round.py --release-fixer --force clears that
without a cron.
