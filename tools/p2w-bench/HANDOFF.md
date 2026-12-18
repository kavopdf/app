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
| started | 15:21 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> 06 Dec 04:24 run: NO engine attempt, and that is the honest state - the gate refused every .docx commit and both refusals were instrument defects, closed this run. (1) GOOGLE-SAFE-MARK.json did not record which engine produced it; five w:before-any rises (policy-2col 69->130, legal-lineno-table-04 57->80, gst-invoice 34->38, delivery-challan 80->82, property-tax-receipt 115->117) were a corpus that still held the previous engine's documents - no engine commit since b27469b4, and the tree's engine emits 130 twice with a byte-identical document.xml. google_safe.py now writes engine_now() into the mark and --check prints ENGINE MOVED; mark re-stamped with that reason. (2) RANKING.csv was stamped 60d23885 = HEAD + the never-landed below-baseline charge patch; re-measured 243/243 on ebbffd9f, rank.py published, regress --stamp, measure_gate READY. Honest corpus vs 15 Nov: 84 worse (unchanged), 56 better (was 52), mean share5 7.6548->7.6515. NEXT RUN CAN LAND AN ENGINE CHANGE - that is the first time in two days. Do not re-measure the docx corpus unless the engine moves.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 201 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A IS STILL THE ONLY WORK, AND THE NUMBER IS 4. Read live off `gverify.py --report` at 09:24 IST on engine 4c4ab5349244b4f2, all 244 current on BOTH legs: Google refused 4, LibreOffice refused 0, Google clean 13, LibreOffice clean 68 of the documents both renderers scored. The four are 041122-Account_Opening_Form (12 for 9), Account_Opening_Form_Fillable_filled (12 for 9), Prakashan_Print_Fidelity_Handbook (11 for 10) and eq-matrix-05 (2 for 1). `7b38fcc0f` WAS REVERTED THIS RUN (`5b83db014`): its global `w:sz w:val="2"` on every anchored-shape run costs 8 documents one check each and buys no clean page - do not rebuild it. THE POD BUILDS - DO NOT BELIEVE ANY REPORT THAT SAYS IT CANNOT. `bash tools/p2w-bench/corpus-fetch.sh` (244 PDFs, 0 missing, 6 s, from this repo's own corpus-v1 release), `bash tools/p2w-bench/jdk-fetch.sh` (JDK 17 from api.adoptium.net, 4 s) and `bash tools/p2w-bench/pod-prep.sh` (pdfbox+bouncycastle from repo1.maven.org, stubs, engine, 244 conversions, 2 min 21 s) all succeed here; adoptium and maven both answer 200. The 09:07 watchdog's 'no JVM, no corpus PDFs, --ensure cannot build' was a guess and it is wrong. WHAT WAS MEASURED AND REFUTED TODAY (attempts 150-152, all reverted, HEAD kept): (1) stripping ALL 2653 anchors from 041122 still renders 11 pages for a 9-page source, so the anchored shapes are worth exactly ONE of its three surplus sheets; (2) coalescing the 2463 vector shapes per paragraph per fill looked like 12->11 and then 12->10 but it DELETES every prstGeom shape (prst="ellipse" 31 -> 0: the radio buttons), because a prstGeom carries its geometry in an attribute and has no a:path - do not rebuild it without converting prstGeom to custGeom and proving the painted set unchanged; (3) moving the page-break carrier onto the next paragraph as w:pageBreakBefore renders 12 pages, no gain, on 217 changed documents. ALSO: `breakPage()` (DocxWriter:1815) is DEAD CODE - BREAK_WHEN_UNFITTABLE is false at :552 - so the 8 carriers in 041122 come from the page loop at :2357-2364, one per source-page boundary. CORRECTED 18 DEC, DO NOT REPEAT THE OLD CLAIM: 041122's in-flow content is 3,591.0 pt for the WHOLE document (4.27 pages) and every one of its 9 declared pages has SLACK - the largest is 836.6 of 841.9 usable. The 'declares 3778/1365/877/2645/5248/3150 pt, the writer never charged those blocks' line was wrong. What fills the pages is a layer of 2,653 page-anchored drawings (57.5 page-heights of extents) carried by 20 paragraphs; the 3 surplus pages are 5.22 percent of that layer. The tightest lever in the file: the page-7 table is 832.45 of 841.9 pt over 24 rows, so 0.223 pt per row costs the page. FINDINGS/18DEC-041122-DECLARES-9-PAGES-AND-EVERY-ONE-HAS-SLACK-18DEC-fixer.md. CHEAPEST REMAINING REFUSAL: eq-matrix-05 is cleared by `-Dp2w.lineRule=auto` (Google 1 page, LibreOffice 1, measured twice on 17 Dec) and landing it costs one full-corpus Google measurement, 2-3 h of Drive calls, which this pod can now do. MEASURE WITH THE DOCUMENTED ROUTE ONLY: platform `upload` -> GOOGLEDRIVE_CREATE_FILE as application/vnd.google-apps.document -> GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE. `gcheck.py` uses GOOGLEDRIVE_UPLOAD_FROM_URL, which is a different converter. PENDING: 150 items, 5 closeable by a patch, 0 blocked on a Google measurement - but Stage A outranks the list until both refusal counts read 0. FINDINGS/18DEC-ANCHORS-ARE-ONE-PAGE-THE-COALESCING-WAS-DELETING-ELLIPSES-18DEC-relay.md carries every number above.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| consA-01 | construct | A | design a per-page switch that writes anchored txbx boxes as flowed par | 06:13 | 06:35 | running |  |
| reviB-01 | review | B | attack that design - verified the code anchors by hand: spacingTw 706  | 06:13 | 06:37 | running |  |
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

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `08:17` attempt 147 on 00_page_count -> reverted (0/244 moved)
- `08:19` agent deployed: 00_page_count / A - ledger of every page-count arm tried and refuted, from ATTEMPTS.json and 17-18 D
- `08:19` agent deployed: 00_page_count / B - independent verification that the four source page counts are 9/9/10/1 and that 
- `08:24` attempt 148 on 00_page_count -> reverted (0/244 moved)
- `08:28` attempt 149 on 00_page_count -> reverted (0/244 moved)
- `09:38` attempt 150 on 00_page_count -> reverted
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

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
