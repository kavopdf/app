# Watchdog — 25 Dec 2026, 03:12 IST

**The pipeline was stopped and is moving again.** The fix stage was held by a dead fixer run; the
slot was released this pass and health.py --stalled now exits 0.

## Clean count

truthnow.py: clean 28 of 244 on engine f909929be1cbc03c, measured 43.3 min ago. No STALE line.

## Stages, after the release (health.py)

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 212 of 244 | 0.7 h |
| matrix | done | 244 of 244 | 0.7 h |
| classify | waiting |  | 1.6 h |
| fix | moving | 4 attempt(s) in 3 h | 1.6 h |
| txt | moving | 238 clean, 4 failing | 0.7 h |

measure-google is unreadable because part of the corpus is not built on this pod: those verdicts
carry a word/document.xml hash whose .docx is not here. That is not a stopped stage.

## Trend (progress.py)

| | 2026-12-23 | 2026-12-24 | |
|:--|--:|--:|:--|
| Google clean | 28 | **28** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 4 | **4** | no change |

Today's row already existed and was amended from the live tables. Flat on all four columns against
the previous row.

## What this pass did

- **STEP 4 D, slot released.** The fixer claim from the 02:03 run had last beaten at 02:05 and
  status.py called it LIKELY DEAD. round.py --release-dead-fixer --force --reason "..." answered
  "fixer released (forced)". ROUND.json fixer_started is now 0, status.py says IDLE, and the fix row
  went from stopped to moving. Reason recorded in BLOCKERS.md.
- **STEP 4 C, not applicable.** round.py --phase is fix, not done, so --reopen was not run.
- **STEP 2b, wasted slots.** The last two closed fixer records both carry produced_nothing true:
  00:55 to 01:39, 43.4 min, 3 attempts, 0 docs improved; 02:03 to never, 1.7 min, 0 attempts, 0 docs
  improved. Recorded in BLOCKERS.md.
- **STEP 5, not triggered.** The 18:56 slot kept a change (2 documents, earlier today), so nothing
  has been stalled for more than 24 hours.
- **No cron tool.** This watchdog has no cron tool, so STEP 3 and STEP 4 A/B could not run: no cron
  was listed, paused, resumed, deleted or recreated. The exact calls it would have made are written
  in BLOCKERS.md. Whether the platform still lists the 02:03 run as running, and so whether the next
  fixer fire is blocked, is unknown from this pass.

## Phase

round.py --phase: fix.
