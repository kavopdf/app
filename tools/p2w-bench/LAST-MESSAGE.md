# P2W Fixer - Run Report

**14 Dec 2026 · slot 01:54 → running IST · 1h 36m**


## Stage, and the two numbers that decide it

| | |
|---|---:|
| **STAGE** | **A - refusals are not zero, so page-count rows are the only work** |
| **Google refused** | **16** of 244 (`gverify.py --report`) |
| **LibreOffice refused** | **7** of 244 (`benchmarks/gverify-lo`) |

Both are above zero, so Stage A is the only work and no new class was taken. `classpick.py` refuses a
new class with "PENDING FIRST: 55 item(s) you can close", which is the mechanism working.

The LibreOffice half, stated separately because it is a different measurement and not the answer:
**66 of the 228 scored documents pass every check offered there**, against 13 of the 228 scored on Google. Both numbers are
in the table below; Google is the one that decides.

## The patch in hand, and what happened to it

`FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch` was the only patch in the tree that
could clear Google refusals - 6 of them, measured on 19 documents, 0 Google document worse. It had
never been through the ink half of the gate. **This run ran that half on the full corpus, and it is
refuted.**

Measured on 243 documents, `share@5` in LibreOffice, the arm against a **clean-HEAD control build made
on the same pod** (patch applied -> engine rebuilt -> 244 converted -> 243 scored; then `app/` reverted
-> rebuilt -> 244 converted -> 243 scored again):

| | documents |
|---|---:|
| **worse** | **81** |
| **better** | **24** |
| unchanged | 138 |

Worst: `script-devanagari-heavy-08` 1.69 -> 47.62, `script-kannada-05` 8.47 -> 50.81,
`script-telugu-03` 3.67 -> 42.70, `script-bengali-02` 2.84 -> 40.34, `script-malayalam-06` 5.29 ->
34.38. And `electricity-bill` 28.83 -> 41.67, `mobile-bill` 29.56 -> 41.26, `purchase-order` 18.44 ->
29.14 - Latin documents nowhere near an Indic face, so the per-family reader-face table **does not gate
the construct**, and moving its constant is not the fix.

Nothing landed from it; the tree is at HEAD `a8562a56bb5e7cb3`. The arm's Google half is real and
unchanged (6 refusals cleared, 0 Google document worse); its LibreOffice half costs 81 documents. That
is a trade, not a patch, and the gate is right to refuse it.

## What landed

| commit | what it is |
|---|---|
| `418f74e7d` | the finding above, **and** a fix to `benchmarks/p2w.py`: the soffice retry re-entered itself with no depth cap, so a truncated `.docx` retried every 1 s until the deadline and spent **two whole measurement budgets on one file** - two passes of `--budget 210` measured **0** documents. Now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. Reproduced before and after: 200 s of nothing -> `returned [] in 2.0s`. |
| `22920af2f` | state: the attempt recorded in `ATTEMPTS.json` |
| `3f8188e66` | `HANDOFF` next-run rewritten: the next slot is told the arm is refuted **with its number**, and what the next attempt is instead, so it does not spend 40 minutes re-deriving it |

`regress.py --check` on the **full corpus 244**: **PASS** - "nothing got worse in both formats, and the
table matches this engine".

## One fact worth keeping, verified

A clean build of HEAD **reproduces `benchmarks/RANKING.csv` byte-identically on all 243 rows** (only
`STATE.json`'s `ran_at` moved; verdict `OK: no regressions against baseline`). The brief warns that
`/scratch/work/p2w/out` is the corpus-v1 release cache and differs from a clean tree build on 47 of 244
bodies - that doubt does not reach the ink table. **The committed table IS the clean-HEAD control**, so
a future run measures only its arm: 91 s to convert at `-j 4`, about 20 min to score 243.

## Attempts and rows closed

**2 attempts.** One real arm attempt on the `page-count` class
(`page-count:59_landscape_mixed_portrait`), recorded `reverted`, `moved 24`, with the 81-document cost
in its reason. One instrument attempt (the `p2w.py` retry fix), which landed.

**0 rows closed, 0 documents clean, 0 refusals cleared.** The run bought a closed lead and a working
instrument, not a document. About 12 of its 87 minutes went to the unbounded retry loop before it was
found.

## The two agents

Both ran inside the slot and both landed a finding.

**Angle A — the run window and the claim leaks.** The 11 Dec finding that says `round.py` restamps a
run's start on a re-claim is **refuted at HEAD as written**: the archive branch it cites is not at
`round.py:833-868` (that is the staleness test inside `claim()`), `_run_record("start")` does not stamp
`time.time()` at write time (`round.py:161` takes `ts`), and `_run_start` comes from the first stamp of
the occupancy (`round.py:1136`, `_own_claim_first()` at `648-663`). A residual defect survives and a
patch is on disk at `/scratch/input/round.py.patch`; it is not applied, because it was not measured in
this slot and this run will not commit an unmeasured tool change to the thing that hands out slots.

**Angle B — the three biggest refusals.** `041122-Account_Opening_Form`,
`Account_Opening_Form_Fillable_filled` and `Prakashan_Print_Fidelity_Handbook` are **+3 / +3 / +3 pages,
not +5 / +5 / +9**: the store's page numbers are `pages_previous` and stale, and a fresh render gives
12 / 12 / 13 against sources of 9 / 9 / 10. The mechanism is accumulated line-height drift, and (a) a
displaced hard page break, (b) empty paragraphs and rows, (c) each anchored drawing forcing a page and
(d) a footer space-before are each **refuted by a measurement** - deleting every empty paragraph and row
leaves LibreOffice at 10/10/10, and inlining the 2,653 anchors gives 36 sheets, not 12. The drift is
**about 0.3 pt per 0.05 pt line box**, one number that yields 12/12/13 with exactly three sections
spilling, and the cheapest lever is to coalesce each page's 1 pt text layer into one paragraph with
`<w:br/>` separators (157/152/193 boxes on one page each). Written up in
`FINDINGS/THE-THREE-BIG-FORMS-ARE-PLUS-THREE-NOT-PLUS-FIVE-AND-IT-IS-0-3PT-PER-BOX-DRIFT-14DEC-agent.md`.
That is the first page-level mechanism anyone has put a number on for these three.

## What remains

Google **16 refused, 13 of the 228 scored pass every check**. LibreOffice **7 refused**. Pending 237 rows.
The next attempt on this class is to **scope the atLeast construct to the pages the engine's own model
says overflow**, the way the landed `6fc88ecea` scoped the auto line box (`ctx.autoPage`,
`googleLineExcessTw`; 121 of 244 carrying it, `share5` moved 0 of 243) - not a wider guard, not a moved
constant. That is written into `HANDOFF.json`'s `next` field with these numbers.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 41 documents |
| 3 or more | 142 documents |

## Progress

| Check-instances passing | **9117** of 9932 (91.8%) on 228 documents |
| Check-instances still failing | **815** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - .txt age: measured 20.2 h ago vs nothing re-measures it on a schedule; restamped rows: 239 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (40 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.41%** — mean 6.71 → 14.66 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **228** re-measured on this engine - **0** of the 228 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **16** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 03:07 | **reverted** | 0/None | atleast-reader-face-guard-13DEC patch rebuilt and put through the FULL-CORPUS ink gate for the first time: 19 documents worse in LibreOffice (script-devanagari-heavy-08 1.69 -> 47.62, script-kannada-0 |
| 03:07 | **reverted** | 0/None | The 'partial payment' arm BAND-GAP-ARM-LANDED section 5 names as the next attempt is arithmetically dead on its own budget numbers, measured with -Dp2w.debugBudget=1 on the tree engine a8562a56b: bus- |
| 03:14 | **reverted** | 24/None | atleast+reader-face-guard arm built and measured on the full corpus against a CLEAN-HEAD control build: 81 documents worse on share5, 24 better, 138 unchanged. Indic families still take the absolute d |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
> Nothing moved because the only lead on this class that had a measured Google win behind it — the
> `atLeast` reader-face-guard patch, which clears 6 Google refusals — turns out to move 47 percent of
> the ink on `script-devanagari-heavy-08`, and the ink gate refuses it. The interesting part is not
> that it failed; it is *why*, because the same "why" explains the five arms before it.
>
> Under `lineRule="atLeast"` LibreOffice places the baseline the face's descent above the bottom of
> the declared box; under `exact` it places it at the bottom. A box of `pitch` therefore advances by
> `pitch` in both forms but puts its text 6.7 pt higher, once per page. Measured by rendering both
> `.docx` and diffing every line's y: every delta is the same 6.7 pt and it does not accumulate. The
> construct preserves the pitch, which is what Google needed, and loses the baseline, which is what
> LibreOffice needed. That is a structural conflict, not a tuning error — and it is why replacing the
> PDF descriptor with a per-family table of the reader's real line height (the fix the previous slot
> asked for) changed the number not at all: 47.62 either way.
>
> Two defects made it worse than it had to be, and both are now fixed in a saved patch. The patch's
> own page-first lead — the one correction that would have put the page back where it belongs — is
> dead code: `ctx.newPage` is cleared 77 lines before the `spacing()` call that reads it, so the lead
> fired on 0 of the 153 documents the arm touches. And the lead's formula is `0.2 x pitch` where the
> quantity to give back is the face's descent, `0.4 x naturalEm x size`. With both fixed the arm is
> 19 documents worse instead of 20. Still refused, and I did not land it.
>
> The second attempt did not need a build. The previous finding names "partial payment on the band gap"
> as the next thing to try on `bus-timetable` and `price-list-right-aligned`; the engine's own debug
> budget says their band-placement gaps are 414 and 1898 twips against 4224 and 6128 owed. Ten and
> thirty-one percent. Even `min(gap, debt)` leaves the page over. Those two documents are not waiting on
> the band gap, and a future run does not have to build that arm to find out.

## The txt

| | |
|:--|:--|
| Measured | **20.2 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pageA-01` | diagnose why fixer runs die early and the run window | 03:19 | - | - |
| `pageB-04` | page-level mechanism of the 14/14/19 forms - refuted | 03:30 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 01:54 → running · 1h 36m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 347 |
| Longest silence | **11.3 min** — from 02:05:26, after `corpus-slice: 50 of 205 converted` |
| Silences over 2 min | 6 |
| Time with no tool call | **36 min of 96 = 38%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `##` |
| build - compiling the engine | **9 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 13m** | `##################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## The two agents

Both ran inside the slot and both landed a finding.

**Angle A — the run window and the claim leaks.** The 11 Dec finding that says `round.py` restamps a
run's start on a re-claim is **refuted at HEAD as written**: the archive branch it cites is not at
`round.py:833-868` (that is the staleness test inside `claim()`), `_run_record("start")` does not stamp
`time.time()` at write time (`round.py:161` takes `ts`), and `_run_start` comes from the first stamp of
the occupancy (`round.py:1136`, `_own_claim_first()` at `648-663`). A residual defect survives and a
patch is on disk at `/scratch/input/round.py.patch`; it is not applied, because it was not measured in
this slot and this run will not commit an unmeasured tool change to the thing that hands out slots.

**Angle B — the three biggest refusals.** `041122-Account_Opening_Form`,
`Account_Opening_Form_Fillable_filled` and `Prakashan_Print_Fidelity_Handbook` are **+3 / +3 / +3 pages,
not +5 / +5 / +9**: the store's page numbers are `pages_previous` and stale, and a fresh render gives
12 / 12 / 13 against sources of 9 / 9 / 10. The mechanism is accumulated line-height drift, and (a) a
displaced hard page break, (b) empty paragraphs and rows, (c) each anchored drawing forcing a page and
(d) a footer space-before are each **refuted by a measurement** - deleting every empty paragraph and row
leaves LibreOffice at 10/10/10, and inlining the 2,653 anchors gives 36 sheets, not 12. The drift is
**about 0.3 pt per 0.05 pt line box**, one number that yields 12/12/13 with exactly three sections
spilling, and the cheapest lever is to coalesce each page's 1 pt text layer into one paragraph with
`<w:br/>` separators (157/152/193 boxes on one page each). Written up in
`FINDINGS/THE-THREE-BIG-FORMS-ARE-PLUS-THREE-NOT-PLUS-FIVE-AND-IT-IS-0-3PT-PER-BOX-DRIFT-14DEC-agent.md`.
That is the first page-level mechanism anyone has put a number on for these three.

## What remains

Google **16 refused, 13 of the 228 scored pass every check**. LibreOffice **7 refused**. Pending 237 rows.
The next attempt on this class is to **scope the atLeast construct to the pages the engine's own model
says overflow**, the way the landed `6fc88ecea` scoped the auto line box (`ctx.autoPage`,
`googleLineExcessTw`; 121 of 244 carrying it, `share5` moved 0 of 243) - not a wider guard, not a moved
constant. That is written into `HANDOFF.json`'s `next` field with these numbers.

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 237 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 16, LibreOffice refused 7. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
