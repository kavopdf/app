# P2W Fixer - Run Report

**16 Dec 2026 · slot 15:57 → 16:23 IST · 25 min**

*(That header is report.py's, for the run holding the slot. My own relay pass ran 11:45-11:53 UTC, 8 minutes, and took nothing.)*

> Relay verdict: stood down. The fixer slot is held by a live, beating run. I took nothing, changed nothing, closed no row.

## The slot is alive - that is the whole finding

`round.py --phase` = `fix`. `round.py --claim-fixer` answered `fixer busy - last activity 10 min ago (stale after 45 min)`, so per STEP 0 I released nothing and claimed nothing.

The witness, read off `origin/main` at 11:50:09 UTC, not off my own working copy:

| stamp | age when read |
|:--|--:|
| `fixer_started` | 21.0 min |
| `fixer_last_beat` | 10.8 min |
| `fixer_doing_since` | 10.8 min |
| doing | `report fix committed; measuring the Google reserve arm` |

10.8 minutes is inside `CLAIM_STALE_MIN = 45`. The run also pushed `1588ee28d` while I was reading it - its own STAGE A report - so it is a slot that is pushing work, not one that died quietly. Nothing to release, nothing to take.

## Stage and the two refusal counts that decide it

**STAGE A.** Google refused **9 of 244**; LibreOffice refused **0 of 244**. Google is above zero, so `[page-count]` is the only legal row, and that row needs the slot I do not hold. `classpick.py` says the same thing in its own words.

| | measured 11:48 UTC |
|:--|--:|
| Google refused (page count) | **9** of 244 |
| LibreOffice refused (page count) | **0** of 244 |
| Google clean - pass every check offered | **13** of 244 |
| LibreOffice clean - pass every check offered | **68** on the 235 pairs the matrix compares |
| Measured on | `19282927258e6ed6`, the engine in the tree: google 244 of 244, libreoffice 244 of 244 |

Both refusal counts come from `gverify.py --report`; the clean pair from `gverify.py --matrix`. Google is primary: 13 clean on Google against 68 on the LibreOffice proxy is the 55-document gap between the renderer the user opens and the one this pod can run.

## What I did, in numbers

| | |
|:--|--:|
| Attempts made by this run | **0** - the slot is not mine |
| Patches in hand | **0** - none landed, none dropped |
| Rows closed | **0** |
| Documents moved | **0** |
| Pending rows (`pending.py`) | **158** (8 closeable by a patch, 0 blocked on a measurement, 202 with no verdict) |

## Two readouts that do not describe what they are printed against

Neither is mine to fix this run - the slot is held - but both are recorded so the run that owns the slot can act on them.

**1. `status.py` called a live run SILENT.** On a fresh clone it printed `verdict SILENT - no beacon for 20 min ... or it has wedged`, `claim 20 min old`, and `this run started 15:57, 82 min elapsed`. It reads the sandbox's own `ROUND.json`, which is a copy of the tree at clone time; the live run's later beats live on `origin/main` and reached it only through pushes after the clone. Its `fixer_last_beat` read 63.6 minutes while origin's read 10.8 - same state, two answers, and the one a watchdog acts on said the run was dead. `round.py` gates on origin and got it right. A watchdog force-releasing on `status.py` would take a healthy slot.

**2. `gverify.py --matrix` prints a stale engine hash in its own header.** It reports `measured on 7cef7b3b4a2da27c / tree now 19282927258e6ed6 <- MOVED: this table is stale, re-run --matrix`, while `gverify.py --report` on the same store says `current against the engine in the tree (19282927258e6ed6): google 244 of 244, libreoffice 244 of 244`. One of the two is reading the wrong column. I quoted `--report`, which owns the clean count, and I am not asserting which is right without a measurement.

## What remains

Stage A on Google: 9 refusals to zero. Then the 158 pending rows in `pending.py`'s own order. Then new document fixing to 243 of 244 clean on Google and on LibreOffice. The :50 run is on the first of those and has the slot until it releases it.

---

## The slot-holding run's own report, copied verbatim

The tables below are the committed `tools/p2w-bench/LAST-MESSAGE.md` of the run that holds the slot - the :50 fixer, window 15:57 -> 16:23 IST. They describe ITS run, not this relay pass. I did not run `report.py`: it writes `LAST-MESSAGE.md` unconditionally, so running it from a relay would overwrite the live run's message. Copied from the committed file instead.

**16 Dec 2026 · slot 15:57 → 16:23 IST · 25 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **0** documents - one class fix finishes each outright |
| 2 checks from clean | 0 documents |
| 3 or more | 8 documents |

## Progress

| Check-instances passing | **9452** of 10226 (92.4%) on 235 documents |
| Check-instances still failing | **774** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - gverify engines: 2 engines: 7cef7b3b4a2da27c=236, 19282927258e6ed6=8 vs a store must hold one engine, or every count is a sum across builds; gverify-lo engines: 2 engines: 7cef7b3b4a2da27c=236, 19282927258e6ed6=8 vs a store must hold one engine, or every count is a sum across builds; gate snapshot: taken 2026-12-07 17:06 (216 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.34%** — mean 6.71 → 13.92 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **235** re-measured on this engine - **0** of the 235 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **9** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `page-count:itr-computation-with-slab-table` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 16:18 | **reverted** | None/None | empty-cell paragraph mark set to 1pt: Google page count 2 -> 2 and surplus-sheet ink 53.6 -> 53.6 pt on 4 of 4 documents (8 Drive round trips) - Google ignores w:pPr/w:rPr/w:sz for an empty paragraph' |
| 16:20 | **reverted** | None/None | second arm, different construct: an empty 1pt <w:r> in each of the 38 empty-cell paragraphs - Google 2 pages, surplus ink 205.5 pt, identical to HEAD and to the pPr arm. Google charges an empty paragr |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Both arms were built, measured against a HEAD control rendered in the same session, and reverted. Neither
> moved a single page count, and the reason is not that the arms were badly chosen — it is that the
> construct they attack is not the one that costs the sheet.
>
> **The mechanism I went after, and the census that named it.** `word/document.xml` was walked with
> `lxml` and every `<w:p>` with no `<w:r>` was counted, split by whether it sits inside a `<w:tc>`.
> `eq-matrix-05` has 40 such paragraphs and **38 of them are inside a table cell**; `itr-computation-with-slab-table`
> 30 and 25; `330_cad_drawing_sheet` 10 and 8; `300_prescription_rx` 5 and 3. `DocxWriter.java:10098-10104`
> is what writes them: an empty cell takes `cellBoxTw = 1` and `cellBeforeTw = 0` from the branch at
> `:9996`, so `spacing(0, 1, 0, …)` emits `w:before="0" w:line="1" w:lineRule="exact"`. LibreOffice honours
> `exact` and lays that 0.05 pt; Google does not implement `exact` at all (`DocxWriter.java:185-192`). So
> 38 rows growing by one line each was a real hypothesis with a real census behind it.
>
> **Arm 1 — the paragraph mark.** Give each empty-cell paragraph the 1 pt paragraph mark the engine already
> writes on the anchor-carrier paragraph (`<w:pPr><w:rPr><w:sz w:val="2"/>`): 74 paragraphs across four
> documents. Google page counts 2, 2, 2, 2 — the same as HEAD — and the surplus sheet's last ink identical
> to a tenth of a point on every pair (205.5, 53.6, 106.7, 41.8 pt). LibreOffice 1 page in every build.
>
> **Arm 2 — a different construct for the same 38 paragraphs.** If Google reads the tallest *run* rather
> than the paragraph mark, an empty `<w:r><w:rPr><w:sz w:val="2"/></w:rPr></w:r>` would do what the
> paragraph mark did not. Google 2 pages, ink 205.5 pt — identical again.
>
> Two arms, two constructs, **not one point of Google geometry between them and HEAD.** The conclusion is
> not that the arm needs a different constant; it is that **Google charges an empty paragraph nothing at
> all.** Empty cells are neutral to Google's page count and were never the surplus sheet. That is worth
> having as a fact, because four of the nine refusals carry dozens of them and the next run no longer has
> to wonder.
>
> **What the measurement says the cause is, and it is not a construct at all.** `gpage-local.py` keeps
> Google's export, so this is read off the render rather than inferred from the model. On `eq-matrix-05`,
> page 1: the source PDF draws its content down to **496.8 pt**; Google lays the same content down to
> **755.3 pt**. That is **1.52x**, and the final equation block is 116 pt tall with 86.7 pt left on the
> sheet — so the sheet is added. The engine's own model puts that page's flow at 420.8 pt, which is exactly
> why the writer believes the page is half empty and never asks for a rewrite: **the model and the reader
> disagree by half a page and the model is the one that decides whether to act.**
>
> That is the same sentence the 15 Dec finding wrote and the 16 Dec `041122` audit re-derived per page —
> *"the writer lays a page's flow 1.5-1.8x taller than the source drew it"* — now confirmed from Google's
> own export instead of from LibreOffice or from the model. The surplus is the flow's pitch: 78 distinct
> source baselines written as 91 paragraphs at `w:line="240" exact`, each charging a whole box whether the
> page drew a line there or not.
>
> **So the next arm is not a reserve, a shave, a box or a paragraph mark.** It is grouping flow items that
> share one baseline into one paragraph, which is an engine change and not a patch — which is why this run
> measured the mechanism rather than claiming to have fixed it.
>
>
> Both arms were built, converted over all 244 documents, measured against a HEAD control built by the
> same harness, and reverted. Neither changed a single page count.
>
> **Arm 1, the crossing-gap clamp, is refuted by the page's own structure.** The idea was that the block
> which crosses a flow page's sheet is its last one and it crosses by the page's own Google debt, so
> clamping that one `w:before` pays the page back. The engine's own debug lines say otherwise. On
> `300_prescription_rx` the page's debt is 1917 tw and its last top-level `w:before` is 168 tw - the
> clamp can pay 8.8 % of it. On `itr-computation-with-slab-table` it is 165 against 803; on
> `330_cad_drawing_sheet`, 0 against 201. The claim the arm rests on is false on every one-page refusal
> in the corpus, and a clamp that pays only part of a debt changes bytes on a page that still has to be
> rewritten anyway. Priced before it is taken, it changes 17 of 244 documents, moves 0 LibreOffice page
> counts, and clears 0 of 9 Google refusals.
>
> **Arm 2 is refuted by the engine's own arithmetic, in one line.** `300_prescription_rx` prints
> `AUTOPAGE auto=16664` with the one-line reserve subtracted from the rewrite's budget and `auto=16664`
> without it - identical to the twip. `pageBody()` in the auto construct does not shorten its lines
> against `ctx.budgetTw`; the rewritten page's height is its own geometry. No target handed to that call
> can move it, so the arm cannot exist in the form the earlier finding suggested.
>
> **What the two refutations leave is a number, and it is the next arm.** Google's own export of the
> tree's `300_prescription_rx` renders 2 pages with page 1's text ending at 801.43 pt of 842.00 and a
> two-line footer on page 2, while the model calls the finished page 16400 tw = 820.00 pt against an
> 841.80 pt budget. The auto construct runs `ctx.googleExtraTw = 0` before `AUTOPAGE-FINAL` is printed,
> so the rewritten page is judged by a model that has stopped counting the very excess it was rewritten
> for. That is why a page can read 436 tw of slack and still spill: the payer must be re-charged from
> the string that is actually written, not from the model that wrote it.
>
> That is consistent with what the run before this one concluded from the other side - that the surplus
> is a reader term the writer does not declare. This run adds where the writer stops counting it.
>
>
>
>
>
>
> Three arms were built, rendered on Google through Drive and compared against HEAD. One cleared a
> refusal. Nothing moved in the store, and the reason is the same for all three: the surplus that
> makes Google lay one more sheet is a **reader** term, not spacing the writer controls.
>
> **The row-fit cleared one and cannot be scoped.** `price-list-right-aligned-amounts` 2 -> 1 with no
> LibreOffice page moved on any of the nine. But the rule changes 60 of 244 documents, one by 787 pt,
> and the pixel leg of those 60 is unmeasured. Landing it would trade one refusal for an unmeasured
> rewrite of a quarter of the corpus - the exact trade that reverted the auto-slack arm.
>
> **And it is not the correction it looked like.** The source PDF draws that table at a 15.6 pt pitch
> and the writer declares exactly 15.6 pt, so the growth looked like the writer outgrowing its own
> declaration. After the fit the arm's own Google export still lays 17.0 pt a row. The second arm
> (`--pad-tw 28`, fitting the content to declaration minus an assumed reader cell padding) rendered
> byte-identical geometry, which refutes the padding hypothesis and shows why: the cell's `w:before`
> is already at 156 tw and the shave is capped at what exists. The residual is ~0.95 pt a row of
> reader term - cell padding or the line box for the cell's face - and no `w:before` shave reaches it.
>
> **That is the same wall the `w:trHeight hRule` family hit this morning.** Two independent
> mechanisms, both measured to the same place: the writer cannot declare a height the reader lays,
> because the reader adds a term the writer does not write. Any further row-height or spacing arm on
> this class is spending a run to arrive here again.
>
> **The three multi-sheet refusals are not page-sized shape extents either.** 17 of `041122`'s 2653
> anchored drawings declare the whole A4 page as their extent; clamping those to 1 EMU gave Google 12
> -> 12 and LibreOffice 9 -> 9. Refuted, and it costs nothing to know.
>
> So the honest state is: the discriminator for this class is not a model quantity (the previous run
> measured that too), and the payer is not a spacing integer the writer owns. The next arm has to
> attack the reader's own term, and the cheapest measurement that would name it is a document with one
> row and one line, where the reader's per-row charge can be read off a single render.
>
> Accounts share 17% of their significant words - a different account (the cut is 50%).
>
> Accounts share 23% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **1.9 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `00_pA-01` | read DocxWriter page-height, margins, line-height an | 16:22 | - | - |
| `00_pA-02` | audited the nine refusals element by element against | 16:22 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 15:57 → 16:23 · 25 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 67 |
| Longest silence | **10.1 min** — from 16:05:01, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **13 min of 25 = 53%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `###` |
| build - compiling the engine | **5 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **11 min** | `##########` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **2 min** | `##` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 25 min, last heartbeat`
- `found the mechanism: empty table cells charge Google a full line; building an arm`
- `page-count:itr-computation-with-slab-table -> reverted`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 158 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 9, LibreOffice refused 0 - read live off gverify.py --report on engine 7cef7b3b4a2da27c, 244 of 244 measured. The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
