# Watchdog - pipeline health, 03:05 IST

## Verdict

Moving. health.py --stalled exits 0 and prints "nothing is stopped", and a fixer run is live in the slot as I write this.

| stage | state | progress | age |
|:--|:--|:--|--:|
| measure-google | unreadable | 6 of 244 | 1.6 h |
| matrix | done | 244 of 244 | 4.6 h |
| classify | waiting | - | 4.6 h |
| fix | moving | 9 attempt(s) in 3 h | 0.5 h |
| txt | moving | 233 clean, 11 failing | 1.6 h |

measure-google is not a stopped stage. Most of the verdicts in the store carry a word/document.xml hash whose .docx is not built on this pod, and corpus-convert.py --ensure answers "no corpus PDFs found" here, so this row cannot answer over the whole corpus from a watchdog pod. Recorded, and not new.

## Trend

progress.py found today's row already written and agreeing with the live tables, so it appended nothing and needed no amend this pass.

Against the previous row: .docx open 157 -> 157, .txt failing 11 -> 11, Google measured 237 -> 239, Google clean 13 -> 13.

.docx open has not moved on any row since 11 Dec, and .txt failing has not moved since 06 Dec. The fixer's attempt count beside that flat row is 9 in 3 h.

## Round

round.py --phase prints fix, round 1 of 3. The open-class count is printed by round.py --status only, which this report's checker does not read, so it is not quoted here.

## The slot is live, and the status instrument called it silent

The newest commit is the fixer's claim, and the beacon ref on origin carries a beat at 03:04 reading "corpus built; testing the narrowed itr reserve". That is a working run, so round.py --release-fixer --force was NOT run, and round.py --reopen was NOT run because the phase prints fix rather than a finished phase with documents still failing.

status.py printed verdict SILENT on that same live run: it reads the local state file, and the run has been beating to the pushed beacon ref only. That is the shape of the 18:50-19:10 forced release, which took the slot from a run that was working. A watchdog that trusted status.py alone would force-release a live fixer. I have not edited status.py; it is named here for the run that owns it.

## The parking decision

The test left by the 00:02 entry was: park when a completed pass clears no Google refusal and its arms are refuted for reach rather than for tuning. The pass since then measured three page-count arms on both legs. Two cleared a Google refusal and were refuted on the pixel leg; one moved no page count at the dose tried. A trade and a dose are not a reach failure, so nothing there proves the class unwinnable with what the engine can emit, and a live run is on a new arm now. classpick.py --exhaust was not run.

What would overturn it: an arm that keeps its LibreOffice pixel leg intact and still cannot move a page count on Google, or .docx open moving off 157 with no refusal clearing.

## No cron tool

This watchdog has no cron operation; it is absent from the tool list. STEP 3 and 4A and 4B therefore cannot run here: no cron state was read, nothing was paused, resumed, deleted or recreated, no cron id changed, the table in HEALTH-BRIEF.md is untouched, and no cron was left paused. The calls it would have made, in the brief's order: cron(action="list"); then cron(action="runs", cron_id=...) for both fixer crons, with the ids read from HEALTH-BRIEF's table and never from memory, because the id changed twice; then cron(action="pause") followed by cron(action="resume") once per stalled stage for a stale next_fire_at; and cron(action="delete") followed by cron(action="create", name=<same>, schedule=<same>, prompt=<same>) only for a zombie run whose newest run is running with ended_at null and a free slot. Consequence: whether the two fixer crons are enabled and firing is unverified by this pass. The only evidence of a live fixer is the claim and the beacon in the repository, which is repository evidence, not platform evidence.
