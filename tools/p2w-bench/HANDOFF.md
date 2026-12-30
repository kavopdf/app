# HANDOFF - read this before you pick a class

## PARKED - what was tried, and what would re-open it

A run tried these and could not get through. That is a record of one approach, not a
verdict on the problem: the next run may take any of them again with a genuinely
different idea. What is not worth repeating is the attempt listed below.

| # | what it is | what was tried | what would re-open it | when |
|---|---|---|---|---|
| 0 | engine fingerprint moved under this run | b8447c4a (another run's TxtWriter commit) landed on main during this r | the release guard compares the run's start fingerprint to the tree, so | 23:42 |

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
| started | 10:21 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> 29 Dec fixer: landed 18_displacement attempt 60 (Arial auto-box, one-sheet scope) - Google clean 36 of 244, LO 77, refused 0/0. Engine 3fd8de454c1d069e; corpus 244/244 converted, 243/243 LO-scored, 244/244 LO verdicts re-measured, Google 3 docs measured via release p2w-arialbox-1page-29dec. Gate PASS, txt gate PASS, selfcheck --save clean. Dead gate branch (ALLOWED-when-Google-improved) documented in FINDINGS/29DEC-18_DISPLACEMENT-ATT60-ARIAL-AUTOBOX-ONE-SHEET-LANDED-29DEC-fixer.md.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 112 item(s) you can close - run pending.py and take them in its order before the class below. Stage C open: Google clean 36 of 244, LibreOffice 77, refused 0/0 both, snapshot CLEAR. 29 Dec attempt 60 LANDED the ARIAL AUTO-BOX arm scoped to a ONE-SHEET anchor-free document (docSourcePages==1 in DocxWriter.arialAutoFace): 3 of 244 word/document.xml moved (410, 413, 414), all three 42/42 CLEAN in Google, Google clean 33 -> 36. LO share@5 rose on 413 0.38->0.78 and 414 0.00->0.06, justified in DEBT-JUSTIFIED.json and frozen; LO clean 77 unchanged. Engine 3fd8de454c1d069e. DO NOT re-run the Arial auto-box family unscoped: the multi-page anchor-free docs 412/416/417/602 pay LO pixels for no Google gain (417 and 602 gain no check at all). NEXT STAGE D DEFECT, proven by two sub-agents: regress.py's 'a LibreOffice regression is ALLOWED when Google improved on the same document' branch is DEAD for any document whose word/document.xml moved - HEAD_STALE (regress.py:1018) pops the row out of g_before at :1618 so the allowance test at :1758 never reaches the comparison at :1760; it has never fired since 20 Dec, and OWNERSHIP 4t cites the wrong line numbers. Fixing that is the highest-value pipeline work in this slot. The .txt half is 242 of 244 (2 t01_word_accuracy).

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| pendratchet-currency-audit-01 | pending | ratchet-currency-audit | does the ratchet _verdict_current fix clear a row that is real work? | 09:52 | SAFE: 61/61, 40/40, 1/1 failing docs carry a current verdict; no kept class left without coverage | landed | FINDINGS/29DEC-THE-RATCHET-CURRENCY-FIX-CLEARS-NOTHING-REAL-29DEC-agent.md |
| gatecold-pod-manifest-check-01 | gate | cold-pod-manifest-check | is the gate pod-independent after the manifest re-record? | 09:52 | POD-INDEPENDENT: fresh clone reads 0 open 0 undecided; counterfactual reproduces 4 open 3 undecided | landed | FINDINGS/29DEC-THE-GATE-IS-POD-INDEPENDENT-AGAIN-29DEC-agent.md |
| 18_dA-12 | 18_displacement | A | what in 410 vs 412 decides the sign of the baseline term under the Ari | 14:33 | 14:02 | landed | FINDINGS/30DEC-47_MARGINS-ATT3-THE-LEAD-TAB-EXCLUDED-THE-PARAGRAPHS-FIRST-RUN-30DEC-fixer.md |
| 18_dB-08 | 18_displacement | B | what LibreOffice's auto line height is for the substituted Arial face  | 14:33 | 14:10 | running |  |
| 18_dA-01 | 18_displacement | A | does regress.py ALLOW a LibreOffice share@5 rise when Google improved  | 16:20 | 17:20 | running |  |
| 18_dB-01 | 18_displacement | B | is the gate's LO-regression-allowed-when-Google-improved branch reacha | 16:20 | 17:20 | running |  |
| 18_dA-13 | 18_displacement | A | has a trHeight-lowering arm (0.75 pt per ruled row) ever been built an | 17:27 | 17:20 | landed | ATTEMPTS.json 18_displacement - trHeight arm record: 18 Dec arm B, 19 Dec row-lattice |
| txtB-01 | txt | B | where does Prakashan_Print_Fidelity_Handbook lose its t01 words - mode | 17:27 | 17:20 | landed | FINDINGS/29DEC-THE-GUTTER-IS-THE-MECHANISM-THAT-LOSES-THE-19-WORDS-AND-THE-CROSSING-THRESHOLD-DOES-NOT-ISOLATE-IT-29DEC-fixer.md |
| 18_dA-02 | 18_displacement | A | census of the 48 solo-18 docs: is the cell line box the mechanism | 18:39 | 18:20 | running |  |
| 18_dB-02 | 18_displacement | B | what has been tried on the ruled-row sub-class and what is untried | 18:39 | 18:25 | running |  |
| 18_dA-03 | 18_displacement | A | where does PdfToWord drop the tail of the eq-inline-01 line: find the  | 19:31 | 20:00 | running |  |
| 18_dB-03 | 18_displacement | B | is the residual on the 48 solo-18 documents a table-top offset, and wh | 19:32 | 20:05 | running |  |
| 18_dA-04 | 18_displacement | A | constant-vs-ramp census of the 49 solo-18 documents | 23:37 | 23:20 | running |  |
| 18_dB-04 | 18_displacement | B | shape census of the 49 solo-18 displacement records (constant vs ramp, | 23:42 | 23:55 | running |  |
| 364A-01 | 364 | A | is any w:spacing form LO-neutral for a table-cell paragraph | 01:21 | construct proof | running |  |
| 364B-01 | 364 | B | does a docx-level feature separate the LO-better from LO-worse moved d | 01:21 | scope predicate | running |  |
| 59_sA-01 | 59_shape_anchor | A | is there a computable structural predicate separating the 59 losers (4 | 03:05 | 03:20 | running |  |
| 364_B-01 | 364_event_ticket | B | what would bring 364's LO share@5 back to the 0.25 baseline | 03:06 | 03:25 | running |  |
| 18_dA-05 | 18_displacement | A | what is the still-untested mechanism behind the residual displacement  | 04:31 | A: box-exact arm fires only on 3 DejaVu faces; 28 solo docs carry no DejaVu run (21 Arial/TNR cell paragraphs 6.5-9.0 pt) -> became attempt 67 | running |  |
| txtA-01 | txt | A | why do Prakashan_Print_Fidelity_Handbook and eq-inline-01 fail t01_wor | 04:31 | B: eq-inline-01 loses 19 tokens incl 3 drawn lines also missing from the docx; Prakashan 57 boundary disagreements; dropping '.' from BARE_DELIMS takes 57->50 lost, still FAIL - no TxtWriter-only change clears either | running |  |
| 18_dA-06 | 18_displacement | A | what mechanism or construct has not yet been tried on 18_displacement  | 05:58 | 05:44 | running |  |
| txtB-02 | txt | B | is there a route to clearing t01_word_accuracy on the two remaining .t | 05:59 | 05:44 | landed | FINDINGS/30DEC-47_MARGINS-ATT3-THE-LEAD-TAB-EXCLUDED-THE-PARAGRAPHS-FIRST-RUN-30DEC-fixer.md |
| t01_B-01 | t01_word_accuracy | B | is the narrow empty-ToUnicode fallback a route to Prakashan t01_word_a | 10:29 | landed: at most +1 clean, screen first - 43 empty-dest bfchar entries on Prakashan, but the arm is new code (no bfchar parsing exists) and the instrument hard-fails when declared==drawn; corpus PDFs not in the clone so the firing count is UNMEASURED - FINDINGS/30DEC-TXT-PRAKASHAN-EMPTY-TOUNICODE-BLAST-RADIUS-30DEC-agent.md | running |  |
| 18_dA-07 | 18_displacement | A | census of the 51 one-check-away 18_displacement documents - shared sig | 10:30 | landed: 51 (not 50/52); 47 of 51 carry a w:tbl, median 0.83 pt per table row; 21 families refuted; one untried (between-rows rule carrier, expected still failing); the linebox arm clears a solo-18 doc but costs 29 LO docs - a wall at HEAD - FINDINGS/30DEC-18_DISPLACEMENT-ONE-CHECK-AWAY-CENSUS-51-DOCS-30DEC-agent.md | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `18:38` attempt 61 on 18_displacement -> reverted (0/48 moved)
- `18:39` agent deployed: 18_displacement / A - census of the 48 solo-18 docs: is the cell line box the mechanism
- `18:39` agent deployed: 18_displacement / B - what has been tried on the ruled-row sub-class and what is untried
- `18:39` agent landed: 18_displacement / A -> FINDINGS/29DEC-CELL-AUTO-BOX-MOVES-DISPLACEMENT-BUT-CLEARS-NOTHING-AND-THE-SZ-PROBE-REFUTES-RULE-WIDTH-29DEC-fixer.md
- `18:40` agent landed: 18_displacement / B -> FINDINGS/29DEC-CELL-AUTO-BOX-MOVES-DISPLACEMENT-BUT-CLEARS-NOTHING-AND-THE-SZ-PROBE-REFUTES-RULE-WIDTH-29DEC-fixer.md
- `19:31` agent deployed: 18_displacement / A - where does PdfToWord drop the tail of the eq-inline-01 line: find the exact run-
- `19:32` agent deployed: 18_displacement / B - is the residual on the 48 solo-18 documents a table-top offset, and what engine-
- `23:34` attempt 64 on 18_displacement -> kept (18/244 moved)
- `23:37` agent deployed: 18_displacement / A - constant-vs-ramp census of the 49 solo-18 documents
- `23:42` agent deployed: 18_displacement / B - shape census of the 49 solo-18 displacement records (constant vs ramp, step in p
- `01:21` agent deployed: 364 / A - is any w:spacing form LO-neutral for a table-cell paragraph
- `01:21` agent deployed: 364 / B - does a docx-level feature separate the LO-better from LO-worse moved docs
- `03:05` agent deployed: 59_shape_anchor / A - is there a computable structural predicate separating the 59 losers (402, 404) f
- `03:06` agent deployed: 364_event_ticket / B - what would bring 364's LO share@5 back to the 0.25 baseline
- `04:12` attempt 66 on 18_displacement -> reverted (0/244 moved)
- `04:28` attempt 67 on 18_displacement -> reverted (0/244 moved)
- `04:31` agent deployed: 18_displacement / A - what is the still-untested mechanism behind the residual displacement and does a
- `04:31` agent deployed: txt / A - why do Prakashan_Print_Fidelity_Handbook and eq-inline-01 fail t01_word_accuracy
- `05:58` agent deployed: 18_displacement / A - what mechanism or construct has not yet been tried on 18_displacement after 68 a
- `05:59` agent deployed: txt / B - is there a route to clearing t01_word_accuracy on the two remaining .txt failure
- `05:59` agent landed: 18_displacement / A -> FINDINGS/30DEC-47_MARGINS-ATT3-THE-LEAD-TAB-EXCLUDED-THE-PARAGRAPHS-FIRST-RUN-30DEC-fixer.md
- `05:59` agent landed: txt / B -> FINDINGS/30DEC-47_MARGINS-ATT3-THE-LEAD-TAB-EXCLUDED-THE-PARAGRAPHS-FIRST-RUN-30DEC-fixer.md
- `10:19` attempt 5 on t01_word_accuracy -> kept (1/244 moved)
- `10:29` agent deployed: t01_word_accuracy / B - is the narrow empty-ToUnicode fallback a route to Prakashan t01_word_accuracy - 
- `10:30` agent deployed: 18_displacement / A - census of the 51 one-check-away 18_displacement documents - shared signature, re

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
