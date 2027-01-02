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
| started | 05:55 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> Stage C, class 18_displacement (Google 48/244 clean, LO 81/244, refused 0/0, snapshot CLEAR). THE ROW-PITCH LAW IS NOW MEASURED: Google lays a declared w:trHeight at laidTw(d)=(round(d/15)+1)*15 (one 0.75pt bucket above the declaration); the staircase excess is 449.6 pt over 648 rows across 43 of the 44 solo-18 docs, but removing it per row clears 0 of 44 (whole-doc subtraction 1, sign-aware 3 - all upper bounds). Do NOT build a row-pitch/staircase arm. The exact-line family ceiling is 1 of 44 (303_discharge_summary). What is left, measured: a constant whole-page offset of +5.5 pt median (IQR 0.2-13.0) on top of the staircase, and a page-foot trailing block (body paragraph after the last table, 89-97% of page height) at -83 to -192 pt. The huge single-run outliers (30-566 pt) are the verify_google _match greedy nearest pairing of repeated cell text (dy wraps by whole row pitches) - already proved NOT the cause of failure (18_dA-93, 31 Dec: 47 of 47 fail regardless of pairing). Findings: FINDINGS/18_drowstair-01-ROW-STAIRCASE-CEILING-IS-0-OF-44-PER-ROW-02JAN-agent.md and FINDINGS/18_dresid-02-01-THE-RESIDUAL-IS-A-CONSTANT-OFFSET-AND-A-PAGE-FOOT-BLOCK-THE-TAIL-MAY-BE-THE-MATCHER-02JAN-agent.md

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. Stage C, class 18_displacement. Google 48 / LibreOffice 81 of 244, refused 0/0, snapshot CLEAR. THE w:trHeight LAW IS NOW MEASURED AND THE ENGINE'S IS WRONG: Google lays round(d/15)*15 (nearest), the +1 bucket the engine's laidTw() carries is the table's insideH sz=3 rule (15 tw). Correcting it was attempt 130 - built, 63 docx moved, 12 of the 44 solo-18 - and REFUTED in Google on two real renders (365_recipe_card med_dy 1.2->6.1 n_out 17->40; 41_coloured_headings_white_bg med_dy 10.0->19.8 worst 15.0->33.5 and gained 23_line_pitch). The rung's 0.75 pt/row was COMPENSATING an unattributed offset - do NOT retry the row law alone. w:before IS honoured 1:1 at every value 1..300 tw (synthetic probe), so 365_recipe_card's 35-tw before that the real render did not apply has another cause and is still open. The real render of 365_recipe_card is fully decomposed in FINDINGS/18_d365-render-01: +4.18 pt/step = 2x(11pt space run x 1.1499) + 7.808 (155 tw before); the ingredient block is the engine's own declaration 14.0 against a 15.0 source pitch. Next: name and fix the +10..+20 pt offset (constant-offset decomposition could not attribute it to any docx-visible quantity) BEFORE any further row/spacer arm.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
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
| 18_dlevers-01 | 18_displacement | levers | which of the 44 solo 18_displacement documents each lever (exact-line  | 01:32 | 20:20 | landed | FINDINGS/02JAN-SOLO-18-NEITHER-LEVER-ALONE-CLEARS-ANY-02JAN-agent.md |
| 18_dwline-01 | 18_displacement | wline | does Google honour w:line under lineRule=auto, and can it close the Go | 01:32 | 20:22 | landed | FINDINGS/02JAN-GOOGLE-HONOURS-W-LINE-UNDER-AUTO-02JAN-agent.md |
| 18_dA-03 | 18_displacement | A | exact-line family decomposed on bs and table-with-merged-cells to 0.1  | 02:31 | 02:12 | running |  |
| 18_dB-03 | 18_displacement | B | CEILING of the exact-line family over the 44 solo docs: removing all t | 02:31 | 02:22 | running |  |
| 18_drowstair-01-01 | 18_displacement | rowstair-01 | Independently quantify the Google laid-height staircase term on the 44 | 03:13 | a number: documents cleared | landed | staircase excess 449.6pt over 648 rows across 43 docs, ~36% of mean |dy|, but per-row bucket tracking clears 0 of 44; Pearson(excess,med_dy)=0.12 |
| 18_dresid-02-01 | 18_displacement | resid-02 | Find the dominant residual term on the 44 solo-18 docs after the stair | 03:17 | the shape and the top mechanism | landed | residual = constant page offset +5.5pt median + page-foot block (-83 to -192pt); the huge tail is the greedy nearest _match pairing repeated cell text to the wrong row (dy wraps by whole row pitches: 328.3 = 29.3 + 23x13.0) |
| 18_dpage-foot trailing gap-01 | 18_displacement | page-foot trailing gap | whether the engine spends the page-foot gap before the trailing body p | 04:34 | 22:40 | landed | page-foot gap measured: gap is measured right then removed by the FOOTERGAP shave (3614-3672); suppressing it in the foot band moves the foot line -215.5 -> -1.01 pt and clears 1 of 6 in the LibreOffice leg, but only 2 of 196 Google out-runs are negative, so predicted Google clears 0 of 44 |
| 18_dconstant page offset-01 | 18_displacement | constant page offset | where the per-document med_dy of +10..20 pt comes from and whether one | 04:34 | 22:50 | landed | dy_first -2.2..-4.8 pt on all 44 so the offset is acquired below line 1; slope median +0.028 pt/pt; no docx-visible quantity carries it (r with med_dy: pgMar top -0.018, box excess +0.099, sum trHeight -0.190, dy_first -0.129); uniform-shift optimistic ceiling 19 of 44 but no construct |
| 18_dd365-render-01 | 18_displacement | d365-render | measure the REAL Google render of 365_recipe_card and name the term be | 05:35 | 05:20 | landed | FINDINGS/18_d365-render-01-REAL-GOOGLE-RENDER-OF-365-RECIPE-CARD-02JAN-agent.md |
| 18_ddbefore-trheight-01 | 18_displacement | dbefore-trheight | synthetic Google probes: is w:before honoured 1:1, and does w:trHeight | 05:35 | 05:30 | landed | FINDINGS/18_dbefore-trheight-probe-02JAN-agent.md |
| 18_d303-decomp-01 | 18_displacement | 303-decomp | where is the +15 pt shift on 303_discharge_summary acquired, from a re | 06:20 | one named term with the arithmetic | running |  |
| 18_dclean-vs-solo18-01 | 18_displacement | clean-vs-solo18 | what separates the 48 clean documents from the 44 solo-18 in the emitt | 06:20 | a predicate with counts | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `00:24` agent landed: 18_displacement / B-lolift -> FINDINGS/01JAN-ATT125-NEGATIVE-SHIFT-FACEBOX-UNDER-9PT-CAP-LANDED-01JAN-fixer.md
- `01:27` attempt 119 on 18_displacement -> reverted (0/44 moved)
- `01:28` attempt 126: diagnosis only, two findings committed (Google honours w:line under auto; neither lever alone clears any of the 44 solo docs)
- `01:32` agent deployed: 18_displacement / levers - which of the 44 solo 18_displacement documents each lever (exact-line spacer cha
- `01:32` agent deployed: 18_displacement / wline - does Google honour w:line under lineRule=auto, and can it close the Google/Libre
- `01:33` agent landed: 18_dlevers-01 /  -> FINDINGS/02JAN-SOLO-18-NEITHER-LEVER-ALONE-CLEARS-ANY-02JAN-agent.md
- `01:33` agent landed: 18_dwline-01 /  -> FINDINGS/02JAN-GOOGLE-HONOURS-W-LINE-UNDER-AUTO-02JAN-agent.md
- `02:30` attempt 119 on 18_displacement -> lead
- `02:31` agent deployed: 18_displacement / A - exact-line family decomposed on bs and table-with-merged-cells to 0.1 pt (spacer
- `02:31` agent deployed: 18_displacement / B - CEILING of the exact-line family over the 44 solo docs: removing all three terms
- `03:13` agent deployed: 18_displacement / rowstair-01 - Independently quantify the Google laid-height staircase term on the 44 documents
- `03:16` agent landed: 18_displacement / rowstair-01 -> staircase excess 449.6pt over 648 rows across 43 docs, ~36% of mean |dy|, but per-row bucket tracking clears 0 of 44; Pearson(excess,med_dy)=0.12
- `03:17` agent deployed: 18_displacement / resid-02 - Find the dominant residual term on the 44 solo-18 docs after the staircase is re
- `03:24` agent landed: 18_displacement / resid-02 -> residual = constant page offset +5.5pt median + page-foot block (-83 to -192pt); the huge tail is the greedy nearest _match pairing repeated cell text to the wrong row (dy wraps by whole row pitches: 328.3 = 29.3 + 23x13.0)
- `03:25` attempt 119 on 18_displacement -> lead (0/244 moved)
- `04:34` agent deployed: 18_displacement / page-foot trailing gap - whether the engine spends the page-foot gap before the trailing body paragraph a
- `04:34` agent deployed: 18_displacement / constant page offset - where the per-document med_dy of +10..20 pt comes from and whether one docx-visi
- `05:32` attempt 120 on 18_displacement -> reverted
- `05:35` agent deployed: 18_displacement / d365-render - measure the REAL Google render of 365_recipe_card and name the term behind its +
- `05:35` agent deployed: 18_displacement / dbefore-trheight - synthetic Google probes: is w:before honoured 1:1, and does w:trHeight bind when
- `05:35` agent landed: 18_displacement / d365-render -> FINDINGS/18_d365-render-01-REAL-GOOGLE-RENDER-OF-365-RECIPE-CARD-02JAN-agent.md
- `05:35` agent landed: 18_displacement / dbefore-trheight -> FINDINGS/18_dbefore-trheight-probe-02JAN-agent.md
- `06:14` attempt 120 on 18_displacement -> reverted (1/44 moved)
- `06:20` agent deployed: 18_displacement / 303-decomp - where is the +15 pt shift on 303_discharge_summary acquired, from a real Google 
- `06:20` agent deployed: 18_displacement / clean-vs-solo18 - what separates the 48 clean documents from the 44 solo-18 in the emitted docx

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
