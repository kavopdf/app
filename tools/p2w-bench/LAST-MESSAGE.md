**Stage A. Google refused 3 of 244, LibreOffice refused 0 of 244 — unchanged, so nothing outside `[page-count]` may run. Clean: 13 in Google, 11 on the LibreOffice proxy.** Three attempts, every one measured on released bytes against a control rendered in the same Drive pass, every one refuted: the page-break run's inherited 11 pt is not what Google bills (12/12/11 unchanged, LibreOffice 9/9/10 unchanged); the anchor charge takes both forms 12 → 11 but leaves page 9 at 843.9 pt of an 842.0 pt sheet, so the blank sheet is a 1.9 pt overflow rather than a freed page; and de-hyphenating the font family names makes Prakashan worse, 11 → 13. Nothing landed, because the only construct that moves a refusing document buys 11 and never 9 and costs eight documents a check.

# P2W Fixer - Run Report

**18 Dec 2026 · slot 21:15 → running IST · 36 min**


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
| **Self-check** | **6 disagreement(s)** - .txt age: measured 6.5 h ago vs nothing re-measures it on a schedule; gverify engines: 1 engine over the 27 row(s) that are not this tree's document vs 217 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it |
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

## Why nothing moved, in this run's own words

> Stage A, and the stage did not move: Google refused 3 of 244, LibreOffice refused 0 of 244, and both
> constructs measured tonight were refuted rather than landed.
>
> **The break paragraph is not a lever, and that is new.** `DocxWriter` writes each declared page break
> as a paragraph whose mark declares `sz=2` and `line=1 exact`, but whose run carries no `<w:rPr>` at
> all, so it inherits Calibri 11 pt. That is the identical shape to the anchor carrier that Google was
> measured to bill at 13.44 pt per paragraph, and it looked like 98 pt of free height on 041122 across
> its eight breaks. It is not: giving the run the mark's own size moved nothing at all - Google 12 / 12
> / 11, LibreOffice 9 / 9 / 10, control and arm rendered in the same pass. Google bills a break-only
> paragraph at its **paragraph mark**, which already declares 1 pt, so the breaks cost the document
> nothing and no future run should spend a slot on them.
>
> **The blank sheet on the two forms is a 1.9 pt overflow, not a freed page.** The anchor charge (the
> reverted `7b38fcc0f` construct, rebuilt as a post-write pass) on top of the break charge takes both
> forms 12 -> 11, reproducibly. The census of that 11-page export is the answer to the question the last
> finding left open: page 9 holds everything at **843.9 pt of an 842.0 pt sheet**, so the break
> paragraph that ends it is stranded on page 10, the break pushes the panel to page 11, and page 10 is
> left with nothing on it. The earlier reading - that the arm freed a page and a blank sheet took it -
> is wrong by the arithmetic: there is no freed page, there are 19 twips of overflow on one page, and a
> construct that takes 2 pt off page 9 collapses the blank sheet entirely.
>
> **And the anchor charge still cannot land, which is why it is not the route.** It buys 11 and never 9,
> and it costs eight documents one check each - `59_shape_anchor` on five, `46_text_crossing_rule`,
> `44_header_footer`, `25_invisible_text` on three more - which `regress.py --check` refuses by rule. I
> tried to take the missing 2 pt a cheaper way, by folding page-anchored carrier paragraphs into
> adjacent text paragraphs, on the principle that a page-anchored shape takes no room in the flow and
> its host paragraph is an artefact of the writer. Measured on the document's own XML before spending a
> Drive round trip: **one carrier per document** has a text-bearing neighbour; the rest sit beside
> tables. That reaches 1.2 pt of the 1.9 pt needed, so it was not rendered.
>
> **What remains, and the shape of it.** The two forms need three sheets each and the only measured
> lever buys one at a cost of eight documents; their next arm is a construct that shaves a page whose
> laid height misses the sheet by a few points, scoped by the renderer-measured height rather than the
> writer's own budget - the number that has been wrong on this document at every attempt.
> `Prakashan_Print_Fidelity_Handbook` (11 for 10) still has no measured lever: its surplus is section 06
> splitting on a multiscript table whose lines Google wraps more times than the model can see, and every
> change that shrinks its flow risks pushing LibreOffice under 10 pages, which would trade a Google
> refusal for a LibreOffice one. Google is primary; that trade is not a fix.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 15:22** - 6.5 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 21:15 → running · 36 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 49 |
| Longest silence | **13.5 min** — from 21:38:02, after `heartbeat from a run that does not hold fixer: relay: writing the repo` |
| Silences over 2 min | 4 |
| Time with no tool call | **29 min of 36 = 81%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **5 min** | `###` |
| fix - diagnose and change the engine | **25 min** | `################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 201 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A. Google refused 3 of 244, LibreOffice 0 of 244, all 244 current on 4c4ab5349244b4f2 - [page-count] is the only legal row and this paragraph supersedes the 'number is still 4' text that report.py was still printing. THE THREE: 041122-Account_Opening_Form and Account_Opening_Form_Fillable_filled (12 for 9) and Prakashan_Print_Fidelity_Handbook (11 for 10). MEASURED THIS RUN, WITH ITS CONTROL, IN ONE DRIVE PASS (releases bodycharge-18dec-relay / rowbucket-18dec-relay / rowbucketpage-18dec-relay, suffixes bc1 / rb1 / sp1): (1) the body-scoped line charge is REFUTED - 12/12/11 unchanged, because the paragraphs that cost these pages declare w:before=0 and there is nothing to pay the charge out of; (2) ONE BUCKET UNDER EVERY RULED ROW takes both forms 12 -> 11 and Prakashan 11 -> 11, LibreOffice page counts unchanged - it is the best measured arm on this class and it is NOT landed because blanket application moves LibreOffice ink 0.75 pt a row (past 5 pt tolerance from about row 8: the reason ROW_RUNG_MAX_ROWS=10 exists); (3) the page-scoped version of it buys nothing and at full dose is byte-identical, because the bucket's gain is CUMULATIVE across every page - do not rebuild the scope. THE NEW DEFECT, from the census of the two renders this run already paid for: in the bucket arm, 041122 p10 is a BLANK SHEET (0 words, 0 chars, 0 images) and p11 carries declared page 9's text and ALL 680 anchors on one sheet. So the anchor split is NOT a per-anchor charge - the bucket clears it - and the sheet that remains is empty. THE NEXT RUN'S FIRST JOB is that blank sheet: find the empty paragraph that carries the w:br type=page at the top of a page (the engine emits the break as its own paragraph) and measure whether attaching it as w:pageBreakBefore on the next paragraph, or folding it into the table's last row, removes it in Google - one release tag and one gpage.py call answers it. Second job: the bucket's LibreOffice cost is 0.75 pt a row, so a landing form must pay it out of something - measure whether the rows the engine declares are the page's own drawn pitch rounded UP to the 0.75 pt bucket, in which case the bucket lands the ink ON the pitch and the pixel leg gains instead of losing.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
