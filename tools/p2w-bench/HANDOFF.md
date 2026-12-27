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
| started | 17:03 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> STAGE B: google refused 0 of 244, libreoffice refused 0 of 244, snapshot 68 frozen / 7 still open (column, encoding, field, font, table, image, stamp). Google clean 28 of 244, LibreOffice clean 75 of 244, .txt 242 of 244. This slot: defect-group-big:encoding attempt 5/10 REVERTED - the t08 cell reader (_t08_txt_seq, baseline-gated) rescored 244 .txt: 0 newly clean, 3 newly failing t08_line_order (315_gazette_notification, magazine-2col-pullquote-spanning, report-2col-table-spanning-both-columns), so the population drop attempt 4 was refused on is NOT a reader bug - the inversions are real. Do not rebuild that reader. Next: any of the 7 frozen rows by name; ~35 attempts of attempt-limit work remain. Engine 658d89848a3cca19 unchanged; regress PASS; selfcheck clean.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 132 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B: 7 frozen rows still open. Take defect-group-big:table (5/10, nearest the limit) or defect-group-big:column/encoding/field/font (3/10 each). NOTE from 26 Dec attempt 10: the page's own measured flow (ctx.measuring pass, needTw/writtenTw vs pageBudgetTw) is the one quantity that separated the hoist's refusing page; no box predicate did (attempts 7-9). The hoist arm is now SKIPPED at 10/10 - do not re-open it without a new mechanism.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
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
| defeA-06 | defect-group-big:table | A | is there a landable variant of the page-reader correction (band test s | 08:05 | 08:50 | running |  |
| defeB-06 | defect-group-big:font | B | blast radius of the per-span w:sz lever in cellParaXml - 10 docs / 106 | 08:05 | 08:58 | running |  |
| coluA-01 | column | A | falsify the n=2 face-group relaxation: does it excuse a column that ge | 11:20 | 10:20 | landed | RISKY, not refuted: the three clearances (301/326/373) are corroborated by the LO control, but at n=2 med=rr[1]=max(r0,r1) makes abs(r0-med)=0 and the predicted edge collapse onto the render's own edge; concrete counterexample shows a 45pt-narrow column clearing. Prescribed the two-pair agreement test (rr[1]-rr[0] <= SUBST_SPREAD, midpoint) which this run adopted. |
| coluB-01 | column | B | next untried arm after attempt 7, and is there any untried engine leve | 11:20 | 11:20 | landed | column next arm: drop the +-10pt y window in _subst_explains pairing (verify_google.py:3138), exact-text pairs at any baseline distance; untried (attempts 5-7 went around the window). font: no lever left - 3 engine-fault docs are the Tf-vs-drawn-size field already reverted twice, 6 are renderer-fault (text inside w:txbxContent dropped by Google). |
| defeA-07 | defect-group-big:column | A | next untried arm after attempt 7 and whether any engine lever is left | 12:45 | 12:10 | landed | tools/p2w-bench/FINDINGS/27DEC-COLUMN-NEXT-ARM-AFTER-ATTEMPT-7-27DEC-agent.md |
| defeB-07 | defect-group-big:table | B | is any remaining table-check failure a provable checker false positive | 12:45 | 12:10 | landed | tools/p2w-bench/FINDINGS/27DEC-TABLE-NEXT-ARM-AFTER-ATTEMPT-8-27DEC-agent.md |
| clas60page-01-01 | class | 60page-01 | 60_page_border: Google failures are the 47 anchored text boxes (53 cha | 14:07 | 13:25 | running |  |
| clas326slab-01-01 | class | 326slab-01 | where the ruled pass loses the 326 slab lattice: PdfToWord.java:9087 w | 14:07 | 14:10 | running |  |
| fontA-01 | font | A | is the near-half-point glyph size truncated by halfPointsDown and what | 15:51 | Prakashan only: engine holds 15.999756 for a page that drew 16.0 (Tf 21.333008 under 0.75 cm); 1 of 244 docx moves; 10_font_sizes would go common 10 -> 13 of need 12 | running |  |
| coluB-02 | column | B | is the 22-document over leg of 60_text_column_right_edge a true overru | 15:51 | false positive on eq-display-02 (source column edge is a heading, not the column) and 600 (page draws an annotation the text layer lacks); eq-inline-01 is a TRUE overrun; arm: source-side gutter split at max(2.0, 0.5*span size) clears 60 on 2 docs, 0 lost | landed | FINDINGS/27DEC-coluB-03-CHECK60-GUTTER-SPLIT-FALSIFIED-SOURCE-SELF-PAIR-11-OF-24-27DEC-agent.md |
| coluB-03 | column | B | falsify the check-60 source-side gutter split: can it excuse a genuine | 17:53 | read-only audit | running |  |
| fielB-01 | field | B | is there any untried lever left in defect-group-big:field or is the ro | 17:54 | read-only audit | landed | FINDINGS/27DEC-fieldB-04-DEFECT-GROUP-BIG-FIELD-HAS-NO-LEVER-ATTEMPT-LIMIT-WORK-27DEC-agent.md |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `06:07` agent deployed: defect-group-big:font / 10_font_sizes - which sizes are missing on the 10 10_font_sizes docs and is there an untried eng
- `06:07` agent landed: defe60 leg-01 /  -> FINDINGS/27DEC-AGENT-COLUMN-60-FAILING-LEG-UNDER-IS-THE-SUBSTITUTED-FACE-NO-UNTRIED-LEVER-27DEC-agent.md
- `06:07` agent landed: defe10_font_sizes-01 /  -> FINDINGS/27DEC-AGENT-FONT-10-FONT-SIZES-MISSING-SETS-ENGINE-AND-RENDERER-NO-UNTRIED-LEVER-27DEC-agent.md
- `07:26` attempt 6 on defect-group-big:column -> kept (7/244 moved)
- `07:56` attempt 8 on defect-group-big:table -> kept (1/244 moved)
- `08:05` agent deployed: defect-group-big:table / A - is there a landable variant of the page-reader correction (band test scoped to 6
- `08:05` agent deployed: defect-group-big:font / B - blast radius of the per-span w:sz lever in cellParaXml - 10 docs / 106 lines, cl
- `08:49` attempt 4 on defect-group-big:font -> kept (4/244 moved)
- `11:20` agent deployed: column / A - falsify the n=2 face-group relaxation: does it excuse a column that genuinely mo
- `11:20` agent deployed: column / B - next untried arm after attempt 7, and is there any untried engine lever left on 
- `11:21` agent landed: coluA-01 /  -> RISKY, not refuted: the three clearances (301/326/373) are corroborated by the LO control, but at n=2 med=rr[1]=max(r0,r1) makes abs(r0-med)=0 and the predicted edge collapse onto the render's own edge; concrete counterexample shows a 45pt-narrow column clearing. Prescribed the two-pair agreement test (rr[1]-rr[0] <= SUBST_SPREAD, midpoint) which this run adopted.
- `11:21` agent landed: coluB-01 /  -> column next arm: drop the +-10pt y window in _subst_explains pairing (verify_google.py:3138), exact-text pairs at any baseline distance; untried (attempts 5-7 went around the window). font: no lever left - 3 engine-fault docs are the Tf-vs-drawn-size field already reverted twice, 6 are renderer-fault (text inside w:txbxContent dropped by Google).
- `12:45` agent deployed: defect-group-big:column / A - next untried arm after attempt 7 and whether any engine lever is left
- `12:45` agent deployed: defect-group-big:table / B - is any remaining table-check failure a provable checker false positive, and what
- `12:45` agent landed: defeA-07 /  -> tools/p2w-bench/FINDINGS/27DEC-COLUMN-NEXT-ARM-AFTER-ATTEMPT-7-27DEC-agent.md
- `12:45` agent landed: defeB-07 /  -> tools/p2w-bench/FINDINGS/27DEC-TABLE-NEXT-ARM-AFTER-ATTEMPT-8-27DEC-agent.md
- `14:07` agent deployed: class / 60page-01 - 60_page_border: Google failures are the 47 anchored text boxes (53 chars); capti
- `14:07` agent deployed: class / 326slab-01 - where the ruled pass loses the 326 slab lattice: PdfToWord.java:9087 word-cut gu
- `15:51` agent deployed: font / A - is the near-half-point glyph size truncated by halfPointsDown and what is the bl
- `15:51` agent deployed: column / B - is the 22-document over leg of 60_text_column_right_edge a true overrun or a sho
- `17:49` attempt 9 on defect-group-big:column -> kept (2/244 moved)
- `17:53` agent deployed: column / B - falsify the check-60 source-side gutter split: can it excuse a genuine column ov
- `17:54` agent deployed: field / B - is there any untried lever left in defect-group-big:field or is the row attempt-
- `17:54` agent landed: column / B -> FINDINGS/27DEC-coluB-03-CHECK60-GUTTER-SPLIT-FALSIFIED-SOURCE-SELF-PAIR-11-OF-24-27DEC-agent.md
- `17:54` agent landed: field / B -> FINDINGS/27DEC-fieldB-04-DEFECT-GROUP-BIG-FIELD-HAS-NO-LEVER-ATTEMPT-LIMIT-WORK-27DEC-agent.md

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
