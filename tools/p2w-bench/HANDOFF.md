# HANDOFF - read this before you pick a class

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
| started | 03:23 |
| ended | still running |
| how it ended | - |
| plan | 18_displacement: build the w:after arm, score it in Google, refuse it on 362, revert, close the !cellPlaced carry-over |

## The picture, in the words of the run that left it

> Google loop WORKS from a fixer pod this run (upload->copy to gdoc->export pdf->verify_google.py). Measured law: Google charges 23/24 of a declared exact line box (14.4/72/144pt all 0.9583); w:before is 1:1; a sub-floor box is charged a 0.069 em floor (0.6pt box at 10pt -> 0.69pt). The pitch-in-box patch, corrected x24/23, is REFUTED on bus-timetable in Google: 41/42 both ways, med_dy 4.2->6.2, worst 5.9->120.1, n_out 155->174. Carrier-merge mechanism found: the cache key cannot see merge-anchor-carriers.py; patch in FINDINGS/carrier-merge-key.patch, verified on a 244-doc rebuild, NOT landed.

## What the next run should do first

> THE CARRIED-OVER ITEM IS CLOSED, WITH A MEASUREMENT. The pending list asked for the !cellPlaced guard on the table-cell deficit raise. It is refuted by building it: !cellPlaced produces BYTE-IDENTICAL document.xml on all four probe documents, because the cells it was meant to exclude are cellPlaced already. A corpus census puts the branch at 75 documents / 3437 cells, 3312 (96.4%) already placed from a real page baseline - the predicate does not refine the guard, it switches it off on 72 documents and forfeits the Google row fill they need. See FINDINGS/18_displacement-ROW-FILL-SPENT-BELOW-THE-TEXT-04DEC-fixer.md, which also records the arm that DOES work (the shortfall spent in w:after instead of w:before) and why it is still refused (362_price_list_dense 42/42 -> 41/42). NEXT, IN ORDER. 1. 46_text_crossing_rule on bus-timetable: 13 runs cross a rule the source does not cross, once the text is put back on the page's own baseline; the Google export that shows it is /scratch/work/p2w/probe-docx/bus-timetable-*.google.pdf - that is a rule-position defect the old foot placement was hiding and it is now the only thing between that document and 42/42. 2. Rank check 18 by the GOOGLE med_dy the store already holds, not by the LibreOffice leg: of the 21 documents that fail only 18, 11 are genuinely displaced in Google, 5 are under 1 pt, and on 5 more LibreOffice passes 18 while Google shows 2.0-7.2 pt. Table in FINDINGS/18_displacement-THE-21-SOLO-DOCUMENTS-MEASURED-IN-GOOGLE-04DEC-fixer.md. 3. Corpus: regress.py --check builds the converted corpus itself (corpus-slice.py, 240 s a slice; a cold pod needs two calls). Do not convert by hand.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 18-AG-01 | 18_displacement | audit | independently verify that exactly 20 documents fail only 18_displaceme | 09:03 | 09:15 | landed | VERIFY-18-DISPLACEMENT-POPULATION-03DEC-agent.md |
| 18-AG-02 | 18_displacement | root-cause | does the whole-point quantisation of page geometry reach colX as well  | 09:03 | 09:15 | landed | PAGE-GEOMETRY-IS-QUANTISED-TO-WHOLE-POINTS-03DEC-agent.md |
| 18_dA-01 | 18_displacement | A | which of the 122 documents can an engine change actually reach | 15:38 | 15:30 | landed | FINDINGS/SLOT-MEAN-CELL-GEOMETRY-REFUTED-IN-GOOGLE-03DEC-fixer.md |
| 60_tB-01 | 60_text_column_right_edge | B | root cause of 60 and 59 and the smallest engine change that tests it | 15:38 | 15:30 | running |  |
| corp-01 | corpus stamp / _docx_ok |  |  | 16:45 |  | running |  |
| one--01 | one-check-away census |  |  | 16:45 |  | running |  |
| 00_pstamp-01 | 00_page_count | stamp | is the 08:49 corpus-stamp blocker real, and what does _docx_ok actuall | 16:45 | a stamp written on a cold pod, or a proven cause | landed | FINDINGS/00_pstamp-01-STAMP-BLOCKER-DOES-NOT-REPRODUCE-03DEC-fixer.md |
| 18_dcensus-01 | 18_displacement | census | which open documents are one check from clean, and what does that chec | 16:45 | a signature table with counts and code line references | landed | FINDINGS/18_dcensus-01-ONE-CHECK-AWAY-CENSUS-03DEC-fixer.md |
| 18_dA-02 | 18_displacement | A | root-cause the table-cell row-fill raise; Google-measure the patch on  | 18:07 | 11:31 | landed | FINDINGS/SLOT-MEAN-CELL-GEOMETRY-REFUTED-IN-GOOGLE-03DEC-fixer.md |
| 18_dB-01 | 18_displacement | B | prove or refute the Google upload loop; deliver a reusable Drive verif | 18:07 | 11:31 | landed | FINDINGS/18-DISPLACEMENT-MECHANISM.md |
| carrA-01 | carrier-merge | A | why the corpus run loses the merge write on 65 and 69 | 20:37 | 20:29 | landed | FINDINGS/CARRIER-MERGE-KEY-CANNOT-SEE-THE-POST-PROCESSOR-03DEC-agent.md |
| 18_dB-02 | 18_displacement | B | what structural mechanism causes med_dy across 122 documents | 20:37 | 20:41 | landed | FINDINGS/SLOT-MEAN-CELL-GEOMETRY-REFUTED-IN-GOOGLE-03DEC-fixer.md |
| 18_dA-03 | 18_displacement | A | is r<keepRows the bug in the row-pitch guard, and what does rowTw cove | 23:30 | 23:20 | landed | FINDINGS/18_displacement-ROW-FILL-SPENT-BELOW-THE-TEXT-04DEC-fixer.md |
| 18_dB-03 | 18_displacement | B | what the Google store holds for the 14 docs failing only 18_displaceme | 23:30 | 23:20 | landed | FINDINGS/SLOT-MEAN-CELL-GEOMETRY-REFUTED-IN-GOOGLE-03DEC-fixer.md |
| 18_dA-04 | 18_displacement | A | is r<keepRows the bug in the row-pitch guard and what does rowTw cover | 23:36 | 23:20 | running |  |
| 18_dB-04 | 18_displacement | B | what the Google store holds for the 14 docs failing only 18_displaceme | 23:36 | 23:20 | landed | FINDINGS/18_displacement-THE-21-SOLO-DOCUMENTS-MEASURED-IN-GOOGLE-04DEC-fixer.md |
| 18_dA-05 | 18_displacement | A | does ROW_RUNG_UNDER_TW 10->0 move the 21 solo-18 documents, and does i | 00:29 | 23:30 | running |  |
| 18_dB-05 | 18_displacement | B | find the within-row baseline offset cause on bus-timetable and price-l | 00:29 | 00:40 | running |  |
| carrA-02 | carrier-merge | A | where is the corpus cache key and does the 03 Dec patch still apply | 01:30 | 00:44 | landed | FINDINGS/patches/carrier-merge-key-v2-04DEC.patch |
| 04_cB-01 | 04_chars_missing | B | what does Google charge for a sub-floor exact line box on a body parag | 01:30 | 00:44 | landed | FINDINGS/04_cB-01-BODY-PARAGRAPH-SUBFLOOR-CHARGE-04DEC.md |
| 18_deng-01 | 18_displacement | eng | the exact engine site that emits a text box as an anchor, and the smal | 02:32 | 02:22 | landed | FINDINGS/18-ROW-RUNG-RUNGS-ARE-COARSE-AND-THE-BOX-IS-LIVE-BUT-NOT-LINEAR-04DEC-fixer.md |
| 18_dcensus-02 | 18_displacement | census | how many documents become CLEAN if the text-box construct is fixed, an | 02:32 | 02:22 | landed | FINDINGS/18-ROW-RUNG-RUNGS-ARE-COARSE-AND-THE-BOX-IS-LIVE-BUT-NOT-LINEAR-04DEC-fixer.md |
| 18_dA-06 | 18_displacement | A | does the deficit raise fire on cells that are already placed, and is t | 03:40 | 03:37 | running |  |
| 18_dB-06 | 18_displacement | B | is 18_displacement a faithful predictor of Google on the 21 documents  | 03:40 | 03:52 | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `23:35` attempt 217 on 18_displacement -> error
- `23:36` agent deployed: 18_displacement / A - is r<keepRows the bug in the row-pitch guard and what does rowTw cover
- `23:36` agent landed: 18_displacement / A -> FINDINGS/SLOT-MEAN-CELL-GEOMETRY-REFUTED-IN-GOOGLE-03DEC-fixer.md
- `23:36` agent deployed: 18_displacement / B - what the Google store holds for the 14 docs failing only 18_displacement
- `23:36` agent landed: 18_displacement / B -> FINDINGS/SLOT-MEAN-CELL-GEOMETRY-REFUTED-IN-GOOGLE-03DEC-fixer.md
- `23:38` attempt 218 on 18_displacement -> lead
- `00:21` attempt 219 on 18_displacement -> lead
- `00:28` attempt 220 on 18_displacement -> lead
- `00:29` agent deployed: 18_displacement / A - does ROW_RUNG_UNDER_TW 10->0 move the 21 solo-18 documents, and does it survive 
- `00:29` agent deployed: 18_displacement / B - find the within-row baseline offset cause on bus-timetable and price-list
- `01:30` attempt 16 on 04_chars_missing -> lead
- `01:30` agent deployed: carrier-merge / A - where is the corpus cache key and does the 03 Dec patch still apply
- `01:30` agent deployed: 04_chars_missing / B - what does Google charge for a sub-floor exact line box on a body paragraph
- `01:30` agent landed: carrier-merge / A -> FINDINGS/patches/carrier-merge-key-v2-04DEC.patch
- `01:30` agent landed: 04_chars_missing / B -> FINDINGS/ANCHORED-TEXT-BOX-TEXT-IS-INVISIBLE-TO-GOOGLE-04DEC-fixer.md
- `02:32` attempt 221 on 18_displacement -> lead
- `02:32` agent deployed: 18_displacement / eng - the exact engine site that emits a text box as an anchor, and the smallest patch
- `02:32` agent deployed: 18_displacement / census - how many documents become CLEAN if the text-box construct is fixed, and what it 
- `02:32` agent landed: 18_displacement / eng -> FINDINGS/18-ROW-RUNG-RUNGS-ARE-COARSE-AND-THE-BOX-IS-LIVE-BUT-NOT-LINEAR-04DEC-fixer.md
- `02:32` agent landed: 18_displacement / census -> FINDINGS/18-ROW-RUNG-RUNGS-ARE-COARSE-AND-THE-BOX-IS-LIVE-BUT-NOT-LINEAR-04DEC-fixer.md
- `03:40` attempt 222 on 18_displacement -> lead
- `03:40` agent deployed: 18_displacement / A - does the deficit raise fire on cells that are already placed, and is the !cellPl
- `03:40` agent deployed: 18_displacement / B - is 18_displacement a faithful predictor of Google on the 21 documents that fail 
- `03:40` agent landed: 18_displacement / A -> FINDINGS/18_displacement-ROW-FILL-SPENT-BELOW-THE-TEXT-04DEC-fixer.md
- `03:40` agent landed: 18_displacement / B -> FINDINGS/18_displacement-THE-21-SOLO-DOCUMENTS-MEASURED-IN-GOOGLE-04DEC-fixer.md

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
