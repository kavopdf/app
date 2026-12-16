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
| started | 18:00 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> 06 Dec 04:24 run: NO engine attempt, and that is the honest state - the gate refused every .docx commit and both refusals were instrument defects, closed this run. (1) GOOGLE-SAFE-MARK.json did not record which engine produced it; five w:before-any rises (policy-2col 69->130, legal-lineno-table-04 57->80, gst-invoice 34->38, delivery-challan 80->82, property-tax-receipt 115->117) were a corpus that still held the previous engine's documents - no engine commit since b27469b4, and the tree's engine emits 130 twice with a byte-identical document.xml. google_safe.py now writes engine_now() into the mark and --check prints ENGINE MOVED; mark re-stamped with that reason. (2) RANKING.csv was stamped 60d23885 = HEAD + the never-landed below-baseline charge patch; re-measured 243/243 on ebbffd9f, rank.py published, regress --stamp, measure_gate READY. Honest corpus vs 15 Nov: 84 worse (unchanged), 56 better (was 52), mean share5 7.6548->7.6515. NEXT RUN CAN LAND AN ENGINE CHANGE - that is the first time in two days. Do not re-measure the docx corpus unless the engine moves.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 159 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 9, LibreOffice refused 0 - read live off gverify.py --report on engine 7cef7b3b4a2da27c, 244 of 244 measured. The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| pageA-03 | page-count | A | where Google's own export gains the height on 300_prescription_rx and  | 04:42 | 04:32 | running |  |
| pageA-04 | page-count | A | same accounting for price-list-right-aligned-amounts, 330_cad_drawing_ | 04:42 | 04:44 | running |  |
| pageA-05 | page-count | A | measure the 8 top-margin probe assets in release probe-top-16dec-relay | 05:24 | 06:00 | running |  |
| pageA-06 | page-count | A | adversarial verification of 621168d65 - refuted 2 of 3 claims: only 7  | 05:24 | 06:35 | running |  |
| pageA-07 | page-count | A | does the source PDF last-ink y predict the Google page break | 07:03 | 06:34 | running |  |
| pageB-04 | page-count | B | which line-box constructs make googleExtraTw over-count | 07:03 | 06:36 | running |  |
| page-01 | pageA-07 |  |  | 07:53 |  | running |  |
| page-02 | pageB-04 |  |  | 07:54 |  | running |  |
| Untr-01 | Untried page-count arms vs the nine refusals |  |  | 08:58 |  | running |  |
| Audi-01 | Audit of the line-box re-parameterisation |  |  | 08:58 |  | running |  |
| read-01 | reader-side merge sites (Explore): named every empty-paragraph emitter in DocxWriter.java with file:line, the table-adjacency hazard that makes some of them mandatory, and the smallest change (Ctx.pendingBeforeTw) - FINDINGS/16DEC-READER-SIDE-MERGE-SITES-agent.md |  |  | 12:01 |  | running |  |
| news-01 | newspaper discriminator (Explore): refuted all six candidate non-fitted discriminators with data, and CLAIMS its own LO render gives the opposite sign on newspaper (89.42 -> 22.14, 2 -> 1 pages) - unverified, recorded as the next run's first measurement - FINDINGS/16DEC-NEWSPAPER-DISCRIMINATOR-AGENT-CLAIMS-THE-SIGN-IS-OPPOSITE-agent.md |  |  | 12:01 |  | running |  |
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

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `12:01` agent deployed: reader-side merge sites (Explore): named every empty-paragraph emitter in DocxWriter.java with file:line, the table-adjacency hazard that makes some of them mandatory, and the smallest change (Ctx.pendingBeforeTw) - FINDINGS/16DEC-READER-SIDE-MERGE-SITES-agent.md /  - 
- `12:01` agent deployed: newspaper discriminator (Explore): refuted all six candidate non-fitted discriminators with data, and CLAIMS its own LO render gives the opposite sign on newspaper (89.42 -> 22.14, 2 -> 1 pages) - unverified, recorded as the next run's first measurement - FINDINGS/16DEC-NEWSPAPER-DISCRIMINATOR-AGENT-CLAIMS-THE-SIGN-IS-OPPOSITE-agent.md /  - 
- `12:02` attempt 22 on page-count:300_prescription_rx -> reverted
- `12:44` attempt 11 on page-count:price-list-right-aligned-amounts -> reverted
- `12:50` agent deployed: page-count / clamp-site - where in the rewrite's own pass a clamp of the one w:before that crosses the she
- `12:50` agent deployed: page-count / lo-leg - what the proven w:before clamp costs on the LibreOffice leg, measured on the thr
- `13:36` attempt 23 on page-count:300_prescription_rx -> reverted
- `13:57` agent deployed: page-count / A - which path emits one extra w:before when a page is shortened
- `13:57` agent deployed: page-count / B - does any model quantity separate the nine Google refusals from the rest
- `14:29` attempt 24 on page-count:300_prescription_rx -> reverted
- `14:29` attempt 25 on page-count:300_prescription_rx -> reverted
- `15:14` attempt 80 on 00_page_count -> reverted (0/244 moved)
- `15:22` agent deployed: page-count / B - render the nine Google-refused documents through Drive and report what content l
- `15:22` agent deployed: page-count / B - the delegated Drive loop is blocked: a sub-agent cannot call the platform upload
- `16:19` attempt 7 on page-count:itr-computation-with-slab-table -> reverted
- `16:20` attempt 8 on page-count:itr-computation-with-slab-table -> reverted
- `16:22` agent deployed: 00_page_count / A - read DocxWriter page-height, margins, line-height and the cell box; proposed a b
- `16:22` agent deployed: 00_page_count / A - audited the nine refusals element by element against Google's extra_pages census
- `17:18` attempt 13 on page-count:price-list-right-aligned-amounts -> reverted (0/1 moved)
- `17:24` agent deployed: Research / page-count arms: which mechanisms are untried against the 9 Google refusals - FINDINGS/PAGECOUNT-UNTRIED-ARMS-16DEC-agent.md - 5 ranked candidates with file:l
- `17:24` agent deployed: Explore / payer-selection signal: what separates the page Google breaks from the page it lays right - FINDINGS/PAYER-SIGNAL-SPEC-THE-CROSSING-PARAGRAPH-16DEC-agent.md - the payer mus
- `18:40` attempt 81 on 00_page_count -> reverted (0/244 moved)
- `18:40` attempt 82 on 00_page_count -> reverted (0/244 moved)
- `18:55` agent deployed: 00_page_count / A - same-baseline fragment merge: the exact <w:p> open site, the guard, the tab-stop
- `18:55` agent deployed: 00_page_count / B - the images-only last sheet on 041122/Fillable/Prakashan: the anchor carries the 

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
