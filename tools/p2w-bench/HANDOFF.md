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
| started | 21:15 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> Engine 4c4ab5349244b4f2; tree and store agree; 244 of 244 measured on it. Google 13 of 244 clean, LibreOffice 68 of 241 clean. Three page-count refusals. Two new tools carry the arms and their measurements: rowbucket.py (blanket, best measured: 12->11 on both forms) and rowbucket-page.py (scoped, refuted as a scope). A bare ConvertAll does NOT reproduce the store's artifact - the corpus path runs _merge_carriers and _merge_baselines post-write; build arms from corpus-slice.py --only, never from ConvertAll.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 201 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A. Google refused 3 of 244, LibreOffice 0 of 244, all 244 current on 4c4ab5349244b4f2 - [page-count] is the only legal row and this paragraph supersedes the 'number is still 4' text that report.py was still printing. THE THREE: 041122-Account_Opening_Form and Account_Opening_Form_Fillable_filled (12 for 9) and Prakashan_Print_Fidelity_Handbook (11 for 10). MEASURED THIS RUN, WITH ITS CONTROL, IN ONE DRIVE PASS (releases bodycharge-18dec-relay / rowbucket-18dec-relay / rowbucketpage-18dec-relay, suffixes bc1 / rb1 / sp1): (1) the body-scoped line charge is REFUTED - 12/12/11 unchanged, because the paragraphs that cost these pages declare w:before=0 and there is nothing to pay the charge out of; (2) ONE BUCKET UNDER EVERY RULED ROW takes both forms 12 -> 11 and Prakashan 11 -> 11, LibreOffice page counts unchanged - it is the best measured arm on this class and it is NOT landed because blanket application moves LibreOffice ink 0.75 pt a row (past 5 pt tolerance from about row 8: the reason ROW_RUNG_MAX_ROWS=10 exists); (3) the page-scoped version of it buys nothing and at full dose is byte-identical, because the bucket's gain is CUMULATIVE across every page - do not rebuild the scope. THE NEW DEFECT, from the census of the two renders this run already paid for: in the bucket arm, 041122 p10 is a BLANK SHEET (0 words, 0 chars, 0 images) and p11 carries declared page 9's text and ALL 680 anchors on one sheet. So the anchor split is NOT a per-anchor charge - the bucket clears it - and the sheet that remains is empty. THE NEXT RUN'S FIRST JOB is that blank sheet: find the empty paragraph that carries the w:br type=page at the top of a page (the engine emits the break as its own paragraph) and measure whether attaching it as w:pageBreakBefore on the next paragraph, or folding it into the table's last row, removes it in Google - one release tag and one gpage.py call answers it. Second job: the bucket's LibreOffice cost is 0.75 pt a row, so a landing form must pay it out of something - measure whether the rows the engine declares are the page's own drawn pitch rounded UP to the 0.75 pt bucket, in which case the bucket lands the ink ON the pitch and the pixel leg gains instead of losing.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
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
| explA-01 | explore | A | diagnose why Google paginates the four refused documents - found the 7 | 17:23 | 17:05 | running |  |
| explB-01 | explore | B | synthesise the whole page-count history: 43 distinct approaches, what  | 17:23 | 17:05 | running |  |
| 00_pA-05 | 00_page_count | A | every page-count arm already tried, per document, with its measured be | 18:23 | 18:33 | running |  |
| 00_pB-06 | 00_page_count | B | the exact list, class split and gcheck command for the 24 documents th | 18:30 | 19:52 | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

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
- `17:23` agent deployed: explore / A - diagnose why Google paginates the four refused documents - found the 768pt-vs-42
- `17:23` agent deployed: explore / B - synthesise the whole page-count history: 43 distinct approaches, what is proven 
- `17:25` attempt 172 on 00_page_count -> reverted (0/4 moved)
- `17:25` attempt 173 on 00_page_count -> reverted (0/4 moved)
- `18:15` attempt 174 on 00_page_count -> kept (1/3 moved)
- `18:17` attempt 175 on 00_page_count -> reverted (0/4 moved)
- `18:23` agent deployed: 00_page_count / A - every page-count arm already tried, per document, with its measured before/after
- `18:30` agent deployed: 00_page_count / B - the exact list, class split and gcheck command for the 24 documents the merge to
- `18:32` attempt 176 on 00_page_count -> lead (0/4 moved)
- `20:40` attempt 181 on 00_page_count -> reverted (0/244 moved)
- `20:40` attempt 182 on 00_page_count -> lead (2/244 moved)
- `20:46` attempt 183 on 00_page_count -> reverted (0/244 moved)

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
