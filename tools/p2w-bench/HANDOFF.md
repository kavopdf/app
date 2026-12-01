# HANDOFF - read this before you pick a class

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
| started | 18:59 |
| ended | still running |
| how it ended | - |
| plan | - |

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 27 item(s) you can close - run pending.py and take them in its order before the class below. READ THIS BEFORE THE REGRESSION WORK BELOW - THE 84-DOCUMENT REGRESSION IS REAL, AND TWO EARLIER AGENT NOTES ABOUT IT WERE WRONG. 1. share@5px: LOW IS GOOD. It is the share of ink MORE THAN 5 px from where it belongs - p2w.py:1053 returns problem 'none' when share5 <= 1.0, commented 'at most 1 % of ink over 5 px away', and median_pt agrees: rank 1 (041122, share5 98.65) has a 477.6 pt median displacement, rank 213 (412_page_labels_roman, share5 0.0) has 0.0. So a FALL is an improvement and a RISE is a regression. The rank column is sorted worst-first (p2w.py:2033, key=lambda x: -x['share5']), which makes the highest number look best; it is not. cronreport.py and regress.py both had this right and an agent commit briefly inverted them - reverted in 91aedeb. Do not invert them again on the strength of the rank column. 2. THE SPACER IS NOT THE CAUSE of the 84. That is commit 8fb4f503 (27 Nov 02:13), which replaced min(wantTw, roomTw) with 0.70 * wantTw at DocxWriter.java:6171. min(fraction, room) was built, converted and measured on table-with-no-header-row: 47.48 -> 47.48. The files differ, the score does not move by a hundredth. That candidate is spent. 3. THE WINDOW, so nothing has to be re-derived. share5 for table-with-no-header-row was 0.61 at 6582e6a7 (26 Nov 20:47) and 47.48 at 560986db (27 Nov 20:43). Two engine commits sit between them and both are still in the tree, neither reverted: 8fb4f503 and 33863086. Of the 84 documents that got worse, 40 are table-shaped at a mean delta of +9.9 against +3.4 for everything else - that ratio is the evidence for one construct rather than 84 faults, and it is what makes 33863086 worth a slot while the other 44 are not. 3b. WHAT IS STILL UNTESTED: 33863086, 'a single-line cell is written at its row's height', against a document with 78 w:tr rows. Test it the only way that counts - revert that one commit on a built engine, convert, measure share5, and require the number to move before believing anything. 4. THE GATE IS NOT BLIND and does not need fixing for this: it refuses a RISE, which is what a regression is. It did its job on 27 Nov - it refused every commit for nine hours after 33863086 landed because the table was measured on d28ca751 while the tree was a05b20eb. What followed was a MEASUREMENT commit (560986db) that republished the table with the damage in it. 5. THE HOLE THAT IS REAL AND STILL OPEN: a measurement commit is checked only for engine-vs-table agreement, not for table-vs-table. 560986db moved table-with-no-header-row 0.61 -> 47.48 and landed. Whatever a run does about the engine, the measurement commit needs the same ratchet as an engine change. 6. TWO MISTAKES THAT COST TIME, SO THEY ARE NOT REPEATED: ConvertOne takes <in.pdf> <outDir>, not a file path - a file name makes every 'docx' a directory and measure_doc then retries soffice against it for nine minutes. And a mechanism whose arithmetic matches a symptom is not evidence: 160 tw = 8 pt next to a median_pt of 4.8 read like proof and was not. AFTER THAT, the order is unchanged: run corpus-changed.py --record straight after the conversion (the manifest is what lets score-slice.py score only the documents a patch moved - ~30 s instead of ~43 min), then score-slice.py, then rank.py and regress.py --check. READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 26 item(s) you can close - run pending.py and take them in its order before the class below. apply PATCHES/ANNOT-CONTENTS-PRINTING-ONLY-01DEC.patch, build, convert --force, then START score-slice.py BY MINUTE 10 - a fresh pod pays 43 min for 213 docs and the store is not in git

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| p2w Explore-01 | p2w 204 | Explore | why benchmarks/p2w.py stops at 204 of 213 and the minimal diff that re | 12:38 | 12:31 | running |  |
| 18_dA-01 | 18_displacement | A | narrow the guarded row-border patch to the failing rows only | 21:16 | Read app/src/main/java + FINDINGS/18-DISPLACEMENT-GUARDED-PATCH-PRICED-AND-REVERTED-30NOV-fixer.md section 4. Produce an exact Java patch that engages only when the source pitch is off Google's 0.75pt grid AND the row is the first after a page break. State how many of the 214 corpus docs it would touch and why. Write to FINDINGS/. | landed | FINDINGS/18-LADDER-QUANTISATION-01DEC-fixer.md |
| gateB-01 | gate | B | find or write the producer of benchmarks/RANKING.csv | 21:16 | The commit gate's third leg reads benchmarks/RANKING.csv and no script is known to write it. Find the producer in tools/ (grep for RANKING.csv), determine its exact command and inputs, and either run it or write the missing script. Report the exact command, its runtime, and whether regress.py --check then passes its third leg. | running |  |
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

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `13:30` attempt 178 on 18_displacement -> lead
- `13:32` attempt 179 on 18_displacement -> lead
- `13:40` attempt 180 on 18_displacement -> reverted
- `13:41` agent deployed: 18_displacement / A - is today's row-pitch finding a duplicate, and has the dither already been refute
- `13:44` agent deployed: 18_displacement / B - where in DocxWriter/PdfToWord is a table first row's y decided, and what carries
- `14:39` attempt 181 on 18_displacement -> lead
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

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
