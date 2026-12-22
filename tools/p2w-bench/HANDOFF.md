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
| started | 08:54 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> 19 Dec relay: STAGE A, Google 3 refused / LO 0 refused, 244 of 244 current on 76ea28c21e01ef34. The blank last page is a trailing spacer: -6 pt gives Google 12->11 on both forms with LO unchanged; -2 pt is NOT enough. cantSplit is inert in Google. Prakashan loses 60% of its text inside Google's import - not a height defect.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 176 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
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
| regrA-03 | regr | A | what each regression row already tried, and whether the 15 Nov baselin | 04:13 | 04:05 | landed | FINDINGS/21DEC-THE-SPACER-W-LINE-CHARGE-IS-2.4X-LO-NOT-A-FIFTH-AND-THE-HAIRLINE-STILL-LEAVES-4.08PT-21DEC-fixer.md |
| 18diB-01 | 18di | B | is the 18_displacement population instrument-artefact or real damage,  | 04:13 | 04:08 | running |  |
| regrbisect which commit moved the score, read-only-01 | regression:041122-Account_Opening_Form | bisect which commit moved the score, read-only | git archaeology over 105 RANKING revisions and 149 engine commits; nam | 04:52 | 23:05 | running |  |
| regraudit DEBT-JUSTIFIED.json for expired grounds, read-only-01 | regression:22_invoice_four_columns_txtpos | audit DEBT-JUSTIFIED.json for expired grounds, read-only | found 151 entries are free text with no ground field; 50 lean on a Goo | 04:52 | 23:44 | running |  |
| read18_displacement: group the 39 class-level attempts by mechanism family, state what the check measures, rank 3-5 untried mechanisms with code sites-01 | read-only-01 | 18_displacement: group the 39 class-level attempts by mechanism family, state what the check measures, rank 3-5 untried mechanisms with code sites | completed | 05:52 | 05:22 | running |  |
| readpending-list audit: rank rows, test the share5 blindness claim against benchmarks/p2w.py, count stale verdicts-01 | read-only-02 | pending-list audit: rank rows, test the share5 blindness claim against benchmarks/p2w.py, count stale verdicts | completed | 05:52 | 05:26 | running |  |
| deadA-01 | dead-ends | A | what has already been refuted on the top 25 pending rows | 09:27 | 09:20 | landed | FINDINGS/22DEC-DEAD-ENDS-BRIEF-WHAT-IS-ALREADY-REFUTED-ON-THE-TOP-25-PENDING-ROWS-22DEC-agent.md |
| regrA-02 | regression-rows | A | are the top 8 [regression] rows real damage or instrument | 09:27 | 09:26 | landed | FINDINGS/22DEC-PENDING-REGRESSION-FIRST8-VERDICT-22DEC-agent.md |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `01:14` attempt 37 on 18_displacement -> reverted
- `01:19` attempt 38 on 18_displacement -> reverted
- `01:22` agent deployed: 18_displacement / A - root cause of 18_displacement: 217/244 fail, 47 fail only it; three candidate en
- `01:22` agent deployed: measurement / B - the exact copy-pasteable measure loop: pod-prep, build-engine, corpus-convert, g
- `02:44` agent deployed: 041122 page count / A - does a page-count-neutral variant of the tmScale size fix exist - reproduced 9->
- `02:44` agent deployed: 18_displacement residual / B - shape of the 217-document residual from the committed store - 31 flat offsets, 0
- `03:38` agent deployed: regression:041122-Account_Opening_Form / A - diagnose the +83 line wrap and the 1 pt body, and propose a patch
- `04:10` attempt 39 on 18_displacement -> reverted (0/243 moved)
- `04:13` agent deployed: regr / A - what each regression row already tried, and whether the 15 Nov baseline crossing
- `04:13` agent deployed: 18di / B - is the 18_displacement population instrument-artefact or real damage, per row, w
- `04:13` agent landed: regr / A -> FINDINGS/21DEC-THE-SPACER-W-LINE-CHARGE-IS-2.4X-LO-NOT-A-FIFTH-AND-THE-HAIRLINE-STILL-LEAVES-4.08PT-21DEC-fixer.md
- `04:47` attempt 5 on regression:041122-Account_Opening_Form -> reverted (0/1 moved)
- `04:49` attempt 2 on regression:22_invoice_four_columns_txtpos -> reverted (0/1 moved)
- `04:52` agent deployed: regression:041122-Account_Opening_Form / bisect which commit moved the score, read-only - git archaeology over 105 RANKING revisions and 149 engine commits; named 88337c4
- `04:52` agent deployed: regression:22_invoice_four_columns_txtpos / audit DEBT-JUSTIFIED.json for expired grounds, read-only - found 151 entries are free text with no ground field; 50 lean on a Google page-c
- `04:53` attempt 3 on regression:22_invoice_four_columns_txtpos -> reverted (0/1 moved)
- `04:55` attempt 4 on regression:22_invoice_four_columns_txtpos -> reverted (0/1 moved)
- `05:43` attempt 5 on regression:22_invoice_four_columns_txtpos -> reverted (0/1 moved)
- `05:52` agent deployed: read-only-01 / 18_displacement: group the 39 class-level attempts by mechanism family, state what the check measures, rank 3-5 untried mechanisms with code sites - completed
- `05:52` agent deployed: read-only-02 / pending-list audit: rank rows, test the share5 blindness claim against benchmarks/p2w.py, count stale verdicts - completed
- `08:14` attempt 40 on 18_displacement -> lead (1/244 moved)
- `09:27` agent deployed: dead-ends / A - what has already been refuted on the top 25 pending rows
- `09:27` agent deployed: regression-rows / A - are the top 8 [regression] rows real damage or instrument
- `09:28` agent landed: dead-ends / A -> FINDINGS/22DEC-DEAD-ENDS-BRIEF-WHAT-IS-ALREADY-REFUTED-ON-THE-TOP-25-PENDING-ROWS-22DEC-agent.md
- `09:28` agent landed: regression-rows / A -> FINDINGS/22DEC-PENDING-REGRESSION-FIRST8-VERDICT-22DEC-agent.md

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
