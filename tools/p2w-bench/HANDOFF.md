# HANDOFF - read this before you pick a class

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
| started | 14:01 |
| ended | still running |
| how it ended | - |
| plan | - |

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 1 item(s) you can close - run pending.py and take them in its order before the class below. DO NOT re-derive the DejaVu Serif -> Libre Baskerville twin: measured twice today, it trades 60 for 53 and the SAME_FACE entry that would make it pass is check-blinding (FINDINGS/60-DEJAVU-METRIC-TWIN-5-CLEAN-IN-GOOGLE-03DEC-fixer.md, CORRECTION at the top). Also refuted: PAGE-TOP-MARGIN-03DEC landable form is inert at HEAD (w:pgMar top hard-coded 0). Next: 60's reach is documents whose widest line is in a family the engine already maps to a metric-identical face - that short edge the engine controls.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 18-AG-01 | 18_displacement | audit | independently verify that exactly 20 documents fail only 18_displaceme | 09:03 | 09:15 | landed | VERIFY-18-DISPLACEMENT-POPULATION-03DEC-agent.md |
| 18-AG-02 | 18_displacement | root-cause | does the whole-point quantisation of page geometry reach colX as well  | 09:03 | 09:15 | landed | PAGE-GEOMETRY-IS-QUANTISED-TO-WHOLE-POINTS-03DEC-agent.md |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `01:00` agent deployed: 18_displacement / A - derive a selection predicate for the cell-box construct that keeps the proven wi
- `02:31` attempt 199 on 18_displacement -> lead
- `03:58` attempt 26 on t12_word_invention -> kept (2/214 moved)
- `05:11` attempt 18 on 00_page_count -> lead
- `05:37` attempt 2 on t06_encoding -> lead
- `05:38` agent deployed: 18_displacement / A:measured-history - 
- `05:38` agent deployed: 18_displacement / B:guard-predicate - 
- `05:38` agent landed: 18_dA:measured-history-01 /  -> tools/p2w-bench/FINDINGS/18-displacement-TWO-LEVERS-REFUTED-IN-GOOGLE-SEPARATOR-BORDERS-AND-ROW-CHARGE-03DEC-fixer.md
- `05:38` agent landed: 18_dB:guard-predicate-01 /  -> tools/p2w-bench/FINDINGS/18-displacement-TWO-LEVERS-REFUTED-IN-GOOGLE-SEPARATOR-BORDERS-AND-ROW-CHARGE-03DEC-fixer.md
- `06:20` attempt 203 on 18_displacement -> lead (0/214 moved)
- `06:38` attempt 204 on 18_displacement -> lead (0/214 moved)
- `06:39` agent deployed: Explore / A - measure which Google-carried font family is closest to DejaVuSerif/Sans/SansMono
- `06:42` agent deployed: Explore / A - run the Condensed-face refutation test on the corpus: does any of the 214 PDFs u
- `08:07` agent deployed: page / A - does the page-top patch regress page count and first-line position across all 22
- `08:07` agent landed: page / A -> FINDINGS/PAGE-TOP-MARGIN-GUARD-REFUTED-03DEC-fixer.md
- `08:19` agent deployed: sing / B - is the page-top patch worse on single-page documents on share@5
- `08:19` agent landed: sing / B -> FINDINGS/SINGLE-PAGE-SHARE5-TABLE-03DEC-fixer.md
- `08:49` attempt 205 on 18_displacement -> lead
- `09:39` attempt 206 on 18_displacement -> reverted (0/244 moved)
- `11:07` attempt 207 on 18_displacement -> lead
- `11:36` attempt 1 on 45_char_accuracy -> kept
- `12:37` attempt 208 on 18_displacement -> lead
- `12:44` attempt 209 on 18_displacement -> lead
- `13:50` attempt 36 on 60_text_column_right_edge -> lead
- `15:03` attempt 210 on 18_displacement -> lead

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
