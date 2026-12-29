# P2W Watchdog - Run Report

**29 Dec 2026 · 09:13 IST**

> The fix slot was held by a dead run. The dead claim was released, and health.py --stalled now reads nothing is stopped.

## Clean count

truthnow.py: **clean 3 of 244** on engine 315bbe2480f682a8, newest measurement 07:11 IST. **STALE** — 30 row(s) pass every check but were measured on another engine and are not a measurement of the bytes this tree emits. Do not quote this as the current count.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 3 of 244 | 1.7 h |
| matrix | done | 244 of 244 | 1.7 h |
| classify | waiting |  | 0.4 h |
| fix | moving | 3 attempt(s) in 3 h | 1.3 h |
| txt | moving | 242 clean, 2 failing | 0.7 h |

## Trend

| | 2026-12-28 | 2026-12-29 | |
|:--|--:|--:|:--|
| Google clean | 30 | **33** | +3 |
| Google measured | 244 | **244** | no change |
| .docx open | 158 | **158** | no change |
| .txt failing | 2 | **2** | no change |

## What this pass did

* Released the dead fixer claim with round.py --release-dead-fixer --force: claimed 08:03 IST, no beat since 07:30 IST, sixty-seven minutes old against a forty-five-minute stale window, status.py LIKELY DEAD, health.py fix stopped. After it, health.py --stalled exits 0 and fix reads moving.
* Amended today's row with progress.py --amend: the stored google clean 30 disagreed with the live 33 after the kept attempt at 07:30 IST. Google clean 30 -> 33 (+3); the other three columns are flat.
* Rebuilt the documents table with docs-rank.py (health.py said STALE); it now reads up to date.
* Wrote this pass into BLOCKERS.md.
* No cron was created, paused or resumed — this watchdog has no cron tool.

## What the evidence says

**Slot.** Before the action: ROUND.json fixer_started 08:03:15 IST, fixer_last_beat 07:30:58 IST, origin/beacon-fixer last pushed 04:28 IST. status.py read LIKELY DEAD, the claim sixty-seven minutes old and past the forty-five-minute stale window. No commit came from that claim — the last commit before this pass was the classifier release at 08:47 IST — so the 08:50 fixer fire passed without taking the stale claim. The 08:28-08:31 timeline beats came from a sandbox that holds no slot ("does not hold unclaimed"), so they are not evidence the claim holder was alive. The release warned the engine moved under the dead run (c2d4be4a1 -> 6ca9c6056) and did not revert it. It also closed the open 06:55 run record as killed - released by a later run: 1 attempt, 3 documents improved, produced_nothing false. That run had released the slot itself at 07:54 IST and left RUN.json open.

**Wasted slots.** The streak is broken: the 06:55 record carries produced_nothing false, 1 attempt, 3 documents improved (attempt fifty-five kept at 07:30 IST, Google clean 30 -> 33). Before it, twenty-two closed fixer runs in a row produced nothing; the last was 05:57 to 06:25, 1 attempt, 0 documents improved.

**Snapshot and classpick.** After the engine change snapshot.py --status reads NOT clear: sixty-eight frozen, four still open, one hundred fifty-four deferred; three frozen rows carry no attempt record at all (page-count:60\_page\_border, regression:332\_bom\_on\_drawing, regression:333\_datasheet\_spec\_tables) and classpick.py refuses PENDING FIRST on them. The 06:10 pass read the snapshot CLEAR; the engine change at 07:30 reopened rows measured on the old engine.

**STEP 5.** Not triggered: attempt fifty-five kept at 07:30 IST moved 3 documents (Google clean 30 -> 33), inside the day-long window. What would overturn this: a day-long window with no kept attempt that moves a document.

**No cron tool.** This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. tool_search for a cron operation returned only unrelated Netlify, Hugging Face, Google Drive and Google Slides operations. No cron was created, paused or resumed. The calls it would have made: cron(action="list"); cron(action="runs", cron_id=<fixer id from HEALTH-BRIEF>); for a zombie cron(action="delete", cron_id=...) then cron(action="create", name=<same>, schedule=<same>, prompt=<same>); for a stale next_fire_at cron(action="pause", cron_id=...) then cron(action="resume", cron_id=...).
