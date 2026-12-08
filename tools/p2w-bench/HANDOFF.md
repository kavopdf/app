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
| started | 19:17 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> 06 Dec 04:24 run: NO engine attempt, and that is the honest state - the gate refused every .docx commit and both refusals were instrument defects, closed this run. (1) GOOGLE-SAFE-MARK.json did not record which engine produced it; five w:before-any rises (policy-2col 69->130, legal-lineno-table-04 57->80, gst-invoice 34->38, delivery-challan 80->82, property-tax-receipt 115->117) were a corpus that still held the previous engine's documents - no engine commit since b27469b4, and the tree's engine emits 130 twice with a byte-identical document.xml. google_safe.py now writes engine_now() into the mark and --check prints ENGINE MOVED; mark re-stamped with that reason. (2) RANKING.csv was stamped 60d23885 = HEAD + the never-landed below-baseline charge patch; re-measured 243/243 on ebbffd9f, rank.py published, regress --stamp, measure_gate READY. Honest corpus vs 15 Nov: 84 worse (unchanged), 56 better (was 52), mean share5 7.6548->7.6515. NEXT RUN CAN LAND AN ENGINE CHANGE - that is the first time in two days. Do not re-measure the docx corpus unless the engine moves.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 278 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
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
| 47_M-A | 47_margins | A | triage every pending item: patch on disk, already refuted, one measure | 07:10 | a ranked shortlist for the next run | landed |  |
| 47_M-B | 47_margins | B | confirm rank.py's mtime refusal and the conversion cache's freshness t | 07:24 | file and line for each | landed |  |
| pendA-01 | pending-queue-audit | A | audit 9 unlanded-finding rows vs git log; 5 STALE 2 LANDED 1 genuinely | 08:31 | 08:20 | running |  |
| stagB-01 | stage0-regression-diff | B | per-document share5 join RANKING vs RANKING-BASELINE: 84 worse 56 bett | 08:32 | 08:35 | running |  |
| ExplA-01 | Explore | A | patch landing map: 131 .patch files triaged against HEAD, 28 apply, 92 | 10:20 | 09:30 | running |  |
| ExplA-02 | Explore | A | regression suspect map: 88 engine commits since 14 Nov, top-12 regress | 10:20 | 09:35 | running |  |
| regrA-01 | regression:very-long-single-column-table | A | which engine commit between 15 Nov and HEAD made the worst 14 share5 r | 14:37 | done 14:30 | running |  |
| 18_dB-02 | 18_displacement | B | is one construct behind 18_displacement/27_text_off_page/04_chars_miss | 14:37 | done 14:35 | running |  |
| regrA-02 | regression:360_restaurant_menu | A | bisect which commit moved share5 34.43->50.18 and 41 0.00->14.14 | 22:53 | measured: 41 pinned to accfd263 (2.16->14.14), 360 bracketed f6ab6874..33863086 (50.18 already at 33863086), lead 8fb4f503 | running |  |
| regrA-03 | regression:price-list-2col-dense-right-aligned | A | which engine commit regressed price-list-2col-dense-right-aligned and  | 03:43 | 04:10 | running |  |
| Expl-01 | Explore: 33_sans bisect, 5b0480b29 then 6fc88ecea |  |  | 16:36 |  | landed | FINDINGS/08DEC-RELAY-AGENT-B-EQ-DISPLAY-02-BISECT.md |
| eq-dA-01 | eq-display-02 | A | which commit after 15 Nov moved 10_stamp_as_image | 20:06 | 19:40 | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `07:14` attempt 5 on content-present-wholly-displaced -> reverted (0/50 moved)
- `08:31` agent deployed: pending-queue-audit / A - audit 9 unlanded-finding rows vs git log; 5 STALE 2 LANDED 1 genuinely unlanded 
- `08:32` agent deployed: stage0-regression-diff / B - per-document share5 join RANKING vs RANKING-BASELINE: 84 worse 56 better 103 sam
- `08:48` attempt 2 on t16_columns -> kept (1/244 moved)
- `08:52` attempt 3 on t16_columns -> kept (1/244 moved)
- `10:20` agent deployed: Explore / A - patch landing map: 131 .patch files triaged against HEAD, 28 apply, 92 conflict,
- `10:20` agent deployed: Explore / A - regression suspect map: 88 engine commits since 14 Nov, top-12 regressions attri
- `14:37` agent deployed: regression:very-long-single-column-table / A - which engine commit between 15 Nov and HEAD made the worst 14 share5 regressions
- `14:37` agent deployed: 18_displacement / B - is one construct behind 18_displacement/27_text_off_page/04_chars_missing/44_hea
- `14:50` attempt 17 on 18_displacement -> reverted (0/8 moved)
- `14:50` attempt 18 on 18_displacement -> lead (0/1 moved)
- `14:51` attempt 19 on 18_displacement -> reverted (0/1 moved)
- `22:53` agent deployed: regression:360_restaurant_menu / A - bisect which commit moved share5 34.43->50.18 and 41 0.00->14.14
- `23:24` relay 22:xx: gate unshut (construct mark re-based on proof, committed d8b3f356). 360_restaurant_menu rise pinned by bisect to 33863086. Attempt 1 (deficitTw<=60 tw bound) improves 16_right 3.83->0, 36_embedded 4.91->0, 360 50.18->43.78, no loss on 5 probes; full-corpus rebuild in progress, engine dirty in working tree.
- `00:10` row1 360: rise pinned to 33863086 by 6-checkpoint bisect; attempt 2 on the cell-fill bound measured 24 better / 2 worse and was refused on 68+370 - reverted, finding committed. Next: bound at <=84 tw, then the residual 6.4-15.75 on 360 is a different construct.
- `00:21` attempt 1 on 360_restaurant_menu -> reverted (24/243 moved)
- `03:43` agent deployed: regression:price-list-2col-dense-right-aligned / A - which engine commit regressed price-list-2col-dense-right-aligned and can a mini
- `16:36` agent deployed: Explore: 33_sans bisect, 5b0480b29 then 6fc88ecea /  - 
- `16:54` attempt 1 on 00_page_count -> kept (92/243 moved)
- `17:47` attempt 1 on 35_four_typefaces_one_page -> reverted (0/1 moved)
- `17:48` attempt 1 on 33_sans_nondefault_body -> reverted (1/1 moved)
- `17:48` attempt 1 on 10_stamp_as_image -> reverted (1/1 moved)
- `19:04` attempt 3 on 35_four_typefaces_one_page -> reverted
- `20:06` agent deployed: eq-display-02 / A - which commit after 15 Nov moved 10_stamp_as_image
- `20:06` agent landed: Expl-01 /  -> FINDINGS/08DEC-RELAY-AGENT-B-EQ-DISPLAY-02-BISECT.md

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
