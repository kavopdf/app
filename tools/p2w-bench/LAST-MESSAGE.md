# P2W Fixer - Run Report

**19 Dec 2026 · slot 11:00 → running IST · 18 min**

## Stage

| | |
|:--|:--|
| **Stage** | **A — refusals are not zero, so nothing else runs** |
| **Google refused (page count)** | **3 of 244** — the primary number |
| **LibreOffice refused (page count)** | **0 of 244** — the second gate |
| The three | `041122-Account_Opening_Form` renders 11, source 9 · `Account_Opening_Form_Fillable_filled` renders 11, source 9 · `Prakashan_Print_Fidelity_Handbook` renders 11, source 10 |
| Row taken | `00_page_count`, the only legal row while either count is above zero |
| Engine in the tree | `76ea28c21e01ef34` — 244 of 244 rows current on it, google 244/244 and libreoffice 244/244 |
| Patches in hand | **1 landed** (`attempt.py` heartbeat, commit `1d0d4eae4`) · **3 arms measured and reverted**, none allowed to land because none cleared a refusal |
| Rows closed | **0** — three attempts on `00_page_count`, each measured in Google, each recorded |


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
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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

### The run before this one said

> No refusal cleared. The reason is now decomposed to a tenth of a point, and it is not what I first
> thought.
>
> Segment 7 of `041122-Account_Opening_Form` is the whole refusal. In Google it needs **1,048.6 pt**
> on a sheet of 820: page 7 carries 616 pt and page 8 carries 432.6. Page 8 breaks down exactly:
>
> row 22  w:trHeight 4630, atLeast + cantSplit   231.50 pt
> row 23  w:trHeight  827                         41.35 pt
> post-table carrier                               4.00 pt
> residual: row 22 laid TALLER than declared      155.75 pt
>
> The residual is the whole Google-versus-LibreOffice difference on that page. Row 22's cell run is
> `<w:rPr><w:rFonts w:ascii="Effra"/><w:b/><w:color w:val="2A2076"/></w:rPr>` — **no `<w:sz>`**. It
> resolves through the `TableText` style to 10 pt, and Google lays its own ~12.2 pt box over 3,159
> characters of one run. LibreOffice honours the declared `exact` 200 tw and keeps the row at 231.5 pt.
>
> I proved the obvious levers are not the lever instead of assuming it. Shaving the 32 rows above the
> `cantSplit` row by 40 pt moved page 7's last ink from 667.3 to **673.0** — *up*. They are
> `w:hRule="atLeast"` and render at content height, so twips taken out of a declaration change nothing
> Google lays. Taking 6% off every exact line box in the segment changed the page count not at all.
> Retargeting the 4,630-twip row to its own measured content did not move it either.
>
> What I did get, and it is the thing the last two runs could not: **the page-height model was the
> bug, and it is fixed.** It read `w:line="240" w:lineRule="auto"` as 240 twips when it is a line
> multiplier on 1 pt runs, which charged every such paragraph 12 pt instead of about 1.2. Corrected,
> it reproduces Google's own count — 11 pages — on the tree's bytes, where it predicted 14. It ships
> as `tools/p2w-bench/19DEC-segfit.py`. With it, a table-row shave takes the document 11 -> 10 pages,
> LibreOffice unchanged at 9, checks unchanged at 24/47.
>
> I did not land that. Ten pages against a source of 9 is still a refusal, and the model is exact on
> this document but 47 pt short on Prakashan, so an engine rule keyed on it would shave tables in
> documents that do not need it. The hard rule is that no document gets worse on any check.
>
> I also corrected two numbers in yesterday's headline finding: 5,306 double-counts the closing tag
> (it is 2,653), and the anchor count is not the lever — stripping every drawing gives 12 -> 11 and
> halving them gives 12 -> 12.
>
> The next run has the arm, with its settling measurement named: put `<w:sz w:val="2"/>` on row 22's
> cell run, render through `probe-docx.sh`, and read page 8's ink. If it falls from 432.6 to about
> 277 pt, the mechanism is confirmed and the only remaining work is shaving ~28 pt of row slack. The
> same rule predicts 162.9 pt for a Nastaliq card row declared at 63.5 pt on Prakashan.

Accounts share 19% of their significant words - a different account (the cut is 50%).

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

## Timing

| | |
|:--|:--|
| Slot window | 11:00 → running · 18 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 35 |
| Longest silence | **4.9 min** — from 11:04:12, after `read OWNERSHIP + the newest page-fit finding; pod-prep to build engine` |
| Silences over 2 min | 4 |
| Time with no tool call | **14 min of 18 = 81%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `#######` |
| fix - diagnose and change the engine | **11 min** | `##############` |
| measure or build - a conversion, screen or compile writes no beacon | **0 min** | `#` |
| record - attempt, handoff, class rows | **0 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 201 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A. Google refused 3 of 244, LibreOffice 0 of 244, all 244 current on 76ea28c21e01ef34 - [page-count] is the only legal row. THE THREE: 041122-Account_Opening_Form (11 for 9), Account_Opening_Form_Fillable_filled (11 for 9), Prakashan_Print_Fidelity_Handbook (11 for 10). THE 19 DEC 'THE ARM' IS MEASURED AND REFUTED - do not build it: giving every text-bearing run with no w:sz a sz=2 (23 runs, incl. the 3,159-char Verification run in row 22) leaves Google at 11 and moves page 8's ink 433.9 -> 482.3, UP, not down to 277. Shaving the declaration is refuted a third time (row 44 4630->3000 + row 45 827->400, 103.35 pt out of segment 7's 845.05 pt of declared rows on an 820 pt body: 11 pages, unchanged). Scaling the Annexure table's grid from its emitted 550 pt to the page's 375 pt band: 11 pages, unchanged. THE MEASUREMENTS THAT REPLACE THEM, all on the shipped bytes: (1) page 7's row boundaries read from the export's own rules - 13 rows lay at 18.0 for a 17.2-17.4 declaration (the 0.75 pt bucket) and the 5-paragraph rows lay at 52 and 57-58 for a 41.0 declaration, so the growth is PER PARAGRAPH, ~3 pt each, and it is the 256 pt that separates segment 7's 845 pt of declarations from the 1,048 pt it occupies. (2) the export's span sizes are 10.0 pt and 2.2 pt: the document declares w:sz=2 (1 pt) on 1,211 runs and Google DRAWS them at 2.2 pt, its sub-2.25 pt clamp, so 426 of the 718 exact-line paragraphs declare a line box smaller than the run inside them and every one is a box Google overruns. Declaring 2.5 pt instead is measured at attempt 45 as Google 10 / LibreOffice 10 against a source of 9 - it clears nothing and costs LibreOffice a refusal, so OWNERSHIP 4d closes it. (3) THE ARM THAT IS LEFT: the Annexure table's column model. tbl19 emits 6 columns of 18/16/327/68/61/60 pt = 550 pt; the page draws 4 columns of 175.7/5.5/96.6/96.8 = 375 pt, right edge x=415.5 against the render's 572.5. The writer puts a 327 pt column where the page drew a 5.5 pt sliver, so the row's text is laid in a column 3.4x too wide and the row is content-driven - which is why every shave and every size lands on nothing. 62_table_columns (source 23 / render 14) and 66_table_cell_width (source 9 / render 3) name it in the 42. It is bigger than a shave and it is the only remaining thing that changes what Google LAYS. FINDING: FINDINGS/THE-ROW-GROWTH-IS-PER-PARAGRAPH-AND-THE-1PT-TEXT-IS-CLAMPED-TO-2.2PT-19DEC-relay.md. (4) LANDED THIS RUN, not a document: attempt.py's heartbeat wrote fixer_started on every attempt, which moved the run's own window forward and desynchronised the sandbox marker so round.py --heartbeat printed 'no fixer claim held by this sandbox' on every beat after the first attempt. It now writes fixer_last_beat; verified the claim stamp is unchanged across a beat and the beacon lands and pushes refs/heads/beacon-fixer.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
