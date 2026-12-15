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
| started | 22:22 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> 06 Dec 04:24 run: NO engine attempt, and that is the honest state - the gate refused every .docx commit and both refusals were instrument defects, closed this run. (1) GOOGLE-SAFE-MARK.json did not record which engine produced it; five w:before-any rises (policy-2col 69->130, legal-lineno-table-04 57->80, gst-invoice 34->38, delivery-challan 80->82, property-tax-receipt 115->117) were a corpus that still held the previous engine's documents - no engine commit since b27469b4, and the tree's engine emits 130 twice with a byte-identical document.xml. google_safe.py now writes engine_now() into the mark and --check prints ENGINE MOVED; mark re-stamped with that reason. (2) RANKING.csv was stamped 60d23885 = HEAD + the never-landed below-baseline charge patch; re-measured 243/243 on ebbffd9f, rank.py published, regress --stamp, measure_gate READY. Honest corpus vs 15 Nov: 84 worse (unchanged), 56 better (was 52), mean share5 7.6548->7.6515. NEXT RUN CAN LAND AN ENGINE CHANGE - that is the first time in two days. Do not re-measure the docx corpus unless the engine moves.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 200 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 9, LibreOffice refused 0 - read live off gverify.py --report on engine 7cef7b3b4a2da27c, 244 of 244 measured (15 Dec 22:5x, this run). THE 15 / 6 IN THIS LINE UNTIL NOW WAS STALE: it was written 14 Dec and no tool produced it after that. THE 9 ARE ONE-SHEET AND MULTI-SHEET, AND THE ARM IS MEASURED (15 Dec, this run, Drive with a unique tag per arm): a w:before SHAVE CLEARS 6 OF THE 9 to their source page count - script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt - and the three multi-sheet documents (041122, Fillable, Prakashan) each lose exactly one surplus sheet 12 -> 11 and plateau there, 480 pt buying nothing over 240. IT IS REFUTED AS A FIX ON THE PIXEL LEG: measure_doc head-vs-arm gives share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, 7.08 -> 12.94 on 330_cad_drawing_sheet, 4.76 -> 6.74 on 300_prescription_rx, 2.08 -> 4.53 on price-list-right-aligned-amounts, 80.12 -> 67.86 on itr. The page count is bought with the placement. Do NOT re-run it unchanged. See FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json (the measured dose table). AND THE ARM THAT HAS NO PIXEL COST IS UNTRIED: 300_prescription_rx at 60 pt had a second sheet with NO text block on it at all - a counter, not a sheet - and at 120 pt was one page. gverify.py --report already prints 'EMPTY: a counter, not a sheet' beside such a page. Removing whatever construct is being given that sheet closes a refusal without moving any ink. AND THERE IS NO MODEL-SIDE SCOPE FOR ANY DOSED SHAVE: writtenTw and pageBudgetTw were read off the engine for all 244 this run and 52 documents sit within 500 tw of their budget while 45 of them are NOT refused, so no headroom threshold separates a page Google breaks from one it does not. Any automatic dose would shave 45 correct documents. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| geneB-02 | general | B | rank the next page-count arms from the surplus-page tables | 16:10 | 16:33 | landed | caught that Account_Opening_Form_Fillable_filled's store row (14) disagreed with the 244-row baseline (12); corrected, and ranked the fit-budget arm first |
| 00_pA-02 | 00_page_count | A | does the body-gap arm at DocxWriter 2496 change any refusal | 18:14 | 16:30 | running |  |
| 00_pB-02 | 00_page_count | B | why does LibreOffice refuse three documents Google measures clean | 18:14 | 16:32 | running |  |
| pagemodel-undercharge-01 | page-count | model-undercharge | why does the writer judge 401_trifold_brochure at 6233 tw of a 11904 t | 20:07 | file:line mechanism and one general arm | landed | FINDINGS/401-MODEL-UNDERCHARGE-IS-THE-FULL-SHEET-PANEL-14DEC-agent.md |
| pageharness-fidelity-01 | page-count | harness-fidelity | what makes ConvertOne and corpus-convert.py produce different document | 20:07 | the state or step responsible, and whether it can move a measurement | landed | FINDINGS/CONVERTALL-STATE-LEAK-6-DOCUMENTS-14DEC-agent.md |
| pageA-03 | page-count | A | spec the cellWrapLines row-height patch, with risks and call sites | 22:33 | 22:00 | running |  |
| pageA-04 | page-count | A | per-face line height: LO lays 1.15-1.56 em by face, AFM says 0.79-0.93 | 22:37 | 22:55 | running |  |
| pageA-05 | page-count-attempt-history | A | which arms are proven inert on the 15 Google page-count refusals and w | 01:44 | 01:05 | running |  |
| nextA-01 | next-page-count-arms | A | ranked arms on the 15 Google refusals + the pixel leg is now the wall | 01:47 | 01:52 | running |  |
| pagebandcharge-01 | page-count:newspaper-2col-fullwidth-headline | bandcharge | where the cell's first w:before is computed and what a general suppres | 03:42 | 04:45 | running |  |
| pagesurplus-01 | page-count | surplus | what the surplus sheet carries for every refused document | 03:42 | 04:47 | running |  |
| page-01 | page-count-arms-triage:A - separate the 52 page-count arms that were MEASURED from the ones only ARGUED, across both findings directories, and rank the 8 untried ones with line numbers verified in the tree: returned FINDINGS/16DEC-PAGE-COUNT-ARMS-TRIED-AND-UNTRIED-VS-THE-15-google-refusals.md |  |  | 04:48 |  | running |  |
| per--01 | per-page-audit-15:A - audit the 15 Google refusals page by page, model height vs LibreOffice ink vs source ink, and name where the model and the renderer disagree: 41 pages, 20 disagree by more than one line box, only ONE page of the 41 is actually over the paper in LO (401_trifold_brochure p1, over by 1 twip); returned FINDINGS/16DEC-PER-PAGE-AUDIT-OF-THE-15-GOOGLE-REFUSALS-41-PAGES-MEASURED-agent.md |  |  | 04:58 |  | running |  |
| measA-01 | measure | A | the 15 Google page-count refusals: engine's judged height vs Google's  | 06:52 | 06:20 | running |  |
| measB-01 | measure | B | the 6 LibreOffice refusals: which construct places each surplus page,  | 06:52 | 06:30 | running |  |
| attr-01 | attribution: per-line height attribution of 363_warranty_card and eq-matrix-05 against Google's own render |  |  | 09:43 |  | running |  |
| pageB-02 | page-count | B | blast radius of the cell line-box charge across all 244 converted docx | 09:43 | 04:20 | running |  |
| genedone-01 | general-purpose | done | ranked 210 one-sheet documents by Google page risk under the line-heig | 10:46 | 10:44 | running |  |
| expldone-01 | explore | done | wrote the multi-sheet page-count arm spec: MULTI-SHEET-CELL-BOX scoped | 10:46 | 10:49 | running |  |
| 00_pA-01 | 00_page_count | A | which function in gverify.py must beat, and does a beat land on an own | 12:12 | 12:31 | running |  |
| 00_pB-01 | 00_page_count | B | is the spilled line on 78_mixed a flow footer or a footer part | 12:12 | 12:35 | running |  |
| 00_ppixel-leg-01 | 00_page_count | pixel-leg | is the LO share@5 veto a real loss or a proxy artefact | 14:13 | PROXY ARTEFACT or REAL LOSS with the measurement | running |  |
| gategoogle-first-01 | gate | google-first | write the google-first gate spec and its falsification tests | 14:13 | spec with file:line sites and 29 test cases | running |  |
| 00_pA-03 | 00_page_count | A | why the two Account Opening Forms render one page too many in LibreOff | 20:56 | 20:25 | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `04:46` attempt 4 on page-count:itr-computation-with-slab-table -> reverted (0/15 moved)
- `04:47` attempt 56 on 00_page_count -> reverted (0/15 moved)
- `04:48` agent deployed: page-count-arms-triage:A - separate the 52 page-count arms that were MEASURED from the ones only ARGUED, across both findings directories, and rank the 8 untried ones with line numbers verified in the tree: returned FINDINGS/16DEC-PAGE-COUNT-ARMS-TRIED-AND-UNTRIED-VS-THE-15-google-refusals.md /  - 
- `04:58` agent deployed: per-page-audit-15:A - audit the 15 Google refusals page by page, model height vs LibreOffice ink vs source ink, and name where the model and the renderer disagree: 41 pages, 20 disagree by more than one line box, only ONE page of the 41 is actually over the paper in LO (401_trifold_brochure p1, over by 1 twip); returned FINDINGS/16DEC-PER-PAGE-AUDIT-OF-THE-15-GOOGLE-REFUSALS-41-PAGES-MEASURED-agent.md /  - 
- `05:03` attempt 5 on page-count:itr-computation-with-slab-table -> reverted (0/15 moved)
- `06:52` agent deployed: measure / A - the 15 Google page-count refusals: engine's judged height vs Google's measured l
- `06:52` agent deployed: measure / B - the 6 LibreOffice refusals: which construct places each surplus page, plus the n
- `09:43` agent deployed: attribution: per-line height attribution of 363_warranty_card and eq-matrix-05 against Google's own render /  - 
- `09:43` agent deployed: page-count / B - blast radius of the cell line-box charge across all 244 converted docx
- `10:46` agent deployed: general-purpose / done - ranked 210 one-sheet documents by Google page risk under the line-height constru
- `10:46` agent deployed: explore / done - wrote the multi-sheet page-count arm spec: MULTI-SHEET-CELL-BOX scoped to docSou
- `12:01` attempt 63 on 00_page_count -> reverted (0/5 moved)
- `12:12` agent deployed: 00_page_count / A - which function in gverify.py must beat, and does a beat land on an owned slot
- `12:12` agent deployed: 00_page_count / B - is the spilled line on 78_mixed a flow footer or a footer part
- `12:21` attempt 64 on 00_page_count -> reverted (0/5 moved)
- `12:21` attempt 65 on 00_page_count -> reverted (0/5 moved)
- `13:43` attempt 3 on page-count:price-list-2col-dense-right-aligned -> reverted
- `14:13` agent deployed: 00_page_count / pixel-leg - is the LO share@5 veto a real loss or a proxy artefact
- `14:13` agent deployed: gate / google-first - write the google-first gate spec and its falsification tests
- `14:17` attempt 4 on page-count:330_cad_drawing_sheet -> reverted
- `15:33` attempt 5 on page-count:330_cad_drawing_sheet -> reverted
- `16:57` attempt 69 on 00_page_count -> reverted (0/3 moved)
- `20:56` agent deployed: 00_page_count / A - why the two Account Opening Forms render one page too many in LibreOffice - foun
- `21:37` attempt 75 on 00_page_count -> kept (1/3 moved)
- `21:37` attempt 76 on 00_page_count -> kept (2/3 moved)

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
