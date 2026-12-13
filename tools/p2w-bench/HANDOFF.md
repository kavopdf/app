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
| started | 03:59 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> 06 Dec 04:24 run: NO engine attempt, and that is the honest state - the gate refused every .docx commit and both refusals were instrument defects, closed this run. (1) GOOGLE-SAFE-MARK.json did not record which engine produced it; five w:before-any rises (policy-2col 69->130, legal-lineno-table-04 57->80, gst-invoice 34->38, delivery-challan 80->82, property-tax-receipt 115->117) were a corpus that still held the previous engine's documents - no engine commit since b27469b4, and the tree's engine emits 130 twice with a byte-identical document.xml. google_safe.py now writes engine_now() into the mark and --check prints ENGINE MOVED; mark re-stamped with that reason. (2) RANKING.csv was stamped 60d23885 = HEAD + the never-landed below-baseline charge patch; re-measured 243/243 on ebbffd9f, rank.py published, regress --stamp, measure_gate READY. Honest corpus vs 15 Nov: 84 worse (unchanged), 56 better (was 52), mean share5 7.6548->7.6515. NEXT RUN CAN LAND AN ENGINE CHANGE - that is the first time in two days. Do not re-measure the docx corpus unless the engine moves.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 237 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 16, LibreOffice refused 7. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| rewrA-01 | rewrite-reserve | A | why a rewritten page's Google excess is dropped and which gap can pay  | 10:12 | 09:40 | running |  |
| lo-rB-01 | lo-refusals | B | the fit test charges the XML, not the reader: lineRule=auto and hRule= | 10:12 | 10:20 | running |  |
| pageA-02 | page-count | A | reconstruct the reverted one-sheet auto arm's exact engine diff and th | 16:54 | 16:22 | landed | /scratch/input/round.py.patch |
| pageA-03 | page-count | A | what exactly is the rewrite-abandon guard's condition and what makes i | 03:18 | the exact file, function and lines, and a replacement condition that separates the 2 winners from the 11 losers | landed | FINDINGS/THE-HEAD-CONTROL-ON-ALL-16-REFUSALS-AND-THE-THREE-FORMS-RENDER-DIFFERENTLY-TODAY-14DEC-fixer.md |
| pageB-01 | page-count | B | is the proposed guard patch sound - accumulator complete, arithmetic i | 03:18 | a verdict with file:line evidence and the single most dangerous thing about it | landed | FINDINGS/THE-HEAD-CONTROL-ON-ALL-16-REFUSALS-AND-THE-THREE-FORMS-RENDER-DIFFERENTLY-TODAY-14DEC-fixer.md |
| row--01 | row-height spec: trHeight is written before the cells; buffer one row |  |  | 06:08 |  | running |  |
| pageA-04 | page-count | A | row-height spec: trHeight is written before the cells that decide it;  | 06:09 | 06:15 | running |  |
| pageB-02 | page-count | B | next-run decision tree with the stop/go line for each cheap measuremen | 06:09 | 06:16 | running |  |
| pageplus-one-cause-01 | page-count | plus-one-cause | what is the last block element and the page height budget on the 13 Go | 08:30 | 08:19 | running |  |
| pageattempt-ledger-01 | page-count | attempt-ledger | what has already been tried on the page-count class and what was refut | 08:30 | 08:19 | running |  |
| explA-03 | explore | A | which of the 16 page-count refusals the mechanism map calls PIN and EX | 10:39 | 09:15 | running |  |
| geneB-01 | general-purpose | B | a verified patch to round.py so a run's clock is its own claim and a d | 10:39 | 09:15 | running |  |
| lineA-01 | line-box | A | Google's real line advance per face - r is 1.555 on Devanagari, and Go | 13:38 | 13:50 | running |  |
| plusA-01 | plus-three | A | byte bisection of the 9/10-page forms - the group is +1 in LO, a 196 p | 13:38 | 14:05 | running |  |
| pageA-05 | page-count:300_prescription_rx | A | byte-level census of all 16 Google-refused documents: what each body c | 16:50 | 16:31 | running |  |
| pageB-03 | page-count:300_prescription_rx | B | Drive render of all 16 refused documents through gpage.py to confirm t | 16:50 | 16:37 | running |  |
| 00_ppage-count band geometry: why four documents are refused on BOTH renderers-01 | 00_page_count | page-count band geometry: why four documents are refused on BOTH renderers | completed | 21:53 | 21:26 | running |  |
| 00_pverify the lineRule=atLeast patch with a reader-line-height guard-01 | 00_page_count | verify the lineRule=atLeast patch with a reader-line-height guard | partial | 22:16 | 21:59 | running |  |
| 00_pLibreOffice refusal root causes-01 | 00_page_count | LibreOffice refusal root causes | Which engine lever clears each of the 7 LibreOffice page-count refusal | 01:10 | measured table: 3 share the floored-line-box mechanism, 4 are three singletons (two account forms = font-size carry, newsletter = foot band, newspaper = band-row top model) | running |  |
| 00_pAccount form page surplus-01 | 00_page_count | Account form page surplus | Is the 1 pt font-size carry the cause of the 12-Google/10-LO page surp | 01:20 | refuted: the 1 pt carry is real but suppresses pages (10 at 1 pt, 12 at 6 pt, 19 at style sizes); the surplus page is a 24-row table with w:ind left 9452/4610 inside a 532 pt cell. General rule proposed: w:sz = max(drawn point size, Tf operand), fires on 2 of 244, closes no refusal | running |  |
| pageA-01 | page-count | A | diagnose why fixer runs die early and the run window resets - verified | 03:19 | 02:30 | running |  |
| pageB-04 | page-count:041122-Account_Opening_Form | B | page-level mechanism of the 14/14/19 forms - refuted a-d, kept e with  | 03:30 | 02:41 | landed | tools/p2w-bench/FINDINGS/THE-THREE-BIG-FORMS-ARE-PLUS-THREE-NOT-PLUS-FIVE-AND-IT-IS-0-3PT-PER-BOX-DRIFT-14DEC-agent.md |
| pageA-06 | page-count | A | spec for scoping a lineRule=atLeast emission to the pages the engine's | 04:56 | 04:05 | running |  |
| pageB-05 | page-count | B | independent structural census of that scope on the full corpus: does i | 04:56 | 04:05 | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `13:38` agent deployed: plus-three / A - byte bisection of the 9/10-page forms - the group is +1 in LO, a 196 pt table in
- `15:28` attempt 1 on page-count:newsletter-3col-header-footer -> reverted
- `16:49` attempt 4 on page-count:300_prescription_rx -> reverted
- `16:50` agent deployed: page-count:300_prescription_rx / A - byte-level census of all 16 Google-refused documents: what each body carries aft
- `16:50` agent deployed: page-count:300_prescription_rx / B - Drive render of all 16 refused documents through gpage.py to confirm the page co
- `16:57` attempt 5 on page-count:300_prescription_rx -> reverted
- `16:57` attempt 3 on page-count:newsletter-3col-header-footer -> reverted
- `17:04` attempt 4 on page-count:newsletter-3col-header-footer -> reverted
- `21:53` agent deployed: 00_page_count / page-count band geometry: why four documents are refused on BOTH renderers - completed
- `22:16` agent deployed: 00_page_count / verify the lineRule=atLeast patch with a reader-line-height guard - partial
- `01:09` attempt 36 on 00_page_count -> reverted
- `01:09` attempt 37 on 00_page_count -> reverted
- `01:10` agent deployed: 00_page_count / LibreOffice refusal root causes - Which engine lever clears each of the 7 LibreOffice page-count refusals, and whi
- `01:20` agent deployed: 00_page_count / Account form page surplus - Is the 1 pt font-size carry the cause of the 12-Google/10-LO page surplus on the
- `03:14` attempt 1 on page-count:59_landscape_mixed_portrait -> reverted
- `03:19` agent deployed: page-count / A - diagnose why fixer runs die early and the run window resets - verified round.py,
- `03:19` agent landed: page-count / A -> /scratch/input/round.py.patch
- `03:30` agent deployed: page-count:041122-Account_Opening_Form / B - page-level mechanism of the 14/14/19 forms - refuted a-d, kept e with a number
- `03:30` agent landed: page-count:041122-Account_Opening_Form / B -> tools/p2w-bench/FINDINGS/THE-THREE-BIG-FORMS-ARE-PLUS-THREE-NOT-PLUS-FIVE-AND-IT-IS-0-3PT-PER-BOX-DRIFT-14DEC-agent.md
- `04:56` agent deployed: page-count / A - spec for scoping a lineRule=atLeast emission to the pages the engine's own model
- `04:56` agent deployed: page-count / B - independent structural census of that scope on the full corpus: does it leak, an
- `04:56` agent landed: page-count / A -> FINDINGS/THE-HEAD-CONTROL-ON-ALL-16-REFUSALS-AND-THE-THREE-FORMS-RENDER-DIFFERENTLY-TODAY-14DEC-fixer.md
- `04:56` agent landed: page-count / B -> FINDINGS/THE-HEAD-CONTROL-ON-ALL-16-REFUSALS-AND-THE-THREE-FORMS-RENDER-DIFFERENTLY-TODAY-14DEC-fixer.md
- `04:57` attempt 38 on 00_page_count -> reverted
- `04:57` attempt 39 on 00_page_count -> lead

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
