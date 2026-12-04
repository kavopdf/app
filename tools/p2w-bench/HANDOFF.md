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
| started | 01:23 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> 60_text_column_right_edge is now measured to the bottom. The right edge is set by the FACE Google draws, and nothing else: w:jc (distribute and both), w:ind w:right, a right-aligned w:tabs tab stop and an embedded ECMA-376 font are all inert on import - the tab arrives as U+200B advancing like a space (3.06 pt where 260.06 was needed), and an embedded DejaVuSerif that LibreOffice draws exactly (539.85 pt vs source 538.63) Google draws as ArialMT at 477.66 pt with a byte-identical verdict to the same file with no font parts. Mechanism: Google has no DejaVu Serif and substitutes Arial, 1.151x narrower (fontTools). 58 documents fail 60, 5 are blocked by 60 alone, 29 are DejaVu-dominant. The candidate fix is BASE14 dejavuserif->Verdana: measured in Google it moves 313 from 82.66% to 94.32% share@5px and 321 from 83.18% to 95.17% (page-wide ink, not just the max edge), and it is metric-defensible (Verdana/Arial 1.157 vs DejaVuSerif/Arial 1.151). It is NOT committed because it costs check 53 (which passes the face Google destroys and fails the face Google reproduces) AND because this box has no Verdana: fc-match resolves it to Noto Sans, 8% narrower than DejaVu Serif, so the LibreOffice leg would get worse and regress.py refuses. One w:rFonts string cannot serve two renderers with disjoint font catalogues - that decision is the next run's, and non-negotiable 1 already says Google is the truth.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 113 item(s) you can close - run pending.py and take them in its order before the class below. land the 18-displacement cellBaseY-rowTopPagePt lead (FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md) - it is a bounded change on the single-paragraph cell path with two falsifiers named

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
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
| reseA-01 | research | A | which single construct finishes the most one-check documents | 23:37 | 22:31 | running |  |
| reseB-01 | research | B | which commit caused the worst share5 regression and is reverting it sa | 23:37 | 22:40 | running |  |
| eq-rA-01 | eq-regressions | A | root-cause the three equation regressions to a commit and method, repl | 00:22 | 00:05 | landed | FINDINGS/TXT-TABLE-REMEASURED-ON-c14083d9-AND-THE-GATE-DEADLOCK-04DEC-fixer.md |
| txt-A-01 | txt-six-regressions | A | which of the six txt rows are writer damage and which are over-strict  | 00:59 | 00:35 | landed | FINDINGS/txt-six-regressions-verdict-191944-cc34.md |
| One--01 | One-check clusters: 36 docs fail exactly one check; 18_displacement holds 25 store-wide and 16 on the current engine, the only cluster with a measured Google 42/42 (6 docs); 61_blank_not_filled needs only a re-collect; do not open 60 or 47 |  |  | 02:25 |  | running |  |
| Txt -01 | Txt regressions: all five rows measured; one guard TxtWriter.java:802 'if (col <= end) col = end + 1' produces the three t13 rows and is load-bearing, the fix needs per-cell right edges not a threshold; t12 is the widget /AP state text |  |  | 02:25 |  | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `16:23` attempt 241 on 18_displacement -> lead
- `16:37` agent deployed: regression-bisect / A - which engine commit raised share5 on the 66 regression documents, and the cheape
- `16:37` agent deployed: one-check-docs / B - which single check finishes the most of the 33 documents that fail exactly one c
- `16:37` agent landed: regression-bisect / A -> FINDINGS/04DEC-REGRESSION-LIST-IS-A-LIBREOFFICE-ARTIFACT-ELECTRICITY-BILL-47-47-1446-fixer.md
- `16:37` agent landed: one-check-docs / B -> FINDINGS/PENDING-COUNTS-ONLY-WORK-AND-14-ROWS-CLOSED-BY-MEASUREMENT-1700-fixer.md
- `17:22` attempt 26 on t01_word_accuracy -> lead
- `17:43` attempt 27 on t01_word_accuracy -> lead
- `17:45` attempt 28 on t01_word_accuracy -> lead
- `18:30` attempt 242 on 18_displacement -> lead
- `18:33` attempt 45 on 60_text_column_right_edge -> reverted
- `18:34` attempt 243 on 18_displacement -> reverted
- `20:13` attempt 245 on 18_displacement -> kept
- `22:46` attempt 246 on 18_displacement -> lead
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

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
