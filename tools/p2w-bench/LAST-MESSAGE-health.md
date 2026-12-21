## Watchdog — is the pipeline moving?

21 Dec 2026. Yes. Nothing is stopped, the fixer is alive, and no counter moved from yesterday's row.

| stage | state | progress | age |
|---|---|---|---|
| measure-google | unreadable | 28 of 244 | 1.5 h |
| matrix | done | 244 of 244 | 1.5 h |
| classify | waiting | — | 7.2 h |
| fix | moving | 9 attempts in 3 h | 0.3 h |
| txt | moving | 233 clean, 11 failing | 5.5 h |

matrix carries 234 of its 244 results on the engine in the tree. measure-google is unreadable because most of its verdicts carry a document hash whose .docx is not on this pod — the tool says that is a corpus not built here, not a stage that stopped. classify is waiting its turn: the phase is fix.

## Trend — the row did not move

Today against yesterday: docx open 161 -> 161, txt failing 11 -> 11, google clean 21 -> 21, google measured 244 -> 244. The fixer made 9 attempts in the last 3 h and no document became newly clean. docx open has held at 161 for three rows; txt failing has held at 11 since 06 Dec. Phase fix, round 1 of 3, and classes are still open.

## What I could not do

This run has no cron tool. It cannot list a cron, read a run, pause, resume, delete or recreate one, so no paused or zombie cron can be moved by automation here. The exact calls, with the tool's argument names, are written into BLOCKERS.md and a run that has the tool must make them. The two fixer crons are a pair by design and share one slot, so a wedged run on one is taken by the other twenty minutes later — that mechanism still works. What does not work is a cron paused by anything else: nothing in this pipeline can un-pause it.

## What I did not do, and why

No reopen. The phase is fix, not done; reopen is for a finished phase whose documents still fail, and running it now would reset a live round.

No release of the fixer slot. Its beacon is past round.py's 15-minute no-beat grace, which is exactly what a forced release exists for — but the owner committed engine and report work after its claim and inside the last quarter hour. It is mid-measurement, not dead. Forcing the slot would put a second run into the same shared build directory while the first is still measuring, which is the trap this pipeline already recorded once today.

## The stall, decided

The 11 .txt failures are not an orphaned stage: ten of the eleven are rows the fixer already has in front of it. One, eq-inline-01, sits in no pending row, so its single word-accuracy failure has no owner in this phase.

Both headline counters are blocked by the same two documents, and their root cause is measured and named in BLOCKERS.md: a heading held twice, in cell 1 and cell 2 of a three-column grid whose outer columns are slivers.

So the class is winnable and is not parked — the duplicate kill is a page-count win on its own, independent of the size leg. What is wrong is the order. The size leg and the duplicate fix keep being applied and reverted together, and each revert returns both documents to where they started. The replacement is the duplicate-cell kill alone, measured with gverify.py --lo on both forms before anything else changes, after a convert of those two documents so the measurement is not another run's bytes. What would overturn it: a measurement showing that kill alone changes no page count on either form.

Decision, evidence and the instrument note are in BLOCKERS.md.
