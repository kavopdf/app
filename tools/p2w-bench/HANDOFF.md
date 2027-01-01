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
| started | 19:56 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> Stage C, 18_displacement, 0 attempts this run. Two sub-agent readings closed two leads with numbers. (A) TOP-GAP IS DEAD for the 45 solo-18 documents: the page's first paragraph carries w:before=0 in 42 of 45 (only 417 61.35 pt, balance-sheet-and-profit-loss 38.85 pt, landscape p2 44.0 pt), the first block is always a w:p direct child of w:body, and no document's med_dy is within 2 pt of its top gap - so the handoff's 'make Google honour the top-of-page offset' lead cannot clear any of the 45. (B) The 11 block-shifted solo-18 docs are NOT a page-top effect: the shift starts at the first table, and on balance-sheet-two-columns-of-figures (+13.0) and 342_packing_list (+17.4) the construct is the engine's pre-table spacer paragraph written w:lineRule=exact, which Google lays at max(2.65 pt, 2.29 x declared) - predicted +11.1 vs measured +13.0 (342 first row +11.28); on annual-review-2col-uneven-columns (no spacer above the table, -4.2) the term is the baseline-in-line-box assumption (1.138 em vs Google's box_bottom - descent), predicted -4.16 vs -4.2 measured. Attempt 112 already built the spacer construct and it loses 59_shape_anchor on 21 documents; the drawing-count predicate (ATT112) admits 6 losers for every N>0 and the 'no drawing rect encloses a text line' predicate (ATT112) also fails, so no docx-visible scope widens it. Next: the 45 solo docs use only Arial/DejaVuSans/TNR/DejaVuSerif/CourierNew/DejaVuSansMono, all already in autoBoxFaceEm except DejaVuSerif (refused for LO debt) - no face-table gain. Open: the 15 drift docs (w:line=240 auto body pitch) and the 19 other docs.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. Stage C, 18_displacement (115 attempts, dead). This run closed the last two open leads with numbers: 417_rotate180_and_mirrored is NOT a reading-frame defect (lines are in source reading order at source pitch, +0.11 pt; the 12.00 pt/line step is Google laying its own 1.1499 em Arial box over w:line=13 exact, and the sign flip is Google dropping page 2's page-top w:before=1227 = 61.35 pt) and 334's residue after attempt 111 is the SQUEEZE (5644 -> 5483 tw, 161 tw = 8.05 pt, minus 0.455 pt box gain and 1.38 pt drift = -6.23 pt) with no construct in the tree that reaches it. Both are in FINDINGS/18_d417-frame-01-*.md and FINDINGS/18_d334-residual-01-*.md. What would reopen the class is a construct that changes what Google LAYS for a body paragraph whose w:line is declared below Google's own face box - the box-exact arm exists (attempt 117/118) and its document scope has been searched 20 predicates deep with no separator. Do not re-run: row-pitch staircase, table spacer exact/auto line, face box, cell box, heading style, insideH->pBdr, the exact-line-box pass.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 18_dA-05 | 18_displacement | A | residual census of the 46 solo-18_displacement documents - which mecha | 02:33 | 02:10 | running |  |
| 18_dB-09 | 18_displacement | B | regress.py gate audit - is the no-document-gets-worse test measuring w | 02:33 | 02:10 | running |  |
| 18_dA-06 | 18_displacement | A | is 18_displacement really the only check id with a document that fails | 03:30 | 02:58 | landed | FINDINGS/01JAN-ONE-CHECK-CENSUS-CONFIRMED-18_DISPLACEMENT-ONLY-01JAN-agent.md |
| 18_dB-12 | 18_displacement | B | what produces the constant vertical offset in the 6 single-constant so | 03:31 | 02:58 | landed | FINDINGS/01JAN-18_DISPLACEMENT-CONSTANT-OFFSET-NO-DOCX-QUANTITY-EXPLAINS-IT-01JAN-agent.md |
| 18_dlinebox-em-01 | 18_displacement | linebox-em | what is Google's line box em per substituted face and size (50 cells,  | 04:35 | 1 Jan 2027 04:45 | landed | tools/p2w-bench/FINDINGS/01JAN-18_DISPLACEMENT-ATT109-AUTO-BOX-DEJAVUSANS-FLOOR-DROPPED-REFUTED-01JAN-fixer.md |
| 18_d303-residual-01 | 18_displacement | 303-residual | which lines still carry a vertical error in the arm render and why | 04:35 | 1 Jan 2027 04:55 | landed | tools/p2w-bench/FINDINGS/01JAN-18_DISPLACEMENT-ATT109-AUTO-BOX-DEJAVUSANS-FLOOR-DROPPED-REFUTED-01JAN-fixer.md |
| 18_dA-predicate-01 | 18_displacement | A-predicate | does a docx-visible predicate separate the winners of the attempt-107  | 09:55 | a boolean predicate with its admission count, or none | landed | FINDINGS/01JAN-ATT107-LEVER-NO-DOCX-VISIBLE-PREDICATE-01JAN-agent.md |
| pipeconvert-cache-01 | pipeline | convert-cache | is the corpus conversion cache keyed on the .docx content, or can it s | 09:55 | real defect with the fix, or not a defect | landed | FINDINGS/01JAN-CONVERT-CACHE-IS-KEYED-ON-THE-DOCX-SIZE-01JAN-agent.md |
| 18_dA-07 | 18_displacement | A | which of the arm's four predicates excludes each of the 46 solo docume | 10:44 | FINDINGS/ATT113-A-PREDICATE-DECOMPOSITION-01JAN-agent.md | running |  |
| 18_dB-05 | 18_displacement | B | is 315_gazette_notification's share@5 5.21->5.71 a real fidelity loss  | 10:45 | FINDINGS/ATT113-B-315-DEBT-AUDIT-01JAN-agent.md | running |  |
| 18_dA-11 | 18_displacement | A | is there a docx-visible drawing-count predicate that admits attempt 11 | 12:22 | a predicate with its admission count, or none | running |  |
| 18_dB-10 | 18_displacement | B | does the 59_shape_anchor subject predicate (no drawing rect encloses a | 12:22 | a predicate with its admission count, or none | running |  |
| 18_dA-01 | 18_displacement | A | which single mechanism explains the residual geometry of the 45 one-ch | 13:39 | 13:10 | running |  |
| 18_dB-01 | 18_displacement | B | is the cell natural-line-box change tried, and where in DocxWriter wou | 13:40 | 13:20 | running |  |
| 18_dA-08 | 18_displacement | A | what property of the page-start paragraph discriminates the 18_displac | 15:20 | 16:05 | running |  |
| 18_dB-06 | 18_displacement | B | does the body-level page-start w:before>0 predictor hold corpus-wide a | 15:21 | 16:12 | running |  |
| face-01 | face line-box em table |  |  | 17:01 |  | running |  |
| cons-01 | constant offset cause |  |  | 17:03 |  | running |  |
| 18_dA-topgap-01 | 18_displacement | A-topgap | does the page-top w:before on the page's first paragraph equal med_dy  | 17:54 | a census table and the count within 2 pt | landed | FINDINGS/01JAN-18_dA-topgap-01-TOP-GAP-IS-NOT-THE-OFFSET-ON-THE-45-SOLO-DOCS-01JAN-agent.md |
| 18_dB-blockshift-01 | 18_displacement | B-blockshift | what vertical quantity before the first text line accounts for the con | 17:54 | the construct and the number it predicts | landed | FINDINGS/01JAN-18_dB-blockshift-01-BLOCK-SHIFT-IS-THE-PRE-TABLE-EXACT-SPACER-01JAN-agent.md |
| 18_dA-shapeanchor-01 | 18_displacement | A-shapeanchor | why does 59_shape_anchor flip when only text moves | 19:38 | 19:02 | landed | FINDINGS/01JAN-18_dA-shapeanchor-01-59_SHAPE_ANCHOR_PASSES_BY_SILENCE_ON_AN_UNJUDGED_PAGE-01JAN-agent.md |
| 18_dB-lineboxscope-01 | 18_displacement | B-lineboxscope | can a paragraph-level docx predicate separate the pass gainers from it | 19:40 | 19:20 | landed | FINDINGS/01JAN-18_dB-lineboxscope-01-NO-DOCX-VISIBLE-SCOPE-SEPARATES-THE-PASS-GAINERS-FROM-ITS-LOSERS-01JAN-agent.md |
| 18_d417-frame-01 | 18_displacement | 417-frame | is 417's 12.35pt/line drift a line-order or line-pitch error, and is a | 20:23 | one measured mechanism plus a construct or none | landed | tools/p2w-bench/FINDINGS/01JAN-FIXER-2010-TWO-READINGS-417-FRAME-AND-334-RESIDUAL-01JAN-fixer.md |
| 18_d334-residual-01 | 18_displacement | 334-residual | what is the 6.23pt left on 334 after attempt 111, and can a docx-visib | 20:23 | the terms with twip numbers and a construct or none | landed | tools/p2w-bench/FINDINGS/01JAN-FIXER-2010-TWO-READINGS-417-FRAME-AND-334-RESIDUAL-01JAN-fixer.md |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `13:40` agent landed: 18_displacement / A -> FINDINGS/01JAN-ATT115-CELL-FACE-BOX-REFUTED-0-CLEAN-17-LO-WORSE-01JAN-fixer.md
- `14:21` attempt 113 on 18_displacement -> reverted (0/244 moved)
- `14:21` attempt 115: pStyle dropped on page-start headings, 11 docs moved, 0 gained, 0 lost, reverted
- `15:18` Attempt 116: found the post-pass attempt 115 left open - merge-baseline-paragraphs.py (_merge_baselines) folded the engine's one-twip page-break carrier into the previous text paragraph (7 docs: 041122, 412, 416, 417, 602, Fillable, Prakashan). Added _has_page_break as a barrier; 244/244 reconverted, 7 docxml moved, all 7 measured in Google (att116) and LO: Google 47->47, LO 81->81, 0 gained, 0 lost, 0 refused; 417 still 41/42 failing 18_displacement. Reverted; corpus and both stores restored to HEAD; regress PASS. Finding: FINDINGS/01JAN-18_DISPLACEMENT-ATT116-INLINED-PAGE-BREAK-CARRIER-IS-NOT-THE-TRIGGER-01JAN-fixer.md
- `15:20` agent deployed: 18_displacement / A - what property of the page-start paragraph discriminates the 18_displacement w:be
- `15:21` agent deployed: 18_displacement / B - does the body-level page-start w:before>0 predictor hold corpus-wide and which d
- `15:21` agent landed: 18_displacement / A -> FINDINGS/01JAN-18_DISPLACEMENT-ATT116-INLINED-PAGE-BREAK-CARRIER-IS-NOT-THE-TRIGGER-01JAN-fixer.md
- `15:21` agent landed: 18_displacement / B -> FINDINGS/01JAN-18_DISPLACEMENT-ATT116-INLINED-PAGE-BREAK-CARRIER-IS-NOT-THE-TRIGGER-01JAN-fixer.md
- `16:44` attempt 114 on 18_displacement -> reverted
- `17:01` attempt 114 on 18_displacement -> reverted
- `17:01` agent deployed: face line-box em table /  - 
- `17:03` agent deployed: constant offset cause /  - 
- `17:54` agent deployed: 18_displacement / A-topgap - does the page-top w:before on the page's first paragraph equal med_dy on the 45 
- `17:54` agent deployed: 18_displacement / B-blockshift - what vertical quantity before the first text line accounts for the constant bloc
- `17:54` agent landed: 18_dA-topgap-01 /  -> FINDINGS/01JAN-TOP-GAP-IS-NOT-THE-OFFSET-ON-THE-45-SOLO-DOCS-01JAN-agent.md
- `17:55` agent landed: 18_dB-blockshift-01 /  -> FINDINGS/01JAN-BLOCK-SHIFT-IS-THE-PRE-TABLE-EXACT-SPACER-01JAN-agent.md
- `18:10` attempt 114 on 18_displacement -> reverted (0/28 moved)
- `19:38` agent deployed: 18_displacement / A-shapeanchor - why does 59_shape_anchor flip when only text moves
- `19:38` agent landed: 18_displacement / A-shapeanchor -> FINDINGS/01JAN-18_dA-shapeanchor-01-59_SHAPE_ANCHOR_PASSES_BY_SILENCE_ON_AN_UNJUDGED_PAGE-01JAN-agent.md
- `19:40` agent deployed: 18_displacement / B-lineboxscope - can a paragraph-level docx predicate separate the pass gainers from its losers
- `19:40` agent landed: 18_displacement / B-lineboxscope -> FINDINGS/01JAN-18_dB-lineboxscope-01-NO-DOCX-VISIBLE-SCOPE-SEPARATES-THE-PASS-GAINERS-FROM-ITS-LOSERS-01JAN-agent.md
- `20:23` agent deployed: 18_displacement / 417-frame - is 417's 12.35pt/line drift a line-order or line-pitch error, and is a construct
- `20:23` agent landed: 18_displacement / 417-frame -> tools/p2w-bench/FINDINGS/01JAN-FIXER-2010-TWO-READINGS-417-FRAME-AND-334-RESIDUAL-01JAN-fixer.md
- `20:23` agent deployed: 18_displacement / 334-residual - what is the 6.23pt left on 334 after attempt 111, and can a docx-visible scope c
- `20:23` agent landed: 18_displacement / 334-residual -> tools/p2w-bench/FINDINGS/01JAN-FIXER-2010-TWO-READINGS-417-FRAME-AND-334-RESIDUAL-01JAN-fixer.md

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
