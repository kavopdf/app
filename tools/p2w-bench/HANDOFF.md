# HANDOFF - read this before you pick a class

## PARKED - what was tried, and what would re-open it

A run tried these and could not get through. That is a record of one approach, not a
verdict on the problem: the next run may take any of them again with a genuinely
different idea. What is not worth repeating is the attempt listed below.

| # | what it is | what was tried | what would re-open it | when |
|---|---|---|---|---|
| - | **anchored text boxes are the page-count cause, and a charge does not fix it** | Google flows every `wps:txbx` anchor as a line in the text flow instead of overlaying it at its page-relative offset; LibreOffice honours the offset. Counted 17 Dec: 189 boxes on `041122-Account_Opening_Form` = its 3 surplus pages, 35 on `eq-matrix-05` = the 296 pt its page 1 is short. Charging the box extent into `ctx.googleExtraTw` was built and measured and REFUTED - `eq-matrix-05` 23.67 -> 30.52, `Prakashan` 68.53 -> 68.95, and no page count moved. | write the box as a normal paragraph at its anchor (the construct Google lays), scoped to the page, and measure the full corpus in LibreOffice before believing the Google half | 17 Dec |

| 0 | engine fingerprint moved under this run | b8447c4a (another run's TxtWriter commit) landed on main during this r | the release guard compares the run's start fingerprint to the tree, so | 23:42 |

Written by handoff.py on every claim, every attempt, every agent and every release.
It is never more than one attempt old. If the claim in ROUND.json is older than the
stale limit, the run that wrote this died without releasing - treat its plan as
unfinished work, not as a result.

## The run that wrote this

| | |
|---|---|
| started | 05:53 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> 06 Dec 04:24 run: NO engine attempt, and that is the honest state - the gate refused every .docx commit and both refusals were instrument defects, closed this run. (1) GOOGLE-SAFE-MARK.json did not record which engine produced it; five w:before-any rises (policy-2col 69->130, legal-lineno-table-04 57->80, gst-invoice 34->38, delivery-challan 80->82, property-tax-receipt 115->117) were a corpus that still held the previous engine's documents - no engine commit since b27469b4, and the tree's engine emits 130 twice with a byte-identical document.xml. google_safe.py now writes engine_now() into the mark and --check prints ENGINE MOVED; mark re-stamped with that reason. (2) RANKING.csv was stamped 60d23885 = HEAD + the never-landed below-baseline charge patch; re-measured 243/243 on ebbffd9f, rank.py published, regress --stamp, measure_gate READY. Honest corpus vs 15 Nov: 84 worse (unchanged), 56 better (was 52), mean share5 7.6548->7.6515. NEXT RUN CAN LAND AN ENGINE CHANGE - that is the first time in two days. Do not re-measure the docx corpus unless the engine moves.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 153 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 7, LibreOffice refused 0 - read live off gverify.py --report on engine b7c0aa5cdc44e916, 244 of 244 measured. CORRECTED 17 Dec 01:20: this said 9 on an engine the tree no longer had. The store now carries seven page_count_refused rows (041122, Fillable, Prakashan, 330_cad_drawing_sheet, eq-matrix-05, itr-computation-with-slab-table, script-devanagari-heavy-08); 300_prescription_rx and price-list-right-aligned-amounts left the list when the unpaid-cell-growth arm landed on 16 Dec. FINDINGS/THE-NINE-REFUSALS-RE-MEASURED-ON-THE-TREE-ENGINE-17DEC-relay.md still says nine - it predates that arm; gverify.py --report is the tool that owns the number. THAT NUMBER IS NOW CURRENT: the nine refusals were stamped 7cef7b3b4a2da27c from 15 Dec until 17 Dec, when each was uploaded once, rendered by Drive and re-recorded through gverify --collect; the SEVEN still refuse at the same page counts (tools/p2w-bench/PAGE-COUNT-REFUSALS.json carries the extra-page census and marks 300_prescription_rx and price-list-right-aligned-amounts superseded). CORRECTED 17 Dec 03:00 by the fixer run: this sentence said "all nine", which the store has not carried since the unpaid-cell-growth arm landed on 16 Dec - the same field said "seven" three sentences earlier. It was corrected once already this run and the correction was lost when a later commit of this file took the older copy; check this sentence survived before quoting nine. The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| pageclamp-site-01 | page-count | clamp-site | where in the rewrite's own pass a clamp of the one w:before that cross | 12:50 | 13:33 | running |  |
| pagelo-leg-01 | page-count | lo-leg | what the proven w:before clamp costs on the LibreOffice leg, measured  | 12:50 | 13:41 | running |  |
| pageA-08 | page-count | A | which path emits one extra w:before when a page is shortened | 13:57 | 13:52 | running |  |
| pageB-02 | page-count | B | does any model quantity separate the nine Google refusals from the res | 13:57 | 13:52 | running |  |
| pageB-05 | page-count | B | render the nine Google-refused documents through Drive and report what | 15:22 | 15:00 | running |  |
| pageB-06 | page-count | B | the delegated Drive loop is blocked: a sub-agent cannot call the platf | 15:22 | 15:01 | running |  |
| 00_pA-01 | 00_page_count | A | read DocxWriter page-height, margins, line-height and the cell box; pr | 16:22 | 16:08 | running |  |
| 00_pA-02 | 00_page_count | A | audited the nine refusals element by element against Google's extra_pa | 16:22 | 16:10 | running |  |
| Resepage-count arms: which mechanisms are untried against the 9 Google refusals-01 | Research | page-count arms: which mechanisms are untried against the 9 Google refusals | FINDINGS/PAGECOUNT-UNTRIED-ARMS-16DEC-agent.md - 5 ranked candidates w | 17:24 | 18:30 | running |  |
| Explpayer-selection signal: what separates the page Google breaks from the page it lays right-01 | Explore | payer-selection signal: what separates the page Google breaks from the page it lays right | FINDINGS/PAYER-SIGNAL-SPEC-THE-CROSSING-PARAGRAPH-16DEC-agent.md - the | 17:24 | 19:40 | running |  |
| 00_pA-03 | 00_page_count | A | same-baseline fragment merge: the exact <w:p> open site, the guard, th | 18:55 | 18:35 | running |  |
| 00_pB-01 | 00_page_count | B | the images-only last sheet on 041122/Fillable/Prakashan: the anchor ca | 18:55 | 18:35 | running |  |
| pageA-01 | page | A | which construct clears a refusal with no pixel cost | 20:17 | 20:02 | landed | FINDINGS/16DEC-PAGE-COUNT-SHORTLIST-NO-PIXEL-COST-agent.md |
| gateB-01 | gate | B | adversarial audit of this run's three findings | 20:17 | 20:05 | landed | FINDINGS/16DEC-THREE-FINDINGS-ADVERSARIAL-REVIEW.md |
| 00_pA-04 | 00_page_count | A | where the surplus height of the 12-for-9 refusals comes from, per buck | 21:31 | 21:00 | running |  |
| 00_pB-02 | 00_page_count | B | where the surplus height of the six single-sheet refusals comes from,  | 21:31 | 21:05 | running |  |
| pageExplore-01 | page-count | Explore | read FIXER-BRIEF and the 16DEC arm findings and return which page-coun | 00:34 | 18:52 | running |  |
| pageExplore-02 | page-count | Explore | explain 041122's 665-image sheet and the early break on page 3 from th | 00:37 | 19:09 | running |  |
| 4PWS-01 | 00_page_count | which shave arm could reach each of the 7 refusals, and the guard that blocks it | map each of the 7 Google page-count refusals to the arm in DocxWriter. | 01:45 | a per-document arm table and one general change to try first | landed | FINDINGS/ARMMAP-THE-7-REFUSALS-AGAINST-THE-SHAVE-ARMS-17DEC-agent.md - its cheapest untested lever is the scope swap at the even-shave arm (carriesRtlText(pg) -> the rewrite predicate) |
| 463M-01 | 00_page_count | per-segment payment plan for the three multi-sheet forms | which page of 041122 / Fillable / Prakashan overflows, by how many twi | 01:45 | a per-page table with the twips each segment must find | landed | FINDINGS/MULTISHEET-SEGMENT-PLAN-TWO-PAGES-HOLD-DEBT-WITH-NO-GAP-TO-PAY-IT-17DEC-agent.md - pages 5 and 6 of both forms hold 13,195 tw of debt and 0 tw of w:before; Prakashan page 9 short 6,288 tw |
| page-01 | page-count refusal diagnosis (Explore sub-agent, read-only): produced /scratch/output/page-count-diagnosis.md, 28 KB, refused stems with measured cause and the refuted-arm list |  |  | 03:53 |  | running |  |
| OCR -01 | OCR and gate audit (Explore sub-agent, read-only): refuted this run's own BLOCKERS claim that tesserocr cannot be installed - measured pip install tesserocr 2.13.0 / leptonica-1.87.0 working, which closed the 8-document OCR gap; also proved regress.py:engine_fingerprint() hashes raw .java bytes so a byte-neutral engine edit still moves the stamp, and named engine_fingerprint()+_measured_on_this_tree() as the two functions to change to create a byte-proof path |  |  | 03:59 |  | running |  |
| 00_pA-05 | 00_page_count | A | why four one-sheet documents render as two pages in Google - built the | 05:22 | 23:05 | running |  |
| 00_pA-06 | 00_page_count | A | why three multi-sheet documents render 12 sheets for 9 in Google and 9 | 05:22 | 23:15 | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `20:05` attempt 84 on 00_page_count -> reverted (0/244 moved)
- `20:17` agent deployed: page / A - which construct clears a refusal with no pixel cost
- `20:17` agent deployed: gate / B - adversarial audit of this run's three findings
- `20:17` agent landed: page / A -> FINDINGS/16DEC-PAGE-COUNT-SHORTLIST-NO-PIXEL-COST-agent.md
- `20:18` agent landed: gate / B -> FINDINGS/16DEC-THREE-FINDINGS-ADVERSARIAL-REVIEW.md
- `21:24` attempt 86 on 00_page_count -> reverted (0/15 moved)
- `21:31` agent deployed: 00_page_count / A - where the surplus height of the 12-for-9 refusals comes from, per bucket in poin
- `21:31` agent deployed: 00_page_count / B - where the surplus height of the six single-sheet refusals comes from, per bucket
- `22:45` attempt 86 on 00_page_count -> reverted (4/9 moved)
- `22:46` attempt 88 on 00_page_count -> reverted (4/9 moved)
- `22:52` attempt 89 on 00_page_count -> reverted (0/2 moved)
- `23:37` attempt 90 on 00_page_count -> reverted (0/9 moved)
- `23:50` attempt 91 on 00_page_count -> reverted (0/1 moved)
- `23:50` attempt 92 on 00_page_count -> reverted (0/1 moved)
- `00:34` agent deployed: page-count / Explore - read FIXER-BRIEF and the 16DEC arm findings and return which page-count arms rem
- `00:37` agent deployed: page-count / Explore - explain 041122's 665-image sheet and the early break on page 3 from the engine s
- `01:45` agent deployed: 4PWS22YKE79NGRCCGSDFSVWWAH arm map for the 7 page-count refusals: which shave arm could reach each, and the guard that blocks it (Explore, completed) /  - 
- `01:45` agent deployed: 463MMP6ZW49PJVCRPFZZM86NYX per-segment payment plan for the three multi-sheet refusals: 5 of 7 segments payable, pages 5 and 6 hold 13,195 tw of debt with no w:before at all (Explore, completed) /  - 
- `02:58` attempt 96 on 00_page_count -> lead
- `02:58` attempt 97 on 00_page_count -> lead
- `03:53` agent deployed: page-count refusal diagnosis (Explore sub-agent, read-only): produced /scratch/output/page-count-diagnosis.md, 28 KB, refused stems with measured cause and the refuted-arm list /  - 
- `03:59` agent deployed: OCR and gate audit (Explore sub-agent, read-only): refuted this run's own BLOCKERS claim that tesserocr cannot be installed - measured pip install tesserocr 2.13.0 / leptonica-1.87.0 working, which closed the 8-document OCR gap; also proved regress.py:engine_fingerprint() hashes raw .java bytes so a byte-neutral engine edit still moves the stamp, and named engine_fingerprint()+_measured_on_this_tree() as the two functions to change to create a byte-proof path /  - 
- `05:11` attempt 101 on 00_page_count -> kept
- `05:22` agent deployed: 00_page_count / A - why four one-sheet documents render as two pages in Google - built the engine, c
- `05:22` agent deployed: 00_page_count / A - why three multi-sheet documents render 12 sheets for 9 in Google and 9 in LibreO

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
