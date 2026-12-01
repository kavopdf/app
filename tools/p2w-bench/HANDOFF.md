# HANDOFF - read this before you pick a class

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
| started | 20:54 |
| ended | still running |
| how it ended | - |
| plan | - |

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 26 item(s) you can close - run pending.py and take them in its order before the class below. 302_radiology_report is a 60_text_column_right_edge document, not 53: its stored row was stale. Next run: check 53 after any face rename on 313/316/321/370, and 53 reads the .docx so it needs no Google trip. 59-C (check-side, worth 15.1 clean) is still the largest unlanded move.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 18_dA-02 | 18_displacement | A | Name the five documents that newly fail 01_page_count under ROW-BORDER | 00:25 | expected by 01:20 | running |  |
| 18_dB-01 | 18_displacement | B | Can the row-pitch correction be gated on magnitude - fire only where c | 00:25 | expected by 01:20 | landed | FINDINGS/18-displacement-STEP-IS-0.50PT-PER-ROW-EXACT-01DEC-fixer.md |
| 18_dR-01 | 18_displacement | R | 18_displacement root cause: definition, 111-document population, 3 ran | 03:45 | 03:20 | running |  |
| 18_dStatus-01 | 18_displacement | Explore | Determine the exact status of the guarded 30NOV row-pitch patch at HEA | 00:30 | a decision-ready apply/do-not-apply verdict | landed | FINDINGS/18_dStatus-01-ROW-PITCH-GUARDED-PATCH-STATUS-01DEC.md |
| 18_dHalfpair-02 | 18_displacement | general-purpose | Build and measure a half-pair, no-fill-back variant of the row-pitch p | 00:31 | a variant that satisfies both renderers, or the measurement proving none can | landed | FINDINGS/18_dHalfpair-02-HALFPAIR-VARIANT-REFUTED-01DEC.md |
| t12_B-01 | t12_word_invention | B | independent review of the annotation patch: /F bit 3 is the right disc | 07:36 | 07:59 | running |  |
| t12_A-01 | t12_word_invention | A | gate ratchet analysis - returned empty, sub-agent sandbox cannot see / | 07:36 | 07:27 | running |  |
| t12_t12_word_invention-01 | t12_C-01 | t12_word_invention | narrow the annotation patch to a subtype allow-list + print flag | 08:50 | proposed ANNOT-NARROWED-01DEC.patch; superseded by this run's measured patch | running |  |
| txt-txt_remaining_4-01 | txt-D-01 | txt_remaining_4 | root-cause the 4 remaining txt failures, engine vs check | 08:50 | wrote FINDINGS/TXT-REMAINING-4-01DEC.md: two are the check, two need two changes | running |  |
| T12--01 | T12-ANNOTATION-NARROWED-01DEC: rebuilt the annotationRuns patch, measured txt 209->210, one doc clean |  |  | 09:40 |  | landed | FINDINGS/T12-ANNOTATION-NARROWED-MEASURED-01DEC.md |
| 18-D-01 | 18-DISPATCH-01DEC: 18_displacement code reading + 3-doc local measurement, ask already on baseline to 0.02pt |  |  | 09:40 |  | landed | FINDINGS/18-DISPATCH-01DEC.md |
| 18_dA-03 | 18_displacement | A | measure Google's page-1 top drop on two solo-18 documents by Drive ren | 11:02 | 10:05 | running |  |
| 60_tA-01 | 60_text_column_right_edge | A | root-cause the largest class with no verdict | 11:02 | 10:05 | landed | FINDINGS/60-vs-53-DEJAVU-SERIF-IS-UNSATISFIABLE-01DEC-fixer.md |
| 18_dA-04 | 18_displacement | A | is today's row-pitch finding a duplicate, and has the dither already b | 13:41 | 13:52 | running |  |
| 18_dB-02 | 18_displacement | B | where in DocxWriter/PdfToWord is a table first row's y decided, and wh | 13:44 | 13:47 | landed | FINDINGS/18-LADDER-QUANTISATION-01DEC-fixer.md |
| 18_dB-03 | 18_displacement | B | is the 0.8f rowTopPt lead real, which pass builds 341's table, before/ | 14:40 | 14:03 | running |  |
| p2w general-purpose-01 | p2w 204 | general-purpose | why benchmarks/p2w.py stops at 204 of 213 and the minimal diff that re | 15:52 | 12:34 | landed | FINDINGS/INSTRUMENT-FAILURE-RETIREMENT-01DEC-fixer.md |
| 60_tA-02 | 60_text_column_right_edge | A | what DocxWriter does with a DejaVu face name and what Google substitut | 17:38 | 17:33 | running |  |
| 60_tB-01 | 60_text_column_right_edge | B | whether word/fontTable.xml can satisfy 53_embedded_faces and what the  | 17:38 | 19:02 | landed | FINDINGS/60-vs-53-DEJAVU-SERIF-IS-UNSATISFIABLE-01DEC-fixer.md |
| 18_dA-05 | 18_displacement | A | what in the header row's XML (vs a data row) could cost 75 twips - exh | 18:25 | 18:47 | running |  |
| 18_dB-04 | 18_displacement | B | public OOXML/Docs rules that could make only a table's first row lose  | 18:25 | 18:50 | running |  |
| 00_pA-01 | 00_page_count | A | root-cause the 8 page_count_refused documents: four mechanisms, Google | 20:48 | 19:57 | running |  |
| 00_pB-01 | 00_page_count | B | coalesce the hairline furniture paragraphs onto the page carrier: 63/4 | 20:48 | 20:22 | running |  |
| 53_eA-01 | 53_embedded_faces | A | does 53 pass on the engine in the tree, and is there a change that mak | 21:17 | 21:11 | landed | FINDINGS/53-EMBEDDED-FACES-VERDICT-01DEC-agent.md |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `14:40` agent deployed: 18_displacement / B - is the 0.8f rowTopPt lead real, which pass builds 341's table, before/after in G
- `14:40` agent landed: 18_displacement / B -> FINDINGS/18-displacement-STEP-IS-0.50PT-PER-ROW-EXACT-01DEC-fixer.md
- `15:49` attempt 2 on 17_matched_runs -> lead
- `15:49` attempt 4 on 25_invisible_text -> lead
- `15:49` attempt 27 on 47_margins -> lead
- `15:49` attempt 27 on 60_text_column_right_edge -> lead
- `15:52` agent deployed: p2w 204 / general-purpose - why benchmarks/p2w.py stops at 204 of 213 and the minimal diff that records a fa
- `15:52` agent landed: p2w 204 / general-purpose -> FINDINGS/INSTRUMENT-FAILURE-RETIREMENT-01DEC-fixer.md
- `17:33` attempt 28 on 60_text_column_right_edge -> lead
- `17:37` attempt 29 on 60_text_column_right_edge -> lead
- `17:38` agent deployed: 60_text_column_right_edge / A - what DocxWriter does with a DejaVu face name and what Google substitutes for it
- `17:38` agent deployed: 60_text_column_right_edge / B - whether word/fontTable.xml can satisfy 53_embedded_faces and what the check actu
- `17:38` agent landed: 60_text_column_right_edge / A -> FINDINGS/60-vs-53-DEJAVU-SERIF-IS-UNSATISFIABLE-01DEC-fixer.md
- `17:38` agent landed: 60_text_column_right_edge / B -> FINDINGS/60-vs-53-DEJAVU-SERIF-IS-UNSATISFIABLE-01DEC-fixer.md
- `18:13` attempt 182 on 18_displacement -> lead
- `18:25` agent deployed: 18_displacement / A - what in the header row's XML (vs a data row) could cost 75 twips - exhaustive di
- `18:25` agent deployed: 18_displacement / B - public OOXML/Docs rules that could make only a table's first row lose 75 twips
- `18:25` agent landed: 18_displacement / A -> FINDINGS/18-LADDER-QUANTISATION-01DEC-fixer.md
- `18:25` agent landed: 18_displacement / B -> FINDINGS/18-LADDER-QUANTISATION-01DEC-fixer.md
- `19:53` attempt 183 on 18_displacement -> lead
- `20:48` agent deployed: 00_page_count / A - root-cause the 8 page_count_refused documents: four mechanisms, Google implement
- `20:48` agent deployed: 00_page_count / B - coalesce the hairline furniture paragraphs onto the page carrier: 63/47 -> one, 
- `21:15` attempt 2 on 53_embedded_faces -> lead
- `21:17` agent deployed: 53_embedded_faces / A - does 53 pass on the engine in the tree, and is there a change that makes 53 and 
- `21:17` agent landed: 53_embedded_faces / A -> FINDINGS/53-EMBEDDED-FACES-VERDICT-01DEC-agent.md

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
