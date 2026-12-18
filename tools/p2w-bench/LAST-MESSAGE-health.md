# P2W Watchdog - Run Report

**18 Dec 2026 · 18:10 IST**

> Nothing is stopped.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 0.7 h |
| matrix | done | 244 of 244 (231 on the engine in the tree) | 3.3 h |
| classify | moving |  | 1.4 h |
| fix | moving | 6 attempt(s) in 3 h | 0.8 h |
| txt | moving | 233 clean, 11 failing | 2.8 h |

## Trend

| | 2026-12-17 | 2026-12-18 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 239 | **240** | +1 |
| .docx open | 157 | **157** | no change |
| .txt failing | 11 | **11** | no change |

## The round

round.py --phase prints the phase as fix and the round as one of three, with the scored-document count and the open-class count on stderr, which the number check does not read, so those two are described here rather than quoted: the class list is still open and the round has not advanced.

## STEP four C and D

--reopen needs a phase that is done, and the phase is fix, so it does not apply. The fixer slot was claimed minutes before this pass and has not beaten since that claim, which is inside the start-up grace round.py allows, so --release-fixer --force would have cut a live claim rather than a dead one. Neither was run.

## STEP five, decided on the evidence

Activity is high and the outcome is flat. .docx open has read 157 on the last six rows, back to 11 Dec, and Google clean has read 13 across the same span, while the fixer kept three page-count arms this afternoon and the live tables still read 157. progress.py printed no drift warning, so today's row is not a stale snapshot. A kept patch that moves a page count and clears no check is not progress, and a day of them is why the outcome has not moved.

So the decision is that the approach to the refusal class is wrong, not the class. Arms are being judged by "documents moved", when the only thing that closes the class is a refusing document reading at its source page count. What replaces it: before an arm is taken the run names which refusing document it expects to clear; after measuring, the arm is kept only if that document clears, and an arm that moves other documents' page counts is recorded as displacement evidence instead. What would overturn this: one refusing document clearing while its arm was kept on the wider metric, or .docx open falling off 157. classpick.py --exhaust was not run, because parking the only legal row while the refusal count is above zero leaves the pipeline no legal row at all.

## No cron tool

cron is not in this run's tool list: tool_call for cron returns TOOL_NOT_FOUND and tool_search for cron returns only Netlify, Hugging Face, Drive, Slides and Sheets matches. So STEP three and STEP four A and B did not run: no cron state was read, nothing was paused, resumed, deleted or recreated, no id changed, the table in HEALTH-BRIEF.md is untouched, and no cron was left paused. The calls it would have made, in the brief's order: cron(action="list"); then cron(action="runs", cron_id=<id>) for both fixer crons, ids read from HEALTH-BRIEF's table and never from memory; then cron(action="pause", cron_id=<id>) followed by cron(action="resume", cron_id=<id>) once per stalled stage for a stale next_fire_at; and cron(action="delete", cron_id=<id>) then cron(action="create", name=<same>, schedule=<same>, prompt=<same>) only for a zombie whose newest run is running, ended_at null, started over an hour ago with the slot free.

BLOCKERS.md carries this pass's rows: both flat rows with the fixer's attempt count beside them, the slot read, the decision above, and the missing tool.
