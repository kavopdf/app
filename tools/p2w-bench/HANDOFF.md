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
| started | 09:59 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> Stage C, class 18_displacement (Google 48/244 clean, LO 81/244, refused 0/0, snapshot CLEAR). THE ROW-PITCH LAW IS NOW MEASURED: Google lays a declared w:trHeight at laidTw(d)=(round(d/15)+1)*15 (one 0.75pt bucket above the declaration); the staircase excess is 449.6 pt over 648 rows across 43 of the 44 solo-18 docs, but removing it per row clears 0 of 44 (whole-doc subtraction 1, sign-aware 3 - all upper bounds). Do NOT build a row-pitch/staircase arm. The exact-line family ceiling is 1 of 44 (303_discharge_summary). What is left, measured: a constant whole-page offset of +5.5 pt median (IQR 0.2-13.0) on top of the staircase, and a page-foot trailing block (body paragraph after the last table, 89-97% of page height) at -83 to -192 pt. The huge single-run outliers (30-566 pt) are the verify_google _match greedy nearest pairing of repeated cell text (dy wraps by whole row pitches) - already proved NOT the cause of failure (18_dA-93, 31 Dec: 47 of 47 fail regardless of pairing). Findings: FINDINGS/18_drowstair-01-ROW-STAIRCASE-CEILING-IS-0-OF-44-PER-ROW-02JAN-agent.md and FINDINGS/18_dresid-02-01-THE-RESIDUAL-IS-A-CONSTANT-OFFSET-AND-A-PAGE-FOOT-BLOCK-THE-TAIL-MAY-BE-THE-MATCHER-02JAN-agent.md

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. Stage C, class 18_displacement. Google 48 / LibreOffice 81 of 244, refused 0/0, snapshot CLEAR, .txt at goal 243/244. LANDED THIS RUN: attempt 136 = attempt 135's spacer-auto scope widening (anchored shapes <= 2 AND spacer gap > 200 tw), engine 8eaed717a7692fbb, commit bc6e13d05 - 7 of 244 word/document.xml moved, 0 checks lost, no document worse; Google clean 48 (unchanged), LO 81 (unchanged). The docx table was re-measured 243/243 on the new engine (rank.py) and all 7 moved documents were re-scored in Google (gcheck release p2w-att135b-02jan, suffix att135c-land); regress.py --check PASS, txt gate PASS. NEXT CONSTRUCT, measured by two sub-agents this run: 73_marksheet_subject_marks_grade is 41/42 with 18_displacement n_out 6 against a budget of 4, all six out-runs in the table HEADER row at +4.3 pt; its header cells carry w:before=200 twips and w:before is charged 1:1 by BOTH renderers, so 200 -> 120 twips moves the header baseline up exactly 4.000 pt in Google and in LibreOffice and is predicted to take the document to 42/42 (FINDINGS/18_dmarksheetbefore-01). BUT the census says this is a per-document value, not a systematic error: modal header-row cell w:before over the 44 solo-18 is 69 twips (3.45 pt), exactly 200 in ONE document, and the only docx-visible predicate that isolates it (w:before >= 200 on every row-0 cell) admits 1 of 44 and 11 of 244; no other solo-18 document is predicted to clear on this lever (FINDINGS/18_dheaderbefore-01). So a header-before arm needs a scope that admits 73_marksheet and is measured safe on the other 10 documents the predicate admits. Do NOT redo: attempt 133's two negative measurements (declared layout at source; Google lays hRule=exact as atLeast), the row-staircase arm (0 of 44 per row), the exact-line family ceiling (1 of 44).

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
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
| 18_dtopgap-reserve-01 | 18_displacement | topgap-reserve | is the page-top ascent reserve (pgMar top vs source first baseline) a  | 07:29 | 07:35 | running |  |
| 18_dnorpr-inherit-01 | 18_displacement | norpr-inherit | does a run with no w:rPr in an auto-line paragraph (inherits 11pt docD | 07:30 | 07:55 | running |  |
| 18_ddeclared-vs-source-01 | 18_displacement | declared-vs-source | does the engine's own declared layout already drift from the source PD | 08:46 | 08:52 | landed | FINDINGS/18_ddeclared-vs-source-01-DECLARED-LAYOUT-IS-AT-THE-SOURCE-THE-DRIFT-IS-GOOGLE-ONLY-02JAN-agent.md |
| 18_dtrheight-exact-01 | 18_displacement | trheight-exact | does Google honour w:trHeight hRule=exact, and what row height does it | 08:47 | 09:05 | landed | FINDINGS/18_dtrheight-exact-01-TRHEIGHT-HRULE-EXACT-IS-LAID-AS-ATLEAST-NO-ARM-02JAN-agent.md |
| 18_dvertprof-01 | 18_displacement | vertprof | complete per-run vertical profile of a live Google render on 3 solo-18 | 09:46 | 09:25 | running |  |
| 18_dcompen-01 | 18_displacement | compen | compensation ceiling: how many of the 44 clear if the three measured G | 09:46 | 09:30 | running |  |
| 18_dmarksheetbefore-01 | 18_displacement | marksheetbefore | the exact vertical charge of 73_marksheet's table header row in Google | 10:38 | 05:00 | landed | FINDINGS/18_dmarksheetbefore-01-73-MARKSHEET-HEADER-WBEFORE-200-TO-120-CLEARS-IT-02JAN-agent.md |
| 18_dheaderbefore-01 | 18_displacement | headerbefore | is the table-header cell w:before systematically too large over the 44 | 10:38 | 05:00 | landed | FINDINGS/18_dheaderbefore-01-HEADER-WBEFORE-NOT-SYSTEMATIC-NO-PREDICATE-02JAN-agent.md |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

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
- `07:28` attempt 120 on 18_displacement -> reverted
- `07:29` agent deployed: 18_displacement / topgap-reserve - is the page-top ascent reserve (pgMar top vs source first baseline) a construct 
- `07:30` agent deployed: 18_displacement / norpr-inherit - does a run with no w:rPr in an auto-line paragraph (inherits 11pt docDefaults) o
- `08:19` attempt 120 on 18_displacement -> reverted (0/244 moved)
- `08:46` agent deployed: 18_displacement / declared-vs-source - does the engine's own declared layout already drift from the source PDF on the 4
- `08:47` agent deployed: 18_displacement / trheight-exact - does Google honour w:trHeight hRule=exact, and what row height does it lay
- `08:47` agent landed: 18_displacement / declared-vs-source -> FINDINGS/18_ddeclared-vs-source-01-DECLARED-LAYOUT-IS-AT-THE-SOURCE-THE-DRIFT-IS-GOOGLE-ONLY-02JAN-agent.md
- `08:47` agent landed: 18_displacement / trheight-exact -> FINDINGS/18_dtrheight-exact-01-TRHEIGHT-HRULE-EXACT-IS-LAID-AS-ATLEAST-NO-ARM-02JAN-agent.md
- `09:46` agent deployed: 18_displacement / vertprof - complete per-run vertical profile of a live Google render on 3 solo-18 docs: the
- `09:46` agent deployed: 18_displacement / compen - compensation ceiling: how many of the 44 clear if the three measured Google laws
- `10:21` attempt 122 on 18_displacement -> kept
- `10:38` agent deployed: 18_displacement / marksheetbefore - the exact vertical charge of 73_marksheet's table header row in Google and the o
- `10:38` agent deployed: 18_displacement / headerbefore - is the table-header cell w:before systematically too large over the 44 solo-18 d
- `10:38` agent landed: 18_displacement / marksheetbefore -> FINDINGS/18_dmarksheetbefore-01-73-MARKSHEET-HEADER-WBEFORE-200-TO-120-CLEARS-IT-02JAN-agent.md
- `10:38` agent landed: 18_displacement / headerbefore -> FINDINGS/18_dheaderbefore-01-HEADER-WBEFORE-NOT-SYSTEMATIC-NO-PREDICATE-02JAN-agent.md

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
