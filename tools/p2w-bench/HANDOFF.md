# HANDOFF - read this before you pick a class

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
| started | 00:18 |
| ended | still running |
| how it ended | - |
| plan | - |

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 37 item(s) you can close - run pending.py and take them in its order before the class below. TAKE 18_displacement, but NOT rank 1 as previously written: FINDINGS/18dA-03-CELLBEFORE-CENSUS-29NOV-relay.md measures that the fallback branch (DocxWriter.java:6923-6933) takes 0 of 1711 table cells on the 19 solo documents - it is inert there, and forcing the accepted branch predicts 0 clears. The live lever is the deficit rule at :7010-7013, which overrides 758 of 1642 accepted cells at median +3.15 pt. PATCHES/18-small-dy-cellbefore.patch rescales exactly that branch and compiles to engine f4ce54f257d15f1c - the engine Google measured on 27 Nov, where 74_balance_indented_subitems went 41/42 -> 42/42 and 72_bank_statement stayed 41/42. Worth +1 clean document, measured, NOT 7 and NOT 53.9. What is missing is only the corpus pass: run it with P2W_ENGINE_SRC=/scratch/work/CS or p2w.py builds /scratch/work/p2w/repo (a separate clone at 78fe0481 without the patch - measured this run). Before committing, check 46_text_crossing_rule on bus-timetable, which this construct created at 3.1 pt on 27 Nov, and the four documents it pushes further from zero: 10_stamp_as_image, eway-bill, 72_bank_statement, balance-sheet-two-columns-of-figures.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 18_dA-01 | 18_displacement | A | Term B: replace the 0.8*rowPitch ascent at PdfToWord.java:9502 with th | 22:01 | 21:49 | landed | tools/p2w-bench/FINDINGS/18_dA-02-18clauses-28NOV-relay.md |
| 18_dB-01 | 18_displacement | B | ascent lead: rowTopPt 0.8*lastPitch -> lastPitch, deployed by the run  | 22:01 | 20:15 | running |  |
| 18_dA-02 | 18_displacement | A | which of the 19 solo documents fail which clause, and which DocxWriter | 23:37 | 18:20 | landed | tools/p2w-bench/FINDINGS/18_dA-02-18clauses-28NOV-relay.md |
| txtB-01 | txt | B | root-cause the documents not clean on the .txt half, and say which are | 23:37 | 18:20 | landed | tools/p2w-bench/FINDINGS/txtB-01-txt-half-28NOV-relay.md |
| txtA-01 | txt | A | root-cause the 5 txt-failing documents on a real build | 00:02 | 23:36 | running |  |
| 17_mB-01 | 17_matched_runs | B | measure which engine txt fix is regression-free | 00:02 | 23:52 | running |  |
| 18dA18_displacement-01 | 18dA-03 | 18_displacement | A | 00:24 | census of the cell w:before fallback branch on the 19 solo documents | running |  |
| 60B-60_text_column_right_edge-01 | 60B-01 | 60_text_column_right_edge | B | 00:24 | what construct sets a text column's right edge, and which of the 16 docs can it clear | running |  |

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
- `00:24` agent deployed: 18dA-03 / 18_displacement - A
- `00:24` agent deployed: 60B-01 / 60_text_column_right_edge - B
- `01:11` attempt 139 on 18_displacement -> lead

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
