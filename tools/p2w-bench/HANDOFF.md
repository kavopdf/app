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
| started | 06:52 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> 06 Dec 04:24 run: NO engine attempt, and that is the honest state - the gate refused every .docx commit and both refusals were instrument defects, closed this run. (1) GOOGLE-SAFE-MARK.json did not record which engine produced it; five w:before-any rises (policy-2col 69->130, legal-lineno-table-04 57->80, gst-invoice 34->38, delivery-challan 80->82, property-tax-receipt 115->117) were a corpus that still held the previous engine's documents - no engine commit since b27469b4, and the tree's engine emits 130 twice with a byte-identical document.xml. google_safe.py now writes engine_now() into the mark and --check prints ENGINE MOVED; mark re-stamped with that reason. (2) RANKING.csv was stamped 60d23885 = HEAD + the never-landed below-baseline charge patch; re-measured 243/243 on ebbffd9f, rank.py published, regress --stamp, measure_gate READY. Honest corpus vs 15 Nov: 84 worse (unchanged), 56 better (was 52), mean share5 7.6548->7.6515. NEXT RUN CAN LAND AN ENGINE CHANGE - that is the first time in two days. Do not re-measure the docx corpus unless the engine moves.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 249 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| eq-dA-01 | eq-display-02 | A | which commit after 15 Nov moved 10_stamp_as_image | 19:55 | 19:40 | landed | FINDINGS/eq-dA-01-08DEC-10_STAMP_AS_IMAGE-BISECT.md |
| eq-dB-01 | eq-display-02 | B | which commit after 15 Nov moved eq-display-02 4.35->9.45 and can a min | 19:56 | 19:45 | landed | FINDINGS/eq-dB-01-08DEC-EQ-DISPLAY-02-BISECT.md |
| 364_Explore-01 | 364_event_ticket | Explore | root-caused the four failing checks to two constructs; measured that t | 05:04 | 04:52 | running |  |
| 311_Explore-01 | 311_fir_police_form | Explore | bisected the 5.59 regression to 8fb4f5035 (27 Nov, 10-twip row rung),  | 05:04 | 05:15 | running |  |
| fielA-01 | field | A | does gating readAnnotationAppearances on a text widget's non-empty /V  | 05:38 | 05:22 | landed | FINDINGS/09DEC-FORM-VALUE-WORDS-PLACE-THE-ANSWER-2-DOCS-CLEAN-ON-LO-THE-MARK-REFUSES-IT-fixer.md |
| 01_sA-01 | 01_stamp_rotated_15deg_upright | A | census of the 121 refusals: 108 are one drawing on one surplus sheet | 23:36 | 22:58 | landed | FINDINGS/09DEC-THE-LADDER-SQUEEZED-THE-LAYOUT-THE-PAGE-HAD-JUST-REFUSED-fixer.md |
| 01_sB-01 | 01_stamp_rotated_15deg_upright | B | ranked lever list for the extra-sheet class, with the refuted arms | 23:36 | 22:58 | running |  |
| pagepitch rung + refusal census-01 | page-count:30_mixed | pitch rung + refusal census | which of the 60 refused can the >10-row rung gate even touch, and the  | 12:38 | 11:58 | running |  |
| pagemixed-font page overflow-01 | page-count:30_mixed | mixed-font page overflow | why 30_mixed draws 2 pages in Google and the scoped auto line box that | 12:38 | 11:58 | running |  |
| --ro-01 | --role |  |  | 16:46 |  | running |  |
| Explcompleted-01 | Explore | completed | what distinguishes the 57 page-count refusals: all are OVER, 54 by exa | 17:37 | 17:24 | running |  |
| gene-01 | general-purpose |  |  | 03:07 |  | running |  |
| reseA-01 | research | A | characterise all 28 Google page-count refusals against 20 controls: al | 06:12 | 06:02 | running |  |
| explA-01 | explore | A | find every site that writes w:before/w:line for a table cell: DocxWrit | 06:12 | 06:06 | running |  |
| reseA-02 | research | A | characterise all 28 Google page-count refusals against 20 controls: al | 06:40 | 06:02 | running |  |
| explA-02 | explore | A | find every site that writes w:before/w:line for a table cell: DocxWrit | 06:40 | 06:06 | running |  |
| runcA-01 | runc | A | why a fixer run's clock restarts and why claims never release | 00:13 | done | running |  |
| pageA-01 | pagec | A | the page-delta table and the budget arithmetic behind 23 Google refusa | 00:13 | done | running |  |
| desiA-01 | design | A | is a Google line break a table row boundary or a paragraph boundary -  | 02:20 | 22:44 | running |  |
| desiB-01 | design | B | same-baseline merge design: DocxWriter.para() 4494 -> flowFromBox 4538 | 02:20 | 22:44 | running |  |
| ExplA-01 | Explore | A | inventory of the 23 Google page-count refusals from the store and the  | 03:31 | 02:20 | running |  |
| geneA-01 | general-purpose | A | why Google breaks early on 341, 330, 401 - XML and export analysis | 03:31 | 03:15 | running |  |
| pageLO-trHeight-probe-01 | page-count:341_shipping_manifest | LO-trHeight-probe | LibreOffice side of the trHeight probe: does hRule=exact clip a row de | 04:25 | 04:06 | running |  |
| pagepage-fit-1-18em-spec-01 | page-count:300_prescription_rx | page-fit-1-18em-spec | Read DocxWriter's page-fit model and produce a line-numbered spec for  | 04:25 | 04:05 | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `06:12` agent deployed: research / A - characterise all 28 Google page-count refusals against 20 controls: all MORE pag
- `06:12` agent deployed: explore / A - find every site that writes w:before/w:line for a table cell: DocxWriter.java:87
- `06:39` attempt 18 on 00_page_count -> reverted (1/244 moved)
- `06:40` agent deployed: research / A - characterise all 28 Google page-count refusals against 20 controls: all MORE pag
- `06:40` agent deployed: explore / A - find every site that writes w:before/w:line for a table cell: DocxWriter.java:87
- `13:52` attempt 2 on 360_restaurant_menu -> lead (1/244 moved)
- `14:55` attempt 22 on 00_page_count -> kept (1/244 moved)
- `17:21` attempt 24 on 00_page_count -> reverted
- `22:29` attempt 26 on 00_page_count -> kept
- `23:36` attempt 1 on page-count:320_balance_sheet_statutory -> reverted
- `23:37` attempt 2 on page-count:300_prescription_rx -> reverted
- `23:39` attempt 3 on page-count:300_prescription_rx -> reverted
- `23:42` attempt 2 on page-count:320_balance_sheet_statutory -> reverted
- `00:13` agent deployed: runc / A - why a fixer run's clock restarts and why claims never release
- `00:13` agent deployed: pagec / A - the page-delta table and the budget arithmetic behind 23 Google refusals
- `02:20` agent deployed: design / A - is a Google line break a table row boundary or a paragraph boundary - byte-read 
- `02:20` agent deployed: design / B - same-baseline merge design: DocxWriter.para() 4494 -> flowFromBox 4538-4544, w:p
- `03:31` agent deployed: Explore / A - inventory of the 23 Google page-count refusals from the store and the built docx
- `03:31` agent deployed: general-purpose / A - why Google breaks early on 341, 330, 401 - XML and export analysis
- `04:07` attempt 1 on page-count:341_shipping_manifest -> reverted
- `04:08` attempt 2 on page-count:payslip-label-left-amount-right -> reverted
- `04:24` attempt 4 on page-count:300_prescription_rx -> lead
- `04:25` agent deployed: page-count:341_shipping_manifest / LO-trHeight-probe - LibreOffice side of the trHeight probe: does hRule=exact clip a row declared bel
- `04:25` agent deployed: page-count:300_prescription_rx / page-fit-1-18em-spec - Read DocxWriter's page-fit model and produce a line-numbered spec for charging G
- `06:40` attempt 1 on page-count:77_arabic_rtl_document -> reverted

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
