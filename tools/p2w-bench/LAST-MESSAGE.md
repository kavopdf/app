# P2W Fixer - Run Report

**19 Dec 2026 · slot 11:00 → 11:33 IST · 32 min**

## Stage

| | |
|:--|:--|
| **Stage** | **A — refusals are not zero, so nothing else runs** |
| **Google refused (page count)** | **3 of 244** — the primary number |
| **LibreOffice refused (page count)** | **0 of 244** — the second gate |
| The three | `041122-Account_Opening_Form` renders 11, source 9 · `Account_Opening_Form_Fillable_filled` renders 11, source 9 · `Prakashan_Print_Fidelity_Handbook` renders 11, source 10 |
| Row taken | `00_page_count`, the only legal row while either count is above zero |
| Engine in the tree | `76ea28c21e01ef34` — 244 of 244 rows current on it |
| Patches in hand | **1 landed** (`attempt.py` heartbeat, `1d0d4eae4`) · **5 arms measured and reverted** — none cleared a refusal, so none was allowed to land |
| Rows closed | **0** — five attempts on `00_page_count`, every one measured in Google and recorded |
| The run's gain | the refusal is now decomposed to **0.48 pt** and its arm is measured: one 41.35 pt page-number row |


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 44 documents |
| 3 or more | 135 documents |

## Progress

| Check-instances passing | **9680** of 10498 (92.2%) on 241 documents |
| Check-instances still failing | **818** |
| Kept attempts vs documents clean | **14** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it; restamped rows: 218 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; gate snapshot: taken 2026-12-07 17:06 (282 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 6 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **37** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.57%** — mean 6.71 → 14.94 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **241** re-measured on this engine - **0** of the 241 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **3** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **27** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 11:12 | **reverted** | 0/None | ARM: every text-bearing run with no w:sz given sz=2 (23 runs incl. the 3,159-char Verification run in row 22), built on the postpass build, measured in Google: 11 pages before and after; page 7 ink 68 |
| 11:12 | **reverted** | 0/None | ARM: shave the declaration - row 44 w:trHeight 4630->3000 and row 45 827->400, 103.35pt out of segment 7's 845.05pt of declared rows on an 820pt body. Measured in Google: 11 pages, unchanged. Third in |
| 11:16 | **reverted** | 0/None | ARM: the Annexure table's grid scaled from its emitted 550pt to the 375pt band the page drew (gridCol+tcW+tblW x 0.682 on tbl19 only). Measured in Google: 11 pages, unchanged. So the table's over-widt |
| 11:32 | **reverted** | 0/None | ARM: the page-7 table's overflowing third column given the width the page draws - grid 363/10636/456 -> 363/9162/1936 (col3 22.8 -> 96.8 pt, the difference taken out of col2). Measured in Google: 11 p |
| 11:32 | **reverted** | 0/None | ARM: the col3 grid fix plus 160 tw off each of the 15 short rows. Measured in Google: 11 pages. Page 7 ends at 815.5 pt of an 820 pt body with the Verification row on it, so 4.5 pt remain and the 41.3 |

## Why nothing moved, in this run's own words

> No refusal cleared. Google stayed at 3 refused of 244 and LibreOffice at 0 refused of 244, and three
> arms were built and measured in Google on the shipped bytes to establish why.
>
> **The instrument was re-proved first.** A fresh `ConvertOne` build of `041122-Account_Opening_Form`
> plus `postpass.py` reproduces the store's HEAD probe byte for byte (content hash `6cc441f2`) and
> renders **11 pages, 24/47** — exactly what `benchmarks/gverify/` holds. The 19 Dec post-pass fix in
> `probe-docx.sh` step 1b is what makes that true; before it the same probe read 14 pages.
>
> **The 19 Dec "THE ARM" is refuted, and it was refuted wider than it was asked.** That finding said:
> put `<w:sz w:val="2"/>` on row 22's cell run and page 8's ink should fall from 432.6 pt to about
> 277 pt. Every text-bearing run in the document that carried no `<w:sz>` got one — 23 runs, including
> the 3,159-character `Verification` run the finding names. Google stayed at **11 pages**, and page 8's
> ink went **433.9 → 482.3 pt, UP**. What the arm did show is the direction: the smaller runs made the
> rows shorter, one more table row fitted on page 7 (ink 684.6 → 836.4), and the section still needed a
> second sheet. The spill is the table, not one row.
>
> **Shaving the declaration is refuted a third time.** Segment 7's rows sum to 845.05 pt of declared
> `w:trHeight` on a body of about 820 pt. Taking 103.35 pt out of them — row 44 4630 → 3000 and row 45
> 827 → 400 — leaves Google at **11**. A row above its content is laid at its content; the 19 Dec
> `+60 pt margin` and `greedy shave` arms are the other two measurements of the same fact.
>
> **And the table's width is not the lever either.** The Annexure grid is emitted at 550 pt where the
> page drew a 375 pt band; scaled to 375 (`gridCol`+`tcW`+`tblW` × 0.682 on that table only), Google
> still reads **11**. The over-width is real — `60_text_column_right_edge` reads 9 — but the band's
> total width is not what decides the page.
>
> **What the export says instead, and it is two measurements that replace all three arms.**
>
> 1. *The growth is per paragraph.* Read off the page's own drawn rules, page 7: thirteen rows lay at
>    18.0 pt for a 17.2–17.4 pt declaration — Google's 0.75 pt bucket — while the five-paragraph rows
>    lay at **52** and **57–58 pt** for a 41.0 pt declaration. About 3 pt a paragraph, and that is the
>    256 pt which separates segment 7's 845 pt of declarations from the 1,048 pt it occupies.
> 2. *The 1 pt text is drawn at 2.2 pt.* The document declares `w:sz=2` on 1,211 runs; the export's
>    spans read 10.0 pt and **2.2 pt** — Google's sub-2.25 pt clamp, already on record from attempt 45.
>    426 of the document's 718 exact-line paragraphs declare a line box smaller than the run inside
>    them, and every one of those is a box Google overruns. Declaring 2.5 pt instead is measured at
>    attempt 45 as Google 10 / LibreOffice 10 against a source of 9: it clears nothing and costs
>    LibreOffice a refusal, which the hard rule forbids.
>
> **So the arm that is left is the table's column model.** `tbl19` emits six columns of
> 18/16/**327**/68/61/60 pt = 550 pt. The page draws four columns of 175.7/**5.5**/96.6/96.8 pt = 375 pt,
> right edge x=415.5 against the render's 572.5. The writer puts a **327 pt** column where the page drew
> a **5.5 pt sliver**, so the row's text is laid in a column 3.4× too wide — which is exactly why the
> row is content-driven and why every shave, every size and the band's width all land on nothing.
> `62_table_columns` (source 23 / render 14) and `66_table_cell_width` (source 9 / render 3) name it
> inside the 42 checks. It is bigger than a shave, and it is the only remaining thing that changes what
> Google **lays** rather than what it is asked to lay.
>
> **One thing did land, and it is the pipeline's own.** `attempt.py`'s `heartbeat()` wrote
> `s["fixer_started"] = time.time()` on every recorded attempt — the exact line `round.py`'s own
> heartbeat documents as having caused two faults. It moved this run's window forward (RUN.json read
> 05:43:01 for a claim at 05:30:15, the 98-minute understatement in
> `FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md` by the other road) and it
> desynchronised the sandbox-local marker `claim()` writes, so `round.py --heartbeat` answered **"no
> fixer claim held by this sandbox — beacon written, slot untouched"** on every beat after the first
> attempt. A live run stopped beating, which is how a live run reads as dead to the next one. It now
> writes `fixer_last_beat`; verified the claim stamp is identical before and after a beat and the
> beacon lands and pushes `refs/heads/beacon-fixer`.
>
> **Then the last two arms found the cause instead.** The page-7 table is emitted with a **22.8 pt**
> third column where the page draws **96.8 pt**. Widening that one column to the page's width (grid
> 363/10636/456 → 363/9162/1936) moves page 7's last rule from 684.5 to **602.5 pt**, takes the four
> tall rows from 52/73/58/57 to **49/48/42/42**, and the 226.5 pt `Verification` row — the whole of page
> 8 at HEAD — fits page 7. Add 100 tw off each of the fifteen short rows and page 7 reaches **815.5 pt
> of an 820 pt body** with exactly one row left over: **827 tw = 41.35 pt carrying the page number
> `7`**. Shaving further moves nothing, because those rows are content-bound at 13 pt by column 2's
> 10 pt text at its 12 pt pitch.
>
> So the refusal is not a shave, not a size and not the band's width. It is **one page-number row that
> costs 41.35 pt of flow at the bottom of a full page**. That row is a page foot; a page foot does not
> belong in the flow. On this evidence, putting it in the section footer takes both forms to **10
> pages**. It does not reach 9 — the `Instruction` section still spills on its own 2,220 tw row, and
> that is a second, separate arm.
>
> A second agent produced the decomposition that made this exact: row 22's declared content is 34.80 pt
> and Google draws it at 56.52 pt (+15.00 from ten line advances at 2.70 pt instead of 1.20, +5.40 from
> two `w:before` gaps drawn at 1.25× their declaration, +1.32 from the line box at 2.52 pt instead of
> 1.20), and the row reconciles to its drawn 57.00 pt with **0.48 pt of cell inset left over**. Page 7
> declares 559.60 pt and draws 660.00 pt.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-19 09:16** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `explExplore-01` | sweep 767 findings + ATTEMPTS.json + git log for eve | 11:18 | - | - |
| `explExplore-02` | decompose page 7 of the HEAD Google export against w | 11:32 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 11:00 → 11:33 · 32 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 55 |
| Longest silence | **12.1 min** — from 11:20:08, after `final: releasing the slot and writing the report` |
| Silences over 2 min | 5 |
| Time with no tool call | **26 min of 32 = 81%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `####` |
| fix - diagnose and change the engine | **23 min** | `#################` |
| measure or build - a conversion, screen or compile writes no beacon | **0 min** | `#` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 201 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A. Google refused 3 of 244, LibreOffice 0 of 244, all 244 current on 76ea28c21e01ef34 - [page-count] is the only legal row. THE THREE: 041122-Account_Opening_Form (11 for 9), Account_Opening_Form_Fillable_filled (11 for 9), Prakashan_Print_Fidelity_Handbook (11 for 10). THE CAUSE IS NOW MEASURED TO HALF A POINT (attempts 207-211, all on the shipped bytes through probe-docx.sh): page 7's table is emitted with a 22.8 pt third column where the page draws 96.8 pt, so that cell's text wraps into 6-8 lines at Google's 2.25 pt clamp and 2.70 pt pitch (declared w:line=24 exact, w:sz=2). Row 22 adds up exactly: declared content 34.80 pt, drawn 56.52 pt (+15.00 pitch, +5.40 w:before at 1.25x, +1.32 line box), row real 57.00 pt against 40.80 declared; page 7 declared 559.60 pt and drew 660.00. THE ARM, MEASURED THIS RUN: give that column the page's width - grid 363/10636/456 -> 363/9162/1936 - and page 7's last rule moves 684.5 -> 602.5 pt, the four tall rows go 52/73/58/57 -> 49/48/42/42, the section loses 82 pt and the 226.5 pt Verification row fits page 7. Add 100 tw off each of the 15 short rows and page 7 reaches 815.5 pt of an 820 pt body with only ONE row left over: 827 tw = 41.35 pt carrying the page number 7. Shaving further moves nothing - those rows are content-bound at 13 pt by column 2's 10 pt text at 12 pt pitch. SO THE NEXT ARM IS THAT ROW, NOT THE TABLE: a trailing row whose only content is the page number is a page FOOT and must not cost 41.35 pt of flow at the bottom of a full page - put it in the section footer, or drop it from the flow where the page has already been charged its bottom (the POST_TABLE_TW trick at 4 pt). On this evidence that takes both forms to 10 pages. It does not reach 9: the Instruction section (pages 9-10) spills on its own 2,220 tw row, a second separate arm. REFUTED THIS RUN, do not rebuild: sz=2 on every unsized text run (11 -> 11, page 8 ink 433.9 -> 482.3 UP); shaving the declaration alone (11 -> 11); scaling the whole grid to the page's band (11 -> 11 - it keeps the wrong RATIO, 531.8:22.8 instead of 175.7:96.8); and an edge-count automation of the column measurement (a band holds 15-170 edges for a table the page draws 4 columns of - see the finding's 7c). FINDING: FINDINGS/THE-ROW-GROWTH-IS-PER-PARAGRAPH-AND-THE-1PT-TEXT-IS-CLAMPED-TO-2.2PT-19DEC-relay.md. LANDED THIS RUN, not a document: attempt.py's heartbeat wrote fixer_started on every attempt, moving the run's own window forward and desynchronising the sandbox marker so round.py --heartbeat stood down on every beat after the first attempt; it now writes fixer_last_beat and the beacon lands (commit 1d0d4eae4).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
