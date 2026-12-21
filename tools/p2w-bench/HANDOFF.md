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
| started | 07:03 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> 19 Dec relay: STAGE A, Google 3 refused / LO 0 refused, 244 of 244 current on 76ea28c21e01ef34. The blank last page is a trailing spacer: -6 pt gives Google 12->11 on both forms with LO unchanged; -2 pt is NOT enough. cantSplit is inert in Google. Prakashan loses 60% of its text inside Google's import - not a height defect.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 183 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| regrB-03 | regression:payslip-label-left-amount-right | B | audit the two-renderer geometry decomposition and name the w:before ea | 08:34 | 09:10 | running |  |
| Rese-01 | Research: analysed the first 10 open regression rows - REGRESSION-BRIEF.md, only 3 of 10 have a named engine commit |  |  | 10:31 |  | running |  |
| gene-01 | general-purpose: ranked the 9 candidate mechanisms for 362_price_list_dense's residual 7.67 pt; 3.18 measured as the spacer line term, 4.49 best explained by the r*size term on the flow lines - FINDINGS/20DEC-362-RESIDUAL-7.67-...-agent.md |  |  | 10:31 |  | running |  |
| gene-02 | general-purpose: diagnosed the postpass 30-point gap - page-fit.py shaves 328tw of w:trHeight and w:before, 5 of 244 documents, this one is page-fit-restore-cost.json's only entry - FINDINGS/20DEC-THE-POSTPASS-COSTS-...-fixer.md |  |  | 10:31 |  | running |  |
| 18_dA-02 | 18_d | A | read every finding on 18_displacement and 23_line_pitch and separate c | 11:43 | 11:04 | landed | tools/p2w-bench/FINDINGS/THE-SPACER-LINE-IS-CHARGED-170PC-AND-THE-21.6PC-LAW-IS-REFUTED-20DEC-fixer.md |
| 18_dB-02 | 18_d | B | decompose the residual on the 47 sole-18 documents into four shapes an | 11:50 | 12:15 | landed | tools/p2w-bench/FINDINGS/18-DISPLACEMENT-RESIDUAL-CLASSES-22-OF-47-ARE-A-PER-LINE-PITCH-SHORTFALL-20DEC-agent.md |
| geneA-01 | general-purpose | A | 18_displacement: partition the 217 into clusters by the spacing constr | 12:58 | 12:26 | landed | FINDINGS/20DEC-18DISPLACEMENT-THREE-CLUSTERS-PARTITION-217-agent.md |
| regrA-05 | regression:table-across-page-break-repeated-header | A | bisect 6179d975b on the four scans that refuse the table - two builds, | 15:21 | 15:05 | running |  |
| diagA-01 | diagnosis | A | locate and explain the 59_shape_anchor failure on the un-fitted bytes  | 16:24 | 16:10 | running |  |
| riskB-01 | risk-bound | B | render 18 documents in LibreOffice before and after the cellbox repair | 16:36 | 16:44 | running |  |
| regrExplore-01 | regression:table-across-page-break-repeated-header | Explore | is 18_displacement mispairing repeated text across pages, or is the dr | 18:34 | 18:30 | running |  |
| regrExplore-02 | regression:table-across-page-break-repeated-header | Explore | map all 185 pending rows by kind and failing check, and the past-attem | 18:34 | 18:28 | running |  |
| Expl-01 | regression:06_rect_paid_stamp_red_transparent | Explore | find the commit since 15 Nov that regressed this document, read its pe | 20:05 | 20:15 | done | FINDINGS/20DEC-ROW1-THE-10.66PT-ENTERS-ABOVE-THE-TABLE-IN-THREE-STEPS-20DEC-fixer.md |
| regrB-04 | regression:06_rect_paid_stamp_red_transparent | B | instrument spacing() on a build of this engine: print the box it compu | 20:17 | 20:20 | done | FINDINGS/20DEC-ROW1-THE-10.66PT-ENTERS-ABOVE-THE-TABLE-IN-THREE-STEPS-20DEC-fixer.md |
| regrB-05 | regression | B | history of the top five regression rows: what each attempt proved and  | 22:44 | 22:05 | running |  |
| writB-01 | writer | B | which sites a face-dependent line box would touch - found -Dp2w.autoEm | 22:44 | 22:30 | running |  |
| regrA-01 | regression:80_gstin_pan_cin_ifsc_table | A | independently re-measure the fill dose curve on a fresh clone and buil | 00:51 | 00:35 | running |  |
| regrB-06 | regression:14_stamp_chars_positioned_td | B | which construct makes LibreOffice render a rotated text box rotated | 00:51 | 01:20 | landed | FINDINGS/21DEC-THE-RUNG-LAW-IS-ONE-BUCKET-WRONG-AND-GOOGLE-SAYS-SO-21DEC-fixer.md |
| --ag-01 | --agent |  |  | 03:06 |  | running |  |
| --ag-02 | --agent |  |  | 03:06 |  | running |  |
| regrA-02 | regression:14_stamp_chars_positioned_td | A | measure whether a floating table (w:tblpPr) keeps its text and its pos | 04:35 | 04:30 | landed | FINDINGS/21DEC-THE-RUNG-LAW-IS-ONE-BUCKET-WRONG-AND-GOOGLE-SAYS-SO-21DEC-fixer.md |
| regrB-01 | regression:14_stamp_chars_positioned_td | B | independently recompute the per-band pixel breakdown of the row-1 docu | 04:35 | 04:33 | running |  |
| regr-01 | regrA-02: Google Drive probe of a wide single-cell floating table (w:tblpPr) - LibreOffice leg measured on 18 probe files: any width >= the label's natural width stops the wrap (0.5x wraps to 3 lines, 0.9x to 2), 1.5x keeps the float, 3x kills the float and renders inline 48pt off; Google leg NOT measured (Drive upload refused: the s3key must be minted in the sub-agent's own session) |  |  | 07:34 |  | running |  |
| regr-02 | regrC-01: asked to split the 47 one-check 18_displacement documents into mechanisms - returned no measurement, its sandbox had no copy of the repo or the store; the run did the analysis itself instead (FINDINGS/21DEC-18DISPLACEMENT-IS-47-DOCUMENTS-AND-74-PERCENT-ARE-A-ROW-HEIGHT-21DEC-fixer.md, tools/p2w-bench/18DEC-18dis-one-check-47.csv): 35 of the 47 carry a table and w:trHeight, 0 carry wps:txbx, med_dy +10.10 pt |  |  | 07:38 |  | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `18:33` attempt 5 on regression:table-across-page-break-repeated-header -> reverted (0/1 moved)
- `18:34` agent deployed: regression:table-across-page-break-repeated-header / Explore - is 18_displacement mispairing repeated text across pages, or is the drift real
- `18:34` agent deployed: regression:table-across-page-break-repeated-header / Explore - map all 185 pending rows by kind and failing check, and the past-attempt reasons
- `20:10` attempt 3 on regression:06_rect_paid_stamp_red_transparent -> lead (0/42 moved)
- `20:11` agent deployed: Explore /  - 
- `20:17` agent deployed: regression:06_rect_paid_stamp_red_transparent / B - instrument spacing() on a build of this engine: print the box it computes for th
- `21:30` attempt 1 on 06_rect_paid_stamp_red_transparent -> reverted (0/63 moved)
- `22:44` agent deployed: regression / B - history of the top five regression rows: what each attempt proved and what remai
- `22:44` agent deployed: writer / B - which sites a face-dependent line box would touch - found -Dp2w.autoEm, which ma
- `00:28` attempt 3 on regression:80_gstin_pan_cin_ifsc_table -> reverted (0/6 moved)
- `00:51` agent deployed: regression:80_gstin_pan_cin_ifsc_table / A - independently re-measure the fill dose curve on a fresh clone and build
- `00:51` agent deployed: regression:14_stamp_chars_positioned_td / B - which construct makes LibreOffice render a rotated text box rotated
- `03:02` attempt 2 on open:very-long-single-column-table -> reverted
- `03:06` agent deployed: --agent /  - 
- `03:06` agent deployed: --agent /  - 
- `03:11` attempt 3 on open:very-long-single-column-table -> reverted
- `04:11` attempt 1 on regression:14_stamp_chars_positioned_td -> lead
- `04:26` attempt 2 on regression:14_stamp_chars_positioned_td -> reverted
- `04:35` agent deployed: regression:14_stamp_chars_positioned_td / A - measure whether a floating table (w:tblpPr) keeps its text and its position in G
- `04:35` agent deployed: regression:14_stamp_chars_positioned_td / B - independently recompute the per-band pixel breakdown of the row-1 document and t
- `04:35` agent landed: regression:14_stamp_chars_positioned_td / A -> FINDINGS/21DEC-THE-RUNG-LAW-IS-ONE-BUCKET-WRONG-AND-GOOGLE-SAYS-SO-21DEC-fixer.md
- `04:35` agent landed: regression:14_stamp_chars_positioned_td / B -> FINDINGS/21DEC-THE-RUNG-LAW-IS-ONE-BUCKET-WRONG-AND-GOOGLE-SAYS-SO-21DEC-fixer.md
- `07:32` attempt 5 on regression:14_stamp_chars_positioned_td -> reverted (13/21 moved)
- `07:34` agent deployed: regrA-02: Google Drive probe of a wide single-cell floating table (w:tblpPr) - LibreOffice leg measured on 18 probe files: any width >= the label's natural width stops the wrap (0.5x wraps to 3 lines, 0.9x to 2), 1.5x keeps the float, 3x kills the float and renders inline 48pt off; Google leg NOT measured (Drive upload refused: the s3key must be minted in the sub-agent's own session) /  - 
- `07:38` agent deployed: regrC-01: asked to split the 47 one-check 18_displacement documents into mechanisms - returned no measurement, its sandbox had no copy of the repo or the store; the run did the analysis itself instead (FINDINGS/21DEC-18DISPLACEMENT-IS-47-DOCUMENTS-AND-74-PERCENT-ARE-A-ROW-HEIGHT-21DEC-fixer.md, tools/p2w-bench/18DEC-18dis-one-check-47.csv): 35 of the 47 carry a table and w:trHeight, 0 carry wps:txbx, med_dy +10.10 pt /  - 

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
