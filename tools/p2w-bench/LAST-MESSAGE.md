# P2W Fixer - Run Report

**18 Dec 2026 · slot 02:53 → running IST**

**Stage A. Google refused 4 of 244 (was 5), LibreOffice refused 0.** One refusal cleared, landed and
pushed: `c3e1ff785` docx: the hairline reserve tier — Google refusals 5 → 4, itr 2 pages → 1, and
`2c0519a63` its attempt record.

The 00:56 run measured that raising the rewritten-page reserve from 400 to 1200 twips clears
`itr-computation-with-slab-table` in Google (2 pages → 1, last text y 828.1 of 842) but moves
`word/document.xml` on 47 of 244 documents — 42 of them not refused — and left it unlanded for that
reason. This run landed the dose SCOPED instead of raised: a rewritten page whose own overrun is no
more than the reserve already in use (`p2w.autoreserve`, 400) is hairline over and is paid at
`p2w.hairreserve` (1200); a page over by more than that has a model materially wrong about it and keeps
the measured 400. The narrowing is measured, not asserted — documents whose `word/document.xml` moved
against HEAD: ungated 1200, 47 of 244; overrun ≤ 1200 (first form, refuted on the pixel leg —
`admission-form-labels-left-boxes-right` 20.96 → 26.99 share@5), 10 of 244; overrun ≤ the reserve in
use, **5 of 244**.

The five, each measured through Drive on the same source PDF by the documented route (platform `upload`
→ `GOOGLEDRIVE_UPLOAD_FILE` → `COPY_FILE_ADVANCED` as a Google Doc → export PDF → `gverify.py --collect`):

| document | source | Google before | Google after | checks before | checks after |
|:--|--:|--:|--:|:--|:--|
| `itr-computation-with-slab-table` | 1 | **2 — refused** | **1** | refused (all 47) | 44/47 |
| `311_fir_police_form` | 1 | 1 | 1 | 5 fail | 5 fail, same five |
| `353_admit_card` | 1 | 1 | 1 | 5 fail | 5 fail, same five |
| `382_architecture_diagram` | 1 | 1 | 1 | 3 fail | 3 fail, same three |
| `gst-invoice-multipage-item-table` | 4 | 4 | 4 | 4 fail | 4 fail, same four |

LibreOffice, `soffice --headless` on the same five `.docx`: 1 / 1 / 1 / 4 / 1 — every one at its source
page count, no LO refusal added. Full corpus, not a sample: 244 converted on the new engine,
`RANKING.csv` rescored 243/243 in LibreOffice and stamped, and `regress.py --check` reads
`PASS - nothing got worse in both formats, and the table matches this engine.`

**What remains: four Google refusals, and none of them is a reserve problem.** `eq-matrix-05`'s own
ledger, read this run: page 1 `flow=8425 budget=16836` — the model calls the page 8411 twips (420 pt)
under the sheet, and even with Google's extra (4560) it reads 13007 of 16836. Its surplus sheet is not
a flow overrun, so no shave or reserve dose can be justified on it, which is why every such arm since
15 Dec has plateaued there. The four refusals all carry text-bearing anchored `wps:txbx` shapes
(041122 189, Fillable 192, Prakashan 349, eq-matrix 35) and 192 of the 240 non-refused documents carry
none — but the obvious arithmetic (flow + the boxes' own heights) is **refuted on a document that
passes**: `05_round_company_seal_curved_text` reads 1320.0 pt against an 842.0 pt page under that rule
and Google renders it in one page. `FINDINGS/18DEC-THE-TEXT-BOX-FLOW-RULE-IS-REFUTED-ON-A-DOCUMENT-
THAT-PASSES-18DEC-fixer.md` carries the six-document table; the next arm is a probe that isolates ONE
text-bearing box, because nothing in this repo has done that yet.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **0** documents - one class fix finishes each outright |
| 2 checks from clean | 0 documents |
| 3 or more | 5 documents |

## Progress

| Check-instances passing | **9662** of 10456 (92.4%) on 240 documents |
| Check-instances still failing | **794** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - gverify-lo engines: 2 engines over the 45 row(s) that are not this tree's document: 562b4558250de5d3=41, 7cef7b3b4a2da27c=4 vs those rows are a sum across builds; 199 row(s) are the tree's document; oldest Google stamp: 2026-12-15T16:01:44 (54 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (251 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **1** — 1 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.57%** — mean 6.71 → 13.94 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **240** re-measured on this engine - **0** of the 240 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **4** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 03:44 | **kept** | 1/244 | THE HAIRLINE RESERVE TIER (commit c3e1ff785): a rewritten page whose own overrun is no more than the reserve already in use (p2w.autoreserve 400) is paid at p2w.hairreserve 1200. itr-computation-with- |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> This run was STAGE A and took `[page-count]` rows, as the order requires. It closed none.
>
> **Google refused 5 -> 5. LibreOffice refused 0 -> 0. Google clean 13 -> 13.**
>
> ## The slot was held by a claim that never beat
>
> A run claimed the fixer slot at 19:30:08Z, wrote no heartbeat and no commit, and the
> `CLAIM_NO_BEAT_GRACE_MIN` window (15 min) expired at 19:45:08Z. `--claim-fixer` reaped it and this
> run took the slot. No forced release, no rival stood down.
>
> ## The pod arrived cold and every number above was false until it was built
>
> `gverify.py --report` on the cold pod printed "1 verified | 0 refused" and `classpick.py` printed
> "google 5 refused". Two tools, one state, opposite answers - because 243 of 244 verdicts had no
> `.docx` on the pod and no engine to build one. `corpus-fetch.sh` (244 PDFs, 0 missing),
> `build-engine.sh` (no javac on the image; JDK fetched from Adoptium, engine built in 7 s) and
> `corpus-convert.py --ensure` (244 in 1.7 min) turned the same store into "236 verified, 5 refused".
> A run that plans against the first number is working a corpus of one.
>
> ## The arm: the three uncharged routes, built and measured on both renderers
>
> `FINDINGS/17DEC-THE-UNCHARGED-TAIL-THREE-MULTI-PAGE-OVERFLOWS-agent.md` named three general changes
> and predicted `041122`/`Fillable` 12 -> 10 from change 1 alone and -> 9 from 1+2+3, `Prakashan`
> 12 -> 11 -> 10. It was never built. This run built it in four combinations.
>
> | build | 041122 | Fillable | Prakashan | eq-matrix | itr | LibreOffice |
> |:--|--:|--:|--:|--:|--:|:--|
> | HEAD control | 12 | 12 | 12 | 2 | 2 | 9/9/10/1/1 |
> | 1 - charge the carrier in `flushShapes` | 12 | 12 | 12 | 2 | 2 | 9/9/10/1/1 |
> | 1+2 - + close the shave scope | 12 | 12 | 12 | 2 | 2 | 9/9/10/1/1 |
> | 1+2+3 - + close the rewrite scope | not rendered | | | | | **10/10/10/1/1 - 2 NEW LO REFUSALS** |
> | 2b - floor relaxed when the page is already over | not rendered | | | | | **10/10/10/1/1 - 2 NEW LO REFUSALS** |
>
> Every Google number is a Drive render taken this run: platform `upload` ->
> `GOOGLEDRIVE_UPLOAD_FILE` -> `GOOGLEDRIVE_COPY_FILE_ADVANCED` as a Google Doc ->
> `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` -> page count, through `gpage-local.py`. Every LibreOffice
> number is `soffice --headless --convert-to pdf` on the same `.docx` this engine emitted. The last two
> builds were stopped at the LO leg: they turn `041122` and `Fillable` (source 9) into LibreOffice
> refusals, and Stage A requires both counts at zero, so a Drive render would have bought a number for a
> build already disqualified. The report says so instead of implying a number it does not have.
>
> ## Why change 1 changes nothing, in the engine's own ledger
>
> `-Dp2w.debugBudget=1 -Dp2w.debugFlow=1` on `041122`, arm 1+2:
>
> page 7  written=16922 extra=0    pinned=1335 budget=16841
> page 8  written=16646 extra=237  pinned=1013 budget=16841
> page 9  written=12392 extra=79   pinned=16   budget=16841
>
> The carrier charge is **79 tw (3.95 pt)**, and page 9's `extra` reads **79 before and after** - so the
> carrier is not the emitter that wrote its 62 uncharged lines, which is the one link the 17 Dec file
> could not close. That link is now excluded by measurement rather than by reading.
>
> `FOOTER_SHAVE_MIN_TW` is **1500** (`DocxWriter.java:1690`) and the two over-sheet pages on `041122`
> carry **1335** and **1013**: change 2 cannot fire on either, because the growth is under the floor and
> the scope above it already excluded pages that are over. Relaxing the floor for a page already over
> the sheet is the principled form of the same change - the floor was measured on documents that PASS -
> and it does fire (`CELLGAP grow=1335 paid=1335`, `grow=1013 paid=1013`, written 15587 and 15633) at the
> cost of a LibreOffice page. Paying pinned growth out of cell gaps changes how the tables break, and the
> extra sheet lands in the renderer that was correct before.
>
> ## What is left
>
> The count of pages the writer leaves over the sheet still equals the count of surplus sheets, and both
> ways to act on it are now closed by measurement: the charge is too small to see, and the shave big
> enough to see costs LibreOffice a page. The next arm is the question the 17 Dec file left open - which
> emitter writes 62 text-bearing hairline paragraphs on `041122` page 9 while charging one line - and
> `flushShapes` is now excluded from the answer.
>
> The tree is reverted to `562b4558250de5d3`, the corpus rebuilt on it, and `regress.py --check` reads
> **PASS**: "txt : no document worse than baseline", "google-safe : no construct Google ignores has
> spread". Attempt 136 in `ATTEMPTS.json`.
>
> ## The fifth build, and it is the one to keep
>
> A read-only sub-agent closed the link the 17 Dec file left open: page 9's 63 text-bearing paragraphs
> are **62 anchored text boxes and 1 flowed line**. One line trips the zero-gap anchor rule
> (`flowFromBox:7067`), which sets `ctx.positioned` and routes the rest of the page through
> `anchorShape` - an emitter that charged nothing. Charging it (`if (!ctx.autoPage) ctx.googleExtraTw +=
> googleLineExcessTw(1f);`) moves page 9's ledger from `extra=79` to **4977 = 63 x 79** and finally
> makes the page visible at `google=17369` against a `16841` budget. Five Drive renders: **12 / 12 / 12
> / 2 / 2, unchanged**, and LibreOffice 9/9/10/1/1 unchanged. The charge is right and it is not
> sufficient: 4898 of those twips sit in absolutely positioned boxes the flow cannot move, so the page
> stays 528 tw over after any re-lay. That refutes the charge as a page-count lever and points at
> `PAGE_POSITION_ON_ANCHOR` itself - a question about the 21 overlaps it was introduced to fix, not
> about a charge.
>
> ## Correction the audit forced, on this run's own arm
>
> An adversarial sub-agent reproduced every number here except one. `FOOTER_SHAVE_MIN_TW` = 1500, the
> pinned growth of 1335 and 1013, the inert scope gate, the relaxed floor paying in full, and the store's
> `236 verified | 13 pass | 5 refused` all reproduced. Two things did not survive as written:
>
> * Dropping **only** `googleExtraTwSeen > 0` — floor and scope untouched — also makes LibreOffice render
> `041122` and `Fillable` at 10 for 9. Two independent edits each cost the page; the table above shows
> one.
> * Arm A's `extra=4977` is real ledger arithmetic and describes a document the pipeline does not ship:
> `corpus-convert.py` merges the anchored carriers after the write (191 raw, 12 merged), so the 63 line
> boxes arm A charges are not in the bytes Google rendered. The emitter is still the finding; the
> number is not a description of the shipped page.
>
> The audit also records two defects in the record rather than in the arms: `attempt.py` truncates a
> reason to 200 characters, so these attempts do not carry their numbers; and `PATCHES/` holds no patch
> for any of the five builds, so none of them can be rebuilt from the repo.
>
> ## And the sixth build says the escalation is not the defect either
>
> Narrowing `PAGE_POSITION_ON_ANCHOR` was the obvious next lever, so a second sub-agent took it. N=2
> returns 2 of page 9's 62 boxes and leaves the page **4384 tw under** budget — the flowed line's own
> positioner error is 20.22 pt, the same miss `Annexure-2` had, so the next row re-trips the rule. N=99
> moves the page's labels by a median −117.20 pt and collides 8 pairs. Corpus: 15 documents carry any
> zero-gap anchor, N=2 changes 7 of 244 and makes `311_fir_police_form` lose its last line; N=99 adds a
> LibreOffice page to `Prakashan`. Both are refusals, not trades.
>
> So the next run's question is narrower than this run's: `041122` page 9 is 4384 tw under its own budget
> and still renders 12 sheets, and the gap is in what the anchored boxes cost Google, not in how many
> there are.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 01:32** |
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
| Slot window | 02:53 → running · 52 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 193 |
| Longest silence | **4.2 min** — from 02:59:50, after `corpus-slice: 63 of 63 converted` |
| Silences over 2 min | 4 |
| Time with no tool call | **13 min of 51 = 26%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `##` |
| build - compiling the engine | **8 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **31 min** | `#############` |
| record - attempt, handoff, class rows | **2 min** | `#` |
| other - not attributed to a tool | **6 min** | `###` |

The unattributed row is 11 distinct beat(s) that matched no phase. They said:

- `corpus built 244/244; diagnosing the itr reserve arm`
- `corpus built; testing the narrowed itr reserve`
- `score-slice: slice 1 starting, 243 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 151 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 7, LibreOffice refused 0 - read live off gverify.py --report on engine b7c0aa5cdc44e916, 244 of 244 measured. CORRECTED 17 Dec 01:20: this said 9 on an engine the tree no longer had. The store now carries seven page_count_refused rows (041122, Fillable, Prakashan, 330_cad_drawing_sheet, eq-matrix-05, itr-computation-with-slab-table, script-devanagari-heavy-08); 300_prescription_rx and price-list-right-aligned-amounts left the list when the unpaid-cell-growth arm landed on 16 Dec. FINDINGS/THE-NINE-REFUSALS-RE-MEASURED-ON-THE-TREE-ENGINE-17DEC-relay.md still says nine - it predates that arm; gverify.py --report is the tool that owns the number. THAT NUMBER IS NOW CURRENT: the nine refusals were stamped 7cef7b3b4a2da27c from 15 Dec until 17 Dec, when each was uploaded once, rendered by Drive and re-recorded through gverify --collect; the SEVEN still refuse at the same page counts (tools/p2w-bench/PAGE-COUNT-REFUSALS.json carries the extra-page census and marks 300_prescription_rx and price-list-right-aligned-amounts superseded). CORRECTED 17 Dec 03:00 by the fixer run: this sentence said "all nine", which the store has not carried since the unpaid-cell-growth arm landed on 16 Dec - the same field said "seven" three sentences earlier. It was corrected once already this run and the correction was lost when a later commit of this file took the older copy; check this sentence survived before quoting nine. The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
