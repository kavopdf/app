# HANDOFF - read this before you pick a class

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
| started | 02:22 |
| ended | still running |
| how it ended | - |
| plan | - |

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 35 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/18_dB-03-RANK1-IS-A-NO-OP-29NOV-fixer.md - RANK 1 IS DEAD for the 19: 0 of 2,171 text cells in those documents reach the cell w:before fallback branch, so the clamp-to-top construct cannot move one cell of one of them, and 403_crossword_puzzle is an ACCEPTED-branch case (+2.70 pt), not the -7.7 the handoff quoted. Do not spend another slot on it. WHERE IT DOES FIRE: 374_org_chart (6 cells), 600_reviewed_invoice_with_annotations (24), itr-computation-with-slab-table (2), newsletter-3col-header-footer (4), payslip (0 - byte-identical, the deficit raise at DocxWriter.java:7006 overrides all 8). Built and Google-measured on 600: 36/42 both sides, 18_displacement med_dy 100.5 -> 97.7 pt, worst 124 -> 115, clears nothing - because 600's displacement is a 100 pt PAGE-LEVEL shift, 10x any cell placement. TAKE THAT NEXT: root-cause the 100 pt page shift on 600. THE GOOGLE LOOP IS OPEN AND CHEAP: build -> push the .docx to a public probe branch (repo is public) -> GOOGLEDRIVE_UPLOAD_FROM_URL(mime_type=application/vnd.google-apps.document, folder 1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij) -> GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(application/pdf) -> verify_google.py src render; ~90 s per document, exact sequence and the six ruled-out failures in FINDINGS/18_dA-04-MEASURE-PATH-29NOV-fixer.md. That closes BLOCKERS.md 2026-11-28 12:15 for a LOCAL build. PENDING: 64 items, 36 closable - pending.py. THE .TXT HALF IS DONE AS AN INSTRUMENT (209/214): do not spend the slot on it.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 18_dA-01 | 18_displacement | A | Term B: replace the 0.8*rowPitch ascent at PdfToWord.java:9502 with th | 22:01 | 21:49 | landed | tools/p2w-bench/FINDINGS/18_dA-02-18clauses-28NOV-relay.md |
| 18_dB-01 | 18_displacement | B | ascent lead: rowTopPt 0.8*lastPitch -> lastPitch, deployed by the run  | 22:01 | 20:15 | landed | FINDINGS/18_dB-03-RANK1-IS-A-NO-OP-29NOV-fixer.md |
| 18_dA-02 | 18_displacement | A | which of the 19 solo documents fail which clause, and which DocxWriter | 23:37 | 18:20 | landed | tools/p2w-bench/FINDINGS/18_dA-02-18clauses-28NOV-relay.md |
| txtB-01 | txt | B | root-cause the documents not clean on the .txt half, and say which are | 23:37 | 18:20 | landed | tools/p2w-bench/FINDINGS/txtB-01-txt-half-28NOV-relay.md |
| txtA-01 | txt | A | root-cause the 5 txt-failing documents on a real build | 00:02 | 23:36 | running |  |
| 17_mB-01 | 17_matched_runs | B | measure which engine txt fix is regression-free | 00:02 | 23:52 | running |  |
| 18_dA-03 | 18_displacement | A | can a locally built .docx be scored in Google in one slot - the upload | 01:47 | 01:05 | landed | FINDINGS/18_dA-04-MEASURE-PATH-29NOV-fixer.md |
| 18_dB-02 | 18_displacement | B | does clamp-to-top move any of the 19 solo documents - engine branch ce | 01:47 | 01:05 | running |  |
| 18_dA-04 | 18_displacement | A | can a locally built .docx be scored in Google in one slot - the upload | 01:05 |  | landed |  |
| 18_dB-03 | 18_displacement | B | does clamp-to-top move any of the 19 solo documents - engine branch ce | 01:05 |  | landed |  |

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
- `01:46` attempt 139 on 18_displacement -> lead
- `01:47` agent deployed: 18_displacement / A - can a locally built .docx be scored in Google in one slot - the upload s3key blo
- `01:47` agent deployed: 18_displacement / B - does clamp-to-top move any of the 19 solo documents - engine branch census
- `01:47` agent landed: 18_displacement / A -> FINDINGS/18_dA-04-MEASURE-PATH-29NOV-fixer.md
- `01:47` agent landed: 18_displacement / B -> FINDINGS/18_dB-03-RANK1-IS-A-NO-OP-29NOV-fixer.md
- `02:41` attempt 140 on 18_displacement -> lead
- `02:41` attempt 11 on 00_page_count -> lead

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
