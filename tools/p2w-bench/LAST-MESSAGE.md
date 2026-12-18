# Fixer report - 2026-12-18 23:57

```
# P2W Fixer - Run Report

**19 Dec 2026 · slot 23:57 → 00:21 IST · 24 min**


## The stage, and the two numbers that decide it

**STAGE A.** Google is above zero, so `00_page_count` was the only legal row and no other kind of
work was taken.

| | Google Docs (primary) | LibreOffice (secondary) |
|---|---|---|
| refused (page count) | **3 of 244** | **0 of 244** |
| pass every check offered | **13** | **68** |
| measured on the tree engine `4c4ab534` | 244 of 244 | 244 of 244 |

Google is the number that matters and it is the one behind: 13 clean against LibreOffice's 68, and
the 3 refusals LibreOffice does not have — `041122-Account_Opening_Form` (12 for 9),
`Account_Opening_Form_Fillable_filled` (12 for 9), `Prakashan_Print_Fidelity_Handbook` (11 for 10).

## Patches in hand, and what landed

**No engine patch in hand, and nothing landed to the engine.** All three attempts were byte probes on
the HEAD build, so there was no engine change to commit and no claim of one. What was committed is
the evidence: one findings file, three attempt records and the sub-agent ledger. Every commit was
pushed with `regress.py --check` green on the full corpus.

## Rows closed

**0.** Three attempts recorded on `page-count:041122-Account_Opening_Form` — attempts 9, 10 and 11,
all `reverted`. The row stays open.

## The attempts, and what each measured

Measured through the documented Drive route — `upload` → `GOOGLEDRIVE_CREATE_FILE` →
`GOOGLEDRIVE_DOWNLOAD_FILE` (application/pdf) → PyMuPDF — with the HEAD build as the before-leg
measured today: **Google 12 pages, LibreOffice 9, source 9.** Every Drive copy was deleted.

| arm | change | Google pages | verdict |
|---|---|---|---|
| 1 | `sz=2` paragraph mark on the 173 empty in-cell filler paragraphs | **12 → 12** | inert; 4476 tokens unchanged |
| 2 | a real 1 pt run in the same 173 paragraphs | **12 → 12** | inert and worse: last sheet's bottom 791.6 → 822.4 pt |
| 3 | `w:line` 80 → 72 tw on the 62 tail paragraphs of declared page 9 | **12 → 12** | render identical to 0.1 pt on all twelve sheets |

Arm 1 refuted that Google scales an empty paragraph's charge by the paragraph mark's `w:sz`; arm 2
that it takes the smallest run on the line — together they kill the suggestion carried into this run
("merge the in-cell spacers"), since **172 of the 173 are the cell's only paragraph**. Arm 3 is the
sharpest: 5.6 pt of declared height was removed from a page measured 2.0 pt over, and **not one
sheet bottom moved**, so `w:line` in this range does not reach Google's page at all.

## What the run established

The sheet map of 041122, measured for the first time: sources 1–6 are exact; sources 7, 8 and 9 each
spill a tail onto a new sheet, and the last spill is an **empty** sheet. The 12-for-9 is three
independent overruns, not one page over by three — which is why every arm so far moved one and left
two.

Then the arithmetic: declared page 7 is 832.45 pt of a 841.9 pt page, and g7 + g8 together hold the
whole of source page 7 at ~1121 pt — **1.33 sheets**. It cannot fit one sheet at the pitch this
writer declares, wherever a break is placed. The excess is the writer's hairline `w:line` against
Google's 1.18 em line box on every line, and `DocxWriter:1980` records that the cell form of that
charge is deliberately kept out of the page-break test because putting it in rewrote 183 documents
of the 233 that fit today. **The three refusals are exactly the documents where that charge crosses
the page.** What is left is a construct that changes how many lines Google lays, not how tall each
one is.

## What remains

* **Stage A: 3 Google refusals, 0 LibreOffice refusals.** Not moved this run.
* Pending: 201 rows, 229 closeable by a patch, 5 blocked on a Google measurement.
* Unmeasured debt: none by `gverify.py --report` (244 of 244 current). `grestamp.py --stamp` refused
  — *"the proof describes df613ed43f1a90a6, the tree is 4c4ab5349244b4f2 - re-prove, do not guess"*
  — while `corpus-changed.py --record` reported 24 `.docx` changed since its last record. Those two
  disagree; the findings file says which tool owns which and warns against re-rendering 24 documents
  on the strength of the weaker number.

## How long the run took

Claimed 23:57, released 00:21 — **24 minutes**, 50 tool beats. Two sub-agents were deployed in the
first ten minutes, one on the account-form overflow and one on Prakashan, and both returned before
any change was made; both are recorded in the handoff ledger.

---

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
| **Self-check** | **5 disagreement(s)** - .txt age: measured 9.0 h ago vs nothing re-measures it on a schedule; gverify engines: 1 engine over the 24 row(s) that are not this tree's document vs 220 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 00:14 | **reverted** | 0/None | ARM 1 (armB): every empty in-cell filler paragraph (173 of them, all 173 empty cells - 33 on declared page 7) given a paragraph-mark rPr sz=2/szCs=2, on the hypothesis that Google charges an empty par |
| 00:14 | **reverted** | 0/None | ARM 2 (armC): the same 173 empty in-cell filler paragraphs, but each given a real run <w:r><w:rPr><w:sz w:val=2/><w:szCs w:val=2/></w:rPr><w:t xml:space=preserve> </w:t></w:r> instead of only a paragr |
| 00:20 | **reverted** | 0/None | ARM 3 (armD): the last page's declared pitch. 62 paragraphs on declared page 9 carry w:line=80 tw (4.0 pt) w:lineRule=exact - the form's tail labels and the footer digit - and the prior run measured t |

## Why nothing moved, in this run's own words

> Three arms, all refuted, and the refutations are the result rather than a failure to produce one.
>
> The class asks a question that the docx cannot answer: how many line boxes Google will lay on a
> page. This run answered it two ways and both say the same thing.
>
> **The declared pitch is not the number.** Arm 3 took 5.6 pt of declared height off a page the prior
> run had measured as 2.0 pt over its sheet, and the Google render did not move at all — every one of
> the twelve sheet content bottoms was identical to the HEAD leg to 0.1 pt. Google lays its own
> 1.18 em line box whatever `w:line` says in this range. So every arm that doses the declared pitch
> — bucket, shave, reserve, gap, `autoSlack`, `autoEm` — was dosing a number Google never reads. That
> is why eight previous attempts each moved the count by exactly one page and none cleared it.
>
> **The empty paragraphs are not the number either.** Arms 1 and 2 tried to cheapen the 173 empty
> in-cell filler paragraphs, by the paragraph mark's `w:sz` and then by a real 1 pt run. Both returned
> 12. And the census showed why there was nothing to gain: 172 of the 173 are the cell's only
> paragraph, so the DOCX schema requires them, and the suggestion this run was handed ("merge the
> in-cell spacers") had nothing to merge.
>
> **What the arithmetic leaves.** Source page 7 of 041122 lays out at ~1121 pt in Google against an
> 842 pt sheet — 1.33 sheets — while LibreOffice fits the same content in 829.5 pt. The gap is the
> line-box model, on every line, and the engine already models it exactly (`googleLineExcessTw`,
> `DocxWriter:6486`). It is deliberately kept out of the page-break test because putting it in
> rewrote 183 documents of the 233 that fit today (`DocxWriter:1980`). So the pipeline is not missing
> a measurement; it is declining to act on one it has, for a reason it measured.
>
> That is the honest state of the class: clearing these three needs a construct that changes **how
> many lines Google lays**, not how tall each one is — and the two routes to that are fewer lines or a
> smaller em, both of which the 42 checks read as fidelity loss. Nothing this run tried could have
> closed a row, and the run says so rather than dressing three inert probes as progress.

### The run before this one said

>
>
>
>
> The arm was not wrong; the control was. I built same-baseline fragment grouping, converted the three
> refusals, and measured Google twice under unique names - the arm at 14/14/19 and a control built from
> the same tree with no arm at 14/14/19. A neutral arm cannot close a gap, so nothing moved.
>
> But the control was supposed to read 12/12/11, which is what the store says. It did not, and a clean
> build of the same engine hash emits different bytes (1452 paragraphs against 1273). So no arm on this
> class can be judged until the control is re-measured on the bytes the tree actually builds. That is
> what this run hands the next one: cache-vs-build.py, which converts and compares, and a rate - 3 of 4
> on the refusals, 2 of 14 at random.

Accounts share 9% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 15:22** - 9.0 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pageA-01` | which code path emits the in-cell empty filler and w | 00:17 | 00:17 | not recorded |
| `pageB-01` | which declared page of Prakashan Google splits, and  | 00:17 | 00:18 | 1 min |

## Timing

| | |
|:--|:--|
| Slot window | 23:57 → 00:21 · 24 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 50 |
| Longest silence | **10.9 min** — from 23:57:41, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **18 min of 24 = 75%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `####` |
| fix - diagnose and change the engine | **5 min** | `#######` |
| measure or build - a conversion, screen or compile writes no beacon | **6 min** | `########` |
| record - attempt, handoff, class rows | **2 min** | `###` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 201 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A. Google refused 3 of 244, LibreOffice 0 of 244, all 244 current on 4c4ab5349244b4f2 - [page-count] is the only legal row. THE THREE: 041122-Account_Opening_Form (12 for 9), Account_Opening_Form_Fillable_filled (12 for 9), Prakashan_Print_Fidelity_Handbook (11 for 10). MEASURED THIS RUN (relay 21:15, all with controls in one Drive pass, gpage-local.py on released bytes): (1) the BREAK-RUN CHARGE is REFUTED - giving a page-break paragraph's run the mark's own sz=2 (18 documents, 47 paragraphs corpus-wide) moves nothing: Google 12/12/11 unchanged, LibreOffice 9/9/10 unchanged. Google bills a break-only paragraph at its PARAGRAPH MARK. Do not spend a slot on the breaks. (2) THE ANCHOR CHARGE on top of it takes both forms 12 -> 11 reproducibly, and the census of that export answers the blank-sheet question: page 9 holds everything at 843.9 pt of an 842.0 pt sheet (2.0 pt OVER), the break paragraph is stranded on p10, the break pushes the panel to p11 and p10 is left empty. So the blank sheet is a 1.9-2.0 pt OVERFLOW, not a freed page - there is no freed page. A construct that takes ~2 pt off that page collapses it. NOT LANDED: it buys 11 and never 9, and it costs 8 documents one check each (59_shape_anchor x5, 46_text_crossing_rule, 44_header_footer, 25_invisible_text), which regress.py --check refuses. Do not re-derive it. (3) FONT FAMILY NAMES ARE NOT THE WRAP COUNT - every w:rFonts names a hyphenated family (Noto-Serif, Noto-Sans, Noto-Nastaliq-Urdu); de-hyphenating every name makes Prakashan WORSE, 11 -> 13, and leaves 041122 at 12. Google resolves those names. (4) MEASURED BY SUB-AGENT B, and it corrects the previous run's reading: nine explicit page breaks lock Prakashan at 10 pages, and a variant that removes 212 pt still renders 10 in LibreOffice - so shrinking Prakashan CANNOT push LO under 10; the cost of shrinking is CONTENT, not pagination. Its hRule=exact row arm passes the page test (>=155.8 pt off Google, need 95) and is disqualified because on Google it clamps away ~155 pt of Nastaliq and Arabic cards - a hidden overflow, not a fit. NEXT ARM on the two forms: a construct that shaves a page whose laid height misses the sheet, scoped on the RENDERER-MEASURED height, not ctx.budgetTw - the writer's own budget has been the wrong number at every attempt on this document. NEXT ARM on Prakashan: the 6801 twips of Google line-box excess is >=307 pt of WRAP COUNT, which no height construct can see; the font-name route is refuted, so the remaining untested term is the table's cell width / text-extent arithmetic.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
