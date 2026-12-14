# P2W Fixer - Run Report

**14 Dec 2026 · slot 11:56 → running IST · 41 min**

## Stage

**Stage A.** Both refusal counts are above zero, so `[page-count]` is the only kind of row this run
could take: **Google refused 15**, **LibreOffice refused 6**. No new class was started, and
`classpick.py` refused one anyway (`PENDING FIRST`). Both counts read on `ee5a5b45773ee07f`, the
engine in the tree (`google 244 of 244, libreoffice 244 of 244`).

| | |
|---|---:|
| **Documents clean in Google** | **13** of 244 |
| Documents clean in LibreOffice | **66** clean, of the 229 pairs measured |
| Google refused (page count) | **15** |
| LibreOffice refused (page count) | **6** |
| Pending rows | **235** |

## Patches in hand

**One patch saved, none landed.**
`PATCHES/14DEC-AUTOSLACK-HONEST-SCOPE-CLEARS-2-REFUSALS-32-COLLATERAL.patch` clears 2 Google
refusals and rewrites 32 healthy documents; it is refused on blast radius, not on measurement.
`app/` was reverted whole and rebuilt, so no measurement was invalidated.

## Attempt 1: the `autoSlack` scope clause is arithmetically impossible

The kept arm `c3cb849af` gates on `autoRewrote && googleExtraTwSeen > pageBudgetTw`, but
`ctx.googleExtraTw` is reset at the head of **every page** (`:1473`, `:2017`, `:2234`, `:2387`,
`:2594`), so the clause asks for a page on which Google lays more *extra* height than a whole sheet
is tall. Measured with `-Dp2w.debugBudget=1` over all 15 Google refusals: the largest per-page excess
is **12863 twips** against a 16836-twip sheet and **not one of the 15 satisfies it** - which is why
this arm has closed exactly one document in its life. The block's own comment describes
`autoRewrote && slack < 1531`; the code adds a clause the comment never mentions.

The honest test - the one its siblings `:2217` and `:2495` already use - **works**. Measured in Google
today (`gpage.py`, releases `p2w-sf-14dec` and `p2w-se-14dec`, unique suffixes, nothing reused):

| document | want | HEAD | floor target | extra target |
|---|---:|---:|---:|---:|
| 300_prescription_rx | 1 | 2 | 2 | **1 - CLEARED** |
| 59_landscape_mixed_portrait | 2 | 3 | **2 - CLEARED** | **2 - CLEARED** |
| 330_cad_drawing_sheet | 1 | 2 | 2 | 2 |
| price-list-right-aligned-amounts | 1 | 2 | 2 | 2 |

That clears **2 of the 15**, and for the first time in this class shows the constant was the binding
constraint rather than the mechanism: the floor target leaves `300` at 2 pages because its own excess
(2751) is larger than `GOOGLE_UNDERCOUNT_TW` (1531).

**Why it is not landed.** The same build changes `word/document.xml` on **36 documents**; only **4**
are refused and **32 are healthy**, and a shave moves text by up to 129 pt. Two candidate scopes were
measured and neither separates the groups: pre-shave slack is 158-649 for the refused against
17-2587 for the healthy (complete overlap), and the source ink-bottom gap is 10.0-39.4 pt for the
refused against 0.0-106.3 pt for the healthy with **19 healthy below 40 pt**.

## Attempt 2: `401`'s blank sheet is neither the trailing anchor paragraph nor height

Moved all **21 anchored shapes** out of `401_trifold_brochure`'s trailing paragraph into paragraph 1,
rebuilt the zip, rendered through Drive (`p2w-mv-14dec`). **Still 2 pages, and page 2 is completely
empty** (0 chars, 0 images, only Google's white background). Page 1 then carries all 342 characters
and all 21 images with text ending at **351.4 of 596.0 pt** - 245 pt of slack.

So the second sheet is not a trailing-anchor effect and not a height overflow. This **refutes** the
`27 x ~22 pt = 594 pt` arithmetic that this run's research agents supported, and the finding file now
carries a correction section saying so. Remaining untested candidates: page-size rounding (`w:pgSz`
841.9x595.3 pt against Google's own 842.2x595.5 pt page), zero margins, and the full-page panel box
`offY=0 ext=(3564000,7560000)` EMU against a 7,569,200 EMU page - 310 EMU inside.

A **shape-free control** was built and published (`p2w-ns-14dec`, asset reachable, HTTP 200) but
`GOOGLEDRIVE_UPLOAD_FROM_URL` failed twice, so whether the shapes are necessary at all is
**unmeasured**. That is the first test the next run should run.

**0 rows closed.** Two attempts recorded, both `reverted`.

## What the two agents established

**Agent A**, from the Docs API and Google's release notes: **Google Docs has no absolute line height
at all**. `ParagraphStyle.lineSpacing` is *"a percentage of normal"*, and since Sep 2020 "normal" is
derived from the **font**. So `w:line="1" w:lineRule="exact"` - the construct this engine relies on
for every line it positions - has **no faithful representation in a Google Doc**. LibreOffice, by
contrast, honours exact spacing 1:1 down to 0.10 pt (measured, body and cells, 8/12/20/40 pt), so this
repo's recorded "LO clamps to 1.0-2.4 pt" is a **UI dialog artefact**, not a layout clamp.

**Agent B**: a floating object travels with its anchor paragraph, and the Docs API has **no
page-relative positioning base** - so `wp:positionV relativeFrom="page"` cannot be represented either.

Agent A's finding stands and is the most useful thing this run bought: it explains why an engine that
positions every line with a sub-point exact line box cannot be laid the same way by Google. Agent B's
premise was then **refuted by Attempt 2** - moving the anchor paragraph changed nothing.

## What remains

14 Google refusals and 6 LibreOffice refusals before Stage A ends and the 235-row pending list becomes
the work. The next run should not re-derive either attempt above. The cheapest open test is the
shape-free control on `401`; the highest-value landable work is the `autoSlack` patch, which needs the
32 healthy documents rendered through `gverify` (the 42 checks) rather than `gpage`.

---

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
| **Self-check** | **5 disagreement(s)** - restamped rows: 243 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (49 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (164 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-113.25%** — mean 6.71 → 14.32 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newspaper-2col-fullwidth-headline, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **229** re-measured on this engine - **0** of the 229 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **15** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `page-count:401_trifold_brochure` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 12:25 | **reverted** | 0/None | AUTOSLACK HONEST SCOPE - 2 REFUSALS CLEARED IN GOOGLE, 32 HEALTHY DOCUMENTS REWRITTEN, NOT LANDED. Defect found and measured: the kept autoSlack arm (c3cb849af) gates on 'googleExtraTwSeen > pageBudge |
| 12:37 | **reverted** | 0/None | TRAILING ANCHOR PARAGRAPH REFUTED AS THE CAUSE OF 401's BLANK SECOND SHEET. Moved all 21 anchored shapes out of the trailing paragraph and into paragraph 1 on the HEAD docx, rebuilt the zip, rendered |

## Why nothing moved, in this run's own words

> # Why nothing moved
>
> Nothing landed, so nothing moved. The honest reason is one measurement, not a shortage of ideas.
>
> The page-count class is Stage A's only work and it has 51 recorded attempts. This run took the one
> arm in it that is already kept (`autoSlack`, `c3cb849af`) and found that its **scope clause is
> arithmetically impossible**, which is why it has closed exactly one document ever:
>
>     if (autoRewrote && googleExtraTwSeen > pageBudgetTw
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

### The run before this one said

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

Accounts share 92% of their significant words - **the same blocker, named twice** (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2.1 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pageA-02` | external research: how Google Docs represents w:line | 12:34 | - | - |
| `pageB-01` | external research: why a trailing anchor-only paragr | 12:34 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 11:56 → running · 41 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 99 |
| Longest silence | **7.0 min** — from 12:27:34, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **20 min of 40 = 50%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `####` |
| build - compiling the engine | **16 min** | `##########` |
| measure or build - a conversion, screen or compile writes no beacon | **11 min** | `#######` |
| record - attempt, handoff, class rows | **2 min** | `#` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `stage A: arming 401_trifold_brochure blank sheet, locating the anchor emitter`
- `page-count:300_prescription_rx -> reverted`
- `page-count:401_trifold_brochure -> reverted`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 235 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 16, LibreOffice refused 7. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
