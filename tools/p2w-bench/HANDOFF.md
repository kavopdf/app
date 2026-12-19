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
| started | 05:19 |
| ended | 05:46 |
| how it ended | released |
| plan | - |

## The picture, in the words of the run that left it

> 19 Dec relay: STAGE A, Google 3 refused / LO 0 refused, 244 of 244 current on 4c4ab5349244b4f2. The blank last page is a trailing spacer: -6 pt gives Google 12->11 on both forms with LO unchanged; -2 pt is NOT enough. cantSplit is inert in Google. Prakashan loses 60% of its text inside Google's import - not a height defect.

## What the next run should do first

> READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 202 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A. Google refused 3 of 244, LibreOffice 0 of 244, all 244 current on 4c4ab5349244b4f2 - [page-count] is the only legal row. THE THREE: 041122-Account_Opening_Form (12 for 9), Account_Opening_Form_Fillable_filled (12 for 9), Prakashan_Print_Fidelity_Handbook (11 for 10). MEASURED THIS RUN (relay 21:15, all with controls in one Drive pass, gpage-local.py on released bytes): (1) the BREAK-RUN CHARGE is REFUTED - giving a page-break paragraph's run the mark's own sz=2 (18 documents, 47 paragraphs corpus-wide) moves nothing: Google 12/12/11 unchanged, LibreOffice 9/9/10 unchanged. Google bills a break-only paragraph at its PARAGRAPH MARK. Do not spend a slot on the breaks. (2) THE ANCHOR CHARGE on top of it takes both forms 12 -> 11 reproducibly, and the census of that export answers the blank-sheet question: page 9 holds everything at 843.9 pt of an 842.0 pt sheet (2.0 pt OVER), the break paragraph is stranded on p10, the break pushes the panel to p11 and p10 is left empty. So the blank sheet is a 1.9-2.0 pt OVERFLOW, not a freed page - there is no freed page. A construct that takes ~2 pt off that page collapses it. NOT LANDED: it buys 11 and never 9, and it costs 8 documents one check each (59_shape_anchor x5, 46_text_crossing_rule, 44_header_footer, 25_invisible_text), which regress.py --check refuses. Do not re-derive it. (3) FONT FAMILY NAMES ARE NOT THE WRAP COUNT - every w:rFonts names a hyphenated family (Noto-Serif, Noto-Sans, Noto-Nastaliq-Urdu); de-hyphenating every name makes Prakashan WORSE, 11 -> 13, and leaves 041122 at 12. Google resolves those names. (4) MEASURED BY SUB-AGENT B, and it corrects the previous run's reading: nine explicit page breaks lock Prakashan at 10 pages, and a variant that removes 212 pt still renders 10 in LibreOffice - so shrinking Prakashan CANNOT push LO under 10; the cost of shrinking is CONTENT, not pagination. Its hRule=exact row arm passes the page test (>=155.8 pt off Google, need 95) and is disqualified because on Google it clamps away ~155 pt of Nastaliq and Arabic cards - a hidden overflow, not a fit. NEXT ARM on the two forms: a construct that shaves a page whose laid height misses the sheet, scoped on the RENDERER-MEASURED height, not ctx.budgetTw - the writer's own budget has been the wrong number at every attempt on this document. NEXT ARM on Prakashan: the 6801 twips of Google line-box excess is >=307 pt of WRAP COUNT, which no height construct can see; the font-name route is refuted, so the remaining untested term is the table's cell width / text-extent arithmetic.

## Agents deployed and not yet accounted for

| id | class | angle | question | deployed | expected | status | finding |
|---|---|---|---|---|---|---|---|
| pagegeneral-purpose-02 | page-count:eq-matrix-05 | general-purpose | measured five scope tests over all 244 docx: the spacer/emptiness prop | 12:18 | 13:35 | running |  |
| eq-m-01 | eq-matrix-05: anchored-shape carrier paragraph is 440.6 pt of uncharged Google flow; arm removes 455.6 pt and does not clear the sheet |  |  | 14:09 |  | running |  |
| 00_pA-03 | 00_page_count | A | what Google pages 10-12 of 041122 hold and the smallest general change | 14:09 | 12:52 | landed | FINDINGS/THE-BLANK-LAST-PAGE-IS-A-SPACER-AND-THE-SEGMENTS-ARE-THE-REAL-DEBT-19DEC-relay.md |
| 00_pB-04 | 00_page_count | B | which construct puts eq-matrix-05 on two Google sheets and whether any | 14:09 | 12:50 | running |  |
| 00_pA-04 | 00_page_count | A | where do 041122's three surplus pages come from - per-page flow census | 15:07 | 041122-census.md: 9 pages declared, every page has slack, flow 4.27 pages, 2653 anchors = 57.5 page-heights, page-7 table has 5.35 pt headroom | running |  |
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

A finding lands as a file in tools/p2w-bench/FINDINGS/. Read it even if the agent
that wrote it is long gone - that is why it writes a file instead of replying.

## What happened, most recent last

- `01:49` agent landed: pagestructure-census-01 /  -> FINDINGS/THE-THREE-SURPLUS-PAGES-ARE-THE-TABLES-19DEC-agent.md
- `01:49` agent landed: pagerow-height-code-01 /  -> FINDINGS/GOOGLE-ROW-HEIGHT-IS-THE-STAIRCASE-19DEC-agent.md
- `02:11` attempt 23 on page-count:041122-Account_Opening_Form -> reverted
- `03:19` agent deployed: text-matrix-size / pagerow-size-01 - which expression produces Glyph.size, and what a getYScale patch does to the cor
- `03:19` agent deployed: column-geometry / pagestructure-census-02 - where the surplus sheets of 041122 go, and an arm that removes the row staircase
- `03:21` attempt 190 on 00_page_count -> reverted
- `03:21` attempt 191 on 00_page_count -> reverted
- `03:22` attempt 192 on 00_page_count -> reverted
- `03:22` attempt 193 on 00_page_count -> reverted
- `04:33` attempt 194 on 00_page_count -> reverted (0/3 moved)
- `04:33` attempt 25 on page-count:041122-Account_Opening_Form -> reverted (0/1 moved)
- `04:51` agent deployed: page-count:041122-Account_Opening_Form / A - are the table columns wide enough to hold the source text at the true 6 pt size
- `04:51` agent deployed: page-count:041122-Account_Opening_Form / B - what construct emits the duplicated right-margin text column and how many docume
- `04:51` agent landed: page-count:041122-Account_Opening_Form / A -> FINDINGS/19DEC-COLUMNS-AT-TRUE-SIZE-ARE-NOT-NARROW-19DEC-relay.md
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

## Where the rest of the state lives

| file | what it answers |
|---|---|
| ROUND.json | phase, round, who holds which slot |
| ATTEMPTS.json | every attempt on every class, with its outcome |
| HYPOTHESES.md | which theories are confirmed, ruled out, untested |
| FINDINGS/ | what subagents proved, including ones that outlived their run |
| BLOCKERS.md | walls a run could not clear, and what is needed |
| RUN-LOG.md | the timeline, one line per event |
