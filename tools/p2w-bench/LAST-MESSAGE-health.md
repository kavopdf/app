# P2W Watchdog - Run Report

**17 Dec 2026 · 18:10 IST**

Nothing is stopped: health.py --stalled exits 0. The score row has not moved for a third day, and the reason is one class. I decided that class on the evidence and recorded it in BLOCKERS.md.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 8 of 244 | 1.5 h |
| matrix | done | 244 of 244 (41 on the engine in the tree) | 8.3 h |
| classify | waiting |  | 0.7 h |
| fix | moving | 10 attempt(s) in 3 h | 0.7 h |
| txt | moving | 233 clean, 11 failing | 6.7 h |

## Trend

| | 2026-12-16 | 2026-12-17 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 237 | **237** | no change |
| .docx open | 157 | **157** | no change |
| .txt failing | 11 | **11** | no change |

Today's row already existed, so nothing was appended. With 10 attempt(s) in 3 h beside a row that did not move, the fixer is spending attempts and converting none into a document that passes a check. .docx open has read 157 on three consecutive rows, and .txt failing has read 11 since 11 Dec.

## The decision

STAGE A is page count: Google refuses on page count and LibreOffice refuses none, so by the ownership order page count is the only row that may be taken and nothing else can move until it clears. Two attempts were measured today and both were reverted on their own numbers - an even body-gap shave that bought a page and paid for it in ink, and a charge of each anchored text box's extent into the page estimate, which cleared no Google refusal and made documents worse in LibreOffice.

The cause the fixer measured is a construct difference, not a number: Google flows an anchored text box as a line of text instead of overlaying it at the offset it was given, while LibreOffice honours the offset. A dose of any size changes the number and not the construct, which is why both attempts moved nothing. So the approach that is wrong is dosing a number per element, and the replacement is the page-level scope the fixer's own finding specifies: select a page by the summed extent of the boxes it carries rather than by a constant, and measure the LibreOffice half on the full corpus before the Google half is believed.

The class is not parked, because nothing yet shows it is unwinnable with what the engine can emit. What would overturn this: one attempt under that scope that clears a Google page-count refusal without losing a LibreOffice document; or a measurement showing those pages' boxes cannot be summed from what the reader emits, which would make the class unwinnable and hand it to classpick.py --exhaust with that measurement as the reason.

## The instrument

gverify.py --report now reads Google 8 of 8 current and LibreOffice 41 of 244 current against the engine in the tree. Earlier passes read none current against it, and 41 is up from what those passes recorded, so the measurement is catching up and is not the thing that is stuck. The rest of the store carries a document that is not on this pod - a corpus that is not built here, not a stopped stage.

## The slot and the crons

The fixer claimed the slot before this pass read it and had not beaten yet. That is inside the grace round.py allows a run after its claim, so the slot was not released and neither fixer cron was deleted or recreated. round.py --reopen was not run: --phase prints fix, not a finished phase.

This watchdog has no cron tool - it is absent from its tool list - so no cron was listed, paused, resumed, deleted or recreated, and whether the fixer pair is enabled and firing is unverified by this pass. The exact calls it would have made, with the ids from the brief's table, are recorded in BLOCKERS.md.
