# P2W Fixer - Run Report

**14 Dec 2026 · slot 13:55 → 15:03 IST · 1h 08m**


## Stage

**Stage A.** Both refusal counts read live at 08:47Z: **Google refused 15** of 244 (page count),
**LibreOffice refused 6** of 244 (page count). So the only row this run could take was `[page-count]`,
and no new class was started.

The slot was dead on arrival: `fixer_started` 08:25:27Z against `fixer_last_beat` 08:16:12Z - the beat
predated the claim by nine minutes, so the run that took the slot had beaten zero times since taking
it, and `refs/heads/beacon-fixer` had not moved either. Watched at 08:47, 08:52, 08:56 and released at
45.1 min, the tool's own `CLAIM_STALE_MIN["fixer"] = 45`, then claimed. Reason and timestamps are in
`BLOCKERS.md`.

## Patches in hand

**One arm, built, measured on both renderers, not landed.** `DocxWriter.spacing()`, auto branch: the
floor case writes the solved advance (`beforeTw + lineTw`, twips) into `w:line`, which
`w:lineRule="auto"` reads as 240ths of a line, so the floor did nothing. The arm declares the floored
box `exact` and leaves the non-floored box `auto`. Arm engine `3207f5861e337b23`, 244 of 244
converted, **77 of 244 `document.xml` changed**.

LibreOffice, the six refused documents: **6 -> 2 refusals**. `78_mixed_english_devanagari_line` 2 ->
page count matches, `legal-indian-court-03` 3 -> matches and **42/42, every check**,
`script-tamil-01` 2 -> matches, `newspaper-2col-fullwidth-headline` 2 -> matches; `041122` and
`Fillable` still 10. Six documents, not a corpus count - the other 238 were not re-rendered.

Google through Drive on 6 of the 15 refused, unique names, copies deleted: `newspaper-2col-fullwidth-headline`
**2 -> 1, cleared**; `Prakashan_Print_Fidelity_Handbook` 19 -> 13, still refused; four unchanged; none
worse. Nine of the fifteen and 62 of the 77 changed documents were not reached, so `regress.py --check`
refuses the commit and the engine is back at HEAD.

**The cost that keeps every arm unlanded, measured:** six documents in one 300 s call at
`gpage.py --jobs 5` is ~50 s a document, so a 77-document leg is ~64 minutes and the 244-document leg
`OWNERSHIP.md` 4b demands is ~3.4 hours - longer than any slot this pipeline has had.

## What remains

14 Google refusals and 2 LibreOffice refusals on the decisive set, then 233 pending rows. The arm
needs only the measurement it does not have: the full-corpus LibreOffice leg (`--lo-stale`, local, no
Drive) and the Google page count on the 77 changed documents. Nothing about it needs rediscovering.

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
| **Self-check** | **5 disagreement(s)** - restamped rows: 243 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (52 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (166 h ago) vs the gate is answering with a snapshot older than two days |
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

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 14:41 | **reverted** | 1/15 | FLOORED BOX DECLARED EXACT (spacing(), auto branch: the floor case writes beforeTw+lineTw - twips - into w:line, which lineRule=auto reads as 240ths of a line; declared exact when floored, auto unchanged above the floor). Arm engine 3207f5861e337b23, 244 of 244 converted, 77 of 244 document.xml chan |
| 14:45 | **reverted** | 0/243 | ONE-SHEET FLOW-ONLY AUTO LINE BOX - REFUTED ON THE LIBREOFFICE LEG ON THE FULL CORPUS. Arm: ONE_SHEET_AUTO = result.pages.size()==1 widens autoFlowLines() only (autoCellBoxes() untouched), so every fl |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> # Why nothing moved
>
> Nothing landed that changed a document, so nothing moved, and the honest reason is that the arm this
> run was handed did not survive the second gate.
>
> The 12 Dec finding left the next run a named arm: take the auto line box, scope it to single-sheet
> sources, keep it to flow lines only, and it clears the Google page-count refusals at no cost to
> LibreOffice. It had been measured on 23 documents. This run built it exactly as specified, converted
> 244 of 244, scored 243 of 243 and compared against the committed clean-HEAD table: **41 documents
> worse, 56 better, 146 unchanged**, with `script-devanagari-heavy-08` going from 1.69 to 93.31.
>
> That is not a near miss that a better guard would recover. I tried to prove my own refutation wrong
> twice. An isolated agent built five variants and showed the construct, not the guard or the floor
> arithmetic, carries the whole effect. Then I swept the one constant that could plausibly hold it -
> `-Dp2w.autoEm` - across five values on the worst document: 93.31, 67.05, 24.60, 63.88, 95.27. It
> bottoms out near 1.45 and rises again, and even the best value leaves the document fifteen times
> worse than HEAD. A Devanagari line box is not one scalar, so a per-face ratio table is not the next
> arm either.
>
> What did land is the reason this run could even be measured: `round.py --heartbeat` could not push
> its beacon. Both the plain push (`fetch first`) and `--force-with-lease` (`stale info`) were rejected
> on every beat, because the other slot's beacon commit is always on the remote ref and never in this
> clone. The beacon now fetches before it forces, verified in this run. That is the mechanism behind
> the 43 percent of claims the ledger calls abandoned - a run that is working, cannot prove it, and
> gets reaped - and it is fixed rather than diagnosed.
>
> The 15 Google refusals stand, and the class now needs a construct whose line box follows the face,
> not a constant. That is a smaller question than it was this morning, because two of the three
> candidate routes are now closed by measurement rather than by opinion.
>
>
>
>
> # Why nothing moved
>
> Nothing landed, so nothing moved, and the honest reason is that I found the win and could not finish
> paying for it - not that the win was not there.
>
> The run produced a measured result that is bigger than anything in this class for weeks:
> **`-Dp2w.lineRule=auto` clears 7 of the 15 Google refusals and regresses none of the 13 documents that
> pass every check**, measured through Drive on all 28 deciding documents, one upload at a time under
> names nobody else has used. `363_warranty_card`, `59_landscape_mixed_portrait`,
> `bus-timetable-station-left-times-right`, `eq-matrix-05`, `price-list-2col-dense-right-aligned`,
> `price-list-right-aligned-amounts` and `script-devanagari-heavy-08` all go to their source page count.
> The three documents that get worse are the three multi-sheet ones, 11 pages to 12 - exactly the three
> the 11 Dec run found a month ago, which is what makes the boundary trustworthy rather than lucky.
>
> It is not landed because landing it honestly needs two things this slot had one of. The engine change
> is small - a single-sheet scope on a construct the engine already carries - but the flag as it stands
> is global and rewrites `word/document.xml` on **181 of 244** documents. I measured the 28 that decide
> the page-count question. I did not measure the ~150 that are failing some other check, and a change
> that rewrites those documents' line boxes cannot be called safe without it. An engine commit also
> moves the fingerprint, which makes every one of the 244 verdicts stale (`OWNERSHIP.md` 4b), so
> landing without that measurement would not be "a win waiting for a re-measure" - it would be a tree
> on which no number is true.
>
> The other half of the run is why that win was findable at all, and it is worth more than the patch I
> wrote:
>
> * The 11:56 run's shape-free control was **not a document**. Its `word/document.xml` had an unclosed
> `txbxContent` from a naive `<w:drawing>` strip, Google answered 400, and the run read that as
> `GOOGLEDRIVE_UPLOAD_FROM_URL` failing twice and stopped. Rebuilt properly it renders 1 page against
> HEAD's 2, so the shapes question is answered for the first time - and `gpage.py` now names a
> malformed arm instead of blaming Drive, which is the tool fix this run did land.
> * Ten arms on `401` then showed the surplus sheet is not any single anchor, not the page-relative
> base, not the object's size, and not its population: a clean document took 30 extra anchors and did
> not move. What it is, measured on the exported renders, is **0.5 pt of slack** - page 1 ends at
> 595.5 of 596.0 pt and Google charges a line for the objects it flows inline.
> * And `-Dp2w.debugFlow` gave the mechanical reason five attempts on that row could never fire: the
> engine believes `401`'s page 1 is **4932 of 11904 twips - 41 % full**. Every shave arm gates on
> that number. It is not that the arms were wrong; it is that on this document they were blind.
>
> So: no document became clean this run, and that is the truth. The next run does not have to rediscover
> any of it, and one scoped change plus one full-corpus measurement is what stands between it and seven
> refusals gone.
>
>
>
>
>
>
>
>
>
>
>
>
> # Why nothing moved
>
> Nothing landed, so nothing moved. The honest reason is one measurement, not a shortage of ideas.
>
> The page-count class is Stage A's only work and it has 51 recorded attempts. This run took the one
> arm in it that is already kept (`autoSlack`, `c3cb849af`) and found that its **scope clause is
> arithmetically impossible**, which is why it has closed exactly one document ever:
>
> if (autoRewrote && googleExtraTwSeen > pageBudgetTw
>
> `ctx.googleExtraTw` is reset at the head of every page (`:1473`, `:2017`, `:2234`, `:2387`, `:2594`),
> so this asks for a page where Google's *extra* height exceeds a whole sheet. Over all 15 Google
> refusals the largest per-page excess is 12863 twips against a 16836-twip sheet, and none of the 15
> satisfies it.
>
> Fixing the clause to the honest test its own comment describes — and to the test its sibling arms at
> `:2217` and `:2495` already use — **works**: measured through Drive today, `300_prescription_rx` goes
> 2→1 and `59_landscape_mixed_portrait` 3→2, both exactly `want`. That is 2 of the 15 refusals cleared.
>
> It did not land because the same build rewrites `word/document.xml` on 36 documents and only 4 of
> them are refused. A shave moves text by up to 129 pt, so the price is 32 healthy documents paying a
> displacement nobody asked for. I measured both candidate scopes that could have narrowed it and
> neither separates the two groups:
>
> * pre-shave slack — refused 158-649, healthy 17-2587, complete overlap;
> * source ink-bottom gap — refused 10.0-39.4 pt, healthy 0.0-106.3 pt with 19 healthy below 40 pt.
>
> So the blocker is not a missing idea and not a missing decision. It is that **the docx does not carry
> the information that says which pages Google spills** — `googleExtraTw` over-estimates for healthy
> pages, which is the same conclusion the 13 Dec predictor finding reached from the other side. Landing
> this win needs the 32 healthy documents rendered through `gverify` (the 42 checks), because `gpage`
> returns only a page count and cannot see the displacement it would cause.
>
> A run that wants these two documents should apply
> `PATCHES/14DEC-AUTOSLACK-HONEST-SCOPE-CLEARS-2-REFUSALS-32-COLLATERAL.patch` and pay that measurement.
> It is a 2-document win with a known, bounded, honest price — not a refutation.
>
>
> # Why nothing moved
>
> Nothing landed, so nothing moved. The honest reason is one measurement, not a shortage of ideas.
>
> The page-count class is Stage A's only work and it has 51 recorded attempts. This run took the one
> arm in it that is already kept (`autoSlack`, `c3cb849af`) and found that its **scope clause is
> arithmetically impossible**, which is why it has closed exactly one document ever:
>
> if (autoRewrote && googleExtraTwSeen > pageBudgetTw
>
> `ctx.googleExtraTw` is reset at the head of every page (`:1473`, `:2017`, `:2234`, `:2387`, `:2594`),
> so this asks for a page where Google's *extra* height exceeds a whole sheet. Over all 15 Google
> refusals the largest per-page excess is 12863 twips against a 16836-twip sheet, and none of the 15
> satisfies it.
>
> Fixing the clause to the honest test its own comment describes — and to the test its sibling arms at
> `:2217` and `:2495` already use — **works**: measured through Drive today, `300_prescription_rx` goes
> 2→1 and `59_landscape_mixed_portrait` 3→2, both exactly `want`. That is 2 of the 15 refusals cleared.
>
> It did not land because the same build rewrites `word/document.xml` on 36 documents and only 4 of
> them are refused. A shave moves text by up to 129 pt, so the price is 32 healthy documents paying a
> displacement nobody asked for. I measured both candidate scopes that could have narrowed it and
> neither separates the two groups:
>
> * pre-shave slack — refused 158-649, healthy 17-2587, complete overlap;
> * source ink-bottom gap — refused 10.0-39.4 pt, healthy 0.0-106.3 pt with 19 healthy below 40 pt.
>
> So the blocker is not a missing idea and not a missing decision. It is that **the docx does not carry
> the information that says which pages Google spills** — `googleExtraTw` over-estimates for healthy
> pages, which is the same conclusion the 13 Dec predictor finding reached from the other side. Landing
> this win needs the 32 healthy documents rendered through `gverify` (the 42 checks), because `gpage`
> returns only a page count and cannot see the displacement it would cause.
>
> A run that wants these two documents should apply
> `PATCHES/14DEC-AUTOSLACK-HONEST-SCOPE-CLEARS-2-REFUSALS-32-COLLATERAL.patch` and pay that measurement.
> It is a 2-document win with a known, bounded, honest price — not a refutation.
>
>
> # Why nothing moved
>
> Nothing landed, so nothing moved. The honest reason is one measurement, not a shortage of ideas.
>
> The page-count class is Stage A's only work and it has 51 recorded attempts. This run took the one
> arm in it that is already kept (`autoSlack`, `c3cb849af`) and found that its **scope clause is
> arithmetically impossible**, which is why it has closed exactly one document ever:
>
> if (autoRewrote && googleExtraTwSeen > pageBudgetTw
>
> `ctx.googleExtraTw` is reset at the head of every page (`:1473`, `:2017`, `:2234`, `:2387`, `:2594`),
> so this asks for a page where Google's *extra* height exceeds a whole sheet. Over all 15 Google
> refusals the largest per-page excess is 12863 twips against a 16836-twip sheet, and none of the 15
> satisfies it.
>
> Fixing the clause to the honest test its own comment describes — and to the test its sibling arms at
> `:2217` and `:2495` already use — **works**: measured through Drive today, `300_prescription_rx` goes
> 2→1 and `59_landscape_mixed_portrait` 3→2, both exactly `want`. That is 2 of the 15 refusals cleared.
>
> It did not land because the same build rewrites `word/document.xml` on 36 documents and only 4 of
> them are refused. A shave moves text by up to 129 pt, so the price is 32 healthy documents paying a
> displacement nobody asked for. I measured both candidate scopes that could have narrowed it and
> neither separates the two groups:
>
> * pre-shave slack — refused 158-649, healthy 17-2587, complete overlap;
> * source ink-bottom gap — refused 10.0-39.4 pt, healthy 0.0-106.3 pt with 19 healthy below 40 pt.
>
> So the blocker is not a missing idea and not a missing decision. It is that **the docx does not carry
> the information that says which pages Google spills** — `googleExtraTw` over-estimates for healthy
> pages, which is the same conclusion the 13 Dec predictor finding reached from the other side. Landing
> this win needs the 32 healthy documents rendered through `gverify` (the 42 checks), because `gpage`
> returns only a page count and cannot see the displacement it would cause.
>
> A run that wants these two documents should apply
> `PATCHES/14DEC-AUTOSLACK-HONEST-SCOPE-CLEARS-2-REFUSALS-32-COLLATERAL.patch` and pay that measurement.
> It is a 2-document win with a known, bounded, honest price — not a refutation.
>
>
>
> Accounts share 3% of their significant words - a different account (the cut is 50%).
>
> Accounts share 94% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 92% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 21% of their significant words - a different account (the cut is 50%).
>
> Accounts share 16% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **4.7 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pageisolate-ink-01` | which component of the one-sheet arm causes the eq-m | 15:01 | - | - |
| `pageper-line-drift-01` | is the auto box's pitch drift one ratio per document | 15:01 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 13:55 → 15:03 · 1h 08m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 228 |
| Longest silence | **6.5 min** — from 14:46:52, after `corpus-slice: 20 of 201 converted` |
| Silences over 2 min | 5 |
| Time with no tool call | **22 min of 68 = 33%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `##` |
| build - compiling the engine | **13 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **42 min** | `##############` |
| other - not attributed to a tool | **3 min** | `#` |

The unattributed row is 11 distinct beat(s) that matched no phase. They said:

- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 195 to go`
- `score-slice: slice 1 starting, 157 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 232 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 16, LibreOffice refused 7. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
