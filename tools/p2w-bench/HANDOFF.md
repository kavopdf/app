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
| started | 15:57 |
| ended | 16:24 |
| how it ended | forced |
| plan | - |

## The picture, in the words of the run that left it

> 06 Dec 04:24 run: NO engine attempt, and that is the honest state - the gate refused every .docx commit and both refusals were instrument defects, closed this run. (1) GOOGLE-SAFE-MARK.json did not record which engine produced it; five w:before-any rises (policy-2col 69->130, legal-lineno-table-04 57->80, gst-invoice 34->38, delivery-challan 80->82, property-tax-receipt 115->117) were a corpus that still held the previous engine's documents - no engine commit since b27469b4, and the tree's engine emits 130 twice with a byte-identical document.xml. google_safe.py now writes engine_now() into the mark and --check prints ENGINE MOVED; mark re-stamped with that reason. (2) RANKING.csv was stamped 60d23885 = HEAD + the never-landed below-baseline charge patch; re-measured 243/243 on ebbffd9f, rank.py published, regress --stamp, measure_gate READY. Honest corpus vs 15 Nov: 84 worse (unchanged), 56 better (was 52), mean share5 7.6548->7.6515. NEXT RUN CAN LAND AN ENGINE CHANGE - that is the first time in two days. Do not re-measure the docx corpus unless the engine moves.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 58 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| One--01 | One-check clusters: 36 docs fail exactly one check; 18_displacement holds 25 store-wide and 16 on the current engine, the only cluster with a measured Google 42/42 (6 docs); 61_blank_not_filled needs only a re-collect; do not open 60 or 47 |  |  | 02:25 |  | running |  |
| Txt -01 | Txt regressions: all five rows measured; one guard TxtWriter.java:802 'if (col <= end) col = end + 1' produces the three t13 rows and is load-bearing, the fix needs per-cell right edges not a threshold; t12 is the widget /AP state text |  |  | 02:25 |  | running |  |
| rc2A-01 | rc2 | A | find the exception behind error:rc2 on 600_reviewed_invoice_with_annot | 02:41 | 02:10 | running |  |
| t13A-01 | t13 | A | fix t13_amount_columns on three documents with the page's own per-cell | 02:41 | 02:20 | running |  |
| t13 -01 | t13 reflow patch: wrote and measured the TxtWriter reflow from the 05:18 description |  |  | 06:55 |  | running |  |
| 6FVPWECFTV83GVP9N314GQK4P5 | 46_text_crossing_rule | 46_text_crossing_rule | bus-timetable rule crossing | 07:50 | which rule do the 13 runs cross, and where is it drawn in the render vs the source? | landed | tools/p2w-bench/FINDINGS/46_text_crossing_rule-BUS-RULE-POSITION-020005-fb06.md |
| 5T0WWAKNGZ8TX9PPZ8ZA5ZB040 | 59_shape_anchor | 59_shape_anchor | anchored drawing position | 07:50 | what is the mechanism by which an anchored shape lands off its source position, and which documents does it explain? | landed | tools/p2w-bench/FINDINGS/59_shape_anchor-ANCHOR-MECHANISM-021332-219d.md |
| TXT-A-01 | TXT-SCAN-8 | A | why 8 scan documents have 0 applicable txt checks and whether OCR clos | 09:27 | 08:38 | running |  |
| VACUA-01 | VACUOUS-PASS | A | how many scored documents pass a check that compared nothing | 09:27 | 08:50 | running |  |
| 18_dA-03 | 18_displacement | A | 13 documents fail ONLY 18_displacement (52.9 clean docs at stake): wha | 14:27 | expected by 09:50 UTC | landed |  |
| txt-B-01 | txt-gate | B | the txt table is stamped on engine 6d0837da and the tree is ef0f3dc7:  | 14:27 | expected by 09:50 UTC | landed |  |
| stagA-01 | stage0 | A | per-document share5 diff vs RANKING-BASELINE: 243 compared, 52 better, | 16:48 | 16:05 | running |  |
| TXT_paths-01 | TXT_DRAWN_MARKS | paths | are the tick marks separate stroke paths inside the 8x8 squares, and w | 22:31 | 8 squares 8.00x8.00 stroke-only, 16 small strokes merging to 8 ticks 5.40x5.00, each tick 3.85pt above its row baseline; patched build emits 8 checkbox glyphs at columns 107,84,84,107,63,95,74,63 | landed | 81 paths on 391_survey page 1: 8 squares (re, 8.00x8.00, stroke, never filled) + 16 stroke segments merging into 8 ticks (5.40x5.00). All 8 squares ticked, 0 unticked. Fill does not separate them - both are strokes; size/no-rect/no-curve/not-closed does. Working patch emits 8 marks at columns 107,84,84,107,63,95,74,63; it also moved 7 other .txt (eq-*, 65_two_col, 318, 330, 382) and the .docx diff was NOT verified, so it is not landable as-is. /scratch/input/candidate.patch |
| gateA-01 | gate | A | attribute the +51 w:drawing / +44 w:before-any / +9 w:spacing-letter t | 04:59 | a commit table with a verdict per carrier | running |  |
| gateB-01 | gate | B | which engine produced GOOGLE-SAFE-MARK.json, and is RANKING.csv measur | 04:59 | the engine behind the mark and the table | running |  |
| 18_dA-01 | 18_displacement | A | Does the whole-row-charge patch still move the corpus at HEAD (apply,  | 07:27 | 08:20 | landed | FINDINGS/18-WHOLE-ROW-CHARGE-PAGE-BASELINE-IS-THE-SAME-LEVER-06DEC-relay.md |
| 18_dB-01 | 18_displacement | B | What exact procedure gives a trustworthy full-corpus fresh score store | 07:27 | 08:20 | running |  |
| rungone-bucket predicate-01 | rung | one-bucket predicate | does laidTw(decl) - laidTw(pitch) == 15 keep the 51 and release the 20 | 11:24 | exact old/new line and every variable's assignment site | running |  |
| rung20-worse trait-01 | rung | 20-worse trait | what distinguishes the 20 worse from the 51 better | 11:24 | counts per feature and a predicate that separates them | running |  |
| 18_dA-02 | 18_displacement | A | does the page-baseline arm separate the 8 fixed from the 6 broken | 12:05 | 11:36 | landed | FINDINGS/18-WHOLE-ROW-CHARGE-DISCRIMINATOR-IS-SLACK-SIDE-06DEC-agent.md |
| stagA-02 | stage0 | A | per-document share5 diff vs 15 Nov baseline: 84 worse 56 better 103 sa | 16:21 | 16:33 | running |  |
| pendB-01 | pending-audit | B | audit of all 48 pending rows: 14 closable by existing measurement, 34  | 16:21 | 16:33 | running |  |
| 18_dA-04 | 18_displacement | A | propose a discriminator for the whole-row-charge patch from code | 17:40 | slack-side guard: fire tail only if rowEdge[r+1]-cellBaseY > deficitTw | landed | FINDINGS/18-WHOLE-ROW-CHARGE-DISCRIMINATOR-IS-SLACK-SIDE-06DEC-agent.md |
| ROW_B-01 | ROW_RUNG | B | pin the engine commit that regressed very-long-single-column-table | 17:40 | 8fb4f503 ROW_RUNG_UNDER_TW=10 | landed | FINDINGS/ROW-RUNG-8FB4F503-PINNED-AS-REGRESSION-06DEC-agent.md |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `20:28` attempt 4 on 18_displacement -> lead (0/1 moved)
- `22:31` agent deployed: TXT_DRAWN_MARKS / paths - are the tick marks separate stroke paths inside the 8x8 squares, and what column
- `22:31` agent landed: TXT_DRAWN_MARKS / paths -> 81 paths on 391_survey page 1: 8 squares (re, 8.00x8.00, stroke, never filled) + 16 stroke segments merging into 8 ticks (5.40x5.00). All 8 squares ticked, 0 unticked. Fill does not separate them - both are strokes; size/no-rect/no-curve/not-closed does. Working patch emits 8 marks at columns 107,84,84,107,63,95,74,63; it also moved 7 other .txt (eq-*, 65_two_col, 318, 330, 382) and the .docx diff was NOT verified, so it is not landable as-is. /scratch/input/candidate.patch
- `03:28` attempt 6 on 18_displacement -> lead (0/243 moved)
- `04:59` agent deployed: gate / A - attribute the +51 w:drawing / +44 w:before-any / +9 w:spacing-letter that three 
- `04:59` agent deployed: gate / B - which engine produced GOOGLE-SAFE-MARK.json, and is RANKING.csv measured on the 
- `07:27` agent deployed: 18_displacement / A - Does the whole-row-charge patch still move the corpus at HEAD (apply, compile, c
- `07:27` agent deployed: 18_displacement / B - What exact procedure gives a trustworthy full-corpus fresh score store, and can 
- `07:55` agent landed: 18_displacement / A -> (no file)
- `07:55` attempt 1 on 04_chars_missing -> lead (0/2 moved)
- `10:40` attempt 1 on t07_symbol_counts -> lead
- `11:24` agent deployed: rung / one-bucket predicate - does laidTw(decl) - laidTw(pitch) == 15 keep the 51 and release the 20
- `11:24` agent deployed: rung / 20-worse trait - what distinguishes the 20 worse from the 51 better
- `12:04` attempt 8 on 18_displacement -> reverted
- `12:05` agent deployed: 18_displacement / A - does the page-baseline arm separate the 8 fixed from the 6 broken
- `12:05` agent landed: 18_displacement / A -> FINDINGS/18-WHOLE-ROW-CHARGE-PAGE-BASELINE-IS-THE-SAME-LEVER-06DEC-relay.md
- `14:54` attempt 11 on 18_displacement -> lead (0/14 moved)
- `15:38` attempt 2 on t07_symbol_counts -> kept (9/244 moved)
- `16:21` agent deployed: stage0 / A - per-document share5 diff vs 15 Nov baseline: 84 worse 56 better 103 same, mean 6
- `16:21` agent deployed: pending-audit / B - audit of all 48 pending rows: 14 closable by existing measurement, 34 genuinely 
- `17:40` agent deployed: 18_displacement / A - propose a discriminator for the whole-row-charge patch from code
- `17:40` agent deployed: ROW_RUNG / B - pin the engine commit that regressed very-long-single-column-table
- `17:40` agent landed: 18_displacement / A -> FINDINGS/18-WHOLE-ROW-CHARGE-DISCRIMINATOR-IS-SLACK-SIDE-06DEC-agent.md
- `17:41` agent landed: ROW_RUNG / B -> FINDINGS/ROW-RUNG-8FB4F503-PINNED-AS-REGRESSION-06DEC-agent.md
- `17:41` agent landed: 18_dA-04 /  -> FINDINGS/18-WHOLE-ROW-CHARGE-DISCRIMINATOR-IS-SLACK-SIDE-06DEC-agent.md

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
