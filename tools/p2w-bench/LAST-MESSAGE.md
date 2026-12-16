# Fixer report - 2026-12-16 14:55

```
# P2W Fixer - Run Report

**16 Dec 2026 · slot 14:55 → 15:22 IST · 27 min**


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
| **Self-check** | **5 disagreement(s)** - gverify engines: 2 engines: 7cef7b3b4a2da27c=236, 19282927258e6ed6=8 vs a store must hold one engine, or every count is a sum across builds; gverify-lo engines: 2 engines: 7cef7b3b4a2da27c=236, 19282927258e6ed6=8 vs a store must hold one engine, or every count is a sum across builds; gate snapshot: taken 2026-12-07 17:06 (214 h ago) vs the gate is answering with a snapshot older than two days |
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
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 15:07 | **reverted** | 0/244 | THE CROSSING-GAP CLAMP, SCOPED AND PRICED (16 Dec fixer). Arm: in the rewrite pass, clamp the page's LAST top-level w:before by the page's own Google debt (written+extra-budget), top-level only, singl |
| 15:14 | **reverted** | 0/244 | CROSSING-GAP CLAMP scoped+priced, and the one-line reserve on the auto rewrite. MEASURED: clamp fires on 300_prescription_rx (debt 1917 tw), itr-computation-with-slab-table (803), 330_cad_drawing_shee |

## Why nothing moved, in this run's own words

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

### The run before this one said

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

Accounts share 17% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **4.1 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pageB-05` | render the nine Google-refused documents through Dri | 15:22 | - | - |
| `pageB-06` | the delegated Drive loop is blocked: a sub-agent can | 15:22 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 14:55 → 15:22 · 27 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 50 |
| Longest silence | **8.4 min** — from 14:59:17, after `STAGE A: measuring how much text sits inside anchored text boxes, per ` |
| Silences over 2 min | 5 |
| Time with no tool call | **22 min of 27 = 80%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `#######` |
| build - compiling the engine | **1 min** | `##` |
| fix - diagnose and change the engine | **9 min** | `########` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **5 min** | `#####` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 19 min, last heartbeat`
- `STAGE A: measuring how much text sits inside anchored text boxes, per document`
- `00_page_count -> reverted`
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

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

---

## Stage, and the two numbers that decide it

**Stage A.** Google refused **9 of 244**, LibreOffice refused **0 of 244**, read live off
`gverify.py --report` at the start of the slot and unchanged at the end. While either is above zero
the only legal row is `[page-count]`, and that is the row this run took.

| | Google (primary) | LibreOffice (secondary) |
|---|---:|---:|
| Pass every check offered | **13** of 244 | **11** of 243 compared |
| Refused (page count) | **9** of 244 | **0** of 244 |

## Patches in hand, and what landed

**No patch landed, and none was in hand.** Two engine arms were built, converted over all 244
documents and measured against a HEAD control built by the same harness. Both are refuted on the
engine's own numbers, both were reverted, and 0 of 244 `word/document.xml` differ from HEAD.

| arm | measurement | verdict |
|---|---|---|
| Crossing-gap clamp: clamp the page's last top-level `w:before` by the page's own Google debt | fires on `300_prescription_rx` (debt 1917 tw), `itr-computation-with-slab-table` (803), `330_cad_drawing_sheet` (201) and pays **168 tw on all three** | **REFUTED** — a last gap cannot pay a page debt; under a full-payment rule it changes 17 of 244 documents, moves 0 LibreOffice page counts, clears **0 of 9** refusals |
| Aim the auto rewrite one line inside the sheet (`googleLineExcessTw(9.5)` = 211 tw) | `300_prescription_rx` prints `AUTOPAGE auto=16664` **with and without** the reserve — identical to the twip | **REFUTED** — `pageBody()` in the auto construct does not shorten against `ctx.budgetTw`; the rewritten page's height is its own geometry. 21 of 244 changed, 0 refusals cleared |

## Rows closed

**0.** `00_page_count` is `PARKED` at 5/5 and all nine Google page-count rows are `SKIPPED` at 5/5, so
this was a re-opened look at the class, not a new row. **2 attempts recorded** on `00_page_count`
(`ATTEMPTS.json`, attempt 80), both `reverted`, both with a measured number, both committed.

## What remains, as a number

Google's own export of the tree's `300_prescription_rx`, measured through Drive this run (upload →
copy to Google Doc → export PDF → PyMuPDF; the document's `word/document.xml` hash confirmed identical
to HEAD first):

```
google pages: 2
page 1  h=842.00  blocks=18  lowest_text=801.43
page 2  h=842.00  blocks= 2  lowest_text= 41.79   'Not valid for medico-legal purposes...'
```

The engine's model calls that finished page **16400 tw = 820.00 pt** against an **841.80 pt** budget —
436 tw of slack — and Google still breaks it. The auto construct runs `ctx.googleExtraTw = 0` before
`AUTOPAGE-FINAL` is printed, so **the rewritten page is judged by a model that has stopped counting
the very excess it was rewritten for.** That is the next arm, and the falsifiable test for it is
written into
`FINDINGS/CROSSING-GAP-CANNOT-PAY-A-PAGE-DEBT-AND-THE-REWRITE-IGNORES-ITS-TARGET-16DEC-fixer.md`.

## Instrument faults found on the way

* A tool restamped this run's own claim start (14:55 → 15:14, `corpus-slice` writing `ROUND.json`
  while converting), which made `round.py --heartbeat` report "no fixer claim held by this sandbox"
  for a slot this run holds. Restored from the sandbox-local claim witness and the beat landed. Same
  class as `FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`, now with a second
  symptom: a restamped start does not just understate the run, it disowns the slot.
* `report.py`'s self-check reports **4 disagreements**, including `gverify` holding two engine stamps
  (7cef7b3b4a2da27c = 236, 19282927258e6ed6 = 8). `gverify.py --report` calls all 244 current because
  the document bytes are the hash this build emits. Both readings are printed here rather than one
  being chosen.

## How long the run took

Slot window **14:55 → running · 25 min** as `report.py` reads it; 39 tool beats, longest silence
8.4 min, and the wall clock from claim to this report is about 31 min.

Nothing moved in the store: **0 documents clean, 0 kept attempts of 2**. What this run bought is two
refutations with numbers and the next arm named — not a document.
