DO NOT BUILD THE PAGE-TOP-MARGIN FAMILY IN ANY FORM. All three carriers refuted 03 Dec 12:00, per-document numbers in FINDINGS/ANCHOR-COMPENSATION-REFUTED-THREE-ARMS-03DEC-fixer.md: (1) gap->w:pgMar guarded: 131 of 243 worse; (2) plus subtracting pageTopTw from every page-relative anchor offset: the rule applies EXACTLY (2888 anchors, 12 documents, every delta = pgMar top x 635 EMU) and is 3.7x-20x WORSE than the guard alone, because LibreOffice resolves relativeFrom=page from the PAGE EDGE - 351_omr_answer_sheet 1.690->36.250, 403_crossword_puzzle 4.130->40.100; (3) gated to multi-page documents: 199 of the 211 affected documents are single page and become byte-identical to HEAD (sha1 proved), but the remaining 12 are 11 worse, 1 unchanged, 0 better, worst +54.91 pt, destroying two documents that were clean at HEAD. All three patches are in PATCHES/ and must not be rebuilt. NEXT: 18_displacement (51.8 clean documents) starts from the line's own placement, NOT from the section margin.

# HANDOFF - read this before you pick a class

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
| started | 12:00 |
| ended | still running |
| how it ended | - |
| plan | - |

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 1 item(s) you can close - run pending.py and take them in its order before the class below. PAGE-TOP-MARGIN-03DEC is refuted as written: it moves 131 of 243 worse and 128 of them carry wp:positionV relativeFrom=page anchors. Landable form is one rule - when pageTopTw>0 subtract pageTopTw from every page-relative anchor offset on that page - then convert+score 243 (4 min + 25 min). Do not re-derive the Google measurement (40/42 -> 42/42 is real); the table reads the two target documents as 0.00 in both arms so it cannot certify the gain. Second, unexplained: 76_devanagari_table and 78_mixed_english_devanagari_line (no anchors, pgMar top 1322, w:line=13 exact) went 0.96 -> 11.04 pt. Third: the 8 page_count_refused are one cause - zero bottom margin, FINDINGS/PAGE-COUNT-REFUSALS-ONE-CAUSE-ZERO-BOTTOM-MARGIN-03DEC-agent.md

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 18-AG-01 | 18_displacement | audit | independently verify that exactly 20 documents fail only 18_displaceme | 09:03 | 09:15 | landed | VERIFY-18-DISPLACEMENT-POPULATION-03DEC-agent.md |
| 18-AG-02 | 18_displacement | root-cause | does the whole-point quantisation of page geometry reach colX as well  | 09:03 | 09:15 | landed | PAGE-GEOMETRY-IS-QUANTISED-TO-WHOLE-POINTS-03DEC-agent.md |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `23:33` attempt 197 on 18_displacement -> lead
- `00:57` attempt 198 on 18_displacement -> lead (0/214 moved)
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

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
