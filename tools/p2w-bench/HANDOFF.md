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
| started | 17:02 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> 06 Dec 04:24 run: NO engine attempt, and that is the honest state - the gate refused every .docx commit and both refusals were instrument defects, closed this run. (1) GOOGLE-SAFE-MARK.json did not record which engine produced it; five w:before-any rises (policy-2col 69->130, legal-lineno-table-04 57->80, gst-invoice 34->38, delivery-challan 80->82, property-tax-receipt 115->117) were a corpus that still held the previous engine's documents - no engine commit since b27469b4, and the tree's engine emits 130 twice with a byte-identical document.xml. google_safe.py now writes engine_now() into the mark and --check prints ENGINE MOVED; mark re-stamped with that reason. (2) RANKING.csv was stamped 60d23885 = HEAD + the never-landed below-baseline charge patch; re-measured 243/243 on ebbffd9f, rank.py published, regress --stamp, measure_gate READY. Honest corpus vs 15 Nov: 84 worse (unchanged), 56 better (was 52), mean share5 7.6548->7.6515. NEXT RUN CAN LAND AN ENGINE CHANGE - that is the first time in two days. Do not re-measure the docx corpus unless the engine moves.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 200 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A, AND THE NUMBER IS STILL 4 (Google 4 refused / LibreOffice 0, all 244 current on 4c4ab5349244b4f2). TWO ARMS WERE MEASURED THROUGH DRIVE THIS RUN AND BOTH ARE WORSE - DO NOT REBUILD THEM: hRule=exact on the ruled/recut rows gives 14/14/19/2, and removing w:cantSplit from the same rows gives 14/14/19/2, against a base of 12/12/11/2 (attempts 168, 169). The exact numbers reproduce attempt 148, which already ran that family at 08:22 today. The 1.158 em Google line floor was confirmed a fourth time on seven purpose-built documents (70 paragraphs declared at 0.65 pt still take 2 pages; 57 take 1, 58 take 2; at 20 pt, 32 already overflow) - it is a CONFIRMATION of FINDINGS/18DEC-GOOGLES-LINE-BOX-IS-1-158-EM-MEASURED-... and not a discovery. WHAT IS ACTUALLY LEFT, read from the record: eq-matrix-05 has seven measured clearing arms and every one either creates a new refusal or costs the pixel leg (lineRule=auto puts 300_prescription_rx on 2 pages; autoBox=advance takes the corpus 4 -> 20 refused; the 240pt w:before shave costs eq-matrix share5 23.67 -> 38.79) - so its page count is KNOWN and the blocker is the new refusal, not the count. The same-baseline fragment merge is NOT the next lever: it clears eq-matrix 2->1 four times and has been refused four times (12 Dec 4 LO regressions; 13 Dec LO share5 25.48->42.20; 18 Dec 29 documents failing more of Google's 42 checks; 16 Dec spec only). The open question is the CHARGE MODEL, not the constant: attempt 148 replaced GOOGLE_LINE_EM 1.18 with the measured 1.158 and made all three forms worse. Full numbers and every source: FINDINGS/18DEC-GOOGLES-LINE-FLOOR-IS-1.16x-THE-FONT-AND-TWO-ROW-ARMS-ARE-WORSE-18DEC-relay.md

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 00_pexplore-01 | 00_page_count | explore | which code path appends a shape-carrier paragraph after a page's last  | 08:18 | 08:10 | running |  |
| 00_pexplore-02 | 00_page_count | explore | which code path appends a shape-carrier paragraph after a page's last  | 08:25 | 08:10 | landed | FINDINGS/17DEC-THE-CARRIER-PARAGRAPH-COSTS-ONE-SHEET-AND-THE-THREE-FORMS-ARE-NOT-ONE-MECHANISM-agent.md |
| 00_pexplore-03 | 00_page_count | explore | what does 041122 hold that a renderer bills three extra sheets for: pe | 08:25 | 08:24 | landed | FINDINGS/17DEC-041122-HOLDS-TWELVE-CARRIER-PARAGRAPHS-AND-THE-MODEL-IS-3835PT-SHORT-agent.md |
| 00_pA-07 | 00_page_count | A | why the shave on 330_cad_drawing_sheet stops 267 tw short, and one gen | 08:44 | 08:20 | running |  |
| 00_pB-03 | 00_page_count | B | Google-side share5 of the four remaining refused documents, via gpage. | 08:44 | 08:20 | running |  |
| Spil-01 | Spill discriminator: pageInkBottomPt room (254 vs 2614) separates 330 from 406 |  |  | 17:26 |  | running |  |
| Prin-01 | Printed-vs-emitted audit: AUTOPAGE auto= is pre-shave; 041122 pages 5-6 emitted 1674/1399 over |  |  | 17:26 |  | running |  |
| pagegoogle-render-census-01 | page-count | google-render-census | Which documents does Google refuse, and where exactly does the render  | 00:44 | A per-document census with want/got and the extra page's own geometry | running |  |
| lineindependent-replication-01 | lineRule | independent-replication | Does -Dp2w.lineRule=auto really take eq-matrix-05 from 2 Google pages  | 00:49 | Four page counts, or a refutation | running |  |
| 00_pA-01 | 00_page_count | A | read-only census of the three 12-page forms: which untried general arm | 06:18 | 05:25 | running |  |
| 00_pB-01 | 00_page_count | B | prove the measurement path: single-doc Google page count, single-doc e | 06:18 | 05:28 | running |  |
| eq-mA-01 | eq-matrix-05 | A | which element adds the second Google sheet: the hairline paragraph con | 07:29 | 07:02 | landed | FINDINGS/18DEC-NO-SPACING-CONSTRUCT-CAN-CARRY-A-HAIRLINE-IN-BOTH-RENDERERS-18DEC-fixer.md |
| googB-01 | google-excess | B | why the engine's predicted Google excess is 190 pt short: the uncharge | 07:29 | 08:22 | running |  |
| 00_pA-02 | 00_page_count | A | ledger of every page-count arm tried and refuted, from ATTEMPTS.json a | 08:19 | 08:04 | running |  |
| 00_pB-02 | 00_page_count | B | independent verification that the four source page counts are 9/9/10/1 | 08:19 | 08:04 | running |  |
| pagegeneral-purpose-01 | page-count:Prakashan_Print_Fidelity_Handbook | general-purpose | found the stacked-table writer defect in PdfToWord.rowTables and built | 11:55 | 11:15 | running |  |
| pagegeneral-purpose-02 | page-count:eq-matrix-05 | general-purpose | measured five scope tests over all 244 docx: the spacer/emptiness prop | 12:18 | 13:35 | running |  |
| eq-m-01 | eq-matrix-05: anchored-shape carrier paragraph is 440.6 pt of uncharged Google flow; arm removes 455.6 pt and does not clear the sheet |  |  | 14:09 |  | running |  |
| 00_pA-03 | 00_page_count | A | what Google pages 10-12 of 041122 hold and the smallest general change | 14:09 | 12:52 | running |  |
| 00_pB-04 | 00_page_count | B | which construct puts eq-matrix-05 on two Google sheets and whether any | 14:09 | 12:50 | running |  |
| 00_pA-04 | 00_page_count | A | where do 041122's three surplus pages come from - per-page flow census | 15:07 | 041122-census.md: 9 pages declared, every page has slack, flow 4.27 pages, 2653 anchors = 57.5 page-heights, page-7 table has 5.35 pt headroom | running |  |
| 00_pB-05 | 00_page_count | B | falsify the revert claim against the measurement store | 15:07 | store-audit.md: 15 of 244 google records have len(failed) != total-passed, 0 in LO, 49 docs fail exactly one check (all 18_displacement) | running |  |
| 00_pcell dose scoped to row pitch-01 | 00_page_count | cell dose scoped to row pitch | does a cell fold that is a fraction of the row's own pitch clear eq-ma | 16:02 | 4 Drive page counts per variant: 12/12/11/2 base, and whether eq-matrix reaches 1 | running |  |
| 00_pprior-arm audit-01 | 00_page_count | prior-arm audit | has the same-baseline merge ever been tried, what is the smallest meas | 16:09 | four answers with file paths, or 'not found' | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `09:43` attempt 151 on 00_page_count -> reverted
- `09:43` attempt 152 on 00_page_count -> reverted
- `09:54` attempt 153 on 00_page_count -> reverted
- `11:54` attempt 8 on page-count:Prakashan_Print_Fidelity_Handbook -> kept (1/244 moved)
- `11:55` agent deployed: page-count:Prakashan_Print_Fidelity_Handbook / general-purpose - found the stacked-table writer defect in PdfToWord.rowTables and built the sameB
- `12:05` attempt 10 on page-count:eq-matrix-05 -> reverted (0/244 moved)
- `12:18` agent deployed: page-count:eq-matrix-05 / general-purpose - measured five scope tests over all 244 docx: the spacer/emptiness property is in
- `12:18` attempt 11 on page-count:eq-matrix-05 -> reverted (0/244 moved)
- `12:35` attempt 9 on page-count:Prakashan_Print_Fidelity_Handbook -> reverted (0/244 moved)
- `13:13` attempt 163 on 00_page_count -> reverted (0/244 moved)
- `13:31` attempt 164 on 00_page_count -> kept (1/244 moved)
- `13:37` attempt 165 on 00_page_count -> reverted (0/244 moved)
- `13:41` attempt 166 on 00_page_count -> kept (2/244 moved)
- `14:09` agent deployed: eq-matrix-05: anchored-shape carrier paragraph is 440.6 pt of uncharged Google flow; arm removes 455.6 pt and does not clear the sheet /  - 
- `14:09` agent deployed: 00_page_count / A - what Google pages 10-12 of 041122 hold and the smallest general change that remo
- `14:09` agent deployed: 00_page_count / B - which construct puts eq-matrix-05 on two Google sheets and whether any general c
- `14:42` attempt 167 on 00_page_count -> reverted
- `15:07` agent deployed: 00_page_count / A - where do 041122's three surplus pages come from - per-page flow census from the 
- `15:07` agent deployed: 00_page_count / B - falsify the revert claim against the measurement store
- `16:00` attempt 168 on 00_page_count -> reverted
- `16:00` attempt 169 on 00_page_count -> reverted
- `16:02` agent deployed: 00_page_count / cell dose scoped to row pitch - does a cell fold that is a fraction of the row's own pitch clear eq-matrix 05 wi
- `16:09` agent deployed: 00_page_count / prior-arm audit - has the same-baseline merge ever been tried, what is the smallest measured count
- `16:13` attempt 170 on 00_page_count -> reverted
- `17:16` attempt 171 on 00_page_count -> reverted (0/4 moved)

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
