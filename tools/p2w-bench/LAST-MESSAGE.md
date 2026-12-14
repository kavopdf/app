# P2W Fixer - Run Report

**14 Dec 2026 · slot 09:01 → running IST · 51 min**

> **newsletter-3col-header-footer** improved — 90.37 → 6.31. Corpus ratchet clean across 244 documents.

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
| **Self-check** | **5 disagreement(s)** - .txt age: measured 26.5 h ago vs nothing re-measures it on a schedule; restamped rows: 243 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (46 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **1** — 2 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-113.25%** — mean 6.71 → 14.32 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newspaper-2col-fullwidth-headline, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **229** re-measured on this engine - **0** of the 229 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **15** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 09:42 | **reverted** | None/None |  |
| 09:44 | **kept** | 1/244 | autoSlack arm (c3cb849af): the auto-rewritten page shaves the last of its slack to GOOGLE_UNDERCOUNT_TW out of ONE body gap, scoped to googleExtraTwSeen>pageBudgetTw. newsletter-3col-header-footer Goo |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
> # Why nothing moved, in this run's own words
>
> Nothing moved because the one change I made does exactly what it was asked to do and still is not
> good enough — and because the first explanation I wrote for what was left over was wrong, and I only
> found that out by auditing it.
>
> The row was `page-count:363_warranty_card`. The only unmeasured lead in the repository was the one the
> 13 Dec finding named and left: a page-first signal that is true on **both** flow paths, because
> `DocxWriter.java:6497` cleared `ctx.newPage` before the `spacing(...)` call 30 lines below that reads
> it. I built it. It works — the 6.7 pt per-page baseline offset the arm was refused for is gone
> (`-6.70` → `-0.10` on `script-devanagari-heavy-08`, measured line by line in LibreOffice), and
> reverting only those two lines puts it straight back, so the fix is the load-bearing line.
>
> It did not land because the arm still costs LibreOffice ink on five documents, and
> `gst-invoice-horizontal-rules-only` costs the most: **0.38 → 30.40** on `share5`. A document HEAD
> renders almost perfectly, with 30 % of its ink displaced. `regress.py --check` refuses that and it is
> right to.
>
> **Then I wrote down the wrong reason.** I said the residual was per-line growth from
> `max(face's natural box, w:line)`. A second agent audited that against the repo's own numbers and
> broke it in one line: the y-deltas I had measured are at most **0.5 pt**, the ink instrument counts a
> pixel as displaced at **2.40 pt**, so the geometry I measured cannot be the cause of `share5` 1.69 →
> 5.58. The two numbers describe different things and I had put one on the other. On three of the four
> Indic documents there is no line-level measurement anywhere in the repository — only the two I diffed.
>
> The audit proposed a specific mechanism: `naturalEm(face)` was reading `runs.get(0).font`, the first
> run's face, so a paragraph mixing a Latin run with a Noto Indic run was guarded at 1.164–1.277 em where
> the reader lays 1.555. That is a real defect — a line box is the max over its runs, so its floor must
> be the max over its runs — and I fixed it. **Measured, it changes nothing:** six documents, identical
> `share5` to the digit with the first-run guard and with the tallest-face guard. So that was not the
> load-bearing term either.
>
> What does stand, measured: `atLeastCells()` must be **true** (5.58 with cells in, 12.10 with them
> out); the lead `0.4 × naturalEm × size` is right for Noto (6.70 pt at 11 pt) and three times too big
> for Liberation Sans (≈1.30 pt at 8.5 pt), read off a `-Dp2w.atleastDescent=0` build; and
> `gst-invoice-horizontal-rules-only` reads **30.40 in four different builds**, so nothing I tried
> touches the document that decides whether this arm can ever land.
>
> So the next attempt is not another arm and not another constant. It is one line-level diff per
> document, on the four Indic faces plus `gst-invoice-horizontal-rules-only`, of the arm against HEAD —
> the same instrument that found the 6.7 pt offset, run on the five documents nobody has run it on.
> Every claim about *why* the ink moves has so far been made without that diff, and two of them have now
> been refuted by it. That is written into the finding and into the handoff, so the next run starts from
> the diff instead of from a story.
>
> I did not take a second arm, because every remaining mechanism in this class already has a measured
> refutation behind it, and a run that spends its slot re-deriving a refutation has moved nothing twice.
>
>
> # Why nothing moved, in this run's own words
>
> Nothing moved because the one change I made does exactly what it was asked to do and still is not
> good enough, and I can say that with a number instead of an opinion.
>
> The row was `page-count:363_warranty_card`. The only unmeasured lead in the repository was the one the
> 13 Dec finding named and left: a page-first signal that is true on **both** flow paths, because
> `DocxWriter.java:6497` cleared `ctx.newPage` before the `spacing(...)` call 30 lines below that reads
> it. I built it. It works — the 6.7 pt per-page baseline offset the arm was refused for is gone
> (`-6.70` → `-0.10` on `script-devanagari-heavy-08`, measured line by line in LibreOffice), and
> reverting only those two lines puts it straight back, so the fix is the load-bearing line.
>
> It did not land because the arm still costs LibreOffice ink on six documents, and
> `gst-invoice-horizontal-rules-only` costs the most: **0.38 → 30.40** on `share5`. A document HEAD
> renders almost perfectly, with 30 % of its ink displaced. `regress.py --check` refuses that and it is
> right to.
>
> The diagnosis is a number, not a guess. Rebuilding with `-Dp2w.atleastDescent=0` and diffing every
> line again reads the descent the reader applies straight off the shift: **6.70 pt at 11 pt for Noto
> Serif Devanagari** (0.609 em) against **≈1.30 pt at 8.5 pt for Liberation Sans** (0.153 em). The lead
> is `0.4 × naturalEm × size`, which is 0.392 of the natural box for the Indic face and 0.131 for the
> Latin one. **The descent share is not a constant of the construct**, so one constant cannot serve
> both, and the Indic face is the one the 13 Dec finding measured.
>
> So the next attempt is not another arm. It is four documents and eight LibreOffice renders: read `D`
> off the first line's shift per face family at two sizes, and replace `ATLEAST_DESCENT_EM` with a
> per-family table the way `naturalEm` already is. That is cheap and it is written down in
> `FINDINGS/ATLEAST-LEAD-FIRES-ON-BOTH-PATHS-THE-OFFSET-IS-GONE-AND-THE-LEAD-IS-NOT-ONE-CONSTANT-14DEC-fixer.md`.
>
> Two other things this run proved and did not have to:
>
> - The saved 13 Dec patch **does not build alone** — it calls `PdfToWord.FACE_LINE_EM`, which a
> different patch adds. A patch that cannot build is a patch the next run cannot use; the combined
> one is saved.
> - The `.txt` gate **fails on pristine HEAD**, with three denominator-drift rows. I stashed the tree
> and ran it again on a clean `a8562a56b` to prove it rather than reason about it. It is stale against
> the tree's txt engine. I did not touch it, because silencing it is the one thing I must not do.
>
> I did not take a second attempt on a different mechanism, because every remaining one in this class
> has been refuted with a number already, and a run that spends its slot re-deriving a refutation has
> moved nothing twice.
>
>
> **STAGE A is the only work.** Google refused 16, LibreOffice refused 7 — both above zero — so every
> row I was allowed to take was a `[page-count]` row, and that is all I took.
>
> **The gate defect I fixed (`b2a058416`).** `regress.py` scored a page-count refusal on **neither**
> side. Both `google_failed_committed()` and `google_failed_now()` did `if status == page_count_refused:
> continue`, so a refused document had no `g_before` entry — and the LibreOffice allowance is guarded by
> `if _c is None or _d not in g_after or _d not in g_before: _kept.append(it)`, where `_d not in
> g_before` is **always true** for a document refused at HEAD. A document that stopped being refused,
> the one transition Stage A exists to produce, could never have its LibreOffice movement weighed
> against the Google improvement it had just made. Its LibreOffice regression was unconditional.
>
> `FINDINGS/10DEC-THE-PAGE-COUNT-FIX-WORKS-IN-GOOGLE-AND-THE-GATE-CANNOT-LET-IT-LAND-fixer.md`
> measured 7 of 8 documents going 2 pages to 1 in Google, losing no check, and could not be committed
> for this reason alone. That run wrote the rule down and left it, calling it the owner's call.
> `OWNERSHIP.md` says the owner is this cron and that "a person has to decide" is not an outcome, so I
> decided it on the evidence. `refused_fails()` now counts a refused document as failing all 47 checks
> — the largest `total` the instrument offers, read from the store, never assumed.
>
> It is a false negative fixed, not a guard loosened. Measured → refused is now caught **twice**,
> because the sentinel also enters the Google-regression clause; refused → measured is the only thing
> that became visible. `regress.py --check` prints the same verdict, line for line, as it did at HEAD
> before the change, so the fix is inert until a transition happens.
>
> **The engine arm was built and it refuted itself.** `FIXER-BRIEF` names "the body-gap one" as the next
> attempt on this class: `DocxWriter`'s BODYGAP arm computes `judgedSlackTw = pageBudgetTw - (writtenTw
> + googleExtraTwSeen)` and omits `cellUnpaidTw`, so it reads slack on a page that is over, and its
> `judgedSlackTw >= 0` guard refuses every page that is genuinely over. I added the term and dropped the
> guard, built clean (engine `4d490350586c8552`), and converted all 244. Then I reverted `app/`, rebuilt
> (engine `a8562a56bb5e7cb3`) and converted all 244 again **on the same pod** as a clean HEAD control,
> and diffed `word/document.xml` md5 across the corpus.
>
> **17 of 244 bodies changed, and 0 of the 17 is a Google page-count refusal.** The arm touches none of
> the 16 refusals and moves bytes on 17 documents Google already measures as OK. It buys nothing and
> risks 17 healthy documents, so it was reverted whole and `app/` is back on HEAD.
>
> **The auto line-rule arm was measured too, and refuted as a default.** `P2W_PROPS='-Dp2w.lineRule=auto
> -Dp2w.autoEm=1.18'`, same method: **235 of 244** bodies changed and **219 of the 235** are documents
> Google does not refuse. It does reach all 16 refusals, so the 12 Dec result is not contradicted — but as
> a corpus default it rewrites the line boxes of 219 healthy documents, which is displacement bought for
> no page. It can only land scoped to the pages the engine's own model says overflow, the way
> `6fc88ecea` scoped the auto line box.
>
> **The second fix, and it is the pipeline's own (`119a41c29`).** `skip.py --reset` set `ATTEMPTS.json`'s
> `attempts` to 0 and dropped `why`. When it parked `00_page_count` and I reset it, 45 recorded attempts
> read as 0. The tally is evidence — `attempt.py` parks a class at `MAX_ATTEMPTS`, and the brief's
> "each attempt a different approach" rule is about that number — so a reset was quietly rewriting
> history. A reset now lifts the skip and keeps the tally; it prints `46 attempt(s) kept/3`.
>
> **Rows closed: zero.** The honest number, and I am not dressing it up. Both fixes remove walls; neither
> takes a document out of the class. Google is still 16 refused.
>
> Two arms are already measured and still unlanded; both are named in `PAGECOUNT-ARMS-LEDGER.md`, which
> I built this run from the 767 findings so no later run has to rediscover them:
>
> 1. **The foot band as a real footer part, V5 — already landed, not pending.** The ledger called this
> "the largest lever, blocked only by `google-safe`, applies clean to HEAD". Both halves are wrong.
> `git apply --check` fails at `DocxWriter.java:1085` and `--3way` leaves 4 conflicts, because the
> patch's own added method — `private static String footPart(String xml, int pageHeightTw, Ctx ctx)` —
> is **already at HEAD :2697**, together with `w:footerReference` :2793 and `hasFlowText()` :2867,
> which the patch does not have and which is the better guard. The refusal count corroborates it:
> **52 on 10 Dec, 16 today.** That fall is this arm working. Do not spend a slot rebasing it.
> 2. **`-Dp2w.lineRule=auto -Dp2w.autoEm=1.18` scoped to single-sheet sources** — 10 cleared, 9
> unchanged, 3 worse, and the 3 worse are exactly the multi-sheet forms the same finding says to
> exclude. Six of today's sixteen are among the ten that cleared.
>
> **A defect I found and did not paper over.** `regress-txt-gate.sh` fails on this tree, and it fails
> identically at HEAD with my change stashed — 244 compared, 3 flagged, and every flagged reason carries
> verdict `pass` → `pass`. The `source` population moved on an **unchanged** input PDF (18→17, 532→527,
> 10→8), so the source-side line reader is not reproducible between runs. The gate is red at HEAD for a
> reason that is not "a document got worse". I did not re-record the baseline: moving a goalpost to make
> a gate green is the failure this pipeline exists to refuse.
>
> The clock: `round.py` inherited a dead record (`recovered a dead fixer claim: it started 06:22`) and
> restamped the start, so the minute count above understates this slot. That is
> `FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`, still open.
>
> Accounts share 15% of their significant words - a different account (the cut is 50%).
>
> Accounts share 26% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **26.5 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 09:01 → running · 51 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 26 |
| Longest silence | **3.8 min** — from 09:38:05, after `corpus-slice: 10 of 49 converted` |
| Silences over 2 min | 1 |
| Time with no tool call | **3 min of 8 = 47%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#####` |
| build - compiling the engine | **5 min** | `###############` |
| other - not attributed to a tool | **0 min** | `##` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `landed the autoSlack arm: Google 16->15, LO 7->6; committing stores and finding`
- `00_page_count -> kept`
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

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

---

## The stage, and the two numbers that decide it

**STAGE A.** Both refusal counts are above zero, so `[page-count]` is the only row kind in scope.
Read from `pagecount.py` on the engine in the tree (`5ac247dca2dbd267`):

| | at the start of this run | at the end |
|---|---:|---:|
| **Google refused** (primary) | 16 | **15** |
| **LibreOffice refused** (secondary) | 7 | **6** |

`pagecount.py` now prints: *Google refused 15, LibreOffice refused 6, refused by both 3,
Google-only 12.*

## Clean count, both renderers, Google first

| | |
|---|---:|
| **Clean in Google** (`gverify.py --report`) | **13** of 244 |
| **Clean in LibreOffice** (`gverify.py --matrix`) | **66** documents pass every check offered, out of the 229 scored pairs |
| Verified on the engine in the tree | google 244 of 244, libreoffice 244 of 244 |

## The patch, and that it landed

`c3cb849af` — *page-count: the auto-rewritten page pays the last of its slack out of ONE body gap.*
Pushed. `regress.py --check --only docx` → **PASS**; `google-leg : all 244 results carry the engine
in the tree`. `benchmarks/gate.py` re-measured the corpus on this engine → *"OK: no regressions
against baseline"*.

`babd4d8de` — the 487 verdicts carried onto the new engine on the byte proof
(`grestamp.py --prove`: unchanged 243, changed 1, missing 0), plus the LibreOffice half
`grestamp.py` did not know existed.

## The row that closed

`page-count:newsletter-3col-header-footer` — **closed, kept.** Google 2 → 1, LibreOffice 2 → 1,
share@5 90.37 → 6.31, invent5 49.91 → 4.83, text_recall 97.36 → 100.

## The attempts, and what each one measured

| # | on which row | what it measured | outcome |
|--:|---|---|---|
| 1 | `page-count:eq-matrix-05` | the 13 Dec body-gap lead: the document's largest `w:before` is **1469** twips and the arm needs **1606** | **dead** — a measured zero, not the next attempt |
| 2 | `page-count:*`, broad | shave every auto-rewritten page from its slack to `GOOGLE_UNDERCOUNT_TW` out of one body gap. 29 of 244 `document.xml` changed, 7 pushed through Drive | **refused** — cleared 1 of 7; on the other six it only moved ink (`300_prescription_rx` share@5 0.35 → 4.76, `59_landscape` 0.01 → 14.67), both still refused |
| 3 | `page-count:newsletter-3col-header-footer`, narrow | same shave, scoped to `googleExtraTwSeen > pageBudgetTw` — the page the exact model is catastrophically wrong about. 1 of 244 changed | **kept** |

## The probe that changes what the next run does

A probe, run after the arm landed and NOT landed: two inert engine properties asked how much slack
the six pages the rewrite lands at 158–649 twips would actually need. At a 4000-twip target, two
more documents **cleared through Drive** — `300_prescription_rx` 2 → 1 pages (source 1) and
`59_landscape_mixed_portrait` 3 → 2 (source 2), both refused at 1531. The cost, on the LibreOffice
leg, is **none**: share@5 4.76 and 14.67 on both documents at both depths, identical to three
significant figures, because the gap shaved sits below the last content line.

It is not landed because the same probe over the full corpus changes **50 of 244** documents and
48 of those are not Google-refused. `GOOGLE_UNDERCOUNT_TW = 1531` is not one boundary — that is now
a measured fact, not a hypothesis, and the scope for a deeper shave has to come from the refusal
list rather than from a threshold.

## What remains

**Google 15, LibreOffice 6.** Six of the remaining Google refusals land at 15305–16700 twips after a
full shave and Google still spills: `newsletter-3col-header-footer` cleared at 15305 and
`300_prescription_rx` did not at the same height. `GOOGLE_UNDERCOUNT_TW` is not one constant across
documents — that is the next thing to measure, not a threshold to widen. `bus-timetable` sits at
13935 of 16836 and still spills, so that one is not height at all.

`regress-txt-gate.sh` still fails on 3 documents. Every `.txt` this run produced is byte-identical
to the HEAD build's — 0 of 244 differ — and `RANKING-TXT.csv` is unmodified from HEAD, so the gate
reads the same inputs it read on HEAD. It failed before this run and it is still open.

## How the run was spent

60 minutes. The JDK was gone on a fresh pod and was restored from Adoptium. Then: read the code,
measured all 16 refusals with `-Dp2w.debugBudget=1`, built the broad arm, measured it on the full
corpus and through Drive, refused it on its own evidence, built the narrow one, measured it on the
full corpus and on both renderers twice, landed it, re-measured the corpus for the table, and
carried 487 verdicts onto the new engine on a byte proof.
