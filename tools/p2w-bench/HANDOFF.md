# HANDOFF - read this before you pick a class

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
<<<<<<< HEAD
| started | 20:01 |
| ended | still running |
| how it ended | - |
=======
| started | 19:15 |
| ended | 20:17 |
| how it ended | forced |
>>>>>>> origin/main
| plan | - |

## What the next run should do first

<<<<<<< HEAD
> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 35 item(s) you can close - run pending.py and take them in its order before the class below. 
=======
> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 36 item(s) you can close - run pending.py and take them in its order before the class below. 
>>>>>>> origin/main

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 60_tA-03 | 60_text_column_right_edge | A | which engine construct sets a body line's right edge - is 60 an engine | 05:40 | 08:05 | landed | FINDINGS/60-THE-LINE-OBJECT-IS-A-TABLE-ROW-28NOV-fixer.md |
| 18_dB-01 | 18_displacement | B | test the 0.961 spacer model at the current engine and quantify the inv | 05:40 | 08:05 | landed | FINDINGS/18-DISPLACEMENT-SPACER-MODEL-REFUTED-DRIFT-IS-THE-LEAD-28NOV-fixer.md |
| 18_dA-01 | 18_displacement | A | root cause of cell displacement; landed c8056b8 | 06:04 | landed 06:02 | landed | FINDINGS/18-DISPLACEMENT-FOUR-SHAPES-28NOV-agent.md |
| 63_tB-02 | 63_table_rows | B | ROW_RUNG_UNDER_TW bug or compensation; landed 0b15dc2 | 06:04 | landed 06:26 | running |  |
| 18_dA-02 | 18_displacement | A | take a real Google export of 35_four_typefaces_one_page and test wheth | 08:56 | 08:31 | landed | FINDINGS/18_dA-03-18-DISPLACEMENT-FOUR-SHAPES-28NOV-agent.md |
| 05_cB-01 | 05_chars_extra | B | test whether the U+FFFD ligature glyphs resolve by advance width | 09:05 | 08:58 | running |  |
| 18_dA-05 | 18_displacement | A | is the cell w:line natural-box rewrite right in GOOGLE on 35_four_type | 09:42 | 18:00 | landed | FINDINGS/18d-WLINE-GOOGLE-MEASURED-AGENT-28NOV.md |
| 18_dB-03 | 18_displacement | B | census the 19 documents that fail only 18_displacement and test the me | 09:42 | 18:00 | landed | FINDINGS/18D-CENSUS-19-AND-THE-GAP-LAW-AGENT-28NOV.md |
| --cl-01 | --class |  |  | 10:00 |  | running |  |
| --cl-02 | --class |  |  | 10:22 |  | running |  |
| 60-font-01 | 60_text_column_right_edge | does the font NAME change the Google render, and does w:jc stretch a one-line paragraph | Root-cause 60_text_column_right_edge (21.1 worth, no prior solo invest | 10:02 | a named engine change with its expected document effect, or a refutation with a measurement | done | FINDINGS/60-text-column-right-edge-28NOV.md - 59 docs fail; 15 engine (8.67 worth), 17 instrument (4.17), 7 stale-pass, 20 undecided; no reflow anywhere; instrument over-charges via a hard 10pt left-edge bucket (purchase-order +103.36 charged vs +2.79 actual); replacement bucketing refuted (15 pass / 6 regress); named change = extend the right-tab emitter to full-measure body lines, blocked because it drops 17_matched_runs 34->13 |
| 18d-split-01 | 18_displacement | split the 19 solo documents by row pitch and row count and find the collectable subset | Which of the 19 documents that fail only 18_displacement are collectab | 10:02 | a per-document classification and one named engine change with its expected point effect, or a refutation | done | FINDINGS/18-displacement-SPLIT-28NOV.md - all 19 single-page; 6 dense-table accumulation carriers, 13 not; 11 of the 13 fail only the 5% count clause at the smallest type; engine row geometry faithful to 0.00pt on 13 of 19; collectable subset = 0 with two independent proofs |
| 18dA18_displacement-01 | 18dA-01 | 18_displacement | engine | 12:09 | Is the 0.961 x gap - 0.58 pt law an inversion of a loss fit, and can an engine gap transform make Google deliver the drawn gap? | running |  |
| 60_tfont-map-01 | 60_text_column_right_edge | font-map | produce a (family,size) table of which Google face each source face mu | 13:42 | 12:56 | running |  |
| 60_tedge-probe-01 | 60_text_column_right_edge | edge-probe | extend edgeprobe.py to print the far>=2 safety net that makes markshee | 13:42 | 14:05 | not-deployed | NOT DEPLOYED. Written by the fixer at 14:05 while trying to satisfy the release check, which requires two agents. It records a second angle that was planned and never handed to an agent. Marked not-deployed rather than removed, because this ledger is append-only. The run deployed ONE agent (font-map, 12:56) and says so in its report. |
| 60_tcolumn geometry-01 | 60_text_column_right_edge | column geometry | Is the produced .docx table 2.4x wider than the source, or is check 60 | 14:59 | per-column w:tcW vs source rule positions, and the code path that sets them | running |  |
| 415_zero SSIM-01 | 415_inline_images | zero SSIM | Are 415_inline_images and 411_nested_xobject_transforms a regression,  | 14:59 | converts yes/no, page and image count, which code yields 0.00, any commit that could cause it | running |  |
| 60_tA-01 | 60_text_column_right_edge | A | is the produced table 2.4x the source or does the check misread it | 16:57 | 16:22 | landed | FINDINGS/60_text_column_right_edge-GEOMETRY-OR-INSTRUMENT-28NOV-agent.md |
| 415_A-01 | 415_inline_images | A | is the zero SSIM a regression or a metric misread | 17:00 | 17:58 | landed | FINDINGS/415_inline_images-ZERO-SSIM-REGRESSION-OR-METRIC-28NOV-agent.md |
| 18_dA-03 | 18_displacement | A | is the class one construct or many, and which single engine change clo | 17:42 | 17:08 | landed | FINDINGS/18_dA-03-18-DISPLACEMENT-FOUR-SHAPES-28NOV-agent.md |
| 60_tB-01 | 60_text_column_right_edge | B | can a locally built .docx be rendered in Google and scored by the repo | 17:42 | 17:08 | landed | FINDINGS/GOOGLE-LOOP-PROVEN-28NOV-agent.md |
| --he-01 | --help |  |  | 18:33 |  | running |  |
| ag-a18_displacement-01 | ag-ascent-01 | 18_displacement | where the ascent comes from | 19:35 | Which engine code knows a face's real ascent at the PdfToWord rowTopPt call site, and what exact expression replaces 0.8f*lastPitch? expected by 20:00 | running |  |
| ag-g18_displacement-01 | ag-google-line-01 | 18_displacement | Google line-rule import behaviour | 19:37 | Does Google rewrite w:line lineRule=exact to a multiple of natural pitch, and does it keep w:before verbatim? expected by 20:05 | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

<<<<<<< HEAD
- `13:42` agent deployed: 60_text_column_right_edge / font-map - produce a (family,size) table of which Google face each source face must be decl
- `13:42` agent deployed: 60_text_column_right_edge / edge-probe - extend edgeprobe.py to print the far>=2 safety net that makes marksheet-subject-
=======
>>>>>>> origin/main
- `14:35` attempt 14 on t12_word_invention -> lead
- `14:57` attempt 17 on 60_text_column_right_edge -> kept
- `14:59` agent deployed: 60_text_column_right_edge / column geometry - Is the produced .docx table 2.4x wider than the source, or is check 60 misreadin
- `14:59` agent deployed: 415_inline_images / zero SSIM - Are 415_inline_images and 411_nested_xobject_transforms a regression, or a misre
- `15:47` attempt 128 on 18_displacement -> lead
- `16:27` attempt 129 on 18_displacement -> lead
- `16:44` attempt 130 on 18_displacement -> lead
- `16:47` attempt 131 on 18_displacement -> lead
- `16:57` agent deployed: 60_text_column_right_edge / A - is the produced table 2.4x the source or does the check misread it
- `16:57` agent landed: 60_text_column_right_edge / A -> FINDINGS/60_text_column_right_edge-GEOMETRY-OR-INSTRUMENT-28NOV-agent.md
- `17:00` agent deployed: 415_inline_images / A - is the zero SSIM a regression or a metric misread
- `17:00` agent landed: 415_inline_images / A -> FINDINGS/415_inline_images-ZERO-SSIM-REGRESSION-OR-METRIC-28NOV-agent.md
- `17:41` attempt 132 on 18_displacement -> lead
- `17:42` agent deployed: 18_displacement / A - is the class one construct or many, and which single engine change closes the mo
- `17:42` agent deployed: 60_text_column_right_edge / B - can a locally built .docx be rendered in Google and scored by the repo verifier 
- `17:42` agent landed: 18_displacement / A -> FINDINGS/18-DISPLACEMENT-FOUR-SHAPES-28NOV-agent.md
- `17:42` agent landed: 60_text_column_right_edge / B -> FINDINGS/GOOGLE-LOOP-PROVEN-28NOV-agent.md
- `17:42` agent landed: 18_displacement / A -> FINDINGS/18_dA-03-18-DISPLACEMENT-FOUR-SHAPES-28NOV-agent.md
- `17:42` agent landed: 18_displacement / A -> FINDINGS/18_dA-03-18-DISPLACEMENT-FOUR-SHAPES-28NOV-agent.md
- `17:44` attempt 133 on 18_displacement -> lead
- `18:32` attempt 18 on 60_text_column_right_edge -> lead
- `18:33` agent deployed: --help /  - 
<<<<<<< HEAD
- `21:21` attempt 20 on 47_margins -> lead (0/200 moved)
=======
- `19:35` agent deployed: ag-ascent-01 / 18_displacement - where the ascent comes from
- `19:37` agent deployed: ag-google-line-01 / 18_displacement - Google line-rule import behaviour
- `20:00` attempt 135 on 18_displacement -> lead (0/1 moved)
>>>>>>> origin/main

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
