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
| started | 13:57 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> Attempt 115 (Arial/TNR/Courier in boxExactCellEm) measured on 21 docs: Google clean 47 -> 47, 4 checks gained, 2 lost, LO share5 worse on 17 of 21. Engine and corpus are back on HEAD 84eaae32edcc7944. Refuted patch saved at PATCHES/01JAN-ATT115-CELL-FACE-BOX-REFUTED-01JAN-fixer.patch; finding at FINDINGS/01JAN-ATT115-CELL-FACE-BOX-REFUTED-0-CLEAN-17-LO-WORSE-01JAN-fixer.md. Sub-agent A: the residual on the 45 solo-18 docs is a block offset above the table (median 12.1 pt) plus ~0.70 pt/row; sub-agent B: the cell natural-box change was tried on 22 Dec (attempt 5) and 30 Dec (67/68/69).

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. Stage C: 18_displacement. Attempt 115 refuted the heading-style hypothesis (dropping pStyle at a page start changed nothing in Google on 417/412/416/602). Next: find the post-pass that inlines the page-break carrier into the last text paragraph of a page (ConvertOne emits a separate carrier, the corpus build does not), stop it, and measure 417/412/416/602 in Google - the page-start w:before loss on 417 is exactly 61.35 pt = 1227 tw.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 18_dA-02 | 18_displacement | A | does the 0.2*box_prev+0.8*box_this advance law hold when the previous  | 16:49 | 16:05 | landed | FINDINGS/01JAN-ATT112-DRAWING-COUNT-PREDICATE-01JAN-agent.md |
| 18_dB-02 | 18_displacement | B | does any docx/store-visible predicate separate the 5 gains from the 11 | 16:49 | 16:05 | landed | FINDINGS/01JAN-ATT112-59-SUBJECT-PREDICATE-01JAN-agent.md |
| 18_dA-03 | 18_displacement | A | why is balance-sheet-two-columns-of-figures uniformly 13 pt low in Goo | 17:33 | 17:25 | landed | FINDINGS/01JAN-ATT115-CELL-FACE-BOX-REFUTED-0-CLEAN-17-LO-WORSE-01JAN-fixer.md |
| 18_dB-07 | 18_displacement | B | is there a docx-visible discriminator for the 59_shape_anchor losers u | 17:33 | 17:30 | running |  |
| 18_dA-04 | 18_displacement | A | can the writer compute a build-time proxy for the attempt-98 face-box  | 19:55 | 13:36 | running |  |
| 18_dB-03 | 18_displacement | B | what does Google lay for an eway-bill table row (trHeight 184-380, cel | 19:55 | 13:45 | running |  |
| 18_dA-09 | 18_displacement | A | is there a docx-visible predicate separating attempt 98's 2 winners fr | 22:00 | 21:30 | landed | none: no docx-visible predicate separates attempt 98's 2 winners from its 3 losers (w:tbl==1 admits 88 docs, incl. 6 clean and newspaper-2col which att98 hurt) |
| 18_dB-04 | 18_displacement | B | can the 400-tw shave or the squeeze be scoped so 334 keeps its gap wit | 22:01 | 21:35 | landed | no: skipping the 400-tw shave leaves 334 at -5.93 pt (2.42x tol, still fails); the squeeze is a page scalar with no per-paragraph hook; 49 of 244 docs have a top-level w:before > 2400 tw |
| 18_dA-10 | 18_displacement | A | auto-dominance census over the 46 solo-18 documents: 37 excluded only  | 01:44 | 01:10 | running |  |
| 18_dB-08 | 18_displacement | B | residual cause of the 46 solo-18 documents from the gverify store: onl | 01:44 | 01:10 | running |  |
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

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `03:31` agent deployed: 18_displacement / B - what produces the constant vertical offset in the 6 single-constant solo-18 docu
- `03:31` agent landed: 18_dA-06 /  -> FINDINGS/01JAN-ONE-CHECK-CENSUS-CONFIRMED-18_DISPLACEMENT-ONLY-01JAN-agent.md
- `03:31` agent landed: 18_dB-12 /  -> FINDINGS/01JAN-18_DISPLACEMENT-CONSTANT-OFFSET-NO-DOCX-QUANTITY-EXPLAINS-IT-01JAN-agent.md
- `04:22` attempt 109 on 18_displacement -> reverted (0/46 moved)
- `04:35` agent deployed: 18_displacement / linebox-em - what is Google's line box em per substituted face and size (50 cells, 6-20 pt)
- `04:35` agent deployed: 18_displacement / 303-residual - which lines still carry a vertical error in the arm render and why
- `04:35` agent landed: 18_displacement / linebox-em -> tools/p2w-bench/FINDINGS/01JAN-18_DISPLACEMENT-ATT109-AUTO-BOX-DEJAVUSANS-FLOOR-DROPPED-REFUTED-01JAN-fixer.md
- `04:35` agent landed: 18_displacement / 303-residual -> tools/p2w-bench/FINDINGS/01JAN-18_DISPLACEMENT-ATT109-AUTO-BOX-DEJAVUSANS-FLOOR-DROPPED-REFUTED-01JAN-fixer.md
- `08:57` attempt 111 on 18_displacement -> reverted
- `09:55` agent deployed: 18_displacement / A-predicate - does a docx-visible predicate separate the winners of the attempt-107 auto-line 
- `09:55` agent deployed: pipeline / convert-cache - is the corpus conversion cache keyed on the .docx content, or can it serve a doc
- `09:56` agent landed: 18_dA-predicate-01 /  -> FINDINGS/01JAN-ATT107-LEVER-NO-DOCX-VISIBLE-PREDICATE-01JAN-agent.md
- `09:56` agent landed: pipeconvert-cache-01 /  -> FINDINGS/01JAN-CONVERT-CACHE-IS-KEYED-ON-THE-DOCX-SIZE-01JAN-agent.md
- `10:43` attempt 111 on 18_displacement -> kept
- `10:44` agent deployed: 18_displacement / A - which of the arm's four predicates excludes each of the 46 solo documents and wh
- `10:45` agent deployed: 18_displacement / B - is 315_gazette_notification's share@5 5.21->5.71 a real fidelity loss or a sub-p
- `12:22` agent deployed: 18_displacement / A - is there a docx-visible drawing-count predicate that admits attempt 112's gainer
- `12:22` agent deployed: 18_displacement / B - does the 59_shape_anchor subject predicate (no drawing rect encloses a text line
- `12:23` agent landed: 18_displacement / A -> FINDINGS/01JAN-ATT112-DRAWING-COUNT-PREDICATE-01JAN-agent.md
- `12:23` agent landed: 18_displacement / B -> FINDINGS/01JAN-ATT112-59-SUBJECT-PREDICATE-01JAN-agent.md
- `13:39` agent deployed: 18_displacement / A - which single mechanism explains the residual geometry of the 45 one-check docs a
- `13:40` agent deployed: 18_displacement / B - is the cell natural-line-box change tried, and where in DocxWriter would it go
- `13:40` agent landed: 18_displacement / A -> FINDINGS/01JAN-ATT115-CELL-FACE-BOX-REFUTED-0-CLEAN-17-LO-WORSE-01JAN-fixer.md
- `14:21` attempt 113 on 18_displacement -> reverted (0/244 moved)
- `14:21` attempt 115: pStyle dropped on page-start headings, 11 docs moved, 0 gained, 0 lost, reverted

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
