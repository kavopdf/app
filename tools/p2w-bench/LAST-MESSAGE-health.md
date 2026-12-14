# P2W Watchdog - Run Report

**14 Dec 2026 · 06:00 IST**

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 1.3 h |
| matrix | done | 244 of 244 | 23.4 h |
| classify | superseded | — | 0.6 h |
| fix | moving | 9 attempt(s) in 3 h | 0.5 h |
| txt | **stopped** | 233 clean, 11 failing | 22.7 h |

## Trend

| | 2026-12-13 | 2026-12-14 | |
|:--|--:|--:|:--|
| Google clean | 13 | 13 | no change |
| Google measured | 228 | 228 | no change |
| .docx open | 158 | 158 | no change |
| .txt failing | 11 | 11 | no change |

## What this pass did

* progress.py appended today's row and it matches the live tables: all four columns are identical to yesterday's. Committed.
* round.py --reopen refused — the phase is fix, not done, so there is nothing to reopen.
* The fixer slot was **not** released, forced or otherwise. status.py reads SILENT with a claim under half an hour old and an attempt recorded after it; health.py reads fix moving with 9 attempt(s) in 3 h at an age of 0.5 h. A claim inside status.py's own stale window is a run inside a step it did not announce, not a dead one, and releasing it would have thrown that attempt away.

## The two things that are actually wrong

**1. This watchdog has no cron tool.** A paused or zombie cron cannot be moved from here. The call I would have made, with the ids read from HEALTH-BRIEF's table and never from memory: cron(action="list"), then cron(action="runs", cron_id=the fixer id) to confirm the newest run carries no end time, then cron(action="delete", cron_id=same) and cron(action="create", name=same, schedule=same, prompt=same), with the new id written back into HEALTH-BRIEF's table and this prompt. Both fixer crons were left in place, because a pair that looks like a duplicate is the mechanism that survives a zombie. A missing tool is not a decision waiting on a person.

**2. txt is stopped because its feeder has not measured anything.** health.py prints measure-google done at 1.3 h, and that 1.3 h is not a gverify pass: the newest commit under the Google results directory is the fixer's own store correction, committed at 23:14Z on 13 Dec, and it touched three result files and no measurement. The newest real gverify commit is 07:05:59Z the same day. The .txt table is regenerated only by gverify's .txt half, so it sits at 22.7 h — the same 22.7 h, from the same non-event. The 11 is an old truthful measurement, not a stale number about a changed engine: health.py prints current true.

**3. The .txt column, second interval.** The 13 Dec decision set one overturn condition: two more rows in which Google clean stays 13 while the refusal count in the Google report falls. The first interval had the refusals falling with clean at 13. This pass reads the same clean count and the refusals did not fall, so the test did not fire and the decision stands unchanged. The .txt stage is 22.7 h old, under the day line, so the decision is not due this pass — but the evidence above already says which way it goes.

## Verdict

One stage stopped, and it is stopped because the cron that feeds it has not measured since 13 Dec — not because the class is unwinnable and not because the instrument lies. The fixer is firing and spending attempts, keeping none. Nothing was released, no cron was recreated, no engine file was touched, no past trend row was edited. What would overturn this: a pass that finds status.py WORKING on a fresh beacon, or a Google measurement pass that regenerates the .txt table and moves the 11.
