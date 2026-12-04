# HANDOFF - read this before you pick a class

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
| started | 16:37 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> 60_text_column_right_edge is now measured to the bottom. The right edge is set by the FACE Google draws, and nothing else: w:jc (distribute and both), w:ind w:right, a right-aligned w:tabs tab stop and an embedded ECMA-376 font are all inert on import - the tab arrives as U+200B advancing like a space (3.06 pt where 260.06 was needed), and an embedded DejaVuSerif that LibreOffice draws exactly (539.85 pt vs source 538.63) Google draws as ArialMT at 477.66 pt with a byte-identical verdict to the same file with no font parts. Mechanism: Google has no DejaVu Serif and substitutes Arial, 1.151x narrower (fontTools). 58 documents fail 60, 5 are blocked by 60 alone, 29 are DejaVu-dominant. The candidate fix is BASE14 dejavuserif->Verdana: measured in Google it moves 313 from 82.66% to 94.32% share@5px and 321 from 83.18% to 95.17% (page-wide ink, not just the max edge), and it is metric-defensible (Verdana/Arial 1.157 vs DejaVuSerif/Arial 1.151). It is NOT committed because it costs check 53 (which passes the face Google destroys and fails the face Google reproduces) AND because this box has no Verdana: fc-match resolves it to Noto Sans, 8% narrower than DejaVu Serif, so the LibreOffice leg would get worse and regress.py refuses. One w:rFonts string cannot serve two renderers with disjoint font catalogues - that decision is the next run's, and non-negotiable 1 already says Google is the truth.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 69 item(s) you can close - run pending.py and take them in its order before the class below. land the 18-displacement cellBaseY-rowTopPagePt lead (FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md) - it is a bounded change on the single-paragraph cell path with two falsifiers named

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 18_deng-01 | 18_displacement | eng | the exact engine site that emits a text box as an anchor, and the smal | 02:32 | 02:22 | landed | FINDINGS/18-ROW-RUNG-RUNGS-ARE-COARSE-AND-THE-BOX-IS-LIVE-BUT-NOT-LINEAR-04DEC-fixer.md |
| 18_dcensus-02 | 18_displacement | census | how many documents become CLEAN if the text-box construct is fixed, an | 02:32 | 02:22 | landed | FINDINGS/18-ROW-RUNG-RUNGS-ARE-COARSE-AND-THE-BOX-IS-LIVE-BUT-NOT-LINEAR-04DEC-fixer.md |
| 18_dA-06 | 18_displacement | A | does the deficit raise fire on cells that are already placed, and is t | 03:40 | 03:37 | running |  |
| 18_dB-06 | 18_displacement | B | is 18_displacement a faithful predictor of Google on the 21 documents  | 03:40 | 03:52 | running |  |
| 18ra-01 | 18ramp / A / 2S96KFRGWH88XAQWHY286CYMZJ - per-row ramp refuted 3 ways |  |  | 03:53 |  | landed | FINDINGS/18ra-01-18-ROW-RAMP-REFUTED-THREE-WAYS-AND-THE-RESIDUAL-IS-ABOVE-THE-TABLE-04DEC-fixer.md |
| 60ed-01 | 60edge / B / 2NH5PQR5PR8FVA9R3SBM5WEYT3 - 60 right edge root cause |  |  | 03:53 |  | landed | FINDINGS/60ed-01-60-DISTRIBUTE-IS-IGNORED-BY-GOOGLE-04DEC-fixer.md |
| 60_tA-01 | 60_text_column_right_edge | A | does a right-aligned w:tabs tab stop move the drawn right edge in Goog | 04:35 | 04:20 | landed | FINDINGS/RIGHT-TAB-STOP-INERT-04DEC-agentA.md |
| 60_tB-02 | 60_text_column_right_edge | B | which declared family makes a line end at the source's x, and what doe | 04:35 | 04:20 | landed | FINDINGS/GOOGLE-FACE-SUBSTITUTION-MAP-04DEC-agentB.md |
| face-01 | 60_text_column_right_edge | risk test | does declaring Verdana where the engine declares DejaVu Serif/Sans mak | 05:00 | a per-document table and a verdict | landed | FINDINGS/face-01-FACE-RENAME-TWELVE-DOCUMENTS-MEASURED-04DEC-agent.md |
| 18rule-01 | 18_displacement | target census | which of the 21 solo-18 documents have alternating declared row height | 05:52 | a 21-row table | dead | FINDINGS/18rule-01-SUBAGENT-HAS-NO-CORPUS-AND-THE-HRULE-CAVEAT-04DEC-agent.md |
| armcA-01 | armc-txtleg | A | can scope.py prove a DocxWriter-only edit cannot move the .txt table,  | 08:30 | 08:55 | landed | tools/p2w-bench/FINDINGS/armcA-01-TXT-LEG-SCOPE-AND-ORDERSTAMPS-04DEC-agentA.md |
| armcB-01 | armc-google | B | which of the 33 one-check-from-clean documents would Arm C (cell-fill  | 08:30 | 08:55 | landed | tools/p2w-bench/FINDINGS/armcB-01-GOOGLE-CENSUS-OF-ARMC-04DEC-agentB.md |
| 60_tright-edge verdict-01 | 60_text_column_right_edge | right-edge verdict | is 60_text_column_right_edge an engine defect or an instrument false p | 09:32 | a verdict with the exact file:line evidence and a patch or a measurement | running |  |
| 18_done-check census-01 | 18_displacement | one-check census | which of the two known 18_displacement mechanisms each one-check docum | 09:32 | a ranked table naming the single construct that closes the most documents | running |  |
| 18_dcarrA-02 landing plan-01 | 18_displacement | carrA-02 landing plan | what does the carrier-merge patch change, and which corpus documents b | 12:21 | a landing plan with the clean-document count | landed | carrA-02-LANDS-ZERO-CLEAN-DOCUMENTS-04DEC-agent.md |
| 18_dsub-construct split-01 | 18_displacement | sub-construct split | split the 119-document 18 population into sub-constructs, each with a  | 12:21 | a ranked lever table naming the next document to attempt | landed | 18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md |
| 18_dA-01 | 18_displacement | A | design the two-pass trHeight landing from the 18-* findings and DocxWr | 14:20 | 14:05 | running |  |
| 18_dB-01 | 18_displacement | B | build the cheapest-route table from DOCS-RANKING-GOOGLE.md and FINDING | 14:20 | 14:05 | running |  |
| tablExplore-01 | table regression bisect | Explore | which engine commit caused the 68 share5 regressions | 14:52 | 14:27 | running |  |
| rungExplore-01 | rung gate separator | Explore | what separates the rows the rung helps from the ones it hurts | 14:52 | 14:35 | running |  |
| 18_dA-02 | 18_displacement | A | digest of the 15 built patches: what is proven, refused, refuted | 15:41 | 15:35 | running |  |
| 18_dB-02 | 18_displacement | B | locate the emitter line that compresses an empty spacer | 15:41 | 15:35 | running |  |
| regrA-01 | regression-bisect | A | which engine commit raised share5 on the 66 regression documents, and  | 16:37 | 16:12 | landed | FINDINGS/04DEC-REGRESSION-LIST-IS-A-LIBREOFFICE-ARTIFACT-ELECTRICITY-BILL-47-47-1446-fixer.md |
| one-B-01 | one-check-docs | B | which single check finishes the most of the 33 documents that fail exa | 16:37 | 16:15 | landed | FINDINGS/PENDING-COUNTS-ONLY-WORK-AND-14-ROWS-CLOSED-BY-MEASUREMENT-1700-fixer.md |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `12:21` agent deployed: 18_displacement / carrA-02 landing plan - what does the carrier-merge patch change, and which corpus documents become CLEA
- `12:21` agent deployed: 18_displacement / sub-construct split - split the 119-document 18 population into sub-constructs, each with a lever and 
- `12:21` agent landed: 18_displacement / carrA-02 landing plan -> carrA-02-LANDS-ZERO-CLEAN-DOCUMENTS-04DEC-agent.md
- `12:21` agent landed: 18_displacement / sub-construct split -> 18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md
- `12:24` attempt 1 on 46_text_crossing_rule -> lead
- `13:28` attempt 1 on 26_text_overlap -> kept
- `13:32` attempt 1 on 61_blank_not_filled -> kept
- `13:35` attempt 19 on 32_stroke_lines -> kept
- `13:51` pending.py item 1 (18-ROW-RUNG-RUNGS-ARE-COARSE...04DEC-fixer.md) is carry-over from the 12:18 run and is still unlanded: it needs an engine change plus the full 244-key corpus pass (43 min score-slice) before the gate will pass. Not startable in this slot; released with --force for that reason, not for lack of work.
- `14:18` attempt 238 on 18_displacement -> lead
- `14:20` agent deployed: 18_displacement / A - design the two-pass trHeight landing from the 18-* findings and DocxWriter.java
- `14:20` agent deployed: 18_displacement / B - build the cheapest-route table from DOCS-RANKING-GOOGLE.md and FINDINGS/
- `14:20` agent landed: 18_displacement / A -> FINDINGS/AGENTS-GET-NO-REPO-AND-NO-CORPUS-04DEC-fixer.md
- `14:20` agent landed: 18_displacement / B -> FINDINGS/AGENTS-GET-NO-REPO-AND-NO-CORPUS-04DEC-fixer.md
- `14:52` agent deployed: table regression bisect / Explore - which engine commit caused the 68 share5 regressions
- `14:52` agent deployed: rung gate separator / Explore - what separates the rows the rung helps from the ones it hurts
- `14:59` attempt 239 on 18_displacement -> lead (0/12 moved)
- `15:41` agent deployed: 18_displacement / A - digest of the 15 built patches: what is proven, refused, refuted
- `15:41` agent deployed: 18_displacement / B - locate the emitter line that compresses an empty spacer
- `15:41` attempt 240 on 18_displacement -> lead
- `16:23` attempt 241 on 18_displacement -> lead
- `16:37` agent deployed: regression-bisect / A - which engine commit raised share5 on the 66 regression documents, and the cheape
- `16:37` agent deployed: one-check-docs / B - which single check finishes the most of the 33 documents that fail exactly one c
- `16:37` agent landed: regression-bisect / A -> FINDINGS/04DEC-REGRESSION-LIST-IS-A-LIBREOFFICE-ARTIFACT-ELECTRICITY-BILL-47-47-1446-fixer.md
- `16:37` agent landed: one-check-docs / B -> FINDINGS/PENDING-COUNTS-ONLY-WORK-AND-14-ROWS-CLOSED-BY-MEASUREMENT-1700-fixer.md

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
