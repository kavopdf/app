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
| started | 17:00 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> Stage C open (Google refused 0, LO refused 0, snapshot CLEAR). Google clean 45, LO 79, txt 243. Attempt 97: attempt-95 face-box construct widened from ctx.inColumn to all paragraphs -> 84 docxml moved, 84 measured in Google (release p2w-att96-scope-31dec, suffix att96scope): 61_two_col_abstract_spanning CLEAN, but 70 lost clean and balance-sheet-and-profit-loss, landscape-page-inside-portrait-document, newspaper-2col-fullwidth-headline each lost a check. Reverted; engine 7e2fef3ec862abd5. Next: probe Google's TNR line box per w:sz; the face table (DejaVuSerif 1.2002/DejaVuSans 1.215) is supported by out_runs slope on 301/302/303/342/374 but refuted on 316/370/365 - not yet landed.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 107 item(s) you can close - run pending.py and take them in its order before the class below. 18_displacement: measure Google's TNR line box per w:sz (synthetic probe at sz 16/17/18/19/20) - attempt 97 (widening attempt 95's face box to all paragraphs) gained 61 but lost 70 and 3 others because the 1.1499em box over-corrects at w:sz=18; the box looks quantised to a 0.1pt grid (8.5->9.8, 9.0->10.5)

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 18_dA-04 | 18_displacement | A | what makes the floored auto line's advance cascade, and the coupled mo | 21:50 | 21:30 | landed | FINDINGS/18_dA-98-SCALED-PREV-LINE-LAW-31DEC-agent.md |
| 18_dB-03 | 18_displacement | B | is the committed Google measurement store current against the tree bui | 21:50 | 21:35 | landed | FINDINGS/18_dB-98-GAIN-LOSS-PREDICATE-31DEC-agent.md |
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
| 18_dA-01 | 18_displacement | A | what Google charges an empty table-spacer paragraph: exact line is 2.2 | 11:32 | 11:55 | running |  |
| 18_dB-01 | 18_displacement | B | is there a docx-visible predicate that widens the spacer fold past hai | 11:32 | 11:59 | running |  |
| 18_dA-08 | 18_displacement | A | scope census: how many of the 47 solo-18 documents change when the fac | 15:39 | 15:02 | landed | FINDINGS/18_dA-08-18_dB-06-31DEC-18_DISPLACEMENT-ATT97-SCOPE-WIDENING-REFUTED-1-GAIN-4-LOSSES-31DEC-fixer.md |
| 18_dB-06 | 18_displacement | B | face-box drift fit on the 17 solo-18 documents with DejaVu faces, from | 15:39 | 15:05 | landed | FINDINGS/18_dA-08-18_dB-06-31DEC-18_DISPLACEMENT-ATT97-SCOPE-WIDENING-REFUTED-1-GAIN-4-LOSSES-31DEC-fixer.md |
| 18_dA-02 | 18_displacement | A | does the 0.2*box_prev+0.8*box_this advance law hold when the previous  | 16:49 | 16:05 | running |  |
| 18_dB-02 | 18_displacement | B | does any docx/store-visible predicate separate the 5 gains from the 11 | 16:49 | 16:05 | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `04:43` agent deployed: 18_displacement / B - is there a document-level predicate (page fullness, max font, anchors) separatin
- `06:32` agent deployed: 18_displacement / A - what line box does Google advance for a w:line=200 auto (fractional) line, and d
- `06:32` agent deployed: 18_displacement / B - audit the attempt 89 landing against the committed stores and gates: clean count
- `07:55` attempt 89 on 18_displacement -> reverted
- `08:01` agent deployed: 18_displacement / 300-residual - What composes 300_prescription_rx's remaining +28.4 pt after attempt 88's DejaVu
- `08:01` agent landed: 18_displacement / 300-residual -> Google-rendered the att88 .docx and reproduced its document.xml byte-for-byte: the +28.4 pt is two large terms that nearly cancel (+70.93 sum of positive steps, -39.08 negative). Largest positive: +45.10 at the 26 pt Rx paragraph written w:line=477 auto for a 23.85 pt pitch -> Google lays (477/240)*1.215*26 = 62.81 pt. Largest negative: -34.82 at the signature paragraph, whose w:before the solver raised 6395 -> 7047 tw believing the flow had shrunk. Attempt 89's floor rule (lineRule=exact when the floored pitch exceeds 240 twips) removes 31.20 pt on 300 (62.81 -> 31.59), foot drift +0.53, one page - but moves 5 of the other 35 and its real blocker is outside the 36: 312_affidavit_stamp_paper loses 59_shape_anchor. No mechanism-shaped guard isolates 300 (pitch/box ratio fails: 375 and 390 at 0.769 against 300's 0.755).
- `08:53` attempt 90 on 18_displacement -> kept
- `08:57` agent deployed: 18_displacement / FOLD-DOSE - is there a dose or narrower scope of the table-spacer fold that keeps 29_dot_lea
- `08:57` agent landed: 18_displacement / FOLD-DOSE -> No dose works, a scope does. 29 needs a block shift of >= 3.005 pt (the fold delivers 3.49 pt) while the three losers tolerate at most 1.62 / 0.23 / 0.55 pt - a contradiction (29 needs f >= 0.861 of the full shift, the losers need f < 0.511 / 0.390 / 0.257). A gap floor does: fold only spacers whose gap exceeds 301 twips (29 is 317; the losers are 301, 168, 247). Measured across the arm's 30 assets: 10 documents still fold, 29 among them, the three losers byte-identical to HEAD. Also corrected two premises: the real Google shifts are 3.49 / 3.17 / 0.53-0.59 / 2.14 pt (not 7.08 / 6.71 / 7.45 / 5.51 - those ignore that the fold also raises w:before), and 29's n_out 12 -> 0 sums only failing pages (29 still has 2 runs out, inside its budget of 3). Every crossing run in the three losers had a negative dy at HEAD. Adopted as attempt 91b: Google clean 43 -> 44 of 244.
- `09:33` attempt 91 on 18_displacement -> reverted (8/244 moved)
- `11:32` agent deployed: 18_displacement / A - what Google charges an empty table-spacer paragraph: exact line is 2.29x its dec
- `11:32` agent deployed: 18_displacement / B - is there a docx-visible predicate that widens the spacer fold past hairline-and-
- `14:23` attempt 94 on 18_displacement -> reverted (0/244 moved)
- `15:38` attempt 95 on 18_displacement -> reverted (1/244 moved)
- `15:39` agent deployed: 18_displacement / A - scope census: how many of the 47 solo-18 documents change when the face-box cons
- `15:39` agent deployed: 18_displacement / B - face-box drift fit on the 17 solo-18 documents with DejaVu faces, from the store
- `15:39` agent landed: 18_displacement / A -> FINDINGS/18_dA-08-18_dB-06-31DEC-18_DISPLACEMENT-ATT97-SCOPE-WIDENING-REFUTED-1-GAIN-4-LOSSES-31DEC-fixer.md
- `15:39` agent landed: 18_displacement / B -> FINDINGS/18_dA-08-18_dB-06-31DEC-18_DISPLACEMENT-ATT97-SCOPE-WIDENING-REFUTED-1-GAIN-4-LOSSES-31DEC-fixer.md
- `15:40` agent landed: 18_dA-08 /  -> FINDINGS/18_dA-08-18_dB-06-31DEC-18_DISPLACEMENT-ATT97-SCOPE-WIDENING-REFUTED-1-GAIN-4-LOSSES-31DEC-fixer.md
- `15:41` agent landed: 18_dB-06 /  -> FINDINGS/18_dA-08-18_dB-06-31DEC-18_DISPLACEMENT-ATT97-SCOPE-WIDENING-REFUTED-1-GAIN-4-LOSSES-31DEC-fixer.md
- `16:38` attempt 96 on 18_displacement -> reverted
- `16:49` agent deployed: 18_displacement / A - does the 0.2*box_prev+0.8*box_this advance law hold when the previous paragraph'
- `16:49` agent landed: 18_displacement / A -> FINDINGS/18_dA-98-SCALED-PREV-LINE-LAW-31DEC-agent.md
- `16:49` agent deployed: 18_displacement / B - does any docx/store-visible predicate separate the 5 gains from the 11 losses of
- `16:49` agent landed: 18_displacement / B -> FINDINGS/18_dB-98-GAIN-LOSS-PREDICATE-31DEC-agent.md

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
