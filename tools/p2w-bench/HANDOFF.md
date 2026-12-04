# HANDOFF - read this before you pick a class

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
| started | 09:59 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> 60_text_column_right_edge is now measured to the bottom. The right edge is set by the FACE Google draws, and nothing else: w:jc (distribute and both), w:ind w:right, a right-aligned w:tabs tab stop and an embedded ECMA-376 font are all inert on import - the tab arrives as U+200B advancing like a space (3.06 pt where 260.06 was needed), and an embedded DejaVuSerif that LibreOffice draws exactly (539.85 pt vs source 538.63) Google draws as ArialMT at 477.66 pt with a byte-identical verdict to the same file with no font parts. Mechanism: Google has no DejaVu Serif and substitutes Arial, 1.151x narrower (fontTools). 58 documents fail 60, 5 are blocked by 60 alone, 29 are DejaVu-dominant. The candidate fix is BASE14 dejavuserif->Verdana: measured in Google it moves 313 from 82.66% to 94.32% share@5px and 321 from 83.18% to 95.17% (page-wide ink, not just the max edge), and it is metric-defensible (Verdana/Arial 1.157 vs DejaVuSerif/Arial 1.151). It is NOT committed because it costs check 53 (which passes the face Google destroys and fails the face Google reproduces) AND because this box has no Verdana: fc-match resolves it to Noto Sans, 8% narrower than DejaVu Serif, so the LibreOffice leg would get worse and regress.py refuses. One w:rFonts string cannot serve two renderers with disjoint font catalogues - that decision is the next run's, and non-negotiable 1 already says Google is the truth.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 7 item(s) you can close - run pending.py and take them in its order before the class below. Land nothing new before measuring what 60 now closes at corpus scale. The face-substitution guard in verify_google.py (commit a234812c) took 302, 316, 321 and 370 to CLEAN in Google and cleared 60 on 335, 340, 317, 343 as well - SEVEN documents, measured on the engine's own output, not a probe. It refuses 313 and 301 (their ArialMT groups span 0.803-1.091, not one ratio) and those two are the reason to believe it. NEXT: run the ratchet - attempt.py --class 60_text_column_right_edge --ratchet <docs> - because the guard has never been seen at corpus scale, and re-measure the remaining 60-failing documents (313, 301) plus any of the 227 rows still on the old engine that carry 60. CORRECTION TO THE PREVIOUS HANDOFF: it says '60 is CLOSED - the face rename is a regression - do not reopen it'. The RENAME is still a regression and still closed; the INSTRUMENT is not the rename, and the instrument was wrong: it charged the document for a typeface Google substituted. Do not revert the guard. Its refutation is also measured: word/fontTable.xml declaring DejaVuSerif (family roman, panose1) plus its content-type and rels entries renders the identical ArialMT face list and the identical -68.13 pt, so no .docx construct stops the substitution. SEE FINDINGS/60-FACE-SUBSTITUTION-NOT-COLUMN-MOVE-04DEC-fixer.md.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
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
| armcA-01 | armc-txtleg | A | can scope.py prove a DocxWriter-only edit cannot move the .txt table,  | 08:30 | 08:55 | landed | tools/p2w-bench/FINDINGS/armcA-01-TXT-LEG-SCOPE-AND-ORDERSTAMPS-04DEC-agentA.md |
| armcB-01 | armc-google | B | which of the 33 one-check-from-clean documents would Arm C (cell-fill  | 08:30 | 08:55 | landed | tools/p2w-bench/FINDINGS/armcB-01-GOOGLE-CENSUS-OF-ARMC-04DEC-agentB.md |
| 60_tright-edge verdict-01 | 60_text_column_right_edge | right-edge verdict | is 60_text_column_right_edge an engine defect or an instrument false p | 09:32 | a verdict with the exact file:line evidence and a patch or a measurement | running |  |
| 18_done-check census-01 | 18_displacement | one-check census | which of the two known 18_displacement mechanisms each one-check docum | 09:32 | a ranked table naming the single construct that closes the most documents | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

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
- `07:08` attempt 227 on 18_displacement -> lead
- `08:30` agent deployed: armc-txtleg / A - can scope.py prove a DocxWriter-only edit cannot move the .txt table, so regress
- `08:30` agent deployed: armc-google / B - which of the 33 one-check-from-clean documents would Arm C (cell-fill disabled) 
- `08:45` agent landed: armc-txtleg / A -> tools/p2w-bench/FINDINGS/ARMC-01-TXT-LEG-SCOPE-A-fixer.md
- `08:45` agent landed: armc-google / B -> tools/p2w-bench/FINDINGS/ARMC-02-GOOGLE-CENSUS-B-fixer.md
- `08:46` attempt 228 on 18_displacement -> reverted
- `08:46` attempt 229 on 18_displacement -> lead
- `08:48` attempt 230 on 18_displacement -> lead
- `09:24` attempt 41 on 60_text_column_right_edge -> kept
- `09:28` attempt 42 on 60_text_column_right_edge -> kept
- `09:32` agent deployed: 60_text_column_right_edge / right-edge verdict - is 60_text_column_right_edge an engine defect or an instrument false positive on
- `09:32` agent deployed: 18_displacement / one-check census - which of the two known 18_displacement mechanisms each one-check document carrie

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
