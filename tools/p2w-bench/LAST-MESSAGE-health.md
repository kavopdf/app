# P2W Watchdog - Run Report

**15 Dec 2026 · 09:06 IST**

> **1 stage(s) stopped: fix** - the one stage that is allowed to change the engine.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 0.8 h |
| matrix | done | 244 of 244 | 0.8 h |
| classify | moving |  | 2.3 h |
| fix | **stopped** | 5 attempt(s) in 3 h | 1.5 h |
| txt | moving | 233 clean, 11 failing | 0.7 h |

## Trend

| | 2026-12-14 | 2026-12-15 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 229 | **231** | +2 |
| .docx open | 158 | **158** | no change |
| .txt failing | 11 | **11** | no change |

## The stop: a slot whose holder stopped beaconing

`health.py` says a run is still marked running and has not beaconed, and `status.py` agrees: LIKELY
DEAD, 0 attempts in the slot, 0.0 attempts/hour. The commit log disagrees about the silence - the same
run pushed its measure, the .txt restamp, the baseline release and the matrix to origin inside that
window. So the work really is stopped at 5 attempt(s) in 3 h, while the why-string's "has not
beaconed" is only half the story: `health.py` reads the beat in ROUND.json, `round.py --claim-fixer`
reads the beacon ref, and the two read the same run 9 min apart.

I did not force-release and did not claim. The beacon was inside the stale window when I read it and
the holder pushed commits inside it; this ledger records releasing a still-working run as its most
expensive move. The window reaps a dead claim by itself, and the relay cron at ten past the hour takes the slot if
the fixer at fifty past cannot fire - which is what the two fixer crons are for.

**This watchdog has no `cron` tool**, so a paused or zombie cron cannot be moved by automation, and
nothing was paused. The calls I would have made, ids from HEALTH-BRIEF's table: `cron(action="list")`,
then `cron(action="runs", cron_id="01M7Y5WNJ9E0N78KRHX2TRJGQ6")`; a zombie needs delete then create
with the same name, schedule and prompt, and the new id written back into that table and into this
prompt; a stale next fire needs one pause and one resume. That is a missing tool, not a decision.

## The stall, decided

`docx open` 158 is unchanged on the 13, 14 and 15 Dec rows and `txt failing` 11 is unchanged across
every row since 10 Dec. Since the 13 Dec row the ledger kept 2 attempts and reverted nearly all the
rest; Google measured moved 229 to 231 while Google clean stayed 13. `classpick.py` will not name a
class at all - it refuses behind a pending queue the fixer has to close first.

The approach is what is wrong, not the effort. Three days went on page-count shave arms against the
Google refusals, and the 16 Dec finding measures the cause on four documents with 0 twips
unaccounted: the height is printed, and the writer then mutates the page - the auto rewrite, the
FOOTERGAP shave, `foldTopGapIntoMargin()` and `footPart()` - and nothing re-measures the string that
is actually written. Every shave acts on a number that is stale before it is used, which is why the
ledger is reverted almost in full. The replacement is to re-measure the written string after those
four mutations so the printed height equals the bytes, then let the existing lever act on a truthful
number. That is engine work and belongs to a fixer slot; it is written into BLOCKERS.md so the next
run does not re-derive it.

What would overturn it: an arm that moves `docx open` or `google clean` by at least 1 without costing
a LibreOffice page, or a measurement showing the printed height already matches the written bytes on a
document that still refuses.

## Files

`progress.py` appended the 15 Dec row and no past row was touched. `round.py --phase` reads `fix`, so
`round.py --reopen` does not apply and was not run. Nothing under `app/src/main/java/com/kavopdf/app/
engine/` was touched, and no brief was edited.
