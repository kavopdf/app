# P2W Watchdog - Run Report

**30 Nov 2026 · 15:22 IST**

> Nothing is stopped.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 214 of 214 | 13.8 h |
| matrix | done | 214 of 214 (213 on the engine in the tree) | 26.6 h |
| classify | superseded |  | 13.7 h |
| fix | moving | 4 attempt(s) in 3 h | 0.2 h |
| txt | moving | 209 clean, 5 failing | 5.7 h |

## Trend

| | 2026-11-29 | 2026-11-30 | |
|:--|--:|--:|:--|
| .docx open | 116 | **116** | no change |
| .txt failing | 5 | **5** | no change |
| Google measured | 206 | **206** | no change |
| Google clean | 48 | **48** | no change |

## What this pass did

Read health.py, health.py --stalled, status.py, progress.py, round.py, classpick.py, the newest FINDINGS entry, ROUND.json, RUN-HISTORY.json and TIMELINE.jsonl. Nothing was stopped, so nothing was moved. No slot was cleared, no cron was touched, no engine file was read. classpick.py was run only to read its suggestion and the rotation it advanced was reverted, so the next fixer picks its class from the state it had before this pass.

## The slot opened live and ended released

When the pass opened, status.py returned WORKING: beacon 5 min old, doing "relay: restoring HEAD engine and corpus", this run started at 14:17, 2 attempt(s), none kept. That is a live claim, not a dead one, so STEP 4 D did not fire and no slot was force-released. The 14:17 run ended by releasing its own slot, and origin carries the release commit. A fresh claim has since taken the slot: status.py now returns WORKING, beacon 2 min ago, so the slot is moving again rather than sitting idle. STEP 4 C did not fire: the phase is fix, not done, so round.py --reopen had nothing to reopen.

## The trend row is flat for a third day

progress.py appended nothing, because today already has a row, and printed no change on any column. docx open has read 116 on four consecutive rows; txt failing has read 5 since 28 Nov. Beside that row, the fixer's count this pass: 4 attempt(s) in 3 h, none kept.

## STEP 5 - the wall is the engine fingerprint's granularity, and the decision changes on a measurement taken today

The class is winnable and today's own measurement says so: the per-table unruled snap was measured on both engines over the whole corpus, every document whose bytes moved came out better, none worse, and the drift budget is small enough that no page count can move.

What changed today is the price of landing it. Today's finding prices the restamp: the engine fingerprint is global, so a one-line change to PdfToWord.java invalidates all 213 docx rows rather than the handful whose bytes actually move, and the per-document measurement state does not travel between pods. A full restamp measured more than an hour on a cold pod, against a slot shorter than that. So the 09:10 plan - spend one slot on apply, convert and stamp - is measured impossible, and it is not repeated here.

The decision is not to park the class. The restamp must accumulate across slots instead of restarting at zero: the per-document measurement files a stamp produces get published with the round, so the next pod starts from the last slot's count and the stamp finishes over consecutive slots. That is a change to how the fixer records what it measured, not to regress.py and not to the engine, so it needs no edit to a file this watchdog may not touch and no decision from a person. Both halves are walled at once by it: all five remaining .txt failures are model-side, so TxtWriter.java, the one file outside the docx fingerprint, reaches none of them.

A second instrument fault is recorded too. RUN-HISTORY still carries the 14:17 row as killed with none released, while status.py read 2 attempts on that run and origin shows it releasing the slot. The ledger is what earlier passes quoted when they concluded that force release is what reaps runs, and it is at least one row wrong. The evidence, the full numbers and what would overturn each decision are in BLOCKERS.md.

## Cron - not available to this run

This watchdog's declared tool list carries no cron operation, so STEP 3 and STEP 4 A and B did not run. No cron was listed, inspected, paused, resumed, deleted or recreated, and no cron id is reported because none was read. The calls it would have made, exactly:

cron(action="list")

cron(action="runs", cron_id="01M7Y5WNJ9E0N78KRHX2TRJGQ6")   the fixer, from the HEALTH-BRIEF table

cron(action="runs", cron_id="01M7Y6DSBB2KBYAREFVMHYAB4D")   the fixer relay, from the same table

and then, only for a stale next_fire_at or a zombie run:

cron(action="pause", cron_id="01M7Y5WNJ9E0N78KRHX2TRJGQ6"); cron(action="resume", cron_id="01M7Y5WNJ9E0N78KRHX2TRJGQ6")

This is a missing tool, not a decision waiting for a person. A paused or zombie cron cannot be moved by automation from this run. Both fixer crons were left alone: the pair sharing one slot is what survives a wedged run.
