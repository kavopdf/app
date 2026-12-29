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
| started | 12:11 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> Stage D landed this run: report.py's 'documents clean' row and the 'other -30' line now agree with the headline (both use _record_current). No engine change; regress.py --check PASS.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 123 item(s) you can close - run pending.py and take them in its order before the class below. 18_displacement is OPEN (skip reset, 54 attempts kept) and attempt 55 LANDED: the box-exact line box with LibreOffice's own box restored, scoped to a document that carries no anchored shape (DocxWriter BOXEXACT_EM/LO_BOX_EM, write() second pass). Google clean 30 -> 33 (310/313/321), LO 77, refused 0/0, engine 315bbe2480f682a8, regress PASS. NEXT ARM (measured by two agents, FINDINGS 18_dA-11 and 18_dB-07): 413/414/417 fail 18_displacement ALONE and are Arial in the HAIRLINE-EXACT branch - the auto line box (w:line=240 auto, before' = before+line-1.15*size*20) would give them n_out 0; corpus-wide that predicate is 14 documents / 661 paragraphs (601 of them 416_many_tiny_pages), ZERO clean documents touched. Test it as a byte arm on 413/414/417 first.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 04_cB-01 | 04_chars_missing | B | what charge does the hoist page-fit rule not see, and is there a gener | 16:19 | 16:15 | running |  |
| 18_dA-01 | 18_displacement | A | is 18_displacement a false positive on 413/414/415 - the every_run_out | 18:57 | 18:40 | landed | FINDINGS/28DEC-AGENT-18_DISPLACEMENT-413-414-415-VERDICT-THE-CHECK-IS-RIGHT-28DEC-agent.md |
| 18_dB-01 | 18_displacement | B | were the 14 refuted arms measured on an engine older than the one in t | 18:57 | 18:40 | landed | FINDINGS/28DEC-AGENT-18_DISPLACEMENT-EVERY-REFUTED-ARM-PREDATES-TODAYS-ENGINE-28DEC-agent.md |
| --he-01 | --help |  |  | 20:20 |  | running |  |
| 18_dA-02 | 18_displacement | A | is the FOOTERGAP shave of cellGrowTw wrong on table-with-no-header-row | 20:26 | 20:05 | landed | FINDINGS/28DEC-18_DISPLACEMENT-ATT15-REMESURED-ARM15-ALONE-FAILS-ARM15-PLUS-UNSHED-FOOTER-CLEARS-BOTH-RENDERERS-28DEC-fixer.md |
| 18_dB-02 | 18_displacement | B | what is the LibreOffice displacement of the combined arm and which hal | 20:26 | 20:20 | landed | /scratch/input/lo-displacement-table-with-no-header-row.md |
| 18_dA-03 | 18_displacement | A | is 'no word/footer1.xml part' a valid construct gate for arm15 (inside | 22:14 | 16:05 | landed | FINDINGS/29DEC-18_DISPLACEMENT-ATT52-SIZE-KEYED-AUTO-BOX-CLEARS-THREE-AND-IS-REFUSED-BY-LO-AND-312-29DEC-fixer.md |
| 18_dB-03 | 18_displacement | B | arm15 corpus blast radius: how many of the 82 drawn-insideH docs fail  | 22:14 | 16:15 | landed | FINDINGS/29DEC-AGENT-THE-27-SOLO-18-DOCS-WITH-NO-DRAWN-INSIDEH-18-WHITESPACE-TABLES-9-BODY-ONLY-29DEC-agent.md |
| 18_dA-04 | 18_displacement | A | why the paragraph-level w:pBdr arm loses 59_shape_anchor on 402_calend | 23:39 | 17:40 | landed | FINDINGS/29DEC-18_dA-10-txtA-02-18DIS-413-415-HAIRLINE-BOX-AND-TWO-TXT-FAILURES-MODEL-SIDE-29DEC-fixer.md |
| 18_dB-04 | 18_displacement | B | what the 18_displacement failure consists of across the 26 solo docume | 23:39 | 17:44 | landed | FINDINGS/29DEC-AGENT-18DIS-ARIAL-AUTOBOX-BLAST-RADIUS-14-DOCS-ZERO-CLEAN-29DEC-agent.md |
| 18_dA-05 | 18_displacement | A | is there an engine-visible quantity separating the 4 pBdr gains from t | 00:29 | 01:05 | landed | FINDINGS/29DEC-AGENT-NO-ENGINE-VISIBLE-PREDICATE-SEPARATES-PBDR-GAINS-FROM-LOSSES-29DEC-agent.md |
| 18_dB-05 | 18_displacement | B | what are the 27 solo-18 documents that carry no drawn insideH table | 00:35 | 01:15 | landed | FINDINGS/29DEC-AGENT-THE-27-SOLO-18-DOCS-WITH-NO-DRAWN-INSIDEH-18-WHITESPACE-TABLES-9-BODY-ONLY-29DEC-agent.md |
| 18_dA-06 | 18_displacement | A | every Google-measured per-face line-box ratio in the record: DejaVuSer | 01:52 | 01:55 | landed | FINDINGS/29DEC-AGENT-18DIS-FOUR-ANCHORFREE-DOCS-THE-CONSTRUCT-NEVER-ENTERS-THE-AUTO-BRANCH-29DEC-agent.md |
| 18_dB-06 | 18_displacement | B | per-document face/size/auto-exact and per-line drift for the 53 solo-1 | 01:52 | 02:05 | running |  |
| 18_dA-07 | 18_displacement | A | has a size-keyed or pixel-rounded auto line box been tried - no, and t | 02:36 | 21:02 | running |  |
| 18_dA-08 | 18_displacement | A | has w:line != 240 under lineRule=auto been measured, and is a paragrap | 04:45 | 04:30 | running |  |
| stagA-01 | stage-b | A | does benchmarks/PRE-RUNG-GOOGLE.json reproduce the git-history pre-run | 05:19 | 05:40 | landed | FINDINGS/29DEC-AGENT-PRERUNG-CACHE-VERIFY-THE-PROXY-SPLIT-IS-IDENTICAL-WITHOUT-GIT-HISTORY-29DEC-agent.md |
| 18_dA-09 | 18_displacement | A | is there an untried Google-safe lever after attempts 49-54 (ascent-box | 05:20 | 05:40 | landed | FINDINGS/29DEC-AGENT-18-DISPLACEMENT-NO-UNTRIED-GOOGLE-SAFE-LEVER-AFTER-ATT52-53-29DEC-agent.md |
| 18_dA-10 | 18_displacement | A | why 413/414/415 fail only 18_displacement at +15.8 pt and whether a ge | 06:19 | 06:40 | running |  |
| txtA-02 | txt | A | whether the two remaining .txt t01 failures can be cleared by a TxtWri | 06:19 | 06:40 | landed | FINDINGS/29DEC-18_dA-10-txtA-02-18DIS-413-415-HAIRLINE-BOX-AND-TWO-TXT-FAILURES-MODEL-SIDE-29DEC-fixer.md |
| 18_dA-11 | 18_displacement | A | why the box-exact construct did not move 362/413/414/417 - they never  | 07:49 | 07:45 | landed | FINDINGS/29DEC-18_dA-11-AGENT-18DIS-FOUR-ANCHORFREE-DOCS-THE-CONSTRUCT-NEVER-ENTERS-THE-AUTO-BRANCH-29DEC-agent.md |
| 18_dB-07 | 18_displacement | B | blast radius of extending the auto line box to Arial flow paragraphs:  | 07:49 | 07:45 | landed | FINDINGS/29DEC-18_dB-07-AGENT-18DIS-ARIAL-AUTOBOX-BLAST-RADIUS-14-DOCS-ZERO-CLEAN-29DEC-agent.md |
| pendratchet-currency-audit-01 | pending | ratchet-currency-audit | does the ratchet _verdict_current fix clear a row that is real work? | 09:52 | SAFE: 61/61, 40/40, 1/1 failing docs carry a current verdict; no kept class left without coverage | landed | FINDINGS/29DEC-THE-RATCHET-CURRENCY-FIX-CLEARS-NOTHING-REAL-29DEC-agent.md |
| gatecold-pod-manifest-check-01 | gate | cold-pod-manifest-check | is the gate pod-independent after the manifest re-record? | 09:52 | POD-INDEPENDENT: fresh clone reads 0 open 0 undecided; counterfactual reproduces 4 open 3 undecided | landed | FINDINGS/29DEC-THE-GATE-IS-POD-INDEPENDENT-AGAIN-29DEC-agent.md |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `02:28` attempt 52 on 18_displacement -> reverted
- `02:36` agent deployed: 18_displacement / A - has a size-keyed or pixel-rounded auto line box been tried - no, and the prior a
- `02:36` agent landed: 18_displacement / A -> FINDINGS/29DEC-18_DISPLACEMENT-ATT52-SIZE-KEYED-AUTO-BOX-CLEARS-THREE-AND-IS-REFUSED-BY-LO-AND-312-29DEC-fixer.md
- `04:41` attempt 53 on 18_displacement -> reverted (6/244 moved)
- `04:45` agent deployed: 18_displacement / A - has w:line != 240 under lineRule=auto been measured, and is a paragraph-mark lin
- `05:19` agent deployed: stage-b / A - does benchmarks/PRE-RUNG-GOOGLE.json reproduce the git-history pre-rung verdict 
- `05:20` agent deployed: 18_displacement / A - is there an untried Google-safe lever after attempts 49-54 (ascent-box form, >=2
- `05:20` agent landed: stage-b / A -> FINDINGS/29DEC-AGENT-PRERUNG-CACHE-VERIFY-THE-PROXY-SPLIT-IS-IDENTICAL-WITHOUT-GIT-HISTORY-29DEC-agent.md
- `05:20` agent landed: 18_displacement / A -> FINDINGS/29DEC-AGENT-18-DISPLACEMENT-NO-UNTRIED-GOOGLE-SAFE-LEVER-AFTER-ATT52-53-29DEC-agent.md
- `06:19` agent deployed: 18_displacement / A - why 413/414/415 fail only 18_displacement at +15.8 pt and whether a general Goog
- `06:19` agent landed: 18_displacement / A -> FINDINGS/29DEC-18DIS-THE-413-415-OFFSET-IS-THE-HAIRLINE-BOX-AND-THE-TWO-TXT-FAILURES-ARE-MODEL-SIDE-29DEC-fixer.md
- `06:19` agent deployed: txt / A - whether the two remaining .txt t01 failures can be cleared by a TxtWriter change
- `06:19` agent landed: txt / A -> FINDINGS/29DEC-18DIS-THE-413-415-OFFSET-IS-THE-HAIRLINE-BOX-AND-THE-TWO-TXT-FAILURES-ARE-MODEL-SIDE-29DEC-fixer.md
- `07:30` attempt 54 on 18_displacement -> kept (3/244 moved)
- `07:31` attempt 55 KEPT: Google 30->33, LO 77, refused 0/0; 3 of 244 docxml moved; regress PASS; LO leg re-measured 244/244 with gverify --lo-stale, table stamped 91f6a3c5c9a62ac7
- `07:49` agent deployed: 18_displacement / A - why the box-exact construct did not move 362/413/414/417 - they never enter the 
- `07:49` agent deployed: 18_displacement / B - blast radius of extending the auto line box to Arial flow paragraphs: 14 docs / 
- `07:49` agent landed: 18_displacement / A -> FINDINGS/29DEC-AGENT-18DIS-FOUR-ANCHORFREE-DOCS-THE-CONSTRUCT-NEVER-ENTERS-THE-AUTO-BRANCH-29DEC-agent.md
- `07:50` agent landed: 18_displacement / B -> FINDINGS/29DEC-AGENT-18DIS-ARIAL-AUTOBOX-BLAST-RADIUS-14-DOCS-ZERO-CLEAN-29DEC-agent.md
- `07:50` agent landed: 18_dA-11 /  -> FINDINGS/29DEC-18_dA-11-AGENT-18DIS-FOUR-ANCHORFREE-DOCS-THE-CONSTRUCT-NEVER-ENTERS-THE-AUTO-BRANCH-29DEC-agent.md
- `07:50` agent landed: 18_dB-07 /  -> FINDINGS/29DEC-18_dB-07-AGENT-18DIS-ARIAL-AUTOBOX-BLAST-RADIUS-14-DOCS-ZERO-CLEAN-29DEC-agent.md
- `09:52` agent deployed: pending / ratchet-currency-audit - does the ratchet _verdict_current fix clear a row that is real work?
- `09:52` agent deployed: gate / cold-pod-manifest-check - is the gate pod-independent after the manifest re-record?
- `09:52` agent landed: pendratchet-currency-audit-01 /  -> FINDINGS/29DEC-THE-RATCHET-CURRENCY-FIX-CLEARS-NOTHING-REAL-29DEC-agent.md
- `09:52` agent landed: gatecold-pod-manifest-check-01 /  -> FINDINGS/29DEC-THE-GATE-IS-POD-INDEPENDENT-AGAIN-29DEC-agent.md

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
