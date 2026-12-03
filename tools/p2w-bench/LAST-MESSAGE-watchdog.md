# P2W Watchdog - Run Report

**03 Dec 2026 · 18:11 IST**

> Nothing is stopped.

## Stages

> **Today's row is stale** - google_clean: committed row says 54, the data says 60. The trend below is the committed row; the data has moved.


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 2.6 h |
| matrix | done | 244 of 244 (240 on the engine in the tree) | 8.3 h |
| classify | superseded |  | 1.6 h |
| fix | moving | 4 attempt(s) in 3 h | 0.1 h |
| txt | moving | 220 clean, 16 failing | 1.3 h |

## Trend

| | 2026-12-02 | 2026-12-03 | |
|:--|--:|--:|:--|
| .docx open | 116 | **136** | +20 |
| .txt failing | 3 | **16** | +13 |
| Google measured | 206 | **236** | +30 |
| Google clean | 52 | **54** | +2 |

## What this pass did

The fix stage read stopped when this run opened: a claim held, no beacon for longer than the window round.py waits, and the verdict LIKELY DEAD. I pulled again before acting and the state was unchanged, so I force-released the claim.

That was wrong, and the next pull proved it. The run was alive in its own sandbox, recorded two more attempts and released the slot itself minutes later. Its beacons had never reached my clone, because a fixer works in its own sandbox and a beat only lands in the repository when the run commits. What my clone showed was the previous slot's record, not a dead run.

So I dropped my own release and kept the live run's state instead of pushing over it, and I corrected the entry I had written rather than leaving a record that says the claim was dead. The rule that comes out of it is now in HEALTH-BRIEF.md: a claim age read from a clone is a lower bound on silence, never evidence of death, and a force release on age alone can only strip a working run. The evidence of a wedged slot is a missed fire, with the fixer fire and the relay fire both passed and the claim still set.

Nothing else needed moving. The phase is fix, so there was nothing to reopen. Today's trend row already existed; it was not appended to and not edited.

One thing I cannot read from this slot: whether the fixer and its relay are firing, paused or blocked. This watchdog has no cron tool. The exact calls I would have made are in BLOCKERS.md with the ids from HEALTH-BRIEF's table.

One instrument note, not a stall: the generator warns that today's committed trend row understates Google clean against the data, and a past row may not be edited, so the row stands and the warning is recorded in BLOCKERS.md.

