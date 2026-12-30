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
| started | 00:17 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> 30 Dec 12:xx fixer: the pipeline was UNCLAIMABLE at the start of this slot - regress.py --check refused every commit on main because ENGINE-STAMP.json said docx 6766bc0114fdab3b (a08bc71f1's build) while the tree hashes 5ff76e96bfc1f1db (d23f6d70a). Cause: a08bc71f1 edited PdfToWord.java and stamped docx WITHOUT re-measuring RANKING.csv; regress.py:_newer_than_engine compared commit times, and an uncommitted engine edit does not move that time. Fixed both: (1) re-measured the whole corpus on the tree engine (corpus-convert warm, measure-parallel -j3 x3 = 243/243, benchmarks/gate.py published RANKING.csv + STATE.json, regress.py --stamp --only docx) - 1 of 244 share5 moved, 392_statistical_console_output 1.68 -> 1.57 (better), no regressions; (2) regress.py:_newer_than_engine now returns False when any of the format's engine sources is modified/staged/untracked (STATE.json is the only evidence for a dirty engine). Commits 3467606a8 and ad4d59fad. Numbers after: Google clean 39 of 244, LibreOffice 76, refused 0/0 both, .txt 243 of 244 clean, snapshot CLEAR, gate PASS, measure_gate READY. No document became clean this run - the work was unblocking the gate.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 110 item(s) you can close - run pending.py and take them in its order before the class below. Stage C. 47_margins: three of the four lead-tab guards (!ctx.inColumn, p.align==0, i==0 floor) are now MEASURED to exclude 0 of 244 docxml (FINDINGS/30DEC-47_MARGINS-THREE-OF-THE-FOUR-GUARDS-EXCLUDE-NOTHING-MEASURED-30DEC-fixer.md) - do not re-run them; the only unprobed guard is tickStopTw<0 (needs the tick stop and the lead tab merged into one w:tabs). 18_displacement: the insideH three-term arm (26 solo documents, FINDINGS/30DEC-18_DISPLACEMENT-ONE-CHECK-AWAY-CENSUS-51-DOCS-30DEC-agent.md). Do not retry trHeight tuning, footer parts, or the wrap-charge family.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| t01_B-01 | t01_word_accuracy | B | is the narrow empty-ToUnicode fallback a route to Prakashan t01_word_a | 10:29 | landed: at most +1 clean, screen first - 43 empty-dest bfchar entries on Prakashan, but the arm is new code (no bfchar parsing exists) and the instrument hard-fails when declared==drawn; corpus PDFs not in the clone so the firing count is UNMEASURED - FINDINGS/30DEC-TXT-PRAKASHAN-EMPTY-TOUNICODE-BLAST-RADIUS-30DEC-agent.md | running |  |
| 18_dA-07 | 18_displacement | A | census of the 51 one-check-away 18_displacement documents - shared sig | 10:30 | landed: 51 (not 50/52); 47 of 51 carry a w:tbl, median 0.83 pt per table row; 21 families refuted; one untried (between-rows rule carrier, expected still failing); the linebox arm clears a solo-18 doc but costs 29 LO docs - a wall at HEAD - FINDINGS/30DEC-18_DISPLACEMENT-ONE-CHECK-AWAY-CENSUS-51-DOCS-30DEC-agent.md | landed | 148 of 244 carry a heading style w:sz larger than the run's with lineRule auto; 103 med_dy improve, 42 worsen, no predicate (best 82 pct) |
| 13_tA-01 | 13_text_colours | A | what is the measured cause of 13_text_colours failing 32/244 in Google | 11:30 | 11:25 | landed | FINDINGS/13_tA-01-30DEC-13-TEXT-COLOURS-CAUSE-CENSUS-agent.md |
| 45_cB-01 | 45_char_accuracy | B | what is the measured cause of 45_char_accuracy failing 45/244 in Googl | 11:30 | 11:25 | landed | FINDINGS/45_cB-01-30DEC-45-CHAR-ACCURACY-CAUSE-CENSUS-agent.md |
| StagA-01 | Stage D | A | audit of stale docx-stamp claims after the catch-up: measure_gate READ | 12:56 | 12:44 | running |  |
| 18_dB-05 | 18_displacement | B | read HYPOTHESES.md + recent FINDINGS for Stage C candidates: 18_displa | 12:56 | 12:47 | landed | discriminant is document type not a mechanism; displacement is page-wide same sign in/out of cells 34 of 34; exact-line lead refuted by measurement |
| 18_dA-08 | 18_displacement | A | does dropping the 9.5pt floor in the AUTO branch of the box-exact arm  | 15:51 | 15:40 | landed | FINDINGS/30DEC-18DIS-AUTO-FLOOR-CENSUS-30DEC-agent.md |
| 18_dB-06 | 18_displacement | B | audit the attempt 71 landing against the store and the gates | 15:51 | 15:40 | landed | FINDINGS/30DEC-ATT71-AUDIT-30DEC-agent.md |
| 18_dA-01 | 18_displacement | A | which face carries the out-of-tolerance runs of the 50 solo-18 documen | 16:45 | 16:23 | running |  |
| 18_dB-01 | 18_displacement | B | why 300_prescription_rx grew 1->2 pages under attempt 66's auto-branch | 16:45 | 16:25 | running |  |
| 18_dA-09 | 18_displacement | A | census of the 41 solo-18 docs with no <9.5pt DejaVuSerif auto paragrap | 17:49 | 17:35 | done | FINDINGS/18_dA-09-CENSUS-OF-THE-41-SOLO-18-DOCS-30DEC-agent.md |
| 18_dB-07 | 18_displacement | B | found the auto-page line over-read: spacingTw reads w:line=240 lineRul | 17:50 | 18:00 | done | FINDINGS/18_dB-07-THE-AUTO-PAGE-LINE-OVER-READ-334-30DEC-agent.md |
| 18_dA-02 | 18_displacement | A | are the 50 solo-18 gverify records current against the engine in the t | 20:00 | 19:10 | running |  |
| 18_dB-02 | 18_displacement | B | census of the empty spacer paragraph before the first table across the | 20:01 | 19:10 | running |  |
| 18_dA-03 | 18_displacement | A | shape of the 50 solo-18 documents: uniform offset or ramp, and by side | 20:48 | 20:35 | running |  |
| StagB-01 | Stage D | B | is selfcheck.py a real detector or blind - import probe over all 221 t | 20:48 | 20:40 | running |  |
| 18_dA-04 | 18_displacement | A | what makes the floored auto line's advance cascade, and the coupled mo | 21:50 | 21:30 | running |  |
| 18_dB-03 | 18_displacement | B | is the committed Google measurement store current against the tree bui | 21:50 | 21:35 | running |  |
| 18_dA-10 | 18_displacement | A | verify the classpick ceiling of 49 from the store and the skip ledger | 23:26 | 23:20 | running |  |
| 18_dB-04 | 18_displacement | B | trace 334_patent_document's 25.93 pt out-run to a construct in DocxWri | 23:26 | 23:25 | running |  |
| 18_dA-11 | 18_displacement | A | does the 1.00 pt body-to-heading w:before step generalise across the 5 | 00:03 | 23:30 | running |  |
| 18_dB-08 | 18_displacement | B | what is the ceiling of the untried between-rows rule-carrier family fo | 00:03 | 23:40 | running |  |
| 18_dA-05 | 18_displacement | A | does removing the heading styles w:sz move Google displacement toward  | 00:40 | 00:28 | running |  |
| 18_dB-09 | 18_displacement | B | which docx-visible feature separates the 50 solo-18 documents from the | 00:40 | 00:30 | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `17:12` attempt 72 on 18_displacement -> reverted (20/244 moved)
- `17:47` attempt 73 on 18_displacement -> reverted (35/244 moved)
- `17:49` agent deployed: 18_displacement / A - census of the 41 solo-18 docs with no <9.5pt DejaVuSerif auto paragraph: 27 of 4
- `17:50` agent deployed: 18_displacement / B - found the auto-page line over-read: spacingTw reads w:line=240 lineRule=auto as 
- `19:19` attempt 75 on 18_displacement -> reverted
- `19:23` attempt 76 on 18_displacement -> reverted
- `19:53` attempt 77 on 18_displacement -> reverted
- `20:00` agent deployed: 18_displacement / A - are the 50 solo-18 gverify records current against the engine in the tree
- `20:01` agent deployed: 18_displacement / B - census of the empty spacer paragraph before the first table across the 50 solo-1
- `20:01` agent landed: 18_displacement / A -> FINDINGS/30DEC-SUBAGENTS-THE-50-SOLO-18-ARE-CURRENT-AND-43-CARRY-THE-TABLE-SPACER-30DEC-fixer.md
- `20:01` agent landed: 18_displacement / B -> FINDINGS/30DEC-SPACER-CENSUS-50-SOLO-18.csv
- `20:45` attempt 78 on 18_displacement -> reverted (1/244 moved)
- `20:48` agent deployed: 18_displacement / A - shape of the 50 solo-18 documents: uniform offset or ramp, and by side of the fi
- `20:48` agent deployed: Stage D / B - is selfcheck.py a real detector or blind - import probe over all 221 tools
- `21:50` agent deployed: 18_displacement / A - what makes the floored auto line's advance cascade, and the coupled model fix
- `21:50` agent deployed: 18_displacement / B - is the committed Google measurement store current against the tree build
- `23:26` agent deployed: 18_displacement / A - verify the classpick ceiling of 49 from the store and the skip ledger
- `23:26` agent deployed: 18_displacement / B - trace 334_patent_document's 25.93 pt out-run to a construct in DocxWriter
- `23:58` attempt 81 on 18_displacement -> reverted (0/244 moved)
- `00:03` agent deployed: 18_displacement / A - does the 1.00 pt body-to-heading w:before step generalise across the 50 solo-18 
- `00:03` agent deployed: 18_displacement / B - what is the ceiling of the untried between-rows rule-carrier family for the 50 s
- `00:40` agent deployed: 18_displacement / A - does removing the heading styles w:sz move Google displacement toward zero and i
- `00:40` agent deployed: 18_displacement / B - which docx-visible feature separates the 50 solo-18 documents from the 41 clean 
- `00:40` agent landed: 18_displacement / A -> 148 of 244 carry a heading style w:sz larger than the run's with lineRule auto; 103 med_dy improve, 42 worsen, no predicate (best 82 pct)
- `00:40` agent landed: 18_displacement / B -> discriminant is document type not a mechanism; displacement is page-wide same sign in/out of cells 34 of 34; exact-line lead refuted by measurement

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
