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
| started | 06:02 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> 60_text_column_right_edge is now measured to the bottom. The right edge is set by the FACE Google draws, and nothing else: w:jc (distribute and both), w:ind w:right, a right-aligned w:tabs tab stop and an embedded ECMA-376 font are all inert on import - the tab arrives as U+200B advancing like a space (3.06 pt where 260.06 was needed), and an embedded DejaVuSerif that LibreOffice draws exactly (539.85 pt vs source 538.63) Google draws as ArialMT at 477.66 pt with a byte-identical verdict to the same file with no font parts. Mechanism: Google has no DejaVu Serif and substitutes Arial, 1.151x narrower (fontTools). 58 documents fail 60, 5 are blocked by 60 alone, 29 are DejaVu-dominant. The candidate fix is BASE14 dejavuserif->Verdana: measured in Google it moves 313 from 82.66% to 94.32% share@5px and 321 from 83.18% to 95.17% (page-wide ink, not just the max edge), and it is metric-defensible (Verdana/Arial 1.157 vs DejaVuSerif/Arial 1.151). It is NOT committed because it costs check 53 (which passes the face Google destroys and fails the face Google reproduces) AND because this box has no Verdana: fc-match resolves it to Noto Sans, 8% narrower than DejaVu Serif, so the LibreOffice leg would get worse and regress.py refuses. One w:rFonts string cannot serve two renderers with disjoint font catalogues - that decision is the next run's, and non-negotiable 1 already says Google is the truth.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 109 item(s) you can close - run pending.py and take them in its order before the class below. land the 18-displacement cellBaseY-rowTopPagePt lead (FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md) - it is a bounded change on the single-paragraph cell path with two falsifiers named

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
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
| reseA-01 | research | A | which single construct finishes the most one-check documents | 23:37 | 22:31 | running |  |
| reseB-01 | research | B | which commit caused the worst share5 regression and is reverting it sa | 23:37 | 22:40 | running |  |
| eq-rA-01 | eq-regressions | A | root-cause the three equation regressions to a commit and method, repl | 00:22 | 00:05 | landed | FINDINGS/TXT-TABLE-REMEASURED-ON-c14083d9-AND-THE-GATE-DEADLOCK-04DEC-fixer.md |
| txt-A-01 | txt-six-regressions | A | which of the six txt rows are writer damage and which are over-strict  | 00:59 | 00:35 | landed | FINDINGS/txt-six-regressions-verdict-191944-cc34.md |
| One--01 | One-check clusters: 36 docs fail exactly one check; 18_displacement holds 25 store-wide and 16 on the current engine, the only cluster with a measured Google 42/42 (6 docs); 61_blank_not_filled needs only a re-collect; do not open 60 or 47 |  |  | 02:25 |  | running |  |
| Txt -01 | Txt regressions: all five rows measured; one guard TxtWriter.java:802 'if (col <= end) col = end + 1' produces the three t13 rows and is load-bearing, the fix needs per-cell right edges not a threshold; t12 is the widget /AP state text |  |  | 02:25 |  | running |  |
| rc2A-01 | rc2 | A | find the exception behind error:rc2 on 600_reviewed_invoice_with_annot | 02:41 | 02:10 | running |  |
| t13A-01 | t13 | A | fix t13_amount_columns on three documents with the page's own per-cell | 02:41 | 02:20 | running |  |
| t13 -01 | t13 reflow patch: wrote and measured the TxtWriter reflow from the 05:18 description |  |  | 06:55 |  | running |  |
| 6FVPWECFTV83GVP9N314GQK4P5 | 46_text_crossing_rule | 46_text_crossing_rule | bus-timetable rule crossing | 07:50 | which rule do the 13 runs cross, and where is it drawn in the render vs the source? | landed | tools/p2w-bench/FINDINGS/46_text_crossing_rule-BUS-RULE-POSITION-020005-fb06.md |
| 5T0WWAKNGZ8TX9PPZ8ZA5ZB040 | 59_shape_anchor | 59_shape_anchor | anchored drawing position | 07:50 | what is the mechanism by which an anchored shape lands off its source position, and which documents does it explain? | landed | tools/p2w-bench/FINDINGS/59_shape_anchor-ANCHOR-MECHANISM-021332-219d.md |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `23:35` attempt 247 on 18_displacement -> lead (1/9 moved)
- `23:37` agent deployed: research / A - which single construct finishes the most one-check documents
- `23:37` agent deployed: research / B - which commit caused the worst share5 regression and is reverting it safe
- `23:39` attempt 248 on 18_displacement -> lead (0/1 moved)
- `23:40` attempt 249 on 18_displacement -> lead (0/1 moved)
- `00:22` agent deployed: eq-regressions / A - root-cause the three equation regressions to a commit and method, replay the fol
- `00:22` agent landed: eq-regressions / A -> FINDINGS/TXT-TABLE-REMEASURED-ON-c14083d9-AND-THE-GATE-DEADLOCK-04DEC-fixer.md
- `00:57` attempt 4 on t02_position -> lead
- `00:59` agent deployed: txt-six-regressions / A - which of the six txt rows are writer damage and which are over-strict checks
- `00:59` agent landed: txt-six-regressions / A -> FINDINGS/txt-six-regressions-verdict-191944-cc34.md
- `02:25` agent deployed: One-check clusters: 36 docs fail exactly one check; 18_displacement holds 25 store-wide and 16 on the current engine, the only cluster with a measured Google 42/42 (6 docs); 61_blank_not_filled needs only a re-collect; do not open 60 or 47 /  - 
- `02:25` agent deployed: Txt regressions: all five rows measured; one guard TxtWriter.java:802 'if (col <= end) col = end + 1' produces the three t13 rows and is load-bearing, the fix needs per-cell right edges not a threshold; t12 is the widget /AP state text /  - 
- `02:40` attempt 5 on t02_position -> kept (4/244 moved)
- `02:40` attempt 27 on t12_word_invention -> kept (1/244 moved)
- `02:41` agent deployed: rc2 / A - find the exception behind error:rc2 on 600_reviewed_invoice_with_annotations and
- `02:41` agent deployed: t13 / A - fix t13_amount_columns on three documents with the page's own per-cell right edg
- `02:42` attempt 9 on t13_amount_columns -> error (0/244 moved)
- `04:44` attempt 28 on t12_word_invention -> kept (2/244 moved)
- `05:51` attempt 10 on t13_amount_columns -> lead
- `07:14` attempt 11 on t13_amount_columns -> lead (0/244 moved)
- `07:50` agent deployed: 6FVPWECFTV83GVP9N314GQK4P5 / 46_text_crossing_rule - bus-timetable rule crossing
- `07:50` agent deployed: 5T0WWAKNGZ8TX9PPZ8ZA5ZB040 / 59_shape_anchor - anchored drawing position
- `07:50` attempt 1 on 27_text_off_page -> lead (0/244 moved)
- `07:51` attempt 2 on 27_text_off_page -> lead (0/244 moved)
- `07:53` attempt 3 on 27_text_off_page -> lead (0/244 moved)

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
