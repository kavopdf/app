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
| started | 12:42 |
| ended | still running |
| how it ended | - |
| plan | Stage C is open (refusals 0/0, snapshot CLEAR); take a Stage C class - the 47_margins lead-tab guards or the 18_displacement insideH three-term arm are the two evidence-backed candidates (see FINDINGS/30DEC-47_MARGINS-ATT3..., FINDINGS/30DEC-18_DISPLACEMENT-ONE-CHECK-AWAY-CENSUS...) |

## The picture, in the words of the run that left it

> 30 Dec 12:xx fixer: the pipeline was UNCLAIMABLE at the start of this slot - regress.py --check refused every commit on main because ENGINE-STAMP.json said docx 6766bc0114fdab3b (a08bc71f1's build) while the tree hashes 5ff76e96bfc1f1db (d23f6d70a). Cause: a08bc71f1 edited PdfToWord.java and stamped docx WITHOUT re-measuring RANKING.csv; regress.py:_newer_than_engine compared commit times, and an uncommitted engine edit does not move that time. Fixed both: (1) re-measured the whole corpus on the tree engine (corpus-convert warm, measure-parallel -j3 x3 = 243/243, benchmarks/gate.py published RANKING.csv + STATE.json, regress.py --stamp --only docx) - 1 of 244 share5 moved, 392_statistical_console_output 1.68 -> 1.57 (better), no regressions; (2) regress.py:_newer_than_engine now returns False when any of the format's engine sources is modified/staged/untracked (STATE.json is the only evidence for a dirty engine). Commits 3467606a8 and ad4d59fad. Numbers after: Google clean 39 of 244, LibreOffice 76, refused 0/0 both, .txt 243 of 244 clean, snapshot CLEAR, gate PASS, measure_gate READY. No document became clean this run - the work was unblocking the gate.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 113 item(s) you can close - run pending.py and take them in its order before the class below. Stage C. 47_margins: three of the four lead-tab guards (!ctx.inColumn, p.align==0, i==0 floor) are now MEASURED to exclude 0 of 244 docxml (FINDINGS/30DEC-47_MARGINS-THREE-OF-THE-FOUR-GUARDS-EXCLUDE-NOTHING-MEASURED-30DEC-fixer.md) - do not re-run them; the only unprobed guard is tickStopTw<0 (needs the tick stop and the lead tab merged into one w:tabs). 18_displacement: the insideH three-term arm (26 solo documents, FINDINGS/30DEC-18_DISPLACEMENT-ONE-CHECK-AWAY-CENSUS-51-DOCS-30DEC-agent.md). Do not retry trHeight tuning, footer parts, or the wrap-charge family.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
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
| 13_tA-01 | 13_text_colours | A | what is the measured cause of 13_text_colours failing 32/244 in Google | 11:30 | 11:25 | landed | FINDINGS/13_tA-01-30DEC-13-TEXT-COLOURS-CAUSE-CENSUS-agent.md |
| 45_cB-01 | 45_char_accuracy | B | what is the measured cause of 45_char_accuracy failing 45/244 in Googl | 11:30 | 11:25 | landed | FINDINGS/45_cB-01-30DEC-45-CHAR-ACCURACY-CAUSE-CENSUS-agent.md |
| StagA-01 | Stage D | A | audit of stale docx-stamp claims after the catch-up: measure_gate READ | 12:56 | 12:44 | running |  |
| 18_dB-05 | 18_displacement | B | read HYPOTHESES.md + recent FINDINGS for Stage C candidates: 18_displa | 12:56 | 12:47 | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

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
- `11:30` agent deployed: 13_text_colours / A - what is the measured cause of 13_text_colours failing 32/244 in Google and 0 in 
- `11:30` agent deployed: 45_char_accuracy / B - what is the measured cause of 45_char_accuracy failing 45/244 in Google and 2 in
- `11:30` agent landed: 13_text_colours / A -> FINDINGS/30DEC-13-TEXT-COLOURS-CAUSE-CENSUS-30DEC-agent.md
- `11:30` agent landed: 45_char_accuracy / B -> FINDINGS/30DEC-45-CHAR-ACCURACY-CAUSE-CENSUS-30DEC-agent.md
- `12:56` agent deployed: Stage D / A - audit of stale docx-stamp claims after the catch-up: measure_gate READY, regress
- `12:56` agent deployed: 18_displacement / B - read HYPOTHESES.md + recent FINDINGS for Stage C candidates: 18_displacement ins

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
