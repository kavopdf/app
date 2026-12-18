# P2W fixer - 19 Dec 2026 · slot 04:13 -> 04:52 IST · 38 min

**Stage A. Google refused 3 of 244, LibreOffice refused 0 of 244. Nothing landed.**

Clean, side by side, both halves current on the engine in the tree (`4c4ab5349244b4f2`):

    Google       13 of 244 pass every check offered
    LibreOffice  68/241 pairs pass every check offered (the 241 documents that carry both halves)
    measurement  google 244 of 244 current, libreoffice 244 of 244 current
                 (LO read 233 of 244 when this run started; gverify.py --lo-stale closed the 11-document gap)

No patch is in hand that could be committed. I built a size arm, measured it in both renderers, and did
not land it because it is a regression on the LO leg and clears nothing on Google:

    HEAD      Google 12 (refused)   LibreOffice  9 (clean)
    2.0 pt    Google 10 (refused)   LibreOffice 10 (refused)   <- LO 0 -> 3 refusals

Three attempts recorded this run - `00_page_count` #194, `page-count:041122-Account_Opening_Form` #25
and #26 - all `reverted`, 0 moved, 0 kept. (report.py's move row counts four attempt rows in its
window; one was written at 04:05, before this slot claimed.)

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 44 documents |
| 3 or more | 135 documents |

## Progress

| Check-instances passing | **9693** of 10498 (92.3%) on 241 documents |
| Check-instances still failing | **805** |
| Kept attempts vs documents clean | **14** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - .txt age: measured 13.5 h ago vs nothing re-measures it on a schedule; gverify engines: 1 engine over the 24 row(s) that are not this tree's document vs 220 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.56%** — mean 6.71 → 13.94 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **241** re-measured on this engine - **0** of the 241 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **3** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `page-count:041122-Account_Opening_Form` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 04:33 | **reverted** | 0/3 | SIZE CURVE MEASURED IN BOTH RENDERERS - the refusal is Google's sub-2.25 pt font floor, not a height dose. 041122 declares w:sz 2 (1 pt) on 1445 runs (40143 of 50206 chars); LO honours 1 pt, Google cl |
| 04:33 | **reverted** | 0/1 | Google 12, source 9 at HEAD (control re-measured on a fresh Drive name this run). Five size-only builds locate the mechanism: Google lays any declaration below 2.25 pt at 2.25 pt, so the 1 pt body (14 |
| 04:52 | **reverted** | 0/1 | ROW LATTICE AT THE SIZE WHERE THE TWO RENDERERS AGREE - REFUTED, and this is the second independent reason the height family is dead. Variant: the 2 pt build (the size at which LibreOffice and Google |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
> Nothing became clean, and the refusal count did not move: Google 3 of 244, LibreOffice 0 of 244,
> before and after. What did move is the class: the row declaration is now bounded on BOTH sides by
> measurement on the full corpus, not on three documents.
>
> The arm came from the law the engine already writes down at `DocxWriter:109` -
> `laidTw(d) = (round(d/15) + 1) * 15` - so Google never lays a declared `w:trHeight` at or below its
> declaration, and the overrun accumulates down the table. Declaring `15 * round(v/15) - 8` puts the
> laid height back on the height the page drew. Built, converted over all 244, measured in Google on
> 244 of 244 documents, one fresh Drive name each.
>
> It is worth exactly ONE sheet on the two Account forms (12 -> 11) and it makes three documents that
> were fine render one page too many: 76_devanagari_table 1 -> 2, itr-computation-with-slab-table
> 1 -> 2, table-across-page-break-repeated-header 3 -> 4. Google refusals 3 -> 6. Refuted.
>
> The gated form - compensate only where `rowHeightTw == rowTwHere`, so the row was not raised by a
> content floor - closes two of the three regressions and not the third, because the writer raises
> `rowHeightTw` above the page's extent only for a RE-CUT table. On an ordinary table that equality
> says nothing about whether the row's cell content is already taller than the band the page drew;
> lower it and `hRule="atLeast"` lets the content win and the row is laid content-driven. The cell
> charge (`cellBeforeTw + cellBoxTw`) is computed AFTER the row's `w:trHeight` is emitted, so a general
> gate on it needs that emission reordered. That is the next arm, and it is a different arm.
>
> So the row lattice is not the lever that clears the refusal. At 11 pages the two Account forms are
> still two sheets over, and the charge that is left is the in-cell line box: 681 in-cell paragraphs
> whose `w:before` sums 92,828 tw (4,641 pt) against `w:trHeight` summing 39,226 tw (1,961 pt), with
> the line box resolving through the `TableText` 10 pt style rather than the 1 pt the run carries.
>
> And underneath it, untouched and bigger than the refusal: these two forms render 46,880 of their
> 50,206 characters at 1 pt against a source drawn at 6 pt, because `PdfToWord:2227` reads
> `TextPosition.getFontSize()` where the drawn size is the `Tf` operand times the text matrix
> (`/TT0 1 Tf`, `6 0 0 6 Tm`).
>
> One more thing this run measured and the pipeline did not know: the two releases published at 21:38
> and 21:43 UTC by the fixer run that died without a commit or a report - `arm-rowlattice-19dec` and
> `arm-rowlattice-cellclamp-19dec` - are 11 / 11 / 11, the same three page counts as the arm this run
> re-derived. Neither had ever been put in front of the other 241 documents, which is exactly where
> the three regressions are.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 15:22** - 13.5 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pageA-02` | are the table columns wide enough to hold the source | 04:51 | 04:51 | not recorded |
| `pageB-02` | what construct emits the duplicated right-margin tex | 04:51 | 04:51 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 04:13 → 04:52 · 38 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 71 |
| Longest silence | **16.8 min** — from 04:34:14, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **33 min of 38 = 85%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `####` |
| build - compiling the engine | **1 min** | `##` |
| fix - diagnose and change the engine | **16 min** | `################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 202 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A. Google refused 3 of 244, LibreOffice 0 of 244, all 244 current on 4c4ab5349244b4f2 - [page-count] is the only legal row. THE THREE: 041122-Account_Opening_Form (12 for 9), Account_Opening_Form_Fillable_filled (12 for 9), Prakashan_Print_Fidelity_Handbook (11 for 10). MEASURED THIS RUN (relay 21:15, all with controls in one Drive pass, gpage-local.py on released bytes): (1) the BREAK-RUN CHARGE is REFUTED - giving a page-break paragraph's run the mark's own sz=2 (18 documents, 47 paragraphs corpus-wide) moves nothing: Google 12/12/11 unchanged, LibreOffice 9/9/10 unchanged. Google bills a break-only paragraph at its PARAGRAPH MARK. Do not spend a slot on the breaks. (2) THE ANCHOR CHARGE on top of it takes both forms 12 -> 11 reproducibly, and the census of that export answers the blank-sheet question: page 9 holds everything at 843.9 pt of an 842.0 pt sheet (2.0 pt OVER), the break paragraph is stranded on p10, the break pushes the panel to p11 and p10 is left empty. So the blank sheet is a 1.9-2.0 pt OVERFLOW, not a freed page - there is no freed page. A construct that takes ~2 pt off that page collapses it. NOT LANDED: it buys 11 and never 9, and it costs 8 documents one check each (59_shape_anchor x5, 46_text_crossing_rule, 44_header_footer, 25_invisible_text), which regress.py --check refuses. Do not re-derive it. (3) FONT FAMILY NAMES ARE NOT THE WRAP COUNT - every w:rFonts names a hyphenated family (Noto-Serif, Noto-Sans, Noto-Nastaliq-Urdu); de-hyphenating every name makes Prakashan WORSE, 11 -> 13, and leaves 041122 at 12. Google resolves those names. (4) MEASURED BY SUB-AGENT B, and it corrects the previous run's reading: nine explicit page breaks lock Prakashan at 10 pages, and a variant that removes 212 pt still renders 10 in LibreOffice - so shrinking Prakashan CANNOT push LO under 10; the cost of shrinking is CONTENT, not pagination. Its hRule=exact row arm passes the page test (>=155.8 pt off Google, need 95) and is disqualified because on Google it clamps away ~155 pt of Nastaliq and Arabic cards - a hidden overflow, not a fit. NEXT ARM on the two forms: a construct that shaves a page whose laid height misses the sheet, scoped on the RENDERER-MEASURED height, not ctx.budgetTw - the writer's own budget has been the wrong number at every attempt on this document. NEXT ARM on Prakashan: the 6801 twips of Google line-box excess is >=307 pt of WRAP COUNT, which no height construct can see; the font-name route is refuted, so the remaining untested term is the table's cell width / text-extent arithmetic.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
## What this run measured, and why no arm was landed

Seven fresh Google page counts (one new Drive name each) and eight LibreOffice renders, on
`041122-Account_Opening_Form` and its Fillable twin, every build differing from HEAD in `w:sz` only:

| declared size | 1.0 pt | 2.0 pt | 2.5 pt | 4.0 pt | 6.0 pt | source |
|:--|--:|--:|--:|--:|--:|--:|
| Google pages | 12 | 10 | 10 | 13 | 15 | 9 |
| LibreOffice pages | 9 | 10 | 10 | 10 | 12 | 9 |

1. **The refusal is Google's font-size floor, not a height dose.** The document declares 1 pt on 1,445
   runs - 40,143 of its 50,206 characters - against a source drawn at 6 pt. LibreOffice lays 1.00 pt;
   Google lays the same bytes at **2.25 pt**, the text 1.80x wider, so every page fitted at 1 pt
   overflows. Read off the Google exports: sz2 -> 2.25 pt, sz4 -> 2.25 pt, sz5 -> 2.50 pt, sz8 -> 4.00 pt,
   sz12 -> 6.00 pt.
2. **The page count is U-shaped in the emitted size, minimum 10 at 2.0-2.5 pt, in both renderers.**
   No size reaches 9, so no size dose can clear this.
3. **At 2.0-2.5 pt the two renderers agree** - 10/10 on both Account forms, the first time they have -
   and the residual sheet is section 7's `FORM NO.60` table, ~104 pt of content over the sheet in both.
   Lowering all 88 `w:trHeight` to `15*round(v/15)-8` leaves LibreOffice at 10: every row is
   `hRule="atLeast"` and content-floored, so the row staircase is inert for a second, independent reason.
4. **LibreOffice is not a general proxy for Google.** `Prakashan_Print_Fidelity_Handbook` has 36 runs at
   1 pt of 1,319 and still disagrees (LO 10, Google 11) at its normal 6-10 pt sizes.

Written up in `FINDINGS/THE-REFUSAL-IS-GOOGLES-FONT-FLOOR-NOT-A-HEIGHT-DOSE-19DEC-relay.md`, committed
and pushed. Attempts recorded: `00_page_count` #194 and `page-count:041122-Account_Opening_Form` #25,
both `reverted`, 0 moved. Rows closed: 0.

**Next arm, corrected by this measurement:** not a height and not a size - the true drawn size
(`getYScale` at `PdfToWord:2231`) *and* a table whose content fits the sheet at that size, in one
change. At 6 pt both renderers overflow (15 / 12), so the columns do not hold the source's text at the
source's size; that is the unbuilt half. Free instrument for that work: on the two Account forms at
2.0-2.5 pt LibreOffice's page count equals Google's, so geometry can be iterated locally instead of at
~1,000 Drive calls a corpus - to be re-confirmed per document, because it is not a proxy in general.

## Two agents, and what they measured (both landed in FINDINGS/)

Both ran on their own clone at the same engine build and their write-ups are committed:
`FINDINGS/19DEC-COLUMNS-AT-TRUE-SIZE-ARE-NOT-NARROW-19DEC-relay.md` and
`FINDINGS/19DEC-THE-PHANTOM-RIGHT-MARGIN-COLUMN-19DEC-relay.md`.

**Agent A - the columns are NOT too narrow. The 19 Dec column-geometry attribution is refuted.**
At the source's true 6 pt the docx renders 12 pages in LibreOffice (9 at HEAD). The page-7 table's
single text column is **531.8 pt** wide against the source's whole 465.2 pt table, so the same cell
takes **fewer** lines, not more: source 3 lines / variant 1 line, line ratio **0.33**. Isolated font
substitution is **1.10x**, nowhere near enough to explain a wrap. The surplus at 6 pt is instead the
row declaration holding content: `hRule="atLeast"` rows of 40.9 / 85.3 / 65.0 / 65.0 pt for 1 / 3 / 2 / 2
lines, plus **one paragraph per source line each carrying ~10.8 pt of `w:before`**. That charge is
independent of font size, which is why the page count does not fall below 10 at any size - and it is
the one term no height arm has dosed.

**Agent B - a phantom 22.8 pt right-margin column, 2 of 244 documents.** The third column of the page
layout table (`tblGrid` 363 / 10636 / 456 tw) ends exactly at the paper edge at x 573.0 pt and holds a
line-by-line **duplicate** of the body text at 1 pt, one paragraph per source line, in 7 cells / 37
paragraphs. It is faithful to delete: the source draws that text once, in the body. Census over 244
docx: **2 documents** (041122 and its Fillable twin), 14 cells / 74 paragraphs, 14 of 14 duplicating
text already in the same row. Deleting it in LibreOffice moves **no page count** (9 -> 9, 80 margin
lines on page 7 -> 1, the page number), so it is not the LO cause; in Google a 22.8 pt column at the
2.25 pt clamp is untested and is the obvious next probe.

**The next arm, sharpened by both:** the in-cell `w:before`, one per source line, ~10.8 pt, size-
independent. The 19 Dec run measured a cell-`w:before` clamp as "byte-for-byte identical pagination,
that lever is inert" while measuring the rows as declaration-driven; Agent A measures the same rows as
content-floored by that very sum. **Those two readings cannot both be true, and resolving that
contradiction is the first job of the next run** - before any further arm is built on either.
