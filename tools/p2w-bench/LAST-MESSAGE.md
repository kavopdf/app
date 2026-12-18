# Fixer report - 2026-12-19 05:04

```
# P2W Fixer - Run Report

**19 Dec 2026 · slot 05:04 → running IST · 1 min**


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
| **Self-check** | **5 disagreement(s)** - .txt age: measured 13.7 h ago vs nothing re-measures it on a schedule; gverify engines: 1 engine over the 24 row(s) that are not this tree's document vs 220 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.56%** — mean 6.71 → 13.94 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **241** re-measured on this engine - **0** of the 241 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **3** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> STAGE A. Google refuses 3, LibreOffice refuses 0. The only legal row is [page-count].
>
> I took page-count:041122-Account_Opening_Form, attempt 24. The work was not a new idea on top of
> the four runs before it - it was finding out whether the thing those runs kept treating as
> legitimate content was content at all.
>
> IT WAS NOT. Seven rows of the FORM NO.60 table carry the same words twice: once as one welded run
> in the 10636-twip column, once as 2, 3, 6 and 17 separate 1 pt paragraphs in the 456-twip (22.8 pt)
> trailing sliver. The source page draws "Annexure-1" once, at x0=513.6. The sliver's copy is not in
> the document.
>
> The cause is mechanical and it is in the reader, not the writer: PdfToWord's ruled pass drops the
> page's all-empty leading column and trims five arrays by the keep list - cells, faces, firstX,
> firstY, colours - but not the sixth, `pieces`, which holds each cell's own lines. So every
> multi-line cell's paragraph list is written one column to the right of its own text. The trace that
> proves it is one line: xsOrig 4 columns, keep=[1,2,3], piecesCols=4, and then RULEDPARA r=22 c=2
> n=17 with cellText=<null> - seventeen paragraphs written into a cell that holds no text.
>
> I fixed it by trimming `pieces` with `keep` like the other five, rebuilt, and measured both
> renderers. Duplicates 7 -> 0 in both forms. LibreOffice 9 -> 9. GOOGLE 12 -> 12.
>
> That is the result of the run, and it is a refutation rather than a fix: the 17 paragraphs in the
> sliver are NOT what grows the row. DocxWriter:10278-10300 records the opposite as measured fact -
> "the renderer lays those paragraphs on 2.5 lines each and the row comes out 251.5 pt. The 20 pt is
> what put the page-number row ... onto a tenth sheet." I removed them from the bytes and Google did
> not move. So the comment is not a description of the engine; it is a description of a defect the
> engine was producing, read back as intent. The wrapDeficitTw shaving built on that premise is
> shaving a cell that does not exist in the form it describes.
>
> And the fix itself was refused by the corpus. Trimming the model gives EVERY affected cell its own
> line structure, so 24 documents change shape and 15 of them get worse: 66_two_col_footnotes_bottom
> 2.92 -> 78.06, gst-invoice-horizontal-rules-only 0.38 -> 46.21, eq-inline-01 6.16 -> 38.86,
> 600_reviewed_invoice_with_annotations 8.22 -> 38.53, eq-matrix-05 23.67 -> 32.78, and ten more.
> Zero better. Reverted. regress.py --check PASS on the reverted tree.
>
> The narrowing that follows from it is written down for the next run: refuse to write a paragraph
> list into a cell whose own text is EMPTY - the sliver case - and leave every populated cell on its
> welded string. That is the part of this that cannot make anything worse, and it was not measured.
>
> Two things cost this run real time and both are now in the record. score-slice.py reported
> "DONE - 243/243 scored" after an engine round-trip without re-measuring, and rank.py published a
> table carrying the other engine's scores - 66_two_col_footnotes_bottom read 78.06 against a direct
> measure1.py of 2.92. regress.py --check compares a table to a table; it is not a measurement, and
> a published RANKING.csv after an engine round-trip has to be spot-checked by hand. Second, the
> commit gate did exactly its job twice: it refused to push an unmeasured engine, and it refused the
> worse table. That is why this run ends with a measured finding and a reverted tree rather than a
> landed regression.
>
> Nothing became clean in Google. Google is still 13 of 244, LibreOffice 68 of 241, and the three
> page-count refusals stand at 12/9, 12/9 and 11/10. What changed is that one of those three is now
> understood down to a line of code, and the explanation four runs were working from has been
> measured and found false.

### The run before this one said

>
>
>
>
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

Accounts share 16% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 15:22** - 13.7 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 05:04 → running · 1 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 3 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `######################` |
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

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
