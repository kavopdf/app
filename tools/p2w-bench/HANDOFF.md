# HANDOFF - read this before you pick a class

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
| started | 03:17 |
| ended | still running |
| how it ended | - |
| plan | - |

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 28 item(s) you can close - run pending.py and take them in its order before the class below. DO NOT land either cell-box patch. Both are now closed on evidence, not on a clock: the UNSCOPED one (patch 18-displacement-SINGLE-LINE-CELL-BOX-HALF-ROW-02DEC) was measured whole-corpus on engine ffff788a this slot - 213/213 scored, stamped, then regress.py --check named 2 REGRESSION(S): 71_invoice_space_aligned_no_rules 26.99->28.70 and purchase-order 14.34->14.97 share@5 (FINDINGS/18-displacement-CELLBOX-PATCH-COSTS-TWO-DOCUMENTS-MEASURED-02DEC-relay.md); the SCOPED one (patch 18-displacement-CELLBOX-SCOPED-NARROW-TABLES-02DEC-relay) was measured whole-corpus AND in four Google renders on engine e3cd1f96 by the 22:34 run - 6 regressions, +3.96 share@5, one Google document +1.00 and three at 0.00, which is under the gate's 3.96 exemption (FINDINGS/18-DISPLACEMENT-CELLBOX-SCOPED-WHOLE-CORPUS-AND-GOOGLE-02DEC.md). Narrowing the predicate did not remove the cost: the same two documents regress by the same numbers on both engines. THE NEXT MOVE IS SELECTION, NOT ANOTHER PATCH: exclude from the predicate the documents it cannot help (a 18_displacement of med_dy beyond ~10 pt is not a cell-box document - 68_journal_wide_table_spanning is med_dy -32.6, worst 35.5, against a 3.05 pt tolerance), re-derive the accept set, and measure the remainder in Google at ~4 min a document (stage, copy to /scratch/output, upload, GOOGLEDRIVE_CREATE_FILE as a Google doc, export PDF, gverify.py --collect <local path> - the export returns artifacts[0].workspace_path and --collect takes it, no s3key needed). Do NOT spend another 28-minute score pass on a predicate that has not been changed. Second lead if the selection work stalls: 60_text_column_right_edge solo five, one Google round trip on 302_radiology_report first (FINDINGS/60_tB-02-SOLO-5-FIRE-UNDER-GOOGLE-HAS-NO-DEJAVU-02DEC-agentB.md).

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| p2w general-purpose-01 | p2w 204 | general-purpose | why benchmarks/p2w.py stops at 204 of 213 and the minimal diff that re | 15:52 | 12:34 | landed | FINDINGS/INSTRUMENT-FAILURE-RETIREMENT-01DEC-fixer.md |
| 60_tA-02 | 60_text_column_right_edge | A | what DocxWriter does with a DejaVu face name and what Google substitut | 17:38 | 17:33 | running |  |
| 60_tB-01 | 60_text_column_right_edge | B | whether word/fontTable.xml can satisfy 53_embedded_faces and what the  | 17:38 | 19:02 | landed | FINDINGS/60-vs-53-DEJAVU-SERIF-IS-UNSATISFIABLE-01DEC-fixer.md |
| 18_dA-05 | 18_displacement | A | what in the header row's XML (vs a data row) could cost 75 twips - exh | 18:25 | 18:47 | running |  |
| 18_dB-04 | 18_displacement | B | public OOXML/Docs rules that could make only a table's first row lose  | 18:25 | 18:50 | running |  |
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

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `10:08` attempt 189 on 18_displacement -> lead
- `13:09` attempt 190 on 18_displacement -> lead
- `13:10` agent deployed: txt leg / A - is arm C's txt leg real or a fingerprint artefact - static call-graph proof
- `13:10` agent deployed: render budget / B - why the corpus pass cannot reach 212 - PER_DOC, rank floor, existing flags
- `13:10` agent deployed: txt leg / A - is arm C txt leg real or a fingerprint artefact
- `13:11` agent deployed: render budget / B - why the corpus pass cannot reach 212
- `13:13` attempt 191 on 18_displacement -> lead
- `13:34` attempt 33 on 60_text_column_right_edge -> lead
- `13:35` agent deployed: gate-strict-improve / A - is regress.py:372 refusing a Google tie, and what minimal change lets arm C thro
- `14:41` attempt 192 on 18_displacement -> lead (0/107 moved)
- `14:41` cell-box patch gate-verified on today's tree; blocked only by the score pass
- `14:48` attempt 34 on 60_text_column_right_edge -> lead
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

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
