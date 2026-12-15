# Fixer report - 2026-12-15 23:17

```
# P2W Fixer - Run Report

**16 Dec 2026 · slot 23:49 → 00:05 IST · 15 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 128 documents |

## Progress

| Check-instances passing | **9452** of 10226 (92.4%) on 235 documents |
| Check-instances still failing | **774** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - gate snapshot: taken 2026-12-07 17:06 (199 h ago) vs the gate is answering with a snapshot older than two days; subagents: 2 deployed vs no FINDINGS filename carries page-count diagn, pitch-in-line Li - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.34%** — mean 6.71 → 13.92 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **235** re-measured on this engine - **0** of the 235 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **9** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
> A `w:before` shave is the only payer measured to move the Google page count on this class, and it
> costs the ink.
>
> Six of the nine Google refusals clear to their source page count with it — `script-devanagari-heavy-08`
> and `price-list-right-aligned-amounts` at 20 pt, `300_prescription_rx` and `330_cad_drawing_sheet` at
> 120 pt, `itr-computation-with-slab-table` and `eq-matrix-05` at 240 pt — and the three multi-sheet
> documents each lose exactly one surplus sheet, 12 → 11, and plateau there. Every one of those numbers
> is a Drive render taken this run with a unique tag per arm.
>
> Then the pixel leg: `measure_doc` head against arm on the same source gives share5 **1.69 → 47.36** on
> `script-devanagari-heavy-08`, **23.67 → 38.79** on `eq-matrix-05`, **7.08 → 12.94** on
> `330_cad_drawing_sheet`, **4.76 → 6.74** on `300_prescription_rx`, **2.08 → 4.53** on
> `price-list-right-aligned-amounts` — five of six worse, one 28x worse. The page count is bought with
> the placement, and OWNERSHIP §5 forbids that.
>
> It also cannot be scoped. `writtenTw` and `pageBudgetTw` were read off the engine for all 244
> documents this run: 52 sit within 500 tw of their budget and 45 of them are not refused, and seven
> clean documents sit nearer the paper than four of the refused ones. No headroom threshold separates a
> page Google breaks from one it does not, so any automatic dose would shave 45 documents that are
> correct today.
>
> Three arms died on the same controlled harness: stripping all 36 `wp:anchor` drawings from
> `eq-matrix-05` still renders 2 pages, `w:pgMar w:top` 82.5 → 0 still renders 2, and shaves of 30, 60
> and 150 pt still render 2.
>
> What landed is the measurement, not the fix: the finding, `SPILL-DOSE.json` (the dose table as data),
> and attempt 6 on `page-count:eq-matrix-05`. The stale `Google refused 15, LibreOffice refused 6` in
> `HANDOFF.md` and `HANDOFF.json` was corrected to the live 9 and 0 — it was written on 14 Dec and no
> tool had produced it since.
>
>
>
> Accounts share 3% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2.3 h ago** |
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
| Slot window | 23:49 → 00:05 · 15 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 36 |
| Longest silence | **10.0 min** — from 23:50:56, after `corpus-slice: 20 of 182 converted` |
| Silences over 2 min | 1 |
| Time with no tool call | **10 min of 15 = 63%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `####` |
| build - compiling the engine | **2 min** | `###` |
| fix - diagnose and change the engine | **10 min** | `##############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 200 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 9, LibreOffice refused 0 - read live off gverify.py --report on engine 7cef7b3b4a2da27c, 244 of 244 measured. The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
```


## This run, in numbers - Stage A, and nothing else

**Stage A.** `gverify.py --report` on the engine in the tree (`7cef7b3b4a2da27c`):
**Google refused 9 of 244, LibreOffice refused 0 of 244.** While either is above zero the only legal
row is `[page-count]`, so no pending row, no new class, no report polish was touched.

| | Google (primary) | LibreOffice (secondary) |
|---|---:|---:|
| Refused - wrong page count | **9** of 244 | **0** of 244 |
| Pass every check offered | **13** clean (235 compared) | **68** clean (235 compared) |
| Measured on the tree engine | 235 pairs, all on it | 235 pairs, all on it |

The nine Google refusals: `041122-Account_Opening_Form`, `300_prescription_rx`,
`330_cad_drawing_sheet`, `Account_Opening_Form_Fillable_filled`, `Prakashan_Print_Fidelity_Handbook`,
`eq-matrix-05`, `itr-computation-with-slab-table`, `price-list-right-aligned-amounts`,
`script-devanagari-heavy-08`.

## The slot

Claimed at 23:54 IST after recovering a dead claim: the 22:22 run committed its report at 22:48
(`0f53899a3`), logged its last beat at 22:47:57, and never released. `--claim-fixer` called that
record alive for its full 45-minute window ("last activity 32 min ago") and `--release-fixer --force`
refused for want of a blocker, so this run waited the window out doing read-only work and then
claimed; `round.py` archived the dead record to `RUN-HISTORY.json` itself. Run duration
23:17 -> 00:35 IST, **78 minutes**; report.py's own clock reads 14 min because the claim restamps the
run window (the known `RUN-WINDOW-RESETS` defect, still open).

## Patches in hand, and what landed

One patch was built, measured and **reverted**. One finding and one measurement table landed.

1. **`p2w.pitchinline=first` - a page-first scope for the pitch-in-line arm.** Built in
   `DocxWriter.spacing()`, engine compiled, 50 documents converted with it (the 9 Google refusals
   plus every 5th of the rest), rendered in LibreOffice, scored on share@5px against a HEAD build of
   the same 50. **Result: byte-identical to the unscoped arm on all 50** - 10 better, 20 unchanged,
   **20 worse**, and 2 new LibreOffice page refusals (`041122` 9 -> 10, `Account_Opening_Form_Fillable_filled`
   9 -> 10). Reverted; nothing is committed that asserts the scope.
2. **Why it could not work, and what the scope actually is** -
   `FINDINGS/PAGE-FIRST-IS-NOT-THE-SCOPE-AND-THE-FOLD-IS-15DEC-relay.md`, with
   `PITCHINLINE-15DEC-50DOC.csv` (all 50 rows, three arms). `pageFirst` is `ctx.newPage`, which is
   **false for the document's first paragraph** - the one whose `w:before` `foldTopGapIntoMargin()`
   (`DocxWriter.java:3320`) folds into `w:pgMar w:top`. Zeroing that `before` silently disables the
   fold: on `script-devanagari-heavy-08` `pgMar w:top` went 1330 -> 0, the page lost its 66.5 pt top
   gap, and share@5px went 1.69 -> 50.55. The condition to scope on is the fold, not the line.

## Rows closed, attempts

* Rows closed: **0**. The `[page-count]` row is not closed - 9 Google refusals still stand.
* Attempts: **1**, on `00_page_count` `[page-count]`: the scoped pitch-in-line arm above. It did not
  land, and it did not reduce a refusal, so no refusal count moved this run.
* `attempt.py` refused to write the ledger row (`PENDING FIRST - '00_page_count' is SKIPPED, 54 rows
  still in the queue`), while `classpick.py` says `00_page_count` is the only legal class in Stage A.
  The two tools disagree about whether the stage's own row is takeable, and the per-document key
  (`page-count:script-devanagari-heavy-08`) is refused as "not a class" because `pending.py` does not
  list page-count rows at all. The attempt is therefore recorded in the finding and in `BLOCKERS.md`
  as an unresolved blocker, with the one-line fix named, and the slot was released with `--force`
  (0 attempts in the ledger, 53 frozen items past).

## What remains

Google refusals 9 -> 0 is the whole of Stage A. The measured unlock, stated and not yet proven:
move the pitch into `w:line` on every paragraph **except the one `foldTopGapIntoMargin()` folds**,
folding the original `before` into `w:pgMar w:top` and subtracting it from the `w:line` written
(`1343 -> 13`). That needs a full-corpus convert + score (the score alone is ~43 min,
`score-slice.py`) and one Google round trip before it can be landed, which is more than this slot had
left after the claim wait. Nothing was measured on the full corpus this run, so no corpus-wide number
is claimed.
