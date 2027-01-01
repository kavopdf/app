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
| started | 01:00 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> Stage C, class 18_displacement. Google clean 48 of 244, LibreOffice 81 of 244, refused 0/0, snapshot CLEAR. This run: no engine change; two sub-agent measurements. (A) GOOGLE HONOURS w:line UNDER lineRule=auto - pitch = (w:line/240) x r_face x size, exact (ratio 1.00000 over 7 w:line values x 2 faces x 2 sizes); the engine's comment that Google ignores w:line under auto is WRONG (it ignores it only under exact). LibreOffice truncates the multiple to a whole percent: pitch = (floor(w:line*100/240)/100) x base. Consequence: the Google/LO box gap (1.2153 vs 1.1641) can NEVER be closed with w:line - (L/240)*r_g > pct*r_lo for every L - so attempt 124's refusal stands and the face box can only be made LO-cheaper, never LO-free. (B) On the 44 solo 18_displacement documents neither lever alone clears ONE of them: spacer charge alone 0/44, face-box drift alone 0/44, both together 2 (303_discharge_summary 15.0 = 7.90 spacer + 7.90 drift; 370_offer_letter 9.1 = 7.33 + 2.17). The drift is exactly zero on 32 of 44 (Arial/TNR/Courier body faces). The binding clause on most of the class is the tail (worst_here > 2.0), not the count.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. An arm that moves this class must clear BOTH levers on the same document, and both current scopes exclude 303: the face box needs faceBoxNegOk (tallest w:sz <= 9 pt, 303's tallest is 13 pt) and the spacer auto line needs no drawing (303 carries one). 303 and 370 are the two documents the two levers together would clean - read FINDINGS/02JAN-SOLO-18-NEITHER-LEVER-ALONE-CLEARS-ANY-02JAN-agent.md for the per-run model before building anything. Do NOT build a w:line compensation for the LO box (measured impossible, FINDINGS/02JAN-GOOGLE-HONOURS-W-LINE-UNDER-AUTO-02JAN-agent.md); DO treat the widgetAuto() comment ('Google ignores w:line') as false - its Google error is measured at <= 1.15 pt per document on the 16 solo docs that use it, so it is not this class's lever.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 18_dA-predicate-01 | 18_displacement | A-predicate | does a docx-visible predicate separate the winners of the attempt-107  | 09:55 | a boolean predicate with its admission count, or none | landed | FINDINGS/01JAN-ATT107-LEVER-NO-DOCX-VISIBLE-PREDICATE-01JAN-agent.md |
| pipeconvert-cache-01 | pipeline | convert-cache | is the corpus conversion cache keyed on the .docx content, or can it s | 09:55 | real defect with the fix, or not a defect | landed | FINDINGS/01JAN-CONVERT-CACHE-IS-KEYED-ON-THE-DOCX-SIZE-01JAN-agent.md |
| 18_dA-07 | 18_displacement | A | which of the arm's four predicates excludes each of the 46 solo docume | 10:44 | FINDINGS/ATT113-A-PREDICATE-DECOMPOSITION-01JAN-agent.md | landed | FINDINGS/01JAN-CHARGES-TERM-CENSUS-45-SOLO-01JAN-agent.md |
| 18_dB-05 | 18_displacement | B | is 315_gazette_notification's share@5 5.21->5.71 a real fidelity loss  | 10:45 | FINDINGS/ATT113-B-315-DEBT-AUDIT-01JAN-agent.md | landed | FINDINGS/01JAN-ATT122-RESIDUAL-01JAN-agent.md |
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
| 18_dA-02 | 18_displacement | A | which declared vertical charge in the docx explains the stored med_dy  | 21:33 | 21:15 | landed | FINDINGS/01JAN-CHARGES-TERM-CENSUS-45-SOLO-01JAN-agent.md |
| 18_dB-02 | 18_displacement | B | what accounts for the residual dy after the pre-table spacer is put in | 21:33 | 21:25 | landed | FINDINGS/01JAN-ATT122-RESIDUAL-01JAN-agent.md |
| 18_dA-342offset-01 | 18_displacement | A-342offset | where does the 11.28 pt offset at 342_packing_list's table header row  | 22:35 | one line per term, the largest named | landed | tools/p2w-bench/FINDINGS/18_dA-342offset-01-342-OFFSET-DECOMPOSITION-agent.md |
| 18_dB-stairguard-01 | 18_displacement | B-stairguard | is there a docx-visible predicate that admits the staircase rung's gai | 22:35 | a predicate with its admission count over 244, or a measured negative | landed | tools/p2w-bench/FINDINGS/18_dB-stairguard-01-STAIRCASE-RUNG-GUARD-PREDICATE-agent.md |
| 18_dA-predicate-02 | 18_displacement | A-predicate | does any docx-visible predicate separate attempt 124's 4 debt-deepenin | 00:23 | 00:40 | landed | FINDINGS/01JAN-ATT124-TWO-SIDED-FACEBOX-CLEARS-334-AND-DEEPENS-FOUR-01JAN-fixer.md |
| 18_dB-lolift-01 | 18_displacement | B-lolift | is there a w:spacing triple that is pitch-exact for both Google 1.215  | 00:24 | 00:40 | landed | FINDINGS/01JAN-ATT125-NEGATIVE-SHIFT-FACEBOX-UNDER-9PT-CAP-LANDED-01JAN-fixer.md |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `19:38` agent deployed: 18_displacement / A-shapeanchor - why does 59_shape_anchor flip when only text moves
- `19:38` agent landed: 18_displacement / A-shapeanchor -> FINDINGS/01JAN-18_dA-shapeanchor-01-59_SHAPE_ANCHOR_PASSES_BY_SILENCE_ON_AN_UNJUDGED_PAGE-01JAN-agent.md
- `19:40` agent deployed: 18_displacement / B-lineboxscope - can a paragraph-level docx predicate separate the pass gainers from its losers
- `19:40` agent landed: 18_displacement / B-lineboxscope -> FINDINGS/01JAN-18_dB-lineboxscope-01-NO-DOCX-VISIBLE-SCOPE-SEPARATES-THE-PASS-GAINERS-FROM-ITS-LOSERS-01JAN-agent.md
- `20:23` agent deployed: 18_displacement / 417-frame - is 417's 12.35pt/line drift a line-order or line-pitch error, and is a construct
- `20:23` agent landed: 18_displacement / 417-frame -> tools/p2w-bench/FINDINGS/01JAN-FIXER-2010-TWO-READINGS-417-FRAME-AND-334-RESIDUAL-01JAN-fixer.md
- `20:23` agent deployed: 18_displacement / 334-residual - what is the 6.23pt left on 334 after attempt 111, and can a docx-visible scope c
- `20:23` agent landed: 18_displacement / 334-residual -> tools/p2w-bench/FINDINGS/01JAN-FIXER-2010-TWO-READINGS-417-FRAME-AND-334-RESIDUAL-01JAN-fixer.md
- `20:29` attempt 115 on 18_displacement -> lead
- `21:33` agent deployed: 18_displacement / A - which declared vertical charge in the docx explains the stored med_dy on the 45 
- `21:33` agent deployed: 18_displacement / B - what accounts for the residual dy after the pre-table spacer is put in the auto 
- `21:33` agent landed: 18_displacement / A -> FINDINGS/01JAN-CHARGES-TERM-CENSUS-45-SOLO-01JAN-agent.md
- `21:33` agent landed: 18_displacement / B -> FINDINGS/01JAN-ATT122-RESIDUAL-01JAN-agent.md
- `21:35` agent landed: 18_dA-02 /  -> FINDINGS/01JAN-CHARGES-TERM-CENSUS-45-SOLO-01JAN-agent.md
- `21:35` agent landed: 18_dB-02 /  -> FINDINGS/01JAN-ATT122-RESIDUAL-01JAN-agent.md
- `22:35` agent deployed: 18_displacement / A-342offset - where does the 11.28 pt offset at 342_packing_list's table header row come from
- `22:35` agent landed: 18_displacement / A-342offset -> tools/p2w-bench/FINDINGS/01JAN-342-OFFSET-DECOMPOSITION-agent.md
- `22:35` agent deployed: 18_displacement / B-stairguard - is there a docx-visible predicate that admits the staircase rung's gainers and e
- `22:35` agent landed: 18_displacement / B-stairguard -> tools/p2w-bench/FINDINGS/01JAN-STAIRCASE-RUNG-GUARD-PREDICATE-agent.md
- `00:23` agent deployed: 18_displacement / A-predicate - does any docx-visible predicate separate attempt 124's 4 debt-deepening document
- `00:24` agent deployed: 18_displacement / B-lolift - is there a w:spacing triple that is pitch-exact for both Google 1.215 em and Lib
- `00:24` agent landed: 18_displacement / A-predicate -> FINDINGS/01JAN-ATT124-TWO-SIDED-FACEBOX-CLEARS-334-AND-DEEPENS-FOUR-01JAN-fixer.md
- `00:24` agent landed: 18_displacement / B-lolift -> FINDINGS/01JAN-ATT125-NEGATIVE-SHIFT-FACEBOX-UNDER-9PT-CAP-LANDED-01JAN-fixer.md
- `01:27` attempt 119 on 18_displacement -> reverted (0/44 moved)
- `01:28` attempt 126: diagnosis only, two findings committed (Google honours w:line under auto; neither lever alone clears any of the 44 solo docs)

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
