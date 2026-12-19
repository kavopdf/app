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
| started | 11:00 |
| ended | still running |
| how it ended | - |
| plan | - |

## The picture, in the words of the run that left it

> 19 Dec relay: STAGE A, Google 3 refused / LO 0 refused, 244 of 244 current on 76ea28c21e01ef34. The blank last page is a trailing spacer: -6 pt gives Google 12->11 on both forms with LO unchanged; -2 pt is NOT enough. cantSplit is inert in Google. Prakashan loses 60% of its text inside Google's import - not a height defect.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 201 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A. Google refused 3 of 244, LibreOffice 0 of 244, all 244 current on 76ea28c21e01ef34 - [page-count] is the only legal row. THE THREE: 041122-Account_Opening_Form (11 for 9), Account_Opening_Form_Fillable_filled (11 for 9), Prakashan_Print_Fidelity_Handbook (11 for 10). THE 19 DEC 'THE ARM' IS MEASURED AND REFUTED - do not build it: giving every text-bearing run with no w:sz a sz=2 (23 runs, incl. the 3,159-char Verification run in row 22) leaves Google at 11 and moves page 8's ink 433.9 -> 482.3, UP, not down to 277. Shaving the declaration is refuted a third time (row 44 4630->3000 + row 45 827->400, 103.35 pt out of segment 7's 845.05 pt of declared rows on an 820 pt body: 11 pages, unchanged). Scaling the Annexure table's grid from its emitted 550 pt to the page's 375 pt band: 11 pages, unchanged. THE MEASUREMENTS THAT REPLACE THEM, all on the shipped bytes: (1) page 7's row boundaries read from the export's own rules - 13 rows lay at 18.0 for a 17.2-17.4 declaration (the 0.75 pt bucket) and the 5-paragraph rows lay at 52 and 57-58 for a 41.0 declaration, so the growth is PER PARAGRAPH, ~3 pt each, and it is the 256 pt that separates segment 7's 845 pt of declarations from the 1,048 pt it occupies. (2) the export's span sizes are 10.0 pt and 2.2 pt: the document declares w:sz=2 (1 pt) on 1,211 runs and Google DRAWS them at 2.2 pt, its sub-2.25 pt clamp, so 426 of the 718 exact-line paragraphs declare a line box smaller than the run inside them and every one is a box Google overruns. Declaring 2.5 pt instead is measured at attempt 45 as Google 10 / LibreOffice 10 against a source of 9 - it clears nothing and costs LibreOffice a refusal, so OWNERSHIP 4d closes it. (3) THE ARM THAT IS LEFT: the Annexure table's column model. tbl19 emits 6 columns of 18/16/327/68/61/60 pt = 550 pt; the page draws 4 columns of 175.7/5.5/96.6/96.8 = 375 pt, right edge x=415.5 against the render's 572.5. The writer puts a 327 pt column where the page drew a 5.5 pt sliver, so the row's text is laid in a column 3.4x too wide and the row is content-driven - which is why every shave and every size lands on nothing. 62_table_columns (source 23 / render 14) and 66_table_cell_width (source 9 / render 3) name it in the 42. It is bigger than a shave and it is the only remaining thing that changes what Google LAYS. FINDING: FINDINGS/THE-ROW-GROWTH-IS-PER-PARAGRAPH-AND-THE-1PT-TEXT-IS-CLAMPED-TO-2.2PT-19DEC-relay.md. (4) LANDED THIS RUN, not a document: attempt.py's heartbeat wrote fixer_started on every attempt, which moved the run's own window forward and desynchronised the sandbox marker so round.py --heartbeat printed 'no fixer claim held by this sandbox' on every beat after the first attempt. It now writes fixer_last_beat; verified the claim stamp is unchanged across a beat and the beacon lands and pushes refs/heads/beacon-fixer.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| 00_pB-05 | 00_page_count | B | falsify the revert claim against the measurement store | 15:07 | store-audit.md: 15 of 244 google records have len(failed) != total-passed, 0 in LO, 49 docs fail exactly one check (all 18_displacement) | running |  |
| 00_pcell dose scoped to row pitch-01 | 00_page_count | cell dose scoped to row pitch | does a cell fold that is a fraction of the row's own pitch clear eq-ma | 16:02 | 4 Drive page counts per variant: 12/12/11/2 base, and whether eq-matrix reaches 1 | running |  |
| 00_pprior-arm audit-01 | 00_page_count | prior-arm audit | has the same-baseline merge ever been tried, what is the smallest meas | 16:09 | four answers with file paths, or 'not found' | running |  |
| explA-01 | explore | A | diagnose why Google paginates the four refused documents - found the 7 | 17:23 | 17:05 | running |  |
| explB-01 | explore | B | synthesise the whole page-count history: 43 distinct approaches, what  | 17:23 | 17:05 | running |  |
| 00_pA-05 | 00_page_count | A | every page-count arm already tried, per document, with its measured be | 18:23 | 18:33 | running |  |
| 00_pB-06 | 00_page_count | B | the exact list, class split and gcheck command for the 24 documents th | 18:30 | 19:52 | running |  |
| 00_pA-06 | 00_page_count | A | the 2 pt on page 9 - a general construct that shaves a page whose laid | 21:52 | 21:45 | running |  |
| 00_pB-03 | 00_page_count | B | Prakashan's 95 pt - is the multiscript table fittable without shrinkin | 21:52 | 21:49 | running |  |
| pageA-01 | page-count:041122-Account_Opening_Form | A | which code path emits the in-cell empty filler and where the 3 extra s | 00:17 | 00:30 | landed | FINDINGS/18DEC-THE-THREE-REFUSALS-ARE-THE-CELL-CHARGE-THE-BREAK-TEST-IS-FORBIDDEN-TO-SEE-18DEC-fixer.md |
| pageB-01 | page-count:Prakashan_Print_Fidelity_Handbook | B | which declared page of Prakashan Google splits, and what sameBlockAcro | 00:17 | 00:35 | landed | FINDINGS/18DEC-THE-THREE-REFUSALS-ARE-THE-CELL-CHARGE-THE-BREAK-TEST-IS-FORBIDDEN-TO-SEE-18DEC-fixer.md |
| pagestructure-census-01 | page-count | structure-census | What in the 041122 docx produces the 3 surplus Google pages: paragraph | 01:49 | A structural census with the paragraph/anchor/table counts, and a general engine change | landed | FINDINGS/THE-THREE-SURPLUS-PAGES-ARE-THE-TABLES-19DEC-agent.md |
| pagerow-height-code-01 | page-count | row-height-code | Why does Google lay each table row 0.4pt taller than LibreOffice, and  | 01:49 | Quoted writer code, ranked candidate causes, one proposed change with blast radius | landed | FINDINGS/GOOGLE-ROW-HEIGHT-IS-THE-STAIRCASE-19DEC-agent.md |
| textpagerow-size-01-01 | text-matrix-size | pagerow-size-01 | which expression produces Glyph.size, and what a getYScale patch does  | 03:19 | 02:35 | running |  |
| colupagestructure-census-02-01 | column-geometry | pagestructure-census-02 | where the surplus sheets of 041122 go, and an arm that removes the row | 03:19 | 03:20 | running |  |
| pageA-02 | page-count:041122-Account_Opening_Form | A | are the table columns wide enough to hold the source text at the true  | 04:51 | 04:55 | landed | FINDINGS/19DEC-COLUMNS-AT-TRUE-SIZE-ARE-NOT-NARROW-19DEC-relay.md |
| pageB-02 | page-count:041122-Account_Opening_Form | B | what construct emits the duplicated right-margin text column and how m | 04:51 | 04:58 | landed | FINDINGS/19DEC-THE-PHANTOM-RIGHT-MARGIN-COLUMN-19DEC-relay.md |
| 00_pA-01 | 00_page_count | A | what page-count arms have NOT been tried, with the repo evidence for e | 05:45 | 05:41 | running |  |
| 00_pB-01 | 00_page_count | B | per-page-break geometry of Google's 12 pages against the docx rows and | 05:45 | 05:52 | running |  |
| 00_pA-02 | 00_page_count | A | why Google keeps 47% of Prakashan's characters and which construct to  | 06:29 | 06:05 | running |  |
| 00_pB-02 | 00_page_count | B | the exact page-by-page decomposition of 041122's 12 Google pages and t | 06:29 | 06:05 | running |  |
| pagesite-map-01 | page-count | site-map | map the writer's page/segment layout model for a gated page-fit pass - | 08:14 | 07:20 | running |  |
| pagecarrier-01 | page-count | carrier | locate the blank sheet in the .docx bytes and name the arm - found bod | 08:22 | 08:20 | running |  |
| explExplore-01 | explore | Explore | sweep 767 findings + ATTEMPTS.json + git log for every prior page-coun | 11:18 | 11:04 | running |  |

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `04:51` agent landed: page-count:041122-Account_Opening_Form / B -> FINDINGS/19DEC-THE-PHANTOM-RIGHT-MARGIN-COLUMN-19DEC-relay.md
- `04:52` attempt 26 on page-count:041122-Account_Opening_Form -> reverted (0/1 moved)
- `05:07` attempt 27 on page-count:041122-Account_Opening_Form -> reverted
- `05:37` attempt 195 on 00_page_count -> reverted (0/4 moved)
- `05:39` attempt 196 on 00_page_count -> lead (1/4 moved)
- `05:41` attempt 197 on 00_page_count -> lead (1/4 moved)
- `05:44` attempt 198 on 00_page_count -> lead (1/4 moved)
- `05:45` agent deployed: 00_page_count / A - what page-count arms have NOT been tried, with the repo evidence for each
- `05:45` agent deployed: 00_page_count / B - per-page-break geometry of Google's 12 pages against the docx rows and the sourc
- `05:45` agent landed: 00_page_count / A -> FINDINGS/THE-BLANK-LAST-PAGE-IS-A-SPACER-AND-THE-SEGMENTS-ARE-THE-REAL-DEBT-19DEC-relay.md
- `05:47` MEASURED 19 Dec (relay 05:19): the ~2 pt claim for the blank last page is WRONG. The trailing spacer at -40 twips (2 pt) leaves Google at 12 pages with p12 still empty; at -120 twips (6 pt) it is 11 on BOTH Account Opening Forms, LibreOffice 9 -> 9 on both. The shortfall is between 2 and 6 pt, above 18_displacement's tolerance, so the rule must be measured on the other 41 checks. Also measured: stripping w:cantSplit from all 88 rows is INERT in Google (identical text per page, 12 pages) and LO stays 9 - the recorded '11/12/11, LO 8/8/10' does not reproduce. Prakashan's Google export carries 11,693 of the .docx's 29,331 chars (60% text loss) - its page count is a symptom, do not arm on it until that is explained. See FINDINGS/THE-BLANK-LAST-PAGE-IS-A-SPACER-AND-THE-SEGMENTS-ARE-THE-REAL-DEBT-19DEC-relay.md
- `06:24` attempt 199 on 00_page_count -> reverted (0/244 moved)
- `06:29` agent deployed: 00_page_count / A - why Google keeps 47% of Prakashan's characters and which construct to change
- `06:29` agent deployed: 00_page_count / B - the exact page-by-page decomposition of 041122's 12 Google pages and the smalles
- `06:30` attempt 200 on 00_page_count -> reverted (0/244 moved)
- `06:30` attempt 201 on 00_page_count -> reverted (0/244 moved)
- `07:00` attempt 28 on page-count:041122-Account_Opening_Form -> lead
- `08:08` attempt 202 on 00_page_count -> kept (2/244 moved)
- `08:14` agent deployed: page-count / site-map - map the writer's page/segment layout model for a gated page-fit pass - returned 
- `08:22` agent deployed: page-count / carrier - locate the blank sheet in the .docx bytes and name the arm - found body[402], th
- `10:30` attempt 206 on 00_page_count -> reverted (0/3 moved)
- `11:12` attempt 207 on 00_page_count -> reverted
- `11:13` attempt 208 on 00_page_count -> reverted
- `11:16` attempt 209 on 00_page_count -> reverted
- `11:18` agent deployed: explore / Explore - sweep 767 findings + ATTEMPTS.json + git log for every prior page-count arm on 0

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
