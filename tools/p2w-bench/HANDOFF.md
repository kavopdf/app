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
| started | 07:22 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> 30 Dec 12:xx fixer: the pipeline was UNCLAIMABLE at the start of this slot - regress.py --check refused every commit on main because ENGINE-STAMP.json said docx 6766bc0114fdab3b (a08bc71f1's build) while the tree hashes 5ff76e96bfc1f1db (d23f6d70a). Cause: a08bc71f1 edited PdfToWord.java and stamped docx WITHOUT re-measuring RANKING.csv; regress.py:_newer_than_engine compared commit times, and an uncommitted engine edit does not move that time. Fixed both: (1) re-measured the whole corpus on the tree engine (corpus-convert warm, measure-parallel -j3 x3 = 243/243, benchmarks/gate.py published RANKING.csv + STATE.json, regress.py --stamp --only docx) - 1 of 244 share5 moved, 392_statistical_console_output 1.68 -> 1.57 (better), no regressions; (2) regress.py:_newer_than_engine now returns False when any of the format's engine sources is modified/staged/untracked (STATE.json is the only evidence for a dirty engine). Commits 3467606a8 and ad4d59fad. Numbers after: Google clean 39 of 244, LibreOffice 76, refused 0/0 both, .txt 243 of 244 clean, snapshot CLEAR, gate PASS, measure_gate READY. No document became clean this run - the work was unblocking the gate.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 108 item(s) you can close - run pending.py and take them in its order before the class below. Stage C. 47_margins: three of the four lead-tab guards (!ctx.inColumn, p.align==0, i==0 floor) are now MEASURED to exclude 0 of 244 docxml (FINDINGS/30DEC-47_MARGINS-THREE-OF-THE-FOUR-GUARDS-EXCLUDE-NOTHING-MEASURED-30DEC-fixer.md) - do not re-run them; the only unprobed guard is tickStopTw<0 (needs the tick stop and the lead tab merged into one w:tabs). 18_displacement: the insideH three-term arm (26 solo documents, FINDINGS/30DEC-18_DISPLACEMENT-ONE-CHECK-AWAY-CENSUS-51-DOCS-30DEC-agent.md). Do not retry trHeight tuning, footer parts, or the wrap-charge family.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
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
| 18_dA-06 | 18_displacement | A | docx-visible predicate separating the 50 solo-18 docs from the 50 that | 01:37 | none separates them: a table-cell paragraph with w:lineRule=exact is 45/50 vs 0/50, precision 1.00 - every one of the 142 documents carrying HEAD's default cell construct fails 18_displacement | running |  |
| txtB-01 | txt | B | is the .txt ratchet gated or inert - RATCHET-TXT.json STALE MARKS | 01:37 | inert: txt_rank exits 3 and skips the whole comparison, txt_gate printed the warning and returned 0, gverify discards its output. Fixed this run: score_rc carried to the exit code, marks reset to 2721671832e0 (0 worse / 4 better) | running |  |
| 18_dA-07 | 18_displacement | A | does the Courier New auto-branch box account for legal-pleading-us-01' | 02:47 | 02:05 | running |  |
| 18_dB-10 | 18_displacement | B | what is the blast radius of widening the auto-branch box-exact face ta | 02:47 | 02:05 | running |  |
| 18_dA-12 | 18_displacement | A | is there a document-visible predicate separating attempt 86's two lose | 04:43 | 04:15 | running |  |
| 18_dB-11 | 18_displacement | B | is there a document-level predicate (page fullness, max font, anchors) | 04:43 | 04:55 | running |  |
| 18_dA-13 | 18_displacement | A | what line box does Google advance for a w:line=200 auto (fractional) l | 06:32 | 06:25 | running |  |
| 18_dB-05 | 18_displacement | B | audit the attempt 89 landing against the committed stores and gates: c | 06:32 | 07:20 | running |  |
| 18_d300-residual-01 | 18_displacement | 300-residual | What composes 300_prescription_rx's remaining +28.4 pt after attempt 8 | 08:01 | a block table + mechanism + a scoped construct, or 'none' | landed | Google-rendered the att88 .docx and reproduced its document.xml byte-for-byte: the +28.4 pt is two large terms that nearly cancel (+70.93 sum of positive steps, -39.08 negative). Largest positive: +45.10 at the 26 pt Rx paragraph written w:line=477 auto for a 23.85 pt pitch -> Google lays (477/240)*1.215*26 = 62.81 pt. Largest negative: -34.82 at the signature paragraph, whose w:before the solver raised 6395 -> 7047 tw believing the flow had shrunk. Attempt 89's floor rule (lineRule=exact when the floored pitch exceeds 240 twips) removes 31.20 pt on 300 (62.81 -> 31.59), foot drift +0.53, one page - but moves 5 of the other 35 and its real blocker is outside the 36: 312_affidavit_stamp_paper loses 59_shape_anchor. No mechanism-shaped guard isolates 300 (pitch/box ratio fails: 375 and 390 at 0.769 against 300's 0.755). |
| 18_dFOLD-DOSE-01 | 18_displacement | FOLD-DOSE | is there a dose or narrower scope of the table-spacer fold that keeps  | 08:57 | a dose/scope answer with the out_run deltas, or 'none' | landed | No dose works, a scope does. 29 needs a block shift of >= 3.005 pt (the fold delivers 3.49 pt) while the three losers tolerate at most 1.62 / 0.23 / 0.55 pt - a contradiction (29 needs f >= 0.861 of the full shift, the losers need f < 0.511 / 0.390 / 0.257). A gap floor does: fold only spacers whose gap exceeds 301 twips (29 is 317; the losers are 301, 168, 247). Measured across the arm's 30 assets: 10 documents still fold, 29 among them, the three losers byte-identical to HEAD. Also corrected two premises: the real Google shifts are 3.49 / 3.17 / 0.53-0.59 / 2.14 pt (not 7.08 / 6.71 / 7.45 / 5.51 - those ignore that the fold also raises w:before), and 29's n_out 12 -> 0 sums only failing pages (29 still has 2 runs out, inside its budget of 3). Every crossing run in the three losers had a negative dy at HEAD. Adopted as attempt 91b: Google clean 43 -> 44 of 244. |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `23:26` agent deployed: 18_displacement / B - trace 334_patent_document's 25.93 pt out-run to a construct in DocxWriter
- `23:58` attempt 81 on 18_displacement -> reverted (0/244 moved)
- `00:03` agent deployed: 18_displacement / A - does the 1.00 pt body-to-heading w:before step generalise across the 50 solo-18 
- `00:03` agent deployed: 18_displacement / B - what is the ceiling of the untried between-rows rule-carrier family for the 50 s
- `00:40` agent deployed: 18_displacement / A - does removing the heading styles w:sz move Google displacement toward zero and i
- `00:40` agent deployed: 18_displacement / B - which docx-visible feature separates the 50 solo-18 documents from the 41 clean 
- `00:40` agent landed: 18_displacement / A -> 148 of 244 carry a heading style w:sz larger than the run's with lineRule auto; 103 med_dy improve, 42 worsen, no predicate (best 82 pct)
- `00:40` agent landed: 18_displacement / B -> discriminant is document type not a mechanism; displacement is page-wide same sign in/out of cells 34 of 34; exact-line lead refuted by measurement
- `01:37` agent deployed: 18_displacement / A - docx-visible predicate separating the 50 solo-18 docs from the 50 that pass it
- `01:37` agent deployed: txt / B - is the .txt ratchet gated or inert - RATCHET-TXT.json STALE MARKS
- `02:45` attempt 84 on 18_displacement -> kept (2/244 moved)
- `02:47` agent deployed: 18_displacement / A - does the Courier New auto-branch box account for legal-pleading-us-01's negative
- `02:47` agent deployed: 18_displacement / B - what is the blast radius of widening the auto-branch box-exact face table
- `03:25` attempt 85 on 18_displacement -> reverted (34/244 moved)
- `04:31` attempt 86 on 18_displacement -> reverted (34/244 moved)
- `04:43` agent deployed: 18_displacement / A - is there a document-visible predicate separating attempt 86's two losers (300_pr
- `04:43` agent deployed: 18_displacement / B - is there a document-level predicate (page fullness, max font, anchors) separatin
- `06:32` agent deployed: 18_displacement / A - what line box does Google advance for a w:line=200 auto (fractional) line, and d
- `06:32` agent deployed: 18_displacement / B - audit the attempt 89 landing against the committed stores and gates: clean count
- `07:55` attempt 89 on 18_displacement -> reverted
- `08:01` agent deployed: 18_displacement / 300-residual - What composes 300_prescription_rx's remaining +28.4 pt after attempt 88's DejaVu
- `08:01` agent landed: 18_displacement / 300-residual -> Google-rendered the att88 .docx and reproduced its document.xml byte-for-byte: the +28.4 pt is two large terms that nearly cancel (+70.93 sum of positive steps, -39.08 negative). Largest positive: +45.10 at the 26 pt Rx paragraph written w:line=477 auto for a 23.85 pt pitch -> Google lays (477/240)*1.215*26 = 62.81 pt. Largest negative: -34.82 at the signature paragraph, whose w:before the solver raised 6395 -> 7047 tw believing the flow had shrunk. Attempt 89's floor rule (lineRule=exact when the floored pitch exceeds 240 twips) removes 31.20 pt on 300 (62.81 -> 31.59), foot drift +0.53, one page - but moves 5 of the other 35 and its real blocker is outside the 36: 312_affidavit_stamp_paper loses 59_shape_anchor. No mechanism-shaped guard isolates 300 (pitch/box ratio fails: 375 and 390 at 0.769 against 300's 0.755).
- `08:53` attempt 90 on 18_displacement -> kept
- `08:57` agent deployed: 18_displacement / FOLD-DOSE - is there a dose or narrower scope of the table-spacer fold that keeps 29_dot_lea
- `08:57` agent landed: 18_displacement / FOLD-DOSE -> No dose works, a scope does. 29 needs a block shift of >= 3.005 pt (the fold delivers 3.49 pt) while the three losers tolerate at most 1.62 / 0.23 / 0.55 pt - a contradiction (29 needs f >= 0.861 of the full shift, the losers need f < 0.511 / 0.390 / 0.257). A gap floor does: fold only spacers whose gap exceeds 301 twips (29 is 317; the losers are 301, 168, 247). Measured across the arm's 30 assets: 10 documents still fold, 29 among them, the three losers byte-identical to HEAD. Also corrected two premises: the real Google shifts are 3.49 / 3.17 / 0.53-0.59 / 2.14 pt (not 7.08 / 6.71 / 7.45 / 5.51 - those ignore that the fold also raises w:before), and 29's n_out 12 -> 0 sums only failing pages (29 still has 2 runs out, inside its budget of 3). Every crossing run in the three losers had a negative dy at HEAD. Adopted as attempt 91b: Google clean 43 -> 44 of 244.

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
