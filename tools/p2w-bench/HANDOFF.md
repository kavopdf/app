# HANDOFF - read this before you pick a class

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
| started | 06:58 |
| ended | still running |
| how it ended | - |
| plan | - |

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 27 item(s) you can close - run pending.py and take them in its order before the class below. APPLY THE PAGE-TOP PATCH FIRST - it is measured twice and costs ~50 min to land. git apply PATCHES/PAGE-TOP-MARGIN-03DEC.patch, then corpus-convert.py --force, score-slice.py to DONE, rank.py, regress.py --stamp --only docx, restamp_txt.py --run --apply, regress.py --check. It takes 416_many_tiny_pages and 412_page_labels_roman to 42/42 in Google on the built engine (both 40/42 today) and pays the page-top gap down on every multi-page document whose first line sits below the sheet's top edge. Do not re-derive the mechanism - FINDINGS/GOOGLE-DROPS-THE-PAGE-TOP-GAP-AND-THE-SECTION-MARGIN-RESTORES-IT-03DEC-fixer.md has the 1:1 measurement on two documents and both refuted repairs. DO NOT take 60_text_column_right_edge or 47_margins: the font wall is now CLOSED by measurement - zero of the 214 PDFs use a Condensed DejaVu face and 76 carry a DejaVu face, so no legal metric-identical rename exists (FINDINGS/ExplA-01-ExplA-02-NO-GOOGLE-FAMILY-IS-WITHIN-13-6-PERCENT-OF-DEJAVU-AND-NO-DOC-IS-CONDENSED-03DEC-fixer.md). The one live case is DejaVuSansMono -> Courier New at 0.9968 width, mono to mono, which needs a SAME_FACE entry with a proof obligation. After the patch, the next class is 18_displacement FILTERED to documents that declare only Google-carried faces: 4 of them, med_dy inside +-3.6 pt with no drift. INSTRUMENT: RUN.json's attempt counter disagreed with the ledger (3 vs 2) because a rebase merged two runs' RUN.json and the newer started_ts window over-counted; re-derived to 2. It is a derived value, so a merge can make it wrong again - report.py's self-check catches it.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 00_pA-01 | 00_page_count | A | root-cause the 8 page_count_refused documents: four mechanisms, Google | 20:48 | 19:57 | running |  |
| 00_pB-01 | 00_page_count | B | coalesce the hairline furniture paragraphs onto the page carrier: 63/4 | 20:48 | 20:22 | running |  |
| 53_eA-01 | 53_embedded_faces | A | does 53 pass on the engine in the tree, and is there a change that mak | 21:17 | 21:11 | landed | FINDINGS/53-EMBEDDED-FACES-VERDICT-01DEC-agent.md |
| 59-CA-01 | 59-C | A | What is 59-C (check-side, reported worth 15.1 clean documents)? Which  | 04:24 | expected by 05:10 | running |  |
| pageB-01 | page-count-mismatch | B | The 8 documents gverify could not score because the page count did not | 04:24 | expected by 05:10 | running |  |
| txt A-01 | txt leg | A | is arm C's txt leg real or a fingerprint artefact - static call-graph  | 13:10 | 12:30 | running |  |
| rendB-01 | render budget | B | why the corpus pass cannot reach 212 - PER_DOC, rank floor, existing f | 13:10 | 12:35 | running |  |
| txt A-02 | txt leg | A | is arm C txt leg real or a fingerprint artefact | 13:10 | 12:30 | running |  |
| rendB-02 | render budget | B | why the corpus pass cannot reach 212 | 13:11 | 12:35 | running |  |
| gateA-01 | gate-strict-improve | A | is regress.py:372 refusing a Google tie, and what minimal change lets  | 13:35 | 13:25 | running |  |
| dejavusans-plan-01 | DejaVu Sans (69 doc) rename: patch shape (BASE14 + SAME_FACE), the solo-60 list, and the first document to prove on | the DejaVu Sans (69 doc) rename: patch shape, solo-60 list, first document to prove on | 14:59 | 14:59 | 16:00 | landed | FINDINGS/DEJAVU-SANS-PLAN-1025.md |
| 59c-spec-01 | what 59-C is, its exact diff, and whether it is really 15.1 documents clean | what 59-C is, its exact diff, and whether it really is 15.1 clean | 15:00 | 14:59 | 16:08 | landed | FINDINGS/59-C-SPEC-1030.md |
| 18_dA-01 | 18_displacement | A | timing probe: does delegate_task return in the background on a schedul | 20:36 | 21:04 | running |  |
| 18_dB-01 | 18_displacement | B | independent arithmetic check of the A/B conversion and scoring cost | 20:36 | 21:05 | running |  |
| 18_dA-02 | 18_displacement | A | does a width/column-scoped cell-box predicate fire on the small tables | 21:19 | 21:25 | running |  |
| 60_tB-02 | 60_text_column_right_edge | B | what causes 60 solo-5 - answered: rightTw is hard 0 for left-aligned b | 21:19 | 21:28 | running |  |
| 18_dsource audit of the scoped cell-box predicate: which tables it admits and the eight ways it can still be wrong-01 | 18_displacement | source audit of the scoped cell-box predicate: which tables it admits and the eight ways it can still be wrong | completed, 180 s, synchronous - returned a FINDINGS file naming eight  | 23:07 | 22:15 | running |  |
| 18_dsource audit of the scoped cell-box predicate-01 | 18_displacement | source audit of the scoped cell-box predicate | completed, 180 s, synchronous - returned a FINDINGS file naming eight  | 23:26 | 22:15 | running |  |
| 18_dA-03 | 18_displacement | A | derive a selection predicate for the cell-box construct that keeps the | 01:00 | 00:20 | running |  |
| 18_dA:measured-history-01 | 18_displacement | A:measured-history |  | 05:38 |  | landed | tools/p2w-bench/FINDINGS/18-displacement-TWO-LEVERS-REFUTED-IN-GOOGLE-SEPARATOR-BORDERS-AND-ROW-CHARGE-03DEC-fixer.md |
| 18_dB:guard-predicate-01 | 18_displacement | B:guard-predicate |  | 05:38 |  | landed | tools/p2w-bench/FINDINGS/18-displacement-TWO-LEVERS-REFUTED-IN-GOOGLE-SEPARATOR-BORDERS-AND-ROW-CHARGE-03DEC-fixer.md |
| ExplA-01 | Explore | A | measure which Google-carried font family is closest to DejaVuSerif/San | 06:39 | 06:16 | running |  |
| ExplA-02 | Explore | A | run the Condensed-face refutation test on the corpus: does any of the  | 06:42 | 07:11 | running |  |
| pageA-01 | page | A | does the page-top patch regress page count and first-line position acr | 08:07 | 07:30 | landed | FINDINGS/PAGE-TOP-MARGIN-GUARD-REFUTED-03DEC-fixer.md |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `16:05` attempt 35 on 60_text_column_right_edge -> lead
- `16:07` agent deployed: dejavusans-plan / the DejaVu Sans (69 doc) rename: patch shape, solo-60 list, first document to prove on - 14:59
- `16:07` agent deployed: 59c-spec / what 59-C is, its exact diff, and whether it really is 15.1 clean - 15:00
- `19:39` attempt 194 on 18_displacement -> lead
- `21:01` attempt 195 on 18_displacement -> lead
- `21:19` agent deployed: 18_displacement / A - does a width/column-scoped cell-box predicate fire on the small tables and skip 
- `21:19` agent deployed: 60_text_column_right_edge / B - what causes 60 solo-5 - answered: rightTw is hard 0 for left-aligned body lines;
- `21:31` attempt 196 on 18_displacement -> lead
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

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
