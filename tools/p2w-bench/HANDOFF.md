# HANDOFF - read this before you pick a class

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
| started | 05:36 |
| ended | 05:45 |
| how it ended | released |
| plan | 18_displacement is now a MEASURED construct, not a mystery: on table-with-no-header-row the failing runs are the running footer (3.99 pt, tolerance 2.24) and the four lowest table rows (2.68-3.18, tolerance 2.59), because ten rows declared at 370 tw lay 18.98 against a page that draws 18.40 and the excess ACCUMULATES. Charging the lower 365-tw rung to four of the ten tall rows takes the document 46/47 -> 47/47 in Google with n_out 28 -> 0 and share@5px 94.31 -> 98.03 (independent metric). Implement that as an engine rule - bound the cumulative excess, do not shift it: when a table's declared heights alternate across >=8 rows and the accumulated excess over the page's own row edges passes ~1.5 pt, charge the lower rung to the next tall row. 320_balance_sheet_statutory is the same shape on two tables: 280 -> 270 tw takes n_out 54 -> 11 against a budget of 4, and the eleven survivors are the SECOND table (rows 16-20, which carry no w:trHeight at all) plus the signature block under it. 60 is CLOSED: the face rename is a regression (0 gain, 7 lose, check 53 reads the declared name), do not reopen it. Arms, numbers and repro: FINDINGS/18-PITCH-DRIFT-BOUNDED-AND-ONE-DOCUMENT-MEASURED-CLEAN-04DEC-fixer.md |

## The picture, in the words of the run that left it

> 60_text_column_right_edge is now measured to the bottom. The right edge is set by the FACE Google draws, and nothing else: w:jc (distribute and both), w:ind w:right, a right-aligned w:tabs tab stop and an embedded ECMA-376 font are all inert on import - the tab arrives as U+200B advancing like a space (3.06 pt where 260.06 was needed), and an embedded DejaVuSerif that LibreOffice draws exactly (539.85 pt vs source 538.63) Google draws as ArialMT at 477.66 pt with a byte-identical verdict to the same file with no font parts. Mechanism: Google has no DejaVu Serif and substitutes Arial, 1.151x narrower (fontTools). 58 documents fail 60, 5 are blocked by 60 alone, 29 are DejaVu-dominant. The candidate fix is BASE14 dejavuserif->Verdana: measured in Google it moves 313 from 82.66% to 94.32% share@5px and 321 from 83.18% to 95.17% (page-wide ink, not just the max edge), and it is metric-defensible (Verdana/Arial 1.157 vs DejaVuSerif/Arial 1.151). It is NOT committed because it costs check 53 (which passes the face Google destroys and fails the face Google reproduces) AND because this box has no Verdana: fc-match resolves it to Noto Sans, 8% narrower than DejaVu Serif, so the LibreOffice leg would get worse and regress.py refuses. One w:rFonts string cannot serve two renderers with disjoint font catalogues - that decision is the next run's, and non-negotiable 1 already says Google is the truth.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 1 item(s) you can close - run pending.py and take them in its order before the class below. 18_displacement is a MEASURED construct now, not a mystery. On table-with-no-header-row the failing runs are the running footer (3.99 pt against a 2.24 tolerance) and the four lowest table rows (2.68-3.18 against 2.59), because ten rows declared at 370 tw lay 18.98 pt against a page that draws 18.40 and the excess ACCUMULATES down the table. Charging the lower 365-tw rung to four of the ten tall rows takes it 46/47 -> 47/47 in Google: n_out 28 -> 0, share@5px 94.31 -> 98.03 on the independent ink metric. Implement that as an engine rule - BOUND the cumulative excess, do not shift it: when a table's declared heights alternate across 8 or more rows and the accumulated excess over the page's own row edges passes about 1.5 pt, charge the lower rung to the next tall row. 320_balance_sheet_statutory went clean too, on the same construct: first table 280 -> 270 tw, its second table's five atLeast rows at exact 250 and then exact 240 - n_out 54 -> 11 -> 7 -> 0, 47/47, share@5px 91.08 -> 99.58. NOTE: w:hRule decides whether a row moves at all - atLeast makes the declared value a floor, so the rule must only touch rows the engine emits exact (FINDINGS/18rule-01-SUBAGENT-HAS-NO-CORPUS-AND-THE-HRULE-CAVEAT-04DEC-agent.md). 60 is CLOSED - the face rename is a regression (0 documents gain, 7 lose; check 53 reads the declared name, not the render) - do not reopen it. Arms, numbers and the exact repro: FINDINGS/18-PITCH-DRIFT-BOUNDED-AND-ONE-DOCUMENT-MEASURED-CLEAN-04DEC-fixer.md

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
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
| 18ra-01 | 18ramp / A / 2S96KFRGWH88XAQWHY286CYMZJ - per-row ramp refuted 3 ways |  |  | 03:53 |  | landed | FINDINGS/18ra-01-18-ROW-RAMP-REFUTED-THREE-WAYS-AND-THE-RESIDUAL-IS-ABOVE-THE-TABLE-04DEC-fixer.md |
| 60ed-01 | 60edge / B / 2NH5PQR5PR8FVA9R3SBM5WEYT3 - 60 right edge root cause |  |  | 03:53 |  | landed | FINDINGS/60ed-01-60-DISTRIBUTE-IS-IGNORED-BY-GOOGLE-04DEC-fixer.md |
| 60_tA-01 | 60_text_column_right_edge | A | does a right-aligned w:tabs tab stop move the drawn right edge in Goog | 04:35 | 04:20 | landed | FINDINGS/RIGHT-TAB-STOP-INERT-04DEC-agentA.md |
| 60_tB-02 | 60_text_column_right_edge | B | which declared family makes a line end at the source's x, and what doe | 04:35 | 04:20 | landed | FINDINGS/GOOGLE-FACE-SUBSTITUTION-MAP-04DEC-agentB.md |
| face-01 | 60_text_column_right_edge | risk test | does declaring Verdana where the engine declares DejaVu Serif/Sans mak | 05:00 | a per-document table and a verdict | landed | FINDINGS/face-01-FACE-RENAME-TWELVE-DOCUMENTS-MEASURED-04DEC-agent.md |
| 18rule-01 | 18_displacement | target census | which of the 21 solo-18 documents have alternating declared row height | 05:52 | a 21-row table | dead | FINDINGS/18rule-01-SUBAGENT-HAS-NO-CORPUS-AND-THE-HRULE-CAVEAT-04DEC-agent.md |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `02:32` agent deployed: 18_displacement / eng - the exact engine site that emits a text box as an anchor, and the smallest patch
- `02:32` agent deployed: 18_displacement / census - how many documents become CLEAN if the text-box construct is fixed, and what it 
- `02:32` agent landed: 18_displacement / eng -> FINDINGS/18-ROW-RUNG-RUNGS-ARE-COARSE-AND-THE-BOX-IS-LIVE-BUT-NOT-LINEAR-04DEC-fixer.md
- `02:32` agent landed: 18_displacement / census -> FINDINGS/18-ROW-RUNG-RUNGS-ARE-COARSE-AND-THE-BOX-IS-LIVE-BUT-NOT-LINEAR-04DEC-fixer.md
- `03:40` attempt 222 on 18_displacement -> lead
- `03:40` agent deployed: 18_displacement / A - does the deficit raise fire on cells that are already placed, and is the !cellPl
- `03:40` agent deployed: 18_displacement / B - is 18_displacement a faithful predictor of Google on the 21 documents that fail 
- `03:40` agent landed: 18_displacement / A -> FINDINGS/18_displacement-ROW-FILL-SPENT-BELOW-THE-TEXT-04DEC-fixer.md
- `03:40` agent landed: 18_displacement / B -> FINDINGS/18_displacement-THE-21-SOLO-DOCUMENTS-MEASURED-IN-GOOGLE-04DEC-fixer.md
- `03:41` attempt 223 on 18_displacement -> error
- `03:42` attempt 224 on 18_displacement -> lead
- `03:51` attempt 37 on 60_text_column_right_edge -> lead
- `03:52` attempt 38 on 60_text_column_right_edge -> lead
- `03:53` agent deployed: 18ramp / A / 2S96KFRGWH88XAQWHY286CYMZJ - per-row ramp refuted 3 ways /  - 
- `03:53` agent deployed: 60edge / B / 2NH5PQR5PR8FVA9R3SBM5WEYT3 - 60 right edge root cause /  - 
- `03:53` agent landed: 18ra-01 /  -> FINDINGS/18ra-01-18-ROW-RAMP-REFUTED-THREE-WAYS-AND-THE-RESIDUAL-IS-ABOVE-THE-TABLE-04DEC-fixer.md
- `03:53` agent landed: 60ed-01 /  -> FINDINGS/60ed-01-60-DISTRIBUTE-IS-IGNORED-BY-GOOGLE-04DEC-fixer.md
- `04:35` agent deployed: 60_text_column_right_edge / A - does a right-aligned w:tabs tab stop move the drawn right edge in Google on impo
- `04:35` agent deployed: 60_text_column_right_edge / B - which declared family makes a line end at the source's x, and what does Google s
- `04:35` agent landed: 60_tA-01 /  -> FINDINGS/RIGHT-TAB-STOP-INERT-04DEC-agentA.md
- `04:35` agent landed: 60_tB-02 /  -> FINDINGS/GOOGLE-FACE-SUBSTITUTION-MAP-04DEC-agentB.md
- `04:36` attempt 39 on 60_text_column_right_edge -> lead (0/5 moved)
- `05:32` attempt 40 on 60_text_column_right_edge -> lead
- `05:36` attempt 225 on 18_displacement -> lead
- `05:43` attempt 226 on 18_displacement -> lead

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
