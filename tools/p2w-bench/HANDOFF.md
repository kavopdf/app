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
| started | 16:03 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> 19 Dec relay: STAGE A, Google 3 refused / LO 0 refused, 244 of 244 current on 76ea28c21e01ef34. The blank last page is a trailing spacer: -6 pt gives Google 12->11 on both forms with LO unchanged; -2 pt is NOT enough. cantSplit is inert in Google. Prakashan loses 60% of its text inside Google's import - not a height defect.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 184 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| cach-01 | cache-key blast radius: a full 244 conversion through the real path moves exactly 2 documents (the two the gate restores); convert_one's _side NameError; _page_fit not idempotent; 246 s per full conversion at -j2 |  |  | 19:22 |  | running |  |
| fres-01 | fresh-pod table mismatch: not a pod artifact - the three documents are the page-fit post-pass, and the committed table's numbers for them are 15 Nov bytes |  |  | 19:22 |  | running |  |
| explAUDIT-01 | explore | AUDIT | is a byte-proof carry of the 17dec Google page count onto this engine  | 20:24 | 14:32 | running |  |
| explGATE-01 | explore | GATE | what do pending.py 196 and classpick.py 48 each count, and does regres | 20:24 | 14:40 | running |  |
| regrA-01 | regression:gst-invoice-multipage-item-table | A | the rewrite trigger's googleExtraTw charge on a table page - measured  | 21:38 | 21:40 | running |  |
| pipeB-01 | pipeline | B | sweep tools/p2w-bench for numbers printed against the wrong population | 21:38 | 21:41 | running |  |
| regrgeneral-purpose-01 | regression:mutual-fund-statement | general-purpose | fit the per-line Google charge against displacement.med_dy for all 244 | 02:36 | 02:29 | running |  |
| regrgeneral-purpose-02 | regression:mutual-fund-statement | general-purpose | split the 86 regression rows into document damage, instrument drift an | 02:43 | 02:38 | running |  |
| 18_dA-01 | 18_displacement | A | decompose the residual after the table row pitch is corrected, from th | 03:18 | 03:52 | running |  |
| 18_dB-01 | 18_displacement | B | read DocxWriter.java and price the w:after row-height arm, with line n | 03:18 | 03:56 | running |  |
| regrA-02 | regression:mutual-fund-statement | A | which commit made this document worse and is it a real engine regressi | 04:38 | 04:21 | running |  |
| regrB-01 | regression:mutual-fund-statement | B | how do the 194 pending rows break down and are the debt justifications | 04:38 | 04:22 | running |  |
| regrA-03 | regression:payslip-label-left-amount-right | A | independent audit of this run's arithmetic on the foot band - killed t | 05:33 | 05:55 | landed | FINDINGS/20DEC-ROW1-THE-FOOT-BAND-IS-GREY-AND-INVISIBLE-TO-THE-METRIC-20DEC-relay.md |
| regrB-02 | regression:payslip-label-left-amount-right | B | charge model vs source anchor - named the anchor arm and the one probe | 05:33 | 05:56 | landed | FINDINGS/20DEC-ROW1-THE-FOOT-BAND-IS-GREY-AND-INVISIBLE-TO-THE-METRIC-20DEC-relay.md |
| regrA-04 | regression:payslip-label-left-amount-right | A | audit the metric arithmetic: grey ink, the 2.40 pt tolerance, and whet | 08:34 | 09:10 | running |  |
| regrB-03 | regression:payslip-label-left-amount-right | B | audit the two-renderer geometry decomposition and name the w:before ea | 08:34 | 09:10 | running |  |
| Rese-01 | Research: analysed the first 10 open regression rows - REGRESSION-BRIEF.md, only 3 of 10 have a named engine commit |  |  | 10:31 |  | running |  |
| gene-01 | general-purpose: ranked the 9 candidate mechanisms for 362_price_list_dense's residual 7.67 pt; 3.18 measured as the spacer line term, 4.49 best explained by the r*size term on the flow lines - FINDINGS/20DEC-362-RESIDUAL-7.67-...-agent.md |  |  | 10:31 |  | running |  |
| gene-02 | general-purpose: diagnosed the postpass 30-point gap - page-fit.py shaves 328tw of w:trHeight and w:before, 5 of 244 documents, this one is page-fit-restore-cost.json's only entry - FINDINGS/20DEC-THE-POSTPASS-COSTS-...-fixer.md |  |  | 10:31 |  | running |  |
| 18_dA-02 | 18_d | A | read every finding on 18_displacement and 23_line_pitch and separate c | 11:43 | 11:04 | landed | tools/p2w-bench/FINDINGS/THE-SPACER-LINE-IS-CHARGED-170PC-AND-THE-21.6PC-LAW-IS-REFUTED-20DEC-fixer.md |
| 18_dB-02 | 18_d | B | decompose the residual on the 47 sole-18 documents into four shapes an | 11:50 | 12:15 | landed | tools/p2w-bench/FINDINGS/18-DISPLACEMENT-RESIDUAL-CLASSES-22-OF-47-ARE-A-PER-LINE-PITCH-SHORTFALL-20DEC-agent.md |
| geneA-01 | general-purpose | A | 18_displacement: partition the 217 into clusters by the spacing constr | 12:58 | 12:26 | landed | FINDINGS/20DEC-18DISPLACEMENT-THREE-CLUSTERS-PARTITION-217-agent.md |
| regrA-05 | regression:table-across-page-break-repeated-header | A | bisect 6179d975b on the four scans that refuse the table - two builds, | 15:21 | 15:05 | running |  |
| diagA-01 | diagnosis | A | locate and explain the 59_shape_anchor failure on the un-fitted bytes  | 16:24 | 16:10 | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `05:33` agent deployed: regression:payslip-label-left-amount-right / A - independent audit of this run's arithmetic on the foot band - killed the slack b
- `05:33` agent deployed: regression:payslip-label-left-amount-right / B - charge model vs source anchor - named the anchor arm and the one probe that deci
- `05:35` attempt 4 on regression:payslip-label-left-amount-right -> reverted (0/38 moved)
- `08:30` attempt 4 on regression:payslip-label-left-amount-right -> reverted (0/38 moved)
- `08:34` agent deployed: regression:payslip-label-left-amount-right / A - audit the metric arithmetic: grey ink, the 2.40 pt tolerance, and whether a metr
- `08:34` agent deployed: regression:payslip-label-left-amount-right / B - audit the two-renderer geometry decomposition and name the w:before each rendere
- `08:34` agent landed: regression:payslip-label-left-amount-right / A -> FINDINGS/20DEC-ROW1-THE-FOOT-BAND-IS-GREY-AND-INVISIBLE-TO-THE-METRIC-20DEC-relay.md
- `08:34` agent landed: regression:payslip-label-left-amount-right / B -> FINDINGS/20DEC-ROW1-THE-FOOT-BAND-IS-GREY-AND-INVISIBLE-TO-THE-METRIC-20DEC-relay.md
- `10:04` attempt 24 on 18_displacement -> kept (1/56 moved)
- `10:31` agent deployed: Research: analysed the first 10 open regression rows - REGRESSION-BRIEF.md, only 3 of 10 have a named engine commit /  - 
- `10:31` agent deployed: general-purpose: ranked the 9 candidate mechanisms for 362_price_list_dense's residual 7.67 pt; 3.18 measured as the spacer line term, 4.49 best explained by the r*size term on the flow lines - FINDINGS/20DEC-362-RESIDUAL-7.67-...-agent.md /  - 
- `10:31` agent deployed: general-purpose: diagnosed the postpass 30-point gap - page-fit.py shaves 328tw of w:trHeight and w:before, 5 of 244 documents, this one is page-fit-restore-cost.json's only entry - FINDINGS/20DEC-THE-POSTPASS-COSTS-...-fixer.md /  - 
- `11:34` attempt 26 on 18_displacement -> reverted
- `11:43` agent deployed: 18_d / A - read every finding on 18_displacement and 23_line_pitch and separate closed arms
- `11:43` agent landed: 18_d / A -> tools/p2w-bench/FINDINGS/THE-SPACER-LINE-IS-CHARGED-170PC-AND-THE-21.6PC-LAW-IS-REFUTED-20DEC-fixer.md
- `11:50` agent deployed: 18_d / B - decompose the residual on the 47 sole-18 documents into four shapes and name the
- `11:50` agent landed: 18_d / B -> tools/p2w-bench/FINDINGS/18-DISPLACEMENT-RESIDUAL-CLASSES-22-OF-47-ARE-A-PER-LINE-PITCH-SHORTFALL-20DEC-agent.md
- `11:51` attempt 26 on 18_displacement -> reverted
- `11:51` attempt 27 on 18_displacement -> reverted
- `11:51` attempt 28 on 18_displacement -> reverted
- `12:58` agent deployed: general-purpose / A - 18_displacement: partition the 217 into clusters by the spacing construct each o
- `12:58` agent landed: general-purpose / A -> FINDINGS/20DEC-18DISPLACEMENT-THREE-CLUSTERS-PARTITION-217-agent.md
- `15:07` attempt 1 on regression:table-across-page-break-repeated-header -> reverted (0/1 moved)
- `15:21` agent deployed: regression:table-across-page-break-repeated-header / A - bisect 6179d975b on the four scans that refuse the table - two builds, four docu
- `16:24` agent deployed: diagnosis / A - locate and explain the 59_shape_anchor failure on the un-fitted bytes of table-a

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
