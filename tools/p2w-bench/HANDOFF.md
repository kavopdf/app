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
| started | 04:59 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> STAGE C. Google refused 0 of 244, LO refused 0 of 244; snapshot CLEAR; Google clean 30 of 244, LO 77. classpick ceiling 38 of 244 because 18_displacement is skipped at 53 attempts - reopened this run and attempted. ATTEMPT 53 (reverted): the BOX-EXACT construct - lineRule=exact with w:line = the face's own GOOGLE line box (1.2002*size twips) and before = pitch - that box, so LO honours w:line as twips and Google ignores it and lays its own box; BOTH advance the pitch the page drew (313 42/42 GOOGLE and 42/42 LO as a byte arm). In the engine 26 of 244 docxml moved, all measured: Google clean 30->33 (310, 313, 321), 352/371 gain 18_displacement, 405 gains 46_text_crossing_rule, 0 page-count refused, ONE Google check lost (312 +59_shape_anchor), LO loses 18_displacement on 370 and 405 (77->75); regress REFUSED. The cost is systematic: LO puts a lineRule=exact baseline at 0.8*box, so the construct sits 0.2*box (0.24 em) high; adding 0.25*r_g*size to w:line fails 23_line_pitch; lineRule=atLeast measured the same in LO. NEXT: an ascent-box form of the same idea, or a scope that keeps 24 pt text out. Also landed: Stage D - the committed DOCX-HASHES manifest was 7.5 h older than the last engine commit, re-recorded for d18f7d0f42813e8d.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 129 item(s) you can close - run pending.py and take them in its order before the class below. STAGE C: new document fixing, target 243 of 244 clean on Google and LibreOffice and .txt. Google clean 30 of 244. The sub-agent census of benchmarks/gverify/*.json (FINDINGS/28DEC-AGENT-STAGE-C-TARGETS-18_DISPLACEMENT-SOLE-FAILURE-ON-53-OF-244-28DEC-agent.md): 18_displacement fails 206 of 244 and is the ONLY failing check on 53 documents (Google clean 30 -> 83 if cleared); no other check is the sole failure on even one document. 51 documents fail exactly two checks. 18_displacement is PARKED at 43 attempts (state skipped) and the second sub-agent found NO untried google-safe lever on the 53 (all construct families measured and refused; w:position is on google_safe IGNORED). classpick.py suggests 04_chars_missing (open lead). PENDING FIRST is still the live list: 133 rows, deferred, not blocking. Also open: the ratchet row for 51_field_values (kept, 2/243 moved, never ratcheted at corpus scale).

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| defeD-01 | 18_displacement | D | what has been tried on 18_displacement and is there an untried google- | 10:12 | 10:20 | landed | FINDINGS/28DEC-AGENT-18_DISPLACEMENT-NO-UNTRIED-GOOGLE-SAFE-LEVER-ON-THE-53-SOLO-DOCS-28DEC-agent.md |
| 04_cA-01 | 04_chars_missing | A | characterise the 61 04_chars_missing failures: overprint vs writer los | 12:24 | 13:10 | landed | FINDINGS/28DEC-04chars-AGENT-CENSUS-61-THE-DEFICIT-IS-OVERPRINT-5-AND-TEXTBOX-49-28DEC-agent.md |
| txtA-01 | txt | A | the two remaining .txt t01_word_accuracy failures: mechanism and wheth | 12:25 | 13:05 | landed | FINDINGS/28DEC-TXT-AGENT-THE-TWO-REMAINING-FAILURES-ARE-MODEL-AND-CAP-28DEC-agent.md |
| 04_cA-02 | 04_chars_missing | A | what mechanism causes 04_chars_missing on the 61 documents failing it, | 13:42 | done: 50 of 61 carry wps:txbx (33 fully hoistable), 11 are eq/script loss in the docx; ledger 2 of 3 attempts used | landed | FINDINGS/28DEC-04_cA-02-CENSUS-04CHARSMISSING-61-DOCS-50-TEXTBOX-11-IN-DOCX-28DEC-agent.md |
| t01_A-01 | t01_word_accuracy | A | why eq-inline-01 loses t01_word_accuracy in the .txt and is there one  | 13:42 | done: the loss is upstream in PdfToWord same-baseline mate claiming (6019/6107/6176), not TxtWriter; t01 skipped at 4 attempts | landed | FINDINGS/28DEC-t01_A-01-WHY-EQ-INLINE-01-LOSES-T01-THE-LOSS-IS-UPSTREAM-28DEC-agent.md |
| 04_cA-03 | 04_chars_missing | A | does the hoisted Run lose its w:rFonts and w:color, and does that expl | 16:19 | 16:15 | running |  |
| 04_cB-01 | 04_chars_missing | B | what charge does the hoist page-fit rule not see, and is there a gener | 16:19 | 16:15 | running |  |
| 18_dA-01 | 18_displacement | A | is 18_displacement a false positive on 413/414/415 - the every_run_out | 18:57 | 18:40 | landed | FINDINGS/28DEC-AGENT-18_DISPLACEMENT-413-414-415-VERDICT-THE-CHECK-IS-RIGHT-28DEC-agent.md |
| 18_dB-01 | 18_displacement | B | were the 14 refuted arms measured on an engine older than the one in t | 18:57 | 18:40 | landed | FINDINGS/28DEC-AGENT-18_DISPLACEMENT-EVERY-REFUTED-ARM-PREDATES-TODAYS-ENGINE-28DEC-agent.md |
| --he-01 | --help |  |  | 20:20 |  | running |  |
| 18_dA-02 | 18_displacement | A | is the FOOTERGAP shave of cellGrowTw wrong on table-with-no-header-row | 20:26 | 20:05 | landed | FINDINGS/28DEC-18_DISPLACEMENT-ATT15-REMESURED-ARM15-ALONE-FAILS-ARM15-PLUS-UNSHED-FOOTER-CLEARS-BOTH-RENDERERS-28DEC-fixer.md |
| 18_dB-02 | 18_displacement | B | what is the LibreOffice displacement of the combined arm and which hal | 20:26 | 20:20 | landed | /scratch/input/lo-displacement-table-with-no-header-row.md |
| 18_dA-03 | 18_displacement | A | is 'no word/footer1.xml part' a valid construct gate for arm15 (inside | 22:14 | 16:05 | landed | FINDINGS/29DEC-18_DISPLACEMENT-ATT52-SIZE-KEYED-AUTO-BOX-CLEARS-THREE-AND-IS-REFUSED-BY-LO-AND-312-29DEC-fixer.md |
| 18_dB-03 | 18_displacement | B | arm15 corpus blast radius: how many of the 82 drawn-insideH docs fail  | 22:14 | 16:15 | landed | FINDINGS/29DEC-AGENT-THE-27-SOLO-18-DOCS-WITH-NO-DRAWN-INSIDEH-18-WHITESPACE-TABLES-9-BODY-ONLY-29DEC-agent.md |
| 18_dA-04 | 18_displacement | A | why the paragraph-level w:pBdr arm loses 59_shape_anchor on 402_calend | 23:39 | 17:40 | landed | FINDINGS/29DEC-AGENT-18-DISPLACEMENT-NO-UNTRIED-GOOGLE-SAFE-LEVER-AFTER-ATT52-53-29DEC-agent.md |
| 18_dB-04 | 18_displacement | B | what the 18_displacement failure consists of across the 26 solo docume | 23:39 | 17:44 | running |  |
| 18_dA-05 | 18_displacement | A | is there an engine-visible quantity separating the 4 pBdr gains from t | 00:29 | 01:05 | landed | FINDINGS/29DEC-AGENT-NO-ENGINE-VISIBLE-PREDICATE-SEPARATES-PBDR-GAINS-FROM-LOSSES-29DEC-agent.md |
| 18_dB-05 | 18_displacement | B | what are the 27 solo-18 documents that carry no drawn insideH table | 00:35 | 01:15 | landed | FINDINGS/29DEC-AGENT-THE-27-SOLO-18-DOCS-WITH-NO-DRAWN-INSIDEH-18-WHITESPACE-TABLES-9-BODY-ONLY-29DEC-agent.md |
| 18_dA-06 | 18_displacement | A | every Google-measured per-face line-box ratio in the record: DejaVuSer | 01:52 | 01:55 | running |  |
| 18_dB-06 | 18_displacement | B | per-document face/size/auto-exact and per-line drift for the 53 solo-1 | 01:52 | 02:05 | running |  |
| 18_dA-07 | 18_displacement | A | has a size-keyed or pixel-rounded auto line box been tried - no, and t | 02:36 | 21:02 | running |  |
| 18_dA-08 | 18_displacement | A | has w:line != 240 under lineRule=auto been measured, and is a paragrap | 04:45 | 04:30 | running |  |
| stagA-01 | stage-b | A | does benchmarks/PRE-RUNG-GOOGLE.json reproduce the git-history pre-run | 05:19 | 05:40 | landed | FINDINGS/29DEC-AGENT-PRERUNG-CACHE-VERIFY-THE-PROXY-SPLIT-IS-IDENTICAL-WITHOUT-GIT-HISTORY-29DEC-agent.md |
| 18_dA-09 | 18_displacement | A | is there an untried Google-safe lever after attempts 49-54 (ascent-box | 05:20 | 05:40 | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `20:26` agent landed: 18_displacement / B -> /scratch/input/lo-displacement-table-with-no-header-row.md
- `20:34` attempt 9 on 04_chars_missing -> kept (5/243 moved)
- `22:14` agent deployed: 18_displacement / A - is 'no word/footer1.xml part' a valid construct gate for arm15 (insideH->pBdr + 
- `22:14` agent deployed: 18_displacement / B - arm15 corpus blast radius: how many of the 82 drawn-insideH docs fail 18 alone? 
- `23:34` attempt 47 on 18_displacement -> reverted (0/244 moved)
- `23:39` agent deployed: 18_displacement / A - why the paragraph-level w:pBdr arm loses 59_shape_anchor on 402_calendar_month_g
- `23:39` agent deployed: 18_displacement / B - what the 18_displacement failure consists of across the 26 solo documents - tabl
- `23:46` attempt 48 on 18_displacement -> reverted (4/244 moved)
- `00:29` agent deployed: 18_displacement / A - is there an engine-visible quantity separating the 4 pBdr gains from the 5 losse
- `00:29` agent landed: 18_dA-05 /  -> FINDINGS/29DEC-AGENT-NO-ENGINE-VISIBLE-PREDICATE-SEPARATES-PBDR-GAINS-FROM-LOSSES-29DEC-agent.md
- `00:35` agent deployed: 18_displacement / B - what are the 27 solo-18 documents that carry no drawn insideH table
- `00:35` agent landed: 18_displacement / B -> FINDINGS/29DEC-AGENT-THE-27-SOLO-18-DOCS-WITH-NO-DRAWN-INSIDEH-18-WHITESPACE-TABLES-9-BODY-ONLY-29DEC-agent.md
- `01:06` attempt 49 on 18_displacement -> reverted (15/193 moved)
- `01:10` agent landed: 18_dB-05 /  -> FINDINGS/29DEC-AGENT-THE-27-SOLO-18-DOCS-WITH-NO-DRAWN-INSIDEH-18-WHITESPACE-TABLES-9-BODY-ONLY-29DEC-agent.md
- `01:52` agent deployed: 18_displacement / A - every Google-measured per-face line-box ratio in the record: DejaVuSerif 1.2002,
- `01:52` agent deployed: 18_displacement / B - per-document face/size/auto-exact and per-line drift for the 53 solo-18 docs: 35
- `02:28` attempt 52 on 18_displacement -> reverted
- `02:36` agent deployed: 18_displacement / A - has a size-keyed or pixel-rounded auto line box been tried - no, and the prior a
- `02:36` agent landed: 18_displacement / A -> FINDINGS/29DEC-18_DISPLACEMENT-ATT52-SIZE-KEYED-AUTO-BOX-CLEARS-THREE-AND-IS-REFUSED-BY-LO-AND-312-29DEC-fixer.md
- `04:41` attempt 53 on 18_displacement -> reverted (6/244 moved)
- `04:45` agent deployed: 18_displacement / A - has w:line != 240 under lineRule=auto been measured, and is a paragraph-mark lin
- `05:19` agent deployed: stage-b / A - does benchmarks/PRE-RUNG-GOOGLE.json reproduce the git-history pre-rung verdict 
- `05:20` agent deployed: 18_displacement / A - is there an untried Google-safe lever after attempts 49-54 (ascent-box form, >=2
- `05:20` agent landed: stage-b / A -> FINDINGS/29DEC-AGENT-PRERUNG-CACHE-VERIFY-THE-PROXY-SPLIT-IS-IDENTICAL-WITHOUT-GIT-HISTORY-29DEC-agent.md
- `05:20` agent landed: 18_displacement / A -> FINDINGS/29DEC-AGENT-18-DISPLACEMENT-NO-UNTRIED-GOOGLE-SAFE-LEVER-AFTER-ATT52-53-29DEC-agent.md

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
