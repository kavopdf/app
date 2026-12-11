# P2W Watchdog - Run Report

**11 Dec 2026 · 12:08 IST**

> Nothing is stopped. Every stage is done, moving or superseded, and the fixer released its slot 3 min before this pass started.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 2.3 h |
| matrix | done | 244 of 244 | 2.2 h |
| classify | superseded |  | 1.7 h |
| fix | moving | 1 attempt(s) in 3 h | 0.0 h |
| txt | moving | 233 clean, 11 failing | 1.8 h |

## Trend

| | 2026-12-10 | 2026-12-11 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 222 | **216** | -6 |
| .docx open | 155 | **155** | no change |
| .txt failing | 11 | **11** | no change |

Round 1 of 3, phase fix. Google 222 to 216 is the same corpus re-measured, not documents getting worse, and clean is unchanged at 13.

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py, round.py --phase and status.py.
* round.py --reopen refused: the phase is fix, not done - there is nothing to reopen.
* status.py reads IDLE, slot free, claim 3 min old from the release at the head of this pass. No dead run holds the slot, so --release-fixer --force was not run and nothing was forced.
* progress.py appended nothing: today's row already existed. Nothing was amended.
* BLOCKERS.md carries this pass's entry.

## The .txt row, decided

.docx open is 155 against 155 and .txt failing is 11 against 11, a fifth consecutive row at 11, with 1 attempt in 3 h. The last fixer run kept nothing: 1 attempt, 0 kept, 0 partial. It is live and the row is not moving.

The previous pass named a probe on script-tamil-01 and recorded it as not yet run. That premise is wrong: the probe ran on 06 Dec and is written up in FINDINGS. Welding the two Paras into one is right in the .txt and wrong in the .docx, the share measure on script-tamil-01 going 4.04 to 5.24, and regress.py refused the patch. So this is a trade between formats, not a missing measurement.

The class is not parked. The script documents in the failing set fail t01\_word\_accuracy with t07\_symbol\_counts, and the engine has a separate .txt emitter, TxtWriter.java, that the refuted patch never used. The approach that failed welds in PdfToWord.Result, the one structure both writers read. The approach that replaces it does the same weld inside TxtWriter.java alone, so the .docx path is untouched and the docx gate has nothing to refuse. The fixer owns that file.

What would overturn it: a measurement showing the fragments are already one Para in PdfToWord.Result, or a TxtWriter-only weld that moves .txt failing without moving docx the share measure.

## Blockers

* This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. The calls it would have made, ids from the brief's table: cron(action="list"), cron(action="runs", cron_id=01M7Y5WNJ9E0N78KRHX2TRJGQ6) for the fixer and cron(action="runs", cron_id=01M7Y6DSBB2KBYAREFVMHYAB4D) for the relay. Nothing was paused, resumed, deleted or recreated, so no id changed and the brief's table stands.
* The flat .txt column is the one live signal, and its approach decision is recorded in BLOCKERS.md with what would overturn it.
