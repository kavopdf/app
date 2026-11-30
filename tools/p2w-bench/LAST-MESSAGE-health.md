# Watchdog - run report

Nothing is stopped, and nothing was moved by me. The pipeline is running; the score is not.

## The five stages

| stage | state | progress | age |
|:--|:--|:--|--:|
| measure-google | done | 214 of 214 | 16.6 h |
| matrix | done | 214 of 214 | 29.4 h |
| classify | superseded | - | 16.5 h |
| fix | moving | 2 attempt(s) in 3 h | 1.4 h |
| txt | moving | 209 clean, 5 failing | 8.5 h |

health.py --stalled exits 0. matrix carries one caveat in its own line: 213 of the 214 results carry the
engine in the tree, and gverify.py --lo-stale re-measures the rest. round.py --phase reads fix.

## The trend, which is the only thing that says whether the work is landing

progress.py compared today against the previous row and every column is unchanged:

| | previous | today |
|:--|--:|--:|
| docx open | 116 | 116 |
| txt failing | 5 | 5 |
| google | 206 | 206 |
| google clean | 48 | 48 |

So the fixer is running — 2 attempt(s) in 3 h, last beat 1.4 h ago — and the corpus has not moved. That is
the signal, and it is recorded in BLOCKERS.md with that attempt count beside it. The reason is on disk, not
in a report: the previous run's four measured attempts in 18_displacement were refuted or unlandable without
a condition (a row-height constant cleans two documents and destroys a third), so nothing was kept.

Today already had a progress row, so progress.py appended nothing and no past row was touched.

## What I did not do, and why

No reopen: the phase is fix, not done, so round.py --reopen does not apply. No slot release: the fixer
claim in ROUND.json is 1.4 h old and TIMELINE.jsonl shows beats from that run, so the slot is held by live
work, not a dead run. No new exhaust: 18_displacement is already parked with an overturn condition and
today's attempts did not meet it.

I did check the instrument rather than trust it. The defect logged on 20 Nov — health.py comparing ages in
hours against thresholds written in seconds, which made stopped unreachable for four of the five rows — is
repaired in the tree, and health.py now refuses at runtime if a threshold is out of unit. The "nothing is
stopped" above is a reading from a check that can fail.

## Crons

No cron was listed, inspected, paused, resumed, deleted or recreated, and no cron id is reported, because
this run has no cron tool. That is a missing tool, not a decision for a person: a paused or zombie cron
cannot be moved by automation from here. The exact calls are written into BLOCKERS.md. Both fixer crons were
left alone — the pair sharing one slot is what survives a wedged run.

## What would overturn this

One kept attempt that takes docx open below 116, or a health.py row reading stopped on the next pass. If
the next pass still shows 116 and 5 while fix reads moving, the attempts are being spent on a class the
engine cannot emit and that class needs an exhaust decision on its own measurement.
