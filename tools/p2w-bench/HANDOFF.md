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
| started | 16:56 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> 29 Dec fixer: landed 18_displacement attempt 60 (Arial auto-box, one-sheet scope) - Google clean 36 of 244, LO 77, refused 0/0. Engine 3fd8de454c1d069e; corpus 244/244 converted, 243/243 LO-scored, 244/244 LO verdicts re-measured, Google 3 docs measured via release p2w-arialbox-1page-29dec. Gate PASS, txt gate PASS, selfcheck --save clean. Dead gate branch (ALLOWED-when-Google-improved) documented in FINDINGS/29DEC-18_DISPLACEMENT-ATT60-ARIAL-AUTOBOX-ONE-SHEET-LANDED-29DEC-fixer.md.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 120 item(s) you can close - run pending.py and take them in its order before the class below. Stage C open: Google clean 36 of 244, LibreOffice 77, refused 0/0 both, snapshot CLEAR. 29 Dec attempt 60 LANDED the ARIAL AUTO-BOX arm scoped to a ONE-SHEET anchor-free document (docSourcePages==1 in DocxWriter.arialAutoFace): 3 of 244 word/document.xml moved (410, 413, 414), all three 42/42 CLEAN in Google, Google clean 33 -> 36. LO share@5 rose on 413 0.38->0.78 and 414 0.00->0.06, justified in DEBT-JUSTIFIED.json and frozen; LO clean 77 unchanged. Engine 3fd8de454c1d069e. DO NOT re-run the Arial auto-box family unscoped: the multi-page anchor-free docs 412/416/417/602 pay LO pixels for no Google gain (417 and 602 gain no check at all). NEXT STAGE D DEFECT, proven by two sub-agents: regress.py's 'a LibreOffice regression is ALLOWED when Google improved on the same document' branch is DEAD for any document whose word/document.xml moved - HEAD_STALE (regress.py:1018) pops the row out of g_before at :1618 so the allowance test at :1758 never reaches the comparison at :1760; it has never fired since 20 Dec, and OWNERSHIP 4t cites the wrong line numbers. Fixing that is the highest-value pipeline work in this slot. The .txt half is 242 of 244 (2 t01_word_accuracy).

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 18_dA-03 | 18_displacement | A | is 'no word/footer1.xml part' a valid construct gate for arm15 (inside | 22:14 | 16:05 | landed | FINDINGS/29DEC-18_DISPLACEMENT-ATT52-SIZE-KEYED-AUTO-BOX-CLEARS-THREE-AND-IS-REFUSED-BY-LO-AND-312-29DEC-fixer.md |
| 18_dB-03 | 18_displacement | B | arm15 corpus blast radius: how many of the 82 drawn-insideH docs fail  | 22:14 | 16:15 | landed | FINDINGS/29DEC-AGENT-THE-27-SOLO-18-DOCS-WITH-NO-DRAWN-INSIDEH-18-WHITESPACE-TABLES-9-BODY-ONLY-29DEC-agent.md |
| 18_dA-04 | 18_displacement | A | why the paragraph-level w:pBdr arm loses 59_shape_anchor on 402_calend | 23:39 | 17:40 | landed | FINDINGS/29DEC-18_dA-10-txtA-02-18DIS-413-415-HAIRLINE-BOX-AND-TWO-TXT-FAILURES-MODEL-SIDE-29DEC-fixer.md |
| 18_dB-04 | 18_displacement | B | what the 18_displacement failure consists of across the 26 solo docume | 23:39 | 17:44 | landed | FINDINGS/29DEC-AGENT-18DIS-ARIAL-AUTOBOX-BLAST-RADIUS-14-DOCS-ZERO-CLEAN-29DEC-agent.md |
| 18_dA-05 | 18_displacement | A | is there an engine-visible quantity separating the 4 pBdr gains from t | 00:29 | 01:05 | landed | FINDINGS/29DEC-AGENT-NO-ENGINE-VISIBLE-PREDICATE-SEPARATES-PBDR-GAINS-FROM-LOSSES-29DEC-agent.md |
| 18_dB-05 | 18_displacement | B | what are the 27 solo-18 documents that carry no drawn insideH table | 00:35 | 01:15 | landed | FINDINGS/29DEC-AGENT-THE-27-SOLO-18-DOCS-WITH-NO-DRAWN-INSIDEH-18-WHITESPACE-TABLES-9-BODY-ONLY-29DEC-agent.md |
| 18_dA-06 | 18_displacement | A | every Google-measured per-face line-box ratio in the record: DejaVuSer | 01:52 | 01:55 | landed | FINDINGS/29DEC-AGENT-18DIS-FOUR-ANCHORFREE-DOCS-THE-CONSTRUCT-NEVER-ENTERS-THE-AUTO-BRANCH-29DEC-agent.md |
| 18_dB-06 | 18_displacement | B | per-document face/size/auto-exact and per-line drift for the 53 solo-1 | 01:52 | 02:05 | running |  |
| 18_dA-07 | 18_displacement | A | has a size-keyed or pixel-rounded auto line box been tried - no, and t | 02:36 | 21:02 | landed | ATTEMPTS.json 18_displacement - the trHeight arm record |
| 18_dA-08 | 18_displacement | A | has w:line != 240 under lineRule=auto been measured, and is a paragrap | 04:45 | 04:30 | running |  |
| stagA-01 | stage-b | A | does benchmarks/PRE-RUNG-GOOGLE.json reproduce the git-history pre-run | 05:19 | 05:40 | landed | FINDINGS/29DEC-AGENT-PRERUNG-CACHE-VERIFY-THE-PROXY-SPLIT-IS-IDENTICAL-WITHOUT-GIT-HISTORY-29DEC-agent.md |
| 18_dA-09 | 18_displacement | A | is there an untried Google-safe lever after attempts 49-54 (ascent-box | 05:20 | 05:40 | landed | FINDINGS/29DEC-AGENT-18-DISPLACEMENT-NO-UNTRIED-GOOGLE-SAFE-LEVER-AFTER-ATT52-53-29DEC-agent.md |
| 18_dA-10 | 18_displacement | A | why 413/414/415 fail only 18_displacement at +15.8 pt and whether a ge | 06:19 | 06:40 | running |  |
| txtA-02 | txt | A | whether the two remaining .txt t01 failures can be cleared by a TxtWri | 06:19 | 06:40 | landed | FINDINGS/29DEC-18_dA-10-txtA-02-18DIS-413-415-HAIRLINE-BOX-AND-TWO-TXT-FAILURES-MODEL-SIDE-29DEC-fixer.md |
| 18_dA-11 | 18_displacement | A | why the box-exact construct did not move 362/413/414/417 - they never  | 07:49 | 07:45 | landed | FINDINGS/29DEC-18_dA-11-AGENT-18DIS-FOUR-ANCHORFREE-DOCS-THE-CONSTRUCT-NEVER-ENTERS-THE-AUTO-BRANCH-29DEC-agent.md |
| 18_dB-07 | 18_displacement | B | blast radius of extending the auto line box to Arial flow paragraphs:  | 07:49 | 07:45 | landed | FINDINGS/29DEC-18_dB-07-AGENT-18DIS-ARIAL-AUTOBOX-BLAST-RADIUS-14-DOCS-ZERO-CLEAN-29DEC-agent.md |
| pendratchet-currency-audit-01 | pending | ratchet-currency-audit | does the ratchet _verdict_current fix clear a row that is real work? | 09:52 | SAFE: 61/61, 40/40, 1/1 failing docs carry a current verdict; no kept class left without coverage | landed | FINDINGS/29DEC-THE-RATCHET-CURRENCY-FIX-CLEARS-NOTHING-REAL-29DEC-agent.md |
| gatecold-pod-manifest-check-01 | gate | cold-pod-manifest-check | is the gate pod-independent after the manifest re-record? | 09:52 | POD-INDEPENDENT: fresh clone reads 0 open 0 undecided; counterfactual reproduces 4 open 3 undecided | landed | FINDINGS/29DEC-THE-GATE-IS-POD-INDEPENDENT-AGAIN-29DEC-agent.md |
| 18_dA-12 | 18_displacement | A | what in 410 vs 412 decides the sign of the baseline term under the Ari | 14:33 | 14:02 | running |  |
| 18_dB-08 | 18_displacement | B | what LibreOffice's auto line height is for the substituted Arial face  | 14:33 | 14:10 | running |  |
| 18_dA-01 | 18_displacement | A | does regress.py ALLOW a LibreOffice share@5 rise when Google improved  | 16:20 | 17:20 | running |  |
| 18_dB-01 | 18_displacement | B | is the gate's LO-regression-allowed-when-Google-improved branch reacha | 16:20 | 17:20 | running |  |
| 18_dA-13 | 18_displacement | A | has a trHeight-lowering arm (0.75 pt per ruled row) ever been built an | 17:27 | 17:20 | landed | ATTEMPTS.json 18_displacement - trHeight arm record: 18 Dec arm B, 19 Dec row-lattice |
| txtB-01 | txt | B | where does Prakashan_Print_Fidelity_Handbook lose its t01 words - mode | 17:27 | 17:20 | landed | FINDINGS/29DEC-THE-GUTTER-IS-THE-MECHANISM-THAT-LOSES-THE-19-WORDS-AND-THE-CROSSING-THRESHOLD-DOES-NOT-ISOLATE-IT-29DEC-fixer.md |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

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
- `13:31` attempt 56 on 18_displacement -> reverted (3/244 moved)
- `13:40` attempt 57 on 18_displacement -> reverted (3/244 moved)
- `14:33` agent deployed: 18_displacement / A - what in 410 vs 412 decides the sign of the baseline term under the Arial ascent 
- `14:33` agent deployed: 18_displacement / B - what LibreOffice's auto line height is for the substituted Arial face at w:line=
- `16:20` agent deployed: 18_displacement / A - does regress.py ALLOW a LibreOffice share@5 rise when Google improved on the sam
- `16:20` agent deployed: 18_displacement / B - is the gate's LO-regression-allowed-when-Google-improved branch reachable for a 
- `17:27` agent deployed: 18_displacement / A - has a trHeight-lowering arm (0.75 pt per ruled row) ever been built and measured
- `17:27` agent deployed: txt / B - where does Prakashan_Print_Fidelity_Handbook lose its t01 words - model or write
- `17:27` agent landed: 18_displacement / A -> ATTEMPTS.json 18_displacement - the trHeight arm record
- `17:28` agent landed: txt / B -> FINDINGS/29DEC-THE-GUTTER-IS-THE-MECHANISM-THAT-LOSES-THE-19-WORDS-AND-THE-CROSSING-THRESHOLD-DOES-NOT-ISOLATE-IT-29DEC-fixer.md
- `17:28` agent landed: 18_dA-13 /  -> ATTEMPTS.json 18_displacement - trHeight arm record: 18 Dec arm B, 19 Dec row-lattice

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
