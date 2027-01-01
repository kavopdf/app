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
| started | 13:01 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> Stage C open (Google refused 0, LO refused 0, snapshot CLEAR). Google clean 45, LO 79, txt 243. Attempt 97: attempt-95 face-box construct widened from ctx.inColumn to all paragraphs -> 84 docxml moved, 84 measured in Google (release p2w-att96-scope-31dec, suffix att96scope): 61_two_col_abstract_spanning CLEAN, but 70 lost clean and balance-sheet-and-profit-loss, landscape-page-inside-portrait-document, newspaper-2col-fullwidth-headline each lost a check. Reverted; engine 7e2fef3ec862abd5. Next: probe Google's TNR line box per w:sz; the face table (DejaVuSerif 1.2002/DejaVuSans 1.215) is supported by out_runs slope on 301/302/303/342/374 but refuted on 316/370/365 - not yet landed.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. 18_displacement: the cell Google-box arm is refuted (attempt 100, 16 docx moved, all 16 measured in Google: 0 clean, 2 checks gained, 3 lost, med_dy worse on 12 of 16) - do not re-widen DocxWriter's googleBoxTw arm past ctx.autoPage. NEW LAW measured by sub-agent B this round (its finding file is not in the repository; the measurement is quoted here): Google lays a table row at max(w:trHeight, cell content) + the border strokes and in a cell it IGNORES w:line, charging w:before + its own box; eway-bill's 27.1 pt = ~+12.1 pt of exact-line spacer over-charge + ~+9 pt of 0.5 pt border strokes over 18 ruled rows - 7 pt rung, and NOT row pitch. The border stroke is a renderer disagreement (LibreOffice charges 0) so it cannot come out of w:trHeight without shortening LibreOffice's row. The build-time proxy for the attempt-98 face-box predicate does NOT exist (sub-agent A, same round, no finding file in the repository).

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 18_dA-08 | 18_displacement | A | scope census: how many of the 47 solo-18 documents change when the fac | 15:39 | 15:02 | landed | FINDINGS/18_dA-08-18_dB-06-31DEC-18_DISPLACEMENT-ATT97-SCOPE-WIDENING-REFUTED-1-GAIN-4-LOSSES-31DEC-fixer.md |
| 18_dB-06 | 18_displacement | B | face-box drift fit on the 17 solo-18 documents with DejaVu faces, from | 15:39 | 15:05 | landed | FINDINGS/18_dA-08-18_dB-06-31DEC-18_DISPLACEMENT-ATT97-SCOPE-WIDENING-REFUTED-1-GAIN-4-LOSSES-31DEC-fixer.md |
| 18_dA-02 | 18_displacement | A | does the 0.2*box_prev+0.8*box_this advance law hold when the previous  | 16:49 | 16:05 | landed | FINDINGS/01JAN-ATT112-DRAWING-COUNT-PREDICATE-01JAN-agent.md |
| 18_dB-02 | 18_displacement | B | does any docx/store-visible predicate separate the 5 gains from the 11 | 16:49 | 16:05 | landed | FINDINGS/01JAN-ATT112-59-SUBJECT-PREDICATE-01JAN-agent.md |
| 18_dA-03 | 18_displacement | A | why is balance-sheet-two-columns-of-figures uniformly 13 pt low in Goo | 17:33 | 17:25 | running |  |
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

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `02:33` agent deployed: 18_displacement / A - residual census of the 46 solo-18_displacement documents - which mechanism, chea
- `02:33` agent deployed: 18_displacement / B - regress.py gate audit - is the no-document-gets-worse test measuring what its ru
- `02:33` agent landed: 18_displacement / A -> FINDINGS/01JAN-18_DISPLACEMENT-RESIDUAL-CENSUS-46-SOLO-DOCS-01JAN-agent.md
- `02:33` agent landed: 18_displacement / B -> FINDINGS/01JAN-REGRESS-GATE-AUDIT-ONE-REPORT-INTEGER-01JAN-agent.md
- `03:30` agent deployed: 18_displacement / A - is 18_displacement really the only check id with a document that fails only it -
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

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
