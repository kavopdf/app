# P2W Watchdog - Run Report

**04 Dec 2026 · 00:15 IST**

> Nothing is stopped. The pipeline is moving and no cron was touched.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 3.0 h |
| matrix | done | 244 of 244 (241 on the engine in the tree) | 2.3 h |
| classify | superseded |  | 1.6 h |
| fix | moving | 4 attempt(s) in 3 h | 0.5 h |
| txt | moving | 220 clean, 16 failing | 0.8 h |

Classify reads superseded because its table is newer than every input that can change it - current, not late.

## Trend

| | 2026-12-02 | 2026-12-03 | |
|:--|--:|--:|:--|
| .docx open | 116 | **136** | +20 |
| .txt failing | 3 | **16** | +13 |
| Google measured | 206 | **236** | +30 |
| Google clean | 52 | **60** | +8 |

The two worsening columns are not a fixer regression. Documents were added to the corpus on 03 Dec at
02:17 (commit 4685fb77, which added them to a smaller corpus); health now counts 244, and the extra open
and failing documents arrive with them. Google clean still rose.

## What this pass did

* Read health.py, health.py --stalled, progress.py, round.py --phase and ROUND.json.
* Nothing stopped, so nothing was moved. round.py --reopen refused because the phase is fix, which is
  the correct refusal. The fixer slot was left alone: its claim has no heartbeat inside the stale window,
  so the next fixer takes it on its own, and a forced release could put two runs on one tree.
* Recorded in BLOCKERS.md, not acted on: the stamp blocker at the top of that file is refuted by the
  15:50 finding of 03 Dec and is marked so, so the next fixer does not spend its slot on _docx_ok again.

## The one thing this watchdog cannot do

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. If a stage were
stopped, the calls would be cron(action="list") to read the ids from HEALTH-BRIEF's table, then for a
zombie cron(action="delete", cron_id=...) followed by cron(action="create", name, schedule, prompt), and
for a stale next_fire_at cron(action="pause", cron_id=...) then cron(action="resume", cron_id=...). None
of that can run here. That is a missing tool, not a decision for a person.
