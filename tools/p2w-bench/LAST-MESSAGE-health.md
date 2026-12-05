## Watchdog pass, 05 Dec, 18:10 IST — one stopped stage, and it was a stale table commit

**Nothing is stopped now.** On arrival `health.py --stalled` named one stage: classify, stopped, age 10.9 h.
It is current as of this pass.

**The five rows, after the fix**

| stage | state | progress | age |
|---|---|---|---|
| measure-google | done | 244 of 244 | 5.0 h |
| matrix | done | 244 of 244 | 0.3 h |
| classify | superseded | — | 0.0 h |
| fix | moving | 5 attempt(s) in 3 h | 0.6 h |
| txt | moving | 221 clean, 15 failing | 0.6 h |

Only 242 of 244 LibreOffice results carry the engine in the tree; the rest are re-measured by
gverify.py --lo-stale.

**What the classify row was.** The row is a commit-time comparison: the class table must be committed at or
after the newest result it summarises. The Google table was committed on 04 Dec, the newest result on 05 Dec.
But classify\_google.py --check exited 0 — regenerating from the store reproduces the same class rows. No
classification work was outstanding. The table was stale in its engine stamp, not its content: it named
`ea8e0248e6d72c51` while the tree holds `ebbffd9f8191d9ca`.

**What I did.** Claimed the classifier slot, regenerated the table, diffed it (two lines: the engine stamp and
the regeneration time; every class row identical), committed it alone as `840ef84e`, pushed, released the
slot. The documents table rebuilt in the same call came back identical.
health.py now reads classify superseded, and --stalled exits 0.

**The trend.** progress.py appended nothing: today already has a row.

| date | docx open | txt failing | google | google clean |
|---|---|---|---|---|
| 2026-12-04 | 136 | 16 | 236 | 60 |
| 2026-12-05 | 134 | 16 | 236 | 71 |

docx open 136 -> 134, txt failing 16 -> 16 no change, google 236 -> 236 no change, google clean 60 -> 71.

**Round.** Phase is fix. Reopen does not apply — it is for a phase of done with documents still failing. A
forced fixer release does not apply either: the slot is held by a live run, started 17:33, inside one scoring
step, silent for 12 min, inside round.py's own staleness window. A release there would put a second run into the
engine while the first was still scoring.

**Cron.** This watchdog has no cron tool. `cron` is not in this run's tool list and describe_tools returns
TOOL_NOT_FOUND for it, so STEP 3 and STEP 4 A and B cannot run from here: a paused, stale or zombie cron
cannot be moved by automation in this slot. That is a missing tool, not a decision a person has to make. No
cron was recreated, and I cannot see whether one is paused. The calls I would have made are written into
BLOCKERS.md with the ids from HEALTH-BRIEF's table.

**Recorded.** BLOCKERS.md, 05 Dec 18:10 IST: what was stopped, the evidence that the table was content-current,
the commit, and what would overturn the reading — a classify row stopped again next pass with --check exiting
0, which would make the row an instrument fault rather than a pipeline one.
