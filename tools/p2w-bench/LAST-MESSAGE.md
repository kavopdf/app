# P2W Fixer - Run Report

**19 Dec 2026 · slot 05:19 → 05:46 IST · 27 min**

**STAGE A.** Google refuses **3** of 244 on page count; LibreOffice refuses **0**. While either is above
zero the only legal row is `[page-count]`, so that is the only row this run touched. Nothing became
clean, no refusal count moved, and no engine change was landed - what moved is the explanation.

| renderer | pass every check offered | refused (page count) | rows current on the tree engine |
|:--|--:|--:|:--|
| **Google** (primary) | **13** (241 scored) | **3** of 244 | 244 of 244 |
| **LibreOffice** (secondary) | **68** (241 scored) | **0** of 244 | 244 of 244 |

The three refusals: `041122-Account_Opening_Form` (renders 12, source 9),
`Account_Opening_Form_Fillable_filled` (12, source 9), `Prakashan_Print_Fidelity_Handbook` (11, source 10).

### What this run measured

Three arms, all on the bytes this tree ships, every Google number from Google's own export of the
document and every LibreOffice number from `soffice` on the same file. `regress.py --check` on the full
corpus: **PASS**.

1. **`w:cantSplit` is inert in Google.** Stripped from all 88 rows: LibreOffice **9**, Google **12**, and
   the export's text is identical page by page on all 12 pages. That refutes the recorded arm reading
   "cantSplit OFF → 11/12/11, LO 8/8/10", and refutes the structural story that rows 44 and 78 invent
   the p7→p8 and p9→p10 breaks.
2. **The blank twelfth page is a trailing spacer, and it costs one page on both forms.** Lowering the
   last spacer's `w:before` 1819 → 1699 twips (6 pt): `041122` Google **12 → 11**, p12 gone, LibreOffice
   **9 → 9**; the twin Google **12 → 11**, LibreOffice **9 → 9**. p11's ink moves 789.6 → 783.6, exactly
   the 6 pt, and no other page moves.
3. **The dose curve, so the next run does not guess:** the same spacer at −2 pt leaves Google at **12**
   with p12 still empty; at −6 pt it is **11**. The shortfall is between 2 and 6 pt - above
   `18_displacement`'s tolerance `clamp(0.35*size, 1.5, 4.5)` - so the rule must be judged on the other
   41 checks and on the full corpus, not on the page count alone.

### The root cause, in numbers

`041122` is authored as nine page segments by eight explicit page breaks. Google's 12 pages are
**9 segments + 2 overflowed segments + 1 blank page**. LibreOffice carries the same file in 9 pages at
7,250.8 pt of ink; Google spends 4,477.5 pt of the 10,104 pt of page it emits on empty paper. Segment 7
(Annexure-1, FORM NO.60) needs **313 pt** more than a page in Google; segment 8 needs **7 pt**.

The third refusal is not a page-count defect at all: **Google's import of `Prakashan` drops 17,638 of the
29,331 characters in the .docx** - 60 % of the text - and turns 1,280 vector drawings into 480 images.
Its page count is downstream of a content loss that no earlier arm on this class had measured.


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
| **Self-check** | **5 disagreement(s)** - .txt age: measured 14.4 h ago vs nothing re-measures it on a schedule; gverify engines: 1 engine over the 24 row(s) that are not this tree's document vs 220 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it |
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
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:37 | **reverted** | 0/4 | ARM: cantSplit removed from all 88 table rows of the shipped 041122 docx (pure XML strip, no engine build). Built: the 244-doc corpus build already on this engine 4c4ab5349244b4f2 (gverify 244/244 cur |
| 05:39 | **lead** | 1/4 | ARM: the trailing spacer gives up 6 pt. The shipped 041122 docx ends .../tbl(427)/p(428) and the empty spacer paragraph before that table declares w:before=1819 twips (90.95 pt) + w:line=781 exact. Go |
| 05:41 | **lead** | 1/4 | ARM REPEATED ON THE TWIN: Account_Opening_Form_Fillable_filled has the identical tail (spacer w:before=1819 w:line=781). Same 6 pt shave, docx-level probe: GOOGLE 12 -> 11 pages (p12 blank gone, p11 i |
| 05:44 | **lead** | 1/4 | DOSE CURVE FOR THE TRAILING-SPACER ARM: 2 pt is NOT enough, 6 pt is. 041122 spacer w:before 1819 -> 1779 (-40 twips, 2 pt): GOOGLE 12 pages, p12 still empty (p11 ink 789.6 -> 787.6), LibreOffice 9. Th |

## Why nothing moved, in this run's own words

STAGE A allows one row and this run took it: page-count, on all three refused documents at once. Three
things came out of it and none of them is a landed fix.

The first is a refutation with a control. The previous runs' structural story - rows 44 and 78 refuse to
split, so they invent the two overflow breaks - is false: stripping `w:cantSplit` from all 88 rows
changes nothing in Google, page for page, and nothing in LibreOffice. That is the second time a recorded
arm on this row has failed to reproduce on today's bytes, and it is the reason the next run should
measure a "known" result again before building on it.

The second is a real lever that stops one page short of a fix. The blank last page is not a rendering
whim: it is a spacer paragraph that pushes the final paragraph past the page edge by more than the 11 pt
that was left. Giving up 6 pt of that spacer removes the blank page on both forms, reproducibly, with
LibreOffice unmoved. It buys 11 pages and never 9, so it clears no refusal - and it moves the last
page's content by 6 pt, which is above the displacement tolerance, so it has to be measured against the
other 41 checks and on the full corpus before it can land. That work is a writer change that rewrites
the bytes of most of the 244 and would leave the whole Google store stale in a run that cannot
re-measure 244 documents through Drive (`OWNERSHIP.md` §4b). Landing it half-measured is worse than
leaving it measured and recorded, so it is recorded: attempts 196-198 carry the construct, the dose
curve and the two documents it moves.

The third is the largest thing found here and it was hiding behind a page count. `Prakashan` is refused
for 11 pages against 10, and every arm ever aimed at it has been aimed at a height. Its Google export
carries 11,693 of the 29,331 characters in our .docx. That document is not one page too long in Google;
it is 60 % missing, and the page count is a symptom. Until that is explained, any arm on its page count
is aimed at the wrong number.

So: Google refused is still 3, LibreOffice still 0, and STAGE A is not cleared. What changed is that
one of the three refusals is now understood to the character, one has a measured one-page lever with a
dose curve, and one has had its diagnosis replaced with the truth.


## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 15:22** - 14.4 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `00_pA-01` | what page-count arms have NOT been tried, with the r | 05:45 | - | - |
| `00_pB-01` | per-page-break geometry of Google's 12 pages against | 05:45 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 05:19 → 05:46 · 27 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 48 |
| Longest silence | **16.9 min** — from 05:19:53, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **21 min of 27 = 80%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `##` |
| fix - diagnose and change the engine | **4 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **17 min** | `##############` |
| record - attempt, handoff, class rows | **2 min** | `##` |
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
## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 15:22** - 14.4 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `00_pA-01` | what page-count arms have NOT been tried, with the r | 05:45 | - | - |
| `00_pB-01` | per-page-break geometry of Google's 12 pages against | 05:45 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 05:19 → 05:46 · 27 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 48 |
| Longest silence | **16.9 min** — from 05:19:53, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **21 min of 27 = 80%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `##` |
| fix - diagnose and change the engine | **4 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **17 min** | `##############` |
| record - attempt, handoff, class rows | **2 min** | `##` |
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
| **Self-check** | **5 disagreement(s)** - .txt age: measured 14.4 h ago vs nothing re-measures it on a schedule; gverify engines: 1 engine over the 24 row(s) that are not this tree's document vs 220 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it |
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
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:37 | **reverted** | 0/4 | ARM: cantSplit removed from all 88 table rows of the shipped 041122 docx (pure XML strip, no engine build). Built: the 244-doc corpus build already on this engine 4c4ab5349244b4f2 (gverify 244/244 cur |
| 05:39 | **lead** | 1/4 | ARM: the trailing spacer gives up 6 pt. The shipped 041122 docx ends .../tbl(427)/p(428) and the empty spacer paragraph before that table declares w:before=1819 twips (90.95 pt) + w:line=781 exact. Go |
| 05:41 | **lead** | 1/4 | ARM REPEATED ON THE TWIN: Account_Opening_Form_Fillable_filled has the identical tail (spacer w:before=1819 w:line=781). Same 6 pt shave, docx-level probe: GOOGLE 12 -> 11 pages (p12 blank gone, p11 i |
| 05:44 | **lead** | 1/4 | DOSE CURVE FOR THE TRAILING-SPACER ARM: 2 pt is NOT enough, 6 pt is. 041122 spacer w:before 1819 -> 1779 (-40 twips, 2 pt): GOOGLE 12 pages, p12 still empty (p11 ink 789.6 -> 787.6), LibreOffice 9. Th |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> STAGE A allows one row and this run took it: page-count, on all three refused documents at once. Three
> things came out of it and none of them is a landed fix.
>
> The first is a refutation with a control. The previous runs' structural story - rows 44 and 78 refuse to
> split, so they invent the two overflow breaks - is false: stripping `w:cantSplit` from all 88 rows
> changes nothing in Google, page for page, and nothing in LibreOffice. That is the second time a recorded
> arm on this row has failed to reproduce on today's bytes, and it is the reason the next run should
> measure a "known" result again before building on it.
>
> The second is a real lever that stops one page short of a fix. The blank last page is not a rendering
> whim: it is a spacer paragraph that pushes the final paragraph past the page edge by more than the 11 pt
> that was left. Giving up 6 pt of that spacer removes the blank page on both forms, reproducibly, with
> LibreOffice unmoved. It buys 11 pages and never 9, so it clears no refusal - and it moves the last
> page's content by 6 pt, which is above the displacement tolerance, so it has to be measured against the
> other 41 checks and on the full corpus before it can land. That work is a writer change that rewrites
> the bytes of most of the 244 and would leave the whole Google store stale in a run that cannot
> re-measure 244 documents through Drive (`OWNERSHIP.md` §4b). Landing it half-measured is worse than
> leaving it measured and recorded, so it is recorded: attempts 196-198 carry the construct, the dose
> curve and the two documents it moves.
>
> The third is the largest thing found here and it was hiding behind a page count. `Prakashan` is refused
> for 11 pages against 10, and every arm ever aimed at it has been aimed at a height. Its Google export
> carries 11,693 of the 29,331 characters in our .docx. That document is not one page too long in Google;
> it is 60 % missing, and the page count is a symptom. Until that is explained, any arm on its page count
> is aimed at the wrong number.
>
> So: Google refused is still 3, LibreOffice still 0, and STAGE A is not cleared. What changed is that
> one of the three refusals is now understood to the character, one has a measured one-page lever with a
> dose curve, and one has had its diagnosis replaced with the truth.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 15:22** - 14.4 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `00_pA-01` | what page-count arms have NOT been tried, with the r | 05:45 | - | - |
| `00_pB-01` | per-page-break geometry of Google's 12 pages against | 05:45 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 05:19 → 05:46 · 27 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 48 |
| Longest silence | **16.9 min** — from 05:19:53, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **21 min of 27 = 80%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `##` |
| fix - diagnose and change the engine | **4 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **17 min** | `##############` |
| record - attempt, handoff, class rows | **2 min** | `##` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 202 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A. Google refused 3 of 244, LibreOffice 0 of 244, all 244 current on 4c4ab5349244b4f2 - [page-count] is the only legal row. THE THREE: 041122-Account_Opening_Form (12 for 9), Account_Opening_Form_Fillable_filled (12 for 9), Prakashan_Print_Fidelity_Handbook (11 for 10). MEASURED 19 Dec relay, on the shipped bytes, Google numbers from Google's own export: (1) w:cantSplit IS INERT - stripped from all 88 rows: Google 12 unchanged and the export's text identical page by page on all 12, LibreOffice 9 unchanged. The recorded arm reading 'cantSplit OFF -> 11/12/11, LO 8/8/10' DOES NOT REPRODUCE; do not build on it. (2) THE BLANK LAST PAGE IS A TRAILING SPACER, and the '~2 pt collapse' claim is WRONG: -40 twips (2 pt) leaves Google at 12 with p12 still empty; -120 twips (6 pt) gives 12 -> 11 on BOTH forms with LibreOffice 9 -> 9 and no other page moving (p11 ink 789.6 -> 783.6, exactly the 6 pt). The shortfall is between 2 and 6 pt, above 18_displacement's clamp(0.35*size,1.5,4.5), so the rule must be measured on the other 41 checks and on the full corpus - that is the next arm, and it is worth one page on two documents, never 9. (3) PRAKASHAN IS NOT A PAGE-COUNT ROW: Google's import of our .docx carries 11,693 of its 29,331 characters (60% text loss) and 480 images in place of 1,280 drawings. Do not arm on its page count until that loss is explained; the test is to export the same file with the media parts removed and compare the surviving character count. (4) STILL TRUE from earlier runs: the break-run charge is refuted; the anchor charge buys 11 and costs 8 documents a check; font family names are not the wrap count; nine explicit page breaks lock Prakashan at 10 in LibreOffice. FINDING: FINDINGS/THE-BLANK-LAST-PAGE-IS-A-SPACER-AND-THE-SEGMENTS-ARE-THE-REAL-DEBT-19DEC-relay.md

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*