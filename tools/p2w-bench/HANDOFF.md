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
| started | 03:05 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> 19 Dec relay: STAGE A, Google 3 refused / LO 0 refused, 244 of 244 current on 76ea28c21e01ef34. The blank last page is a trailing spacer: -6 pt gives Google 12->11 on both forms with LO unchanged; -2 pt is NOT enough. cantSplit is inert in Google. Prakashan loses 60% of its text inside Google's import - not a height defect.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 178 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| --ag-02 | --agent |  |  | 03:06 |  | running |  |
| regrA-02 | regression:14_stamp_chars_positioned_td | A | measure whether a floating table (w:tblpPr) keeps its text and its pos | 04:35 | 04:30 | landed | FINDINGS/21DEC-THE-RUNG-LAW-IS-ONE-BUCKET-WRONG-AND-GOOGLE-SAYS-SO-21DEC-fixer.md |
| regrB-01 | regression:14_stamp_chars_positioned_td | B | independently recompute the per-band pixel breakdown of the row-1 docu | 04:35 | 04:33 | running |  |
| regr-01 | regrA-02: Google Drive probe of a wide single-cell floating table (w:tblpPr) - LibreOffice leg measured on 18 probe files: any width >= the label's natural width stops the wrap (0.5x wraps to 3 lines, 0.9x to 2), 1.5x keeps the float, 3x kills the float and renders inline 48pt off; Google leg NOT measured (Drive upload refused: the s3key must be minted in the sub-agent's own session) |  |  | 07:34 |  | running |  |
| regr-02 | regrC-01: asked to split the 47 one-check 18_displacement documents into mechanisms - returned no measurement, its sandbox had no copy of the repo or the store; the run did the analysis itself instead (FINDINGS/21DEC-18DISPLACEMENT-IS-47-DOCUMENTS-AND-74-PERCENT-ARE-A-ROW-HEIGHT-21DEC-fixer.md, tools/p2w-bench/18DEC-18dis-one-check-47.csv): 35 of the 47 carry a table and w:trHeight, 0 carry wps:txbx, med_dy +10.10 pt |  |  | 07:38 |  | running |  |
| debtA-01 | debt | A | read the 20DEC debt finding and bisect which of a0fb1c6ac/edb810976/25 | 08:31 | 09:02 | running |  |
| 18_dB-01 | 18_dis | B | asked for the construct gate the reverted spacer arm needs: is there a | 08:40 | 10:30 | running |  |
| 075p-01 | 075pt ramp survey (Explore): 9 of 244 documents show a constant 0.75 pt row step, 31 show sub-point row drift, so a grid-snapped trHeight can help at most those 9 |  |  | 09:43 |  | running |  |
| OCR -01 | OCR sidecar diagnosis (Explore): the 8 scans build empty because tesserocr is not provisioned on the --ensure path; exact fix at corpus-convert.py:1056 |  |  | 09:43 |  | running |  |
| corpA-01 | corpus-build | A | how to build the converted corpus on a fresh pod: fetch, engine, conve | 12:27 | 11:55 | landed | FINDINGS/21DEC-60-TEXT-COLUMN-RIGHT-EDGE-IS-A-HALF-POINT-FONT-SIZE-QUANTISATION-21DEC-agent.md |
| 60_cB-01 | 60_colright | B | measure why the Google render's left text column is 13.8 pt narrower t | 12:31 | 12:20 | landed | FINDINGS/21DEC-60-TEXT-COLUMN-RIGHT-EDGE-IS-A-HALF-POINT-FONT-SIZE-QUANTISATION-21DEC-agent.md |
| 18_dExplore-01 | 18_displacement | Explore | where the residual displacement sits on three of the 47 after the rowg | 13:40 | 13:20 | running |  |
| 18_dExplore-02 | 18_displacement | Explore | rank all 47 by how far each is from passing 18_displacement, and name  | 13:40 | 13:25 | running |  |
| acco-01 | account-form-size |  |  | 14:50 |  | running |  |
| Accopage-fit-01 | Account_Opening_Form_Fillable_filled | page-fit | can the drawn size come from the text matrix's scaleY while the line p | 16:53 | a unified diff that writes w:sz only, with the measurement that proves the page count holds | running |  |
| Accosliver-01 | Account_Opening_Form_Fillable_filled | sliver | why is the table heading emitted twice, one copy into a 456-twip colum | 16:53 | the code path that writes one page object's text into two cells | running |  |
| Expl6W8WYNMFV09VFV8XHVVGVB6JK6-01 | Explore | 6W8WYNMFV09VFV8XHVVGVB6JK6 | the source row pitch for the 47 one-check documents, measured | 21:06 | 22:52 | landed | FINDINGS/21DEC-ROW-HEIGHT-NEVER-OVERSHOOTS-THE-SOURCE-PITCH-MEASURED-47-21DEC-explore.md |
| Expl5PG5FY0T7Y9BE8AFDQ08K21FD8-01 | Explore | 5PG5FY0T7Y9BE8AFDQ08K21FD8 | every reader that takes a document name from a JSON field | 21:06 | 22:58 | landed | FINDINGS/21DEC-THE-LO-STORE-HAS-NO-NAME-FIELD-AND-ONE-READER-DIED-ON-IT-21DEC-explore.md |
| pendExplore-01 | pending-list leverage analysis | Explore | ranked the 177 pending rows by failing check and named the rows that f | 23:02 | 22:30 | running |  |
| 18_dA-01 | 18_displacement | A | root cause of 18_displacement: 217/244 fail, 47 fail only it; three ca | 01:22 | 01:09 | running |  |
| measB-01 | measurement | B | the exact copy-pasteable measure loop: pod-prep, build-engine, corpus- | 01:22 | 01:10 | running |  |
| 0411A-01 | 041122 page count | A | does a page-count-neutral variant of the tmScale size fix exist - repr | 02:44 | 21:10 | running |  |
| 18_dB-02 | 18_displacement residual | B | shape of the 217-document residual from the committed store - 31 flat  | 02:44 | 21:40 | running |  |
| regrA-01 | regression:041122-Account_Opening_Form | A | diagnose the +83 line wrap and the 1 pt body, and propose a patch | 03:38 | 03:36 | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `14:50` attempt recorded twice at 14:41 and 14:44 - the first attempt.py call was OOM-killed after it had written, the retry wrote again. Both rows are the same attempt on the same change; do not read them as two.
- `15:35` attempt 3 on regression:Account_Opening_Form_Fillable_filled -> lead
- `16:27` attempt 4 on regression:Account_Opening_Form_Fillable_filled -> kept (1/244 moved)
- `16:53` agent deployed: Account_Opening_Form_Fillable_filled / page-fit - can the drawn size come from the text matrix's scaleY while the line pitch and p
- `16:53` agent deployed: Account_Opening_Form_Fillable_filled / sliver - why is the table heading emitted twice, one copy into a 456-twip column at 1 pt
- `18:36` attempt 5 on regression:351_omr_answer_sheet -> reverted (0/6 moved)
- `19:57` attempt 34 on 18_displacement -> reverted (8/61 moved)
- `20:02` attempt 35 on 18_displacement -> reverted (0/5 moved)
- `20:02` attempt 36 on 18_displacement -> reverted (0/61 moved)
- `21:06` agent deployed: Explore / 6W8WYNMFV09VFV8XHVVGVB6JK6 - the source row pitch for the 47 one-check documents, measured
- `21:06` agent deployed: Explore / 5PG5FY0T7Y9BE8AFDQ08K21FD8 - every reader that takes a document name from a JSON field
- `21:06` agent landed: Explore / 6W8WYNMFV09VFV8XHVVGVB6JK6 -> FINDINGS/21DEC-ROW-HEIGHT-NEVER-OVERSHOOTS-THE-SOURCE-PITCH-MEASURED-47-21DEC-explore.md
- `21:06` agent landed: Explore / 5PG5FY0T7Y9BE8AFDQ08K21FD8 -> FINDINGS/21DEC-THE-LO-STORE-HAS-NO-NAME-FIELD-AND-ONE-READER-DIED-ON-IT-21DEC-explore.md
- `21:16` attempt 1 on regression:05_round_company_seal_curved_text -> reverted (0/42 moved)
- `21:21` attempt 2 on regression:05_round_company_seal_curved_text -> reverted (0/42 moved)
- `21:33` attempt 4 on regression:05_round_company_seal_curved_text -> reverted (0/42 moved)
- `23:02` agent deployed: pending-list leverage analysis / Explore - ranked the 177 pending rows by failing check and named the rows that fail only 1
- `23:37` attempt 1 on regression:041122-Account_Opening_Form -> reverted
- `01:14` attempt 37 on 18_displacement -> reverted
- `01:19` attempt 38 on 18_displacement -> reverted
- `01:22` agent deployed: 18_displacement / A - root cause of 18_displacement: 217/244 fail, 47 fail only it; three candidate en
- `01:22` agent deployed: measurement / B - the exact copy-pasteable measure loop: pod-prep, build-engine, corpus-convert, g
- `02:44` agent deployed: 041122 page count / A - does a page-count-neutral variant of the tmScale size fix exist - reproduced 9->
- `02:44` agent deployed: 18_displacement residual / B - shape of the 217-document residual from the committed store - 31 flat offsets, 0
- `03:38` agent deployed: regression:041122-Account_Opening_Form / A - diagnose the +83 line wrap and the 1 pt body, and propose a patch

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
