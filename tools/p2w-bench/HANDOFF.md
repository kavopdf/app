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
| started | 06:17 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> STAGE B: google refused 0 of 244, libreoffice refused 0 of 244, snapshot 68 frozen / 7 still open (column, encoding, field, font, table, image, stamp). Google clean 28 of 244, LibreOffice clean 75 of 244, .txt 242 of 244. This slot: defect-group-big:encoding attempt 5/10 REVERTED - the t08 cell reader (_t08_txt_seq, baseline-gated) rescored 244 .txt: 0 newly clean, 3 newly failing t08_line_order (315_gazette_notification, magazine-2col-pullquote-spanning, report-2col-table-spanning-both-columns), so the population drop attempt 4 was refused on is NOT a reader bug - the inversions are real. Do not rebuild that reader. Next: any of the 7 frozen rows by name; ~35 attempts of attempt-limit work remain. Engine 658d89848a3cca19 unchanged; regress PASS; selfcheck clean.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 135 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B: 7 frozen rows still open. Take defect-group-big:table (5/10, nearest the limit) or defect-group-big:column/encoding/field/font (3/10 each). NOTE from 26 Dec attempt 10: the page's own measured flow (ctx.measuring pass, needTw/writtenTw vs pageBudgetTw) is the one quantity that separated the hoist's refusing page; no box predicate did (attempts 7-9). The hoist arm is now SKIPPED at 10/10 - do not re-open it without a new mechanism.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| char44audit-01 | chars-missing | 44 single-page audit | what fails 44_header_footer on the 13 single-page documents of the 29 | 05:33 | dropped clause, footPart already runs, txbx hoist named | landed | FINDINGS/26DEC-44-HEADER-FOOTER-THE-13-SINGLE-PAGE-DOCS-FAIL-THE-DROPPED-CLAUSE-26DEC-agent.md |
| chartxbxhoist-01 | chars-missing | txbx hoist scope | is a scoped wps:txbx text hoist an untried evidence-backed arm | 05:33 | yes - 07DEC patch applies at HEAD, stamp flag + single-line scope untried | landed | FINDINGS/26DEC-TXBX-HOIST-SCOPED-IS-THE-UNTRIED-ARM-FOR-CHARS-MISSING-26DEC-agent.md |
| charA-01 | chars-missing | A | is there one guard (page-slack gate and/or placement guard) that makes | 12:26 | 12:10 | landed | FINDINGS/26DEC-charsmissing-attempt-7-guard-read-agent.md |
| encoB-01 | encoding | B | is the /ActualText census rewrite one change to verify_txt.py, and is  | 12:26 | 12:10 | landed | FINDINGS/26DEC-encoding-actualtext-insertion-rule-agent.md |
| frozA-01 | frozen-rows | A | is any of the 11 frozen rows closable without an engine build or a Goo | 13:14 | 13:03 | landed | FINDINGS/frozA-01-26DEC-CLOSABILITY-ELEVEN-FROZEN-ROWS-NO-MEASUREMENT-ROUTE-EXCEPT-BOOKKEEPING-agent.md |
| tallB-01 | tally | B | does any tool read an attempt tally from one ledger key instead of the | 13:14 | 13:03 | landed | FINDINGS/tallB-01-26DEC-SPLIT-KEY-ATTEMPT-TALLY-AUDIT-ONE-LIVE-DEFECT-AT-PENDING-2137-agent.md |
| defecolourA-01 | defect-group:colour | colourA | why share@5 rose after the per-baseline colour pick, and a narrower ru | 15:29 | 15:20 | landed | tools/p2w-bench/FINDINGS/26DEC-COLOUR-ATTEMPT-5-THE-1PT-MARK-SEPARATION-LANDS-AND-THE-RATCHET-PASSES-26DEC-fixer.md |
| defestampA-01 | defect-group-big:stamp | stampA | what a landable rotation arm for 35_rotation would look like | 15:30 | 15:26 | landed | tools/p2w-bench/FINDINGS/26DEC-STAMP-ROT-ONLY-ARM-MEASURED-LO-NEUTRAL-GOOGLE-UNMEASURED-26DEC-fixer.md |
| defeA-05 | defect-group-big:stamp | A | which of the 9 open frozen rows closes by a measurement already in the | 17:32 | 17:20 | landed | defeA-05-26DEC-WHICH-FROZEN-ROW-CLOSES-BY-MEASUREMENT-26DEC-agent.md |
| defeB-01 | defect-group-big:stamp | B | is the split-anchor stamp arm sound: 35_rotation, LO text, Google risk | 17:32 | 17:35 | landed | defeB-01-26DEC-IS-THE-SPLIT-ANCHOR-STAMP-ARM-SOUND-26DEC-agent.md |
| encoA-01 | encoding | A | which clause of 13_text_colours fires on the Prakashan dropRetellings  | 18:23 | 18:40 | landed |  |
| regrB-01 | regress | B | does regress.py --check catch a moved document that loses a Google che | 18:23 | 19:15 | landed |  |
| defeA-01 | defect-group-big:margin | A | is there ONE untried evidence-backed engine lever for 47_margins on th | 20:34 | no - all 42 Google 47_margins failures also fail 18_displacement or 43_within_10pt_x; only untouched construct is the off-centre centred line | landed | FINDINGS/26DEC-AGENT-MARGIN-NEXT-LEVER-THE-LEVER-SPACE-IS-CLOSED-26DEC-agent.md |
| defeB-02 | defect-group-big:chars-missing | B | which open frozen row has an untried lever, and does any row close by  | 20:34 | chars-missing is the only row with an untried engine lever (per-line placement test in the hoist flush); no row closes by measurement; stamp NOT closable on the gate's rules | landed | FINDINGS/26DEC-AGENT-FROZEN-ROWS-NEXT-ATTEMPT-AND-CLOSABILITY-26DEC-agent.md |
| defeA-02 | defect-group-big:chars-missing | A | which box predicate separates the 3 hoist page-count refusers | 22:29 | 22:05 | landed | FINDINGS/26DEC-agent-HOIST-REFUSER-DISCRIMINATOR-26DEC-agent.md |
| defeB-03 | defect-group-big:table | B | rank the 7 remaining frozen rows by untried engine lever | 22:29 | 22:40 | landed | FINDINGS/26DEC-agent-ROW-RANK-7-FROZEN-ROWS-26DEC-agent.md |
| defeA-03 | defect-group-big:encoding | A | is the t08 partner-population rule a false refusal and what is the nar | 00:22 | 18:37 | landed | FINDINGS/defeA-03-26DEC-T08-POPULATION-RULE-IS-A-FALSE-REFUSAL-AND-THE-PIECES-READER-IS-REFUTED-26DEC-agent.md |
| defeB-04 | defect-group-big:encoding | B | design a narrow t08 rule that sees a row line's cells without inventin | 00:22 | 18:37 | landed | FINDINGS/defeB-04-26DEC-T08-ROW-CELL-BASELINE-PREDICATE-26DEC-agent.md |
| defeA-04 | defect-group-big:table | A | is the 64/65 failure on 75_merged_header_cell_three_columns a false po | 02:15 | yes/no + exact change | landed | FINDINGS/27DEC-tableA-IS-THE-64-65-TABLE-FAILURE-A-FALSE-POSITIVE-65-YES-64-NO-AND-NO-MEASURER-ONLY-FIX-27DEC-agent.md |
| defeB-05 | defect-group-big:stamp | B | is the share@5 refusal of the rot-only stamp arm a true visual regress | 02:15 | true/false + variant | landed | FINDINGS/27DEC-stampB-THE-SHARE5-REFUSAL-IS-A-TRUE-REGRESSION-AND-NO-LANDABLE-STAMP-VARIANT-27DEC-agent.md |
| stamA-01 | stamp | A | does anchorShape put the rotation centre on frame.cx,frame.cy and can  | 04:11 | 04:20 | running |  |
| stamB-01 | stamp | B | how does LibreOffice place the glyphs of a wps:wsp text box carrying a | 04:11 | 04:35 | running |  |
| defe60 leg-01 | defect-group-big:column | 60 leg | which leg of 60 fires on the 7 two-fail docs and is there an untried e | 06:07 | 05:40 | landed | FINDINGS/27DEC-AGENT-COLUMN-60-FAILING-LEG-UNDER-IS-THE-SUBSTITUTED-FACE-NO-UNTRIED-LEVER-27DEC-agent.md |
| defe10_font_sizes-01 | defect-group-big:font | 10_font_sizes | which sizes are missing on the 10 10_font_sizes docs and is there an u | 06:07 | 05:55 | landed | FINDINGS/27DEC-AGENT-FONT-10-FONT-SIZES-MISSING-SETS-ENGINE-AND-RENDERER-NO-UNTRIED-LEVER-27DEC-agent.md |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `20:34` agent deployed: defect-group-big:margin / A - is there ONE untried evidence-backed engine lever for 47_margins on this row
- `20:34` agent deployed: defect-group-big:chars-missing / B - which open frozen row has an untried lever, and does any row close by measuremen
- `20:35` agent landed: defect-group-big:margin / A -> FINDINGS/26DEC-AGENT-MARGIN-NEXT-LEVER-THE-LEVER-SPACE-IS-CLOSED-26DEC-agent.md
- `20:35` agent landed: defect-group-big:chars-missing / B -> FINDINGS/26DEC-AGENT-FROZEN-ROWS-NEXT-ATTEMPT-AND-CLOSABILITY-26DEC-agent.md
- `20:35` agent landed: defeB-02 /  -> FINDINGS/26DEC-AGENT-FROZEN-ROWS-NEXT-ATTEMPT-AND-CLOSABILITY-26DEC-agent.md
- `22:28` agent landed: defect-group-big:chars-missing / hoist refuser discriminator -> FINDINGS/26DEC-agent-HOIST-REFUSER-DISCRIMINATOR-26DEC-agent.md (no box predicate separates the 3 refusers; Prakashan page 10 = 15252 tw HEAD -> 17446 with the hoist vs 16836 budget)
- `22:28` agent landed: 7 frozen rows / row rank -> FINDINGS/26DEC-agent-ROW-RANK-7-FROZEN-ROWS-26DEC-agent.md (NO untried engine lever recorded for any of the 7: encoding 3/10, table 5/10, stamp 4/10, column 3/10, font 3/10, field 3/10, image 2/6; closing them is now attempt-limit work, ~40 attempts at 1 per run)
- `22:29` agent deployed: defect-group-big:chars-missing / A - which box predicate separates the 3 hoist page-count refusers
- `22:29` agent deployed: defect-group-big:table / B - rank the 7 remaining frozen rows by untried engine lever
- `22:30` agent landed: defeA-02 /  -> FINDINGS/26DEC-agent-HOIST-REFUSER-DISCRIMINATOR-26DEC-agent.md
- `22:30` agent landed: defeB-03 /  -> FINDINGS/26DEC-agent-ROW-RANK-7-FROZEN-ROWS-26DEC-agent.md
- `00:22` agent deployed: defect-group-big:encoding / A - is the t08 partner-population rule a false refusal and what is the narrowest non
- `00:22` agent deployed: defect-group-big:encoding / B - design a narrow t08 rule that sees a row line's cells without inventing an inver
- `00:22` agent landed: defect-group-big:encoding / A -> tools/p2w-bench/FINDINGS/26DEC-AGENT-T08-POPULATION-RULE-IS-A-FALSE-REFUSAL-AND-THE-PIECES-READER-IS-REFUTED-26DEC-agent.md
- `00:23` agent landed: defect-group-big:encoding / B -> tools/p2w-bench/FINDINGS/26DEC-AGENT-T08-ROW-CELL-BASELINE-PREDICATE-26DEC-agent.md
- `02:15` agent deployed: defect-group-big:table / A - is the 64/65 failure on 75_merged_header_cell_three_columns a false positive of 
- `02:15` agent deployed: defect-group-big:stamp / B - is the share@5 refusal of the rot-only stamp arm a true visual regression and is
- `02:15` agent landed: defeA-04 /  -> FINDINGS/27DEC-tableA-IS-THE-64-65-TABLE-FAILURE-A-FALSE-POSITIVE-65-YES-64-NO-AND-NO-MEASURER-ONLY-FIX-27DEC-agent.md
- `02:15` agent landed: defeB-05 /  -> FINDINGS/27DEC-stampB-THE-SHARE5-REFUSAL-IS-A-TRUE-REGRESSION-AND-NO-LANDABLE-STAMP-VARIANT-27DEC-agent.md
- `04:11` agent deployed: stamp / A - does anchorShape put the rotation centre on frame.cx,frame.cy and can the symmet
- `04:11` agent deployed: stamp / B - how does LibreOffice place the glyphs of a wps:wsp text box carrying a:xfrm rot,
- `06:07` agent deployed: defect-group-big:column / 60 leg - which leg of 60 fires on the 7 two-fail docs and is there an untried engine leve
- `06:07` agent deployed: defect-group-big:font / 10_font_sizes - which sizes are missing on the 10 10_font_sizes docs and is there an untried eng
- `06:07` agent landed: defe60 leg-01 /  -> FINDINGS/27DEC-AGENT-COLUMN-60-FAILING-LEG-UNDER-IS-THE-SUBSTITUTED-FACE-NO-UNTRIED-LEVER-27DEC-agent.md
- `06:07` agent landed: defe10_font_sizes-01 /  -> FINDINGS/27DEC-AGENT-FONT-10-FONT-SIZES-MISSING-SETS-ENGINE-AND-RENDERER-NO-UNTRIED-LEVER-27DEC-agent.md

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
