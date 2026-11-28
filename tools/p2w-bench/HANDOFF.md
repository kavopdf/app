# HANDOFF - read this before you pick a class

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
| started | 23:18 |
| ended | 00:05 |
| how it ended | forced |
| plan | - |

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 35 item(s) you can close - run pending.py and take them in its order before the class below. TAKE 18_displacement RANK 1: the cell's w:before level. FINDINGS/18_dA-02-18clauses-28NOV-relay.md ranks the knobs and puts a CEILING on the class for the first time - 5 of the 19 solo documents clean outright, 5 marginal, 9 impossible by any level change, so the best case is 6 and the realistic case 2-3. Rank 1 is the accepted placement at DocxWriter.java:6911-6921 and the fallback at :6923-6933: when the source baseline sits ABOVE the minimum placeable position (wantPt < LINE_BASE*cellSz) the fallback drops the cell to the FOOT of the row, which is the worst of the two ends, and 403_crossword_puzzle's -7.7 pt median dy is that 7.1 pt disagreement. This is the one vertical knob with a MEASURED 1:1 response in Google that does not disturb the row pitch - the 27NOV refutation used it to move the PITCH, which Google floors, and never tested it as a LEVEL. Before building: every document it could move is a table document, so measure at least 403, 10_stamp_as_image, 70_magazine and two controls in Google, not LibreOffice. THE .TXT HALF IS DONE AS AN INSTRUMENT: it is 209/214 clean, the ratchet speaks again (FINDINGS/TXT-RATCHET-COULD-NOT-SPEAK-28NOV-relay.md), and the charter recomputes itself (FINDINGS/CHARTER-WAS-STALE-28NOV-relay.md) - do not spend the slot on either.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 18_dA-01 | 18_displacement | A | Term B: replace the 0.8*rowPitch ascent at PdfToWord.java:9502 with th | 22:01 | 21:49 | landed | tools/p2w-bench/FINDINGS/18_dA-02-18clauses-28NOV-relay.md |
| 18_dB-01 | 18_displacement | B | ascent lead: rowTopPt 0.8*lastPitch -> lastPitch, deployed by the run  | 22:01 | 20:15 | running |  |
| 18_dA-02 | 18_displacement | A | which of the 19 solo documents fail which clause, and which DocxWriter | 23:37 | 18:20 | landed | tools/p2w-bench/FINDINGS/18_dA-02-18clauses-28NOV-relay.md |
| txtB-01 | txt | B | root-cause the documents not clean on the .txt half, and say which are | 23:37 | 18:20 | landed | tools/p2w-bench/FINDINGS/txtB-01-txt-half-28NOV-relay.md |
| txtA-01 | txt | A | root-cause the 5 txt-failing documents on a real build | 00:02 | 23:36 | running |  |
| 17_mB-01 | 17_matched_runs | B | measure which engine txt fix is regression-free | 00:02 | 23:52 | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `22:00` attempt 136 on 18_displacement -> lead
- `22:01` agent deployed: 18_displacement / A - Term B: replace the 0.8*rowPitch ascent at PdfToWord.java:9502 with the face asc
- `22:01` agent deployed: 18_displacement / B - ascent lead: rowTopPt 0.8*lastPitch -> lastPitch, deployed by the run whose beat
- `22:19` attempt 18 on 32_stroke_lines -> kept (1/1 moved)
- `23:37` agent deployed: 18_displacement / A - which of the 19 solo documents fail which clause, and which DocxWriter knob sets
- `23:37` agent deployed: txt / B - root-cause the documents not clean on the .txt half, and say which are checker p
- `23:37` agent landed: 18_displacement / A -> FINDINGS/AGENT-A-18clauses-28NOV-relay.md
- `23:37` agent landed: txt / B -> FINDINGS/AGENT-B-txt-28NOV-relay.md
- `23:50` agent landed: 18_displacement / A -> FINDINGS/18_dA-02-18clauses-28NOV-relay.md
- `23:50` attempt 137 on 18_displacement -> reverted (0/19 moved)
- `00:02` agent deployed: txt / A - root-cause the 5 txt-failing documents on a real build
- `00:02` agent deployed: 17_matched_runs / B - measure which engine txt fix is regression-free
- `00:05` attempt 138 on 18_displacement -> reverted (0/19 moved)
- `00:05` attempt 15 on t12_word_invention -> reverted (0/5 moved)

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
