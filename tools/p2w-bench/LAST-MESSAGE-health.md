# P2W Watchdog - Run Report

**16 Dec 2026 · 00:07 IST**

> Nothing is stopped. The pipeline is moving, the fixer slot is free and correctly free, and the
> thing that is flat is flat because two instruments stand on the only legal row.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 2.2 h |
| matrix | done | 244 of 244 | 2.5 h |
| classify | superseded |  | 1.3 h |
| fix | moving | 4 attempt(s) in 3 h | 1.4 h |
| txt | moving | 233 clean, 11 failing | 2.2 h |

## Trend

| | 2026-12-14 | 2026-12-15 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 229 | **235** | +6 |
| .docx open | 158 | **157** | -1 |
| .txt failing | 11 | **11** | no change |

## What this pass did

* Read health.py, health.py --stalled, progress.py, round.py --phase and gverify.py --report.
* round.py --phase reads fix. Nothing is stopped, so the zombie test and the pause/resume repair had
  nothing to act on; this watchdog also has no cron tool, so neither could run at all. That is written
  plainly in BLOCKERS.md with the exact calls it would have made, against the cron ids in the brief.
* Touched no cron, released no slot, paused nothing. The fixer slot was free and correctly free: the
  run that held it freed it itself before this pass, so there was no dead run to clear.

## The trend, against the previous row

.docx open moved by one and google measured moved by six, so work is landing. Google clean is flat at
13 and .txt failing is flat at 11.

The flat Google clean is no longer an ordering artefact, and the last pass's own overturn test says so:
gverify.py --report now reads the Google store and the LibreOffice store both complete on the engine in
the tree, and clean is still 13. A keep is no longer outrunning its evidence. That decision is replaced
in BLOCKERS.md, with what would overturn the replacement.

## What I decided

The class is winnable and the measurement is honest. What stops the pipeline is two instruments standing
on the only legal row: attempt.py will not admit a page-count row, so a Stage A attempt cannot be
recorded at all; and regress.py vetoes every arm that would clear a refusal, on the secondary
renderer's proxy, while Google is the primary renderer and a Google refusal is what gates the row.

I did not land either change. The relay claims this tree minutes after this pass, and an untested change
to the ledger's own admission rule, committed into a tree a live fixer is about to claim, is the
blindness the non-negotiables forbid. regress.py is on the watchdog's forbidden list outright. The two
exact changes, in order, and what would prove me wrong about each are in BLOCKERS.md.
