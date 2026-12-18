# Fixer report - 2026-12-18 21:15

```
# P2W Fixer - Run Report

**18 Dec 2026 · slot 21:15 → 21:53 IST · 37 min**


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
| **Self-check** | **6 disagreement(s)** - .txt age: measured 7.5 h ago vs nothing re-measures it on a schedule; gverify engines: 1 engine over the 26 row(s) that are not this tree's document vs 218 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it |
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
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 21:32 | **reverted** | 0/244 | BREAK-RUN CHARGE REFUTED. A page-break paragraph's run carries no w:rPr, so it inherits docDefaults (Calibri 11 pt) while its paragraph mark declares sz=2 and line=1 exact. charge-break-runs.py gives |
| 21:36 | **reverted** | 0/244 | BLANK SHEET IS A 1.9 pt OVERFLOW OF PAGE 9, NOT A FREED PAGE. Arm: the break-run charge (inert alone, attempt 184) PLUS sz=2 on all 2653 anchor runs - the reverted 7b38fcc0f construct rebuilt as a pos |
| 21:51 | **reverted** | 0/244 | FONT FAMILY NAMES ARE NOT THE WRAP-COUNT CAUSE. Every w:rFonts in these documents uses a HYPHENATED family name - Noto-Serif, Noto-Sans, Noto-Nastaliq-Urdu, DejaVu-Sans-Mono - and a sub-agent proposed |
| 22:05 | **reverted** | None/None | ARM A refuted on Google. autoPage rewrite box AUTO_LINE_EM*size -> 240 tw (the 'advance' identity, DocxWriter.spacing()) made the rewrite's own sum honest (041122 page 5 exact 16728, auto 33437 -> 16728, all 9 pages under 16836) but Google went 12 -> 14 pages. Cause: the auto construct emits w:line= |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Stage A, and the stage did not move: Google refused 3 of 244, LibreOffice refused 0 of 244, and three
> constructs measured tonight were refuted rather than landed.
>
> **The break paragraph is not a lever, and that is new.** The engine writes each declared page break as
> a paragraph whose mark declares `sz=2` and `line=1 exact`, but whose run carries no `<w:rPr>` and so
> inherits Calibri 11 pt - the identical shape to the anchor carrier Google bills at 13.44 pt. Giving
> that run the mark's own size moved nothing: Google 12 / 12 / 11, LibreOffice 9 / 9 / 10, control and
> arm in the same pass. Google bills a break-only paragraph at its paragraph mark, so 041122's eight
> breaks cost it nothing and no future run should spend a slot on them.
>
> **The blank sheet on the two forms is a 1.9 pt overflow, not a freed page.** The anchor charge (the
> reverted `7b38fcc0f` construct, rebuilt as a post-write pass) on top of the break charge takes both
> forms 12 -> 11, reproducibly, and the census of that export answers the question the last finding left
> open: page 9 holds everything at **843.9 pt of an 842.0 pt sheet**, so the break paragraph that ends
> it is stranded on page 10, the break pushes the panel to page 11, and page 10 is left empty. There is
> no freed page; there are 19 twips of overflow, and a construct that takes 2 pt off page 9 collapses the
> blank sheet entirely.
>
> **The anchor charge still cannot land.** It buys 11 and never 9, and it costs eight documents one check
> each, which `regress.py --check` refuses by rule. I tried to take the missing 2 pt more cheaply, by
> folding page-anchored carrier paragraphs into adjacent text paragraphs - a page-anchored shape takes no
> room in the flow, so its host paragraph is an artefact of the writer. Measured on the document's own
> XML before spending a Drive round trip: **one carrier per document** has a text-bearing neighbour; the
> rest sit beside tables. That reaches 1.2 pt of the 1.9 pt needed, so it was not rendered.
>
> **And the one lead big enough to explain the class is dead too.** Every `w:rFonts` in these documents
> names a hyphenated family (`Noto-Serif`, `Noto-Sans`, `Noto-Nastaliq-Urdu`), and a sub-agent showed the
> unexplained wrap count - 307 of Prakashan's 6801 twips - is the only term large enough to be it.
> De-hyphenating every name made Prakashan **worse**, 11 -> 13 pages, and left 041122 at 12. Google is
> resolving those names; the space form is a taller face.
>
> **What remains, and two corrections to my own reading.** The two forms need three sheets each and the
> only measured lever buys one at a cost of eight documents; their next arm is a construct that shaves a
> page whose laid height misses the sheet, scoped on the renderer-measured height rather than
> `ctx.budgetTw`, which has been the wrong number at every attempt. For Prakashan, the second sub-agent
> measured that my worry was wrong: nine explicit page breaks lock it at 10 pages, and a variant that
> removes 212 pt still renders 10 in LibreOffice - the cost of shrinking it is content, not pagination.
> Its `hRule="exact"` row arm passes the page test and is disqualified for the right reason: it clamps
> away 155 pt of Nastaliq and Arabic cards, which is a hidden overflow and not a fix.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 15:22** - 7.5 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `00_pA-06` | the 2 pt on page 9 - a general construct that shaves | 21:52 | - | - |
| `00_pB-03` | Prakashan's 95 pt - is the multiscript table fittabl | 21:52 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 21:15 → 21:53 · 37 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 54 |
| Longest silence | **13.5 min** — from 21:38:02, after `heartbeat from a run that does not hold fixer: relay: writing the repo` |
| Silences over 2 min | 4 |
| Time with no tool call | **29 min of 37 = 79%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `##` |
| build - compiling the engine | **5 min** | `###` |
| fix - diagnose and change the engine | **25 min** | `###############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `relay: stage A, google refused 3, investigating 00_page_count`
- `00_page_count -> reverted`
- `heartbeat from a run that does not hold fixer: relay: writing the report`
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
