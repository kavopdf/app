# P2W Watchdog - Run Report

**01 Dec 2026 · 06:04 IST**

> **1 stage(s) stopped: fix**

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | moving | 88 of 214 | 0.1 h |
| matrix | done | 214 of 214 (61 on the engine in the tree) | 0.2 h |
| classify | waiting |  | 7.5 h |
| fix | **stopped** | 3 attempt(s) in 3 h | 0.6 h |
| txt | moving | 209 clean, 5 failing | 1.5 h |

## Trend

| | 2026-11-30 | 2026-12-01 | |
|:--|--:|--:|:--|
| .docx open | 116 | **116** | no change |
| .txt failing | 5 | **5** | no change |
| Google measured | 206 | **206** | no change |
| Google clean | 48 | **51** | +3 |
## What this pass did

* Read health.py and health.py --stalled. One row is stopped: fix, at 3 attempt(s) in 3 h.
* Ran progress.py, which appended today's row. Against the previous row .docx open and .txt failing are unchanged, and Google clean moved up.
* Ran round.py --phase. It reads fix, so there is nothing to reopen.
* Did not force-release the fixer slot. The claim is inside round.py's own stale window, and the wedged run had already committed its attempt and its run report before it went silent, so the slot is not sitting on unlanded work. The next fixer slot fires on a different cron and finds the claim expired. The reason is written up in BLOCKERS.md.
* Wrote the blocker and the STEP 5 decision into BLOCKERS.md.

**The docx row is flat for a fifth time.** .docx open has read 116 on each of the last 5 rows while the fixer keeps recording attempts. The decision taken earlier today stands: the docx leg is stalled on a measurement path - a patched .docx cannot be rendered in Google to get an after number - not on a class, and the slots have been redirected to the .txt leg, where this hour's run worked the t12 duplicated-container lead. Google clean moving from 48 to 51 is the evidence that the instrument is not the thing that is broken. What would overturn it: an upload path that takes a local file without an s3key.

**No cron tool in this run.** This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. Nothing was listed, inspected, paused, resumed, deleted or recreated. The calls it would have made, exactly: `cron(action="list")`, then `cron(action="runs")` on the fixer id 01M7Y5WNJ9E0N78KRHX2TRJGQ6 and on the relay id 01M7Y6DSBB2KBYAREFVMHYAB4D from the health brief's table. For a stale next_fire_at, pause then resume in the same run; for a run still listed running past an hour with ended_at null, delete and recreate. This is a missing tool, not a decision waiting for a person.

**Touched nothing else.** No engine file was read or changed, no check script was edited, stage.py --set was not called, no past row of the trend was edited, and no Drive file was read or deleted.
