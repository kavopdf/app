# P2W Fixer - Run Report

**14 Dec 2026 · slot 06:58 → running IST · 11 min**

## Stage

**STAGE A.** Both refusal counts that decide it are above zero, so no other kind of row is allowed.

| | refused | pass every check offered |
|---|---:|---:|
| **Google (primary)** | **16** of 244 | **13** — 228 scored |
| **LibreOffice (secondary)** | **7** of 244 | **66** — 228 scored |

Google first, always: 12 of the 16 Google refusals have a LibreOffice page count that matches the
source, so LibreOffice is not the renderer failing there.

## Patch in hand

**One, and it landed: `b2a058416`** — `tools/p2w-bench/regress.py`, the gate that could not score a
page-count refusal on either side. What it is, why it was a false negative and not a loosened guard,
and the four legs of its proof are in the section below, in this run's own words.

| leg | result |
|---|---|
| `refused_class_test.py` (new, committed) | **11** checks, PASS |
| `regress.py --check` | **PASS**, line-for-line identical to HEAD before the change |
| `gate_debt_test.py` | **13 of 13** |
| `regress-txt-gate.sh` | **FAILS — and failed identically at HEAD with the change stashed** |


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
| **Self-check** | **4 disagreement(s)** - .txt age: measured 23.8 h ago vs nothing re-measures it on a schedule; restamped rows: 239 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (44 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.41%** — mean 6.71 → 14.66 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **228** re-measured on this engine - **0** of the 228 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **16** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:07 | **lead** | 0/None | GATE FIX, NOT A DOCUMENT FIX - moved 0 by design. regress.py scored a page_count_refused document on NEITHER side of its comparison, so refused->measured (the transition Stage A exists to produce) had |

## Why nothing moved, in this run's own words

> **STAGE A is the only work, and the change this run could carry all the way to a verified commit
> was the gate, not a document.** Google refused 16, LibreOffice refused 7 — both above zero — so
> every row I was allowed to take was a `[page-count]` row, and that is all I took.
>
> The defect I fixed: `regress.py` scored a page-count refusal on **neither** side. Both
> `google_failed_committed()` and `google_failed_now()` did `if status == page_count_refused:
> continue`, so a refused document had no `g_before` entry — and the LibreOffice allowance is guarded
> by `if _c is None or _d not in g_after or _d not in g_before: _kept.append(it)`, where
> `_d not in g_before` is **always true** for a document refused at HEAD. So a document that stopped
> being refused, the one transition Stage A exists to produce, could never have its LibreOffice
> movement weighed against the Google improvement it had just made. Its LibreOffice regression was
> unconditional.
>
> `FINDINGS/10DEC-THE-PAGE-COUNT-FIX-WORKS-IN-GOOGLE-AND-THE-GATE-CANNOT-LET-IT-LAND-fixer.md`
> measured 7 of 8 documents going 2 pages to 1 in Google, losing no check, and could not be committed
> for this reason alone. That run wrote the rule down and left it, calling it the owner's call.
> `OWNERSHIP.md` says the owner is this cron, and that "a person has to decide" is not an outcome. So
> I decided it on the evidence, and `refused_fails()` now counts a refused document as failing all 47
> checks — the largest `total` the instrument offers, read from the store and not assumed.
>
> It is a false negative fixed, not a guard loosened. Measured → refused is now caught **twice**,
> because the sentinel also enters the Google-regression clause; refused → measured is the only thing
> that became visible. `regress.py --check` prints the same verdict, line for line, as it did at HEAD
> before the change, so the fix is inert until a transition happens.
>
> **Rows closed: zero.** That is the honest number and I am not dressing it up. The change removes the
> wall in front of the class; it takes no document out of it. Google is still 16 refused.
>
> Why no engine arm: there is no JDK in this image, so a build has to fetch one, and a full-corpus
> convert plus a LibreOffice leg costs what was left of the slot. I will not commit an engine change
> whose full-corpus `regress.py --check` I have not watched pass, so I did not start one.
>
> Two arms are already measured and still unlanded; both are named in `PAGECOUNT-ARMS-LEDGER.md`,
> which I built this run from the 767 findings so no later run has to rediscover them:
>
> 1. **The foot band as a real footer part, V5** — 20 of 52 refusals closed, 12 documents pass all 42
>    checks, LibreOffice moves on only 2 of 85. Blocked **only** by `google-safe`, a certification gap,
>    not a measurement of harm. Its patch applies clean to HEAD. This is the largest lever in the repo.
> 2. **`-Dp2w.lineRule=auto -Dp2w.autoEm=1.18` scoped to single-sheet sources** — 10 cleared, 9
>    unchanged, 3 worse, and the 3 worse are exactly the multi-sheet forms the same finding says to
>    exclude. Six of today's sixteen are among the ten that cleared.
>
> And one defect I found and did **not** paper over: `regress-txt-gate.sh` fails on this tree, and it
> fails identically at HEAD with my change stashed — 244 compared, 3 regressed, where the three rows
> are population-count moves with the verdict `pass` on both sides. The metric's denominator shrank;
> the text did not get worse. I did not re-record the baseline, because moving a goalpost to make a
> gate green is the failure this pipeline exists to refuse. The next run owns it.
>
> The clock: `round.py` inherited a dead record (`recovered a dead fixer claim: it started 06:22`) and
> restamped the start, so the minute count above understates this slot. That is
> `FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`, still open.

### The run before this one said

> The arm was the even-shave one, and its own corpus diff refuted it before a single render could
> flatter it. `DocxWriter` already pays a page's Google overrun out of its gaps evenly, capped at 60 pt
> (`EVEN_SHAVE_MAX_TW = 1200`), and it was gated on `carriesRtlText(pg)` - a property the two
> `tail-spill` documents in the 13 Dec refusal map do not have. I removed the gate and kept the arm's
> own three scopes.
>
> Built, converted 244 of 244, and the content diff said: **26 of 244 `word/document.xml` changed, and
> neither `300_prescription_rx` nor `newsletter-3col-header-footer` is among them.** The arm does not
> fire on either document it was written for, because on both the page already overruns the writer's
> own model and the squeeze owns it, so this arm never sees a `googleOverTw` on a page the model says
> fits.
>
> It did change six refusals, so I spent the renders: **`59_landscape_mixed_portrait` 3 -> 2 pages,
> its source**; 041122 12, Fillable 12, Prakashan 13, 330 2, price-list-right 2, all unchanged. One
> Google page, bought with twenty non-refused documents' bytes moved and not measured. That is
> displacement bought for one page, which `OWNERSHIP.md` §5 forbids, so the change was reverted whole
> and the corpus rebuilt on `a8562a56bb5e7cb3`.
>
> The next arm is the same shave scoped to the LAST source page - an overrun with another page after
> it costs nothing, and `59` cleared because its surplus was on its last page.

Accounts share 12% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **23.8 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 06:58 → running · 11 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 26 |
| Longest silence | **6.3 min** — from 06:59:33, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **6 min of 8 = 73%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **6 min** | `################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 238 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 16, LibreOffice refused 7. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
