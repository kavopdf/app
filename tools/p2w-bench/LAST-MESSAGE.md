# P2W Fixer - Run Report

**14 Dec 2026 · slot 20:16 → running IST · 37 min**

Stage A, and Stage A only: **Google refused 15, LibreOffice refused 6**. Nothing new was started, and neither arm that came out of this slot landed. Two dead gates in the page model were found by arithmetic, built, converted over all 244 and put in front of both renderers — one clears a Google refusal and rewrites 24 documents that are already correct, the other is inert. Both are saved as patches with their numbers. The tree is unchanged (`ee5a5b45773ee07f`), which is why the store's 244 + 244 rows are still true of the engine that produced them.

**Google, the primary render: 13 of 244 pass every check offered, 15 refused on page count.**

**LibreOffice, the second gate: 66 of 244 pass every check offered, 6 refused on page count.**

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 42 documents |
| 3 or more | 142 documents |

## Progress

| Check-instances passing | **9157** of 9974 (91.8%) on 229 documents |
| Check-instances still failing | **817** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - .txt age: measured 10.3 h ago vs nothing re-measures it on a schedule; restamped rows: 240 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (57 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-113.25%** — mean 6.71 → 14.32 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newspaper-2col-fullwidth-headline, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **229** re-measured on this engine - **0** of the 229 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **15** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Two patches in hand, none landed

**1. `AUTOSLACK`'s gate compared a height excess against a paper budget and could never open.** `DocxWriter.java:2451` read `googleExtraTwSeen > pageBudgetTw` — 2,751 twips of Google excess against a 16,836-twip sheet. Measured on `300_prescription_rx` at HEAD: `BUDGET written=16002 extra=2751 budget=16836`, `AUTOPAGE auto=16664` (172 twips of slack, inside the 1,531-twip band the arm exists for) and no `AUTOSLACK` line, because 2,751 > 16,836 is false. Judged on the page's own slack instead the arm fires (`slack=172 want=1359 gave=1359`, height 16,664 → 15,305).

Live Google page counts, arm against a HEAD control rendered in the same batch: `59_landscape_mixed_portrait` **3 → 2** (source 2, **cleared**); `300_prescription_rx` 2 → 2; `330_cad_drawing_sheet` 2 → 2; `price-list-right-aligned-amounts` 2 → 2. Against a clean `--force` HEAD build it changes **28 of 244 bodies**, only 4 of them refused today — the band is not the discriminator, because clean documents sit in it too (`302_radiology_report` 290, `12_stamp_across_page_break` 640). One refusal for 24 documents moved up to 68 pt off the y their source drew is the trade the floored-line arm already lost, so: refused, saved. A 12:25 entry today found the same gate defect independently; re-measured on a clean baseline this run reads 28 changed and 1 cleared, not 32 and 2.

**2. `pageFits` reads the pin before it is set.** `p.pinned` is written at `:5212` inside `pinShortParas`, whose only call site is `:3056` inside `pageBody` — but `pageFits` skips pinned paragraphs at `:5641` and is called at `:2059`, before `pageBody`. The skip never skipped, and `ctx.spendGaps` (20,000 vs 2,400 twips of gap cap) was decided on the unpinned page: exactly the disagreement the comment at `:5637` forbids. Calling `pinShortParas` first changes **2 of 244 bodies** and moves **no page count on either renderer** — Google `Prakashan` 13 → 13, `table-inside-two-column-page` 1 → 1, with HEAD controls in the same batch; LibreOffice 10 → 10 and 1 → 1. Inert, so not landed: an inert engine change still costs a full re-measurement of both legs and buys nothing.

Two rows were attempted (`page-count:59_landscape_mixed_portrait`, now 5 of 5; `page-count:Prakashan_Print_Fidelity_Handbook`, 4 of 5). **No row closed** — nothing landed, and no arm proved the class impossible.

## Two traps this run walked into, both already written down

`/scratch/work/p2w/out` is not a HEAD baseline: the stale cache made the same arm read 36 changed documents where a clean build reads 28, and 9 where it reads 2. Every number here is from a `corpus-convert.py --force` HEAD build, snapshotted, then the arm built on top. And a local `.docx` **can** be rendered in Google from this sandbox — the 403 the 401 finding hit is about the file key, not the file, and the platform upload tool produces that key. Nine renders this run; `tools/p2w-bench/gpage-local.py` is that path, written down.

## What remains

Stage A is still the only work, at 15 Google and 6 LibreOffice. A sub-agent gate audit, re-checked by grep here, names three more unmeasured dead gates: `BREAK_WHEN_UNFITTABLE` is a `false` constant so `:1448`, three `fit == null` blocks and `breakPage` are unreachable (`ctx.brokePage` can never be incremented); `:8253`'s `roomTw` is declared and never read, so the spacer split's documented room test is not in its condition; `cellWrapLines` (`:5782`) has no call site at all. `Prakashan` (13 for 10) still has no arm — all five of its rewritten pages land under the sheet and Google still answers 13.

**The next arm is named, with the line it goes in.** `cellWrapLines` (`:5766`) is a measured wrap estimator for cell lines that **no code calls** — `grep -rn` returns the declaration only; it was introduced in `7c1cd3c65` and never wired. Meanwhile `:9591`/`:9595` charge a cell one line per **explicit break**, so a cell the renderer wraps is charged 1 line and laid as 2–3, and `rowContentTw`, `rowGrowTw` and `cellGrowPinnedTw` all under-count: the page is judged shorter than Google draws it. 9 of the 15 Google refusals are table-dense, and every arm measured today that touches flow height instead of row height has failed to move them. `w:trHeight` is honoured by Google to within 0.8–1.9 pt, so a row charged its true line count is a row Google lays correctly. The wiring problem is small and stated in `FINDINGS/TWO-DEAD-GATES-IN-THE-PAGE-MODEL-ONE-CLEARS-A-REFUSAL-ONE-MOVES-NOTHING-14DEC-relay.md` §6: lift the count to take `(text, size, availTw)` instead of a `Box`, because the branch at `:9449-9599` has no box in scope. It is also the top entry in `HANDOFF.md`.

The other live question on this class is a predicate that separates the four in-band refusals from the clean documents sitting in the same band; slack, `AUTOSCOPE box` and the pinned set all fail to separate them.

`regress.py --check` PASS on the full corpus. Committed and pushed as `7adb67f24`.

## The txt

| | |
|:--|:--|
| Measured | **10.3 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |
## Timing

| | |
|:--|:--|
| Slot window | 20:16 → running · 37 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 52 |
| Longest silence | **24.4 min** — from 20:19:28, after `corpus-slice: 40 of 188 converted` |
| Silences over 2 min | 2 |
| Time with no tool call | **26 min of 36 = 73%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `##` |
| build - compiling the engine | **7 min** | `#####` |
| fix - diagnose and change the engine | **24 min** | `###############` |
