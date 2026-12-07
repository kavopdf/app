# P2W Watchdog - Run Report

**08 Dec 2026 · 03:07 IST**

> Nothing is stopped. All five stages read done or moving.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 3.2 h |
| matrix | done | 244 of 244 (91 on the engine in the tree) | 1.7 h |
| classify | superseded |  | 0.2 h |
| fix | moving | 1 attempt(s) in 3 h | 0.7 h |
| txt | moving | 226 clean, 18 failing | 1.2 h |

## Trend

| | 2026-12-06 | 2026-12-07 | |
|:--|--:|--:|:--|
| .docx open | 134 | **116** | -18 |
| .txt failing | 11 | **18** | +7 |
| Google measured | 236 | **53** | -183 |
| Google clean | 62 | **0** | -62 |

## What moved

The .docx column improved and the .txt column did not. 134 documents failed the pixel test on the previous
row and 116 fail it now: eighteen repaired, none newly opened. 11 failed the .txt check on the previous row
and 18 fail it now: seven regressed, none repaired. None of the seven is among the eighteen repairs, so the
.txt loss was not the price of the .docx gain - the two columns moved independently.

## The one that moved the wrong way

The baseline restamped the .txt table at 20:23 UTC on engine 3670c2db and it reads 226 clean. The restamp
before it, at 07:23 UTC on engine 27973b1e, read eleven failing over the same 244 documents.

The verifier did not move between those two tables: verify_txt.py last changed 06 Dec 17:54 and
restamp_txt.py 06 Dec 13:55, both before the earlier restamp. The engine did, twice. So the seven belong to
the engine and not to the instrument, and that is recorded in BLOCKERS.md with the seven documents named
and with what would overturn it.

## What this pass did

Amended today's trend row to the live tables and committed it - today's row only, no past row touched. Read
round.py --phase: fix. The fixer slot is claimed and inside its stale window, so it was left alone; a claim
inside the window is a run still working, and a force release there is the move round.py's own ledger
records as harmful.

## Cron - this pass has no cron tool

This watchdog has no cron tool, so the zombie and stale-next-fire branches did not run and are not claimed
to have run. A paused or zombie cron cannot be moved by automation from here. That is a missing tool, not a
decision for a person.

The calls I would have made: cron(action="list"), then cron(action="runs") for the fixer at fifty past the
hour and for its relay at ten past, before touching either. The pair shares one slot by design, and deleting
one of them puts the silent-dead failure back.
