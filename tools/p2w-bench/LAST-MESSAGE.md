# P2W Fixer - Run Report

**22 Dec 2026 · slot 03:05 → running IST · 44 min**

**STAGE B. Refusals are zero on both renderers, so the work is the pending list, and the run took its
first row.** Google refused **0 of 244**, LibreOffice refused **0 of 244**. Pending is **178** rows.
No patch landed: the one this run built is refuted on the page count, and the numbers are below.

## The two counts that decide the stage

| | Google (primary) | LibreOffice (secondary) |
|---|---:|---:|
| Documents refused (page count) | **0** of 244 | **0** of 244 |
| Documents clean - pass every check offered | **21** of 244 | **70** of 244 |

Google is the number that matters and it is the low one: 49 documents that LibreOffice calls clean
Google does not. Nothing about that changed this run.

## Progress

| Check-instances passing | **9785** of 10637 (92.0%) on 244 documents |
| Check-instances still failing | **852** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 154 restamped row(s): 154 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-18T08:55:19 (85 h ago); gate watermark: 26 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Patches in hand: one, and it did not land

**Rows closed: 0. Attempts: 1 — row 1, `regression:041122-Account_Opening_Form`, now 4 of 5.**

The attempt found a defect no earlier run had named: **the document's whole body is emitted at 1 pt.**
1174 of 1174 text runs carry `w:sz="2"`. Corpus-wide that is exactly **2 documents of 244** — the two
Account Opening Forms — while every other document's dominant size is 6.5 to 11 pt.

The cause is measured with a debug print on the real PDF, not inferred from the code:

```
fs=1.0  inPt=6.0  trmY=6.0  sizePt=6.0  size=1.0
```

The page sets `Tf 1.0` and carries the drawn size in the text matrix. `getFontSize()` returns the raw
Tf operand, 1.0; `getYScale()` returns the true 6.0. The emitted `w:sz` comes from `g.size`, so the
runs are written at 1 pt while the layout model is already at 6 pt.

The arm was `g.size` from `tp.getYScale()`. It fixes the body — the form goes 26 to 27 on LibreOffice
and clears `10_font_sizes`, `23_line_pitch`, `25_invisible_text`, `34a_span_size_match`,
`42_justification_edges` — and it **renders 11 pages against a source of 9**. HEAD renders 9, the
source is 9. That single number decides it.

That is why it cannot land. HEAD renders this document at exactly 9 pages *because* 1 pt glyphs fit
inside a 6 pt layout model; draw them at the size the page names and the document runs two pages long.
A new page-count refusal on the primary renderer, on the document the row exists for. Stage A forbids
it and `regress.py` refuses it by name. The narrow version that skips the `Tf=1.0` case is no better:
of the **17** documents whose `word/document.xml` the change moves, **11 are verdict-identical, 0 get
better and 6 get worse**. Nothing improved.

Full corpus, not a sample: 17 of 244 changed, **227 byte-identical** and therefore unable to move
under any renderer.

**And a correction worth more than the arm.** The first pass reported 5 documents better — including
`Prakashan_Print_Fidelity_Handbook` at 24 to 37 — because the HEAD leg and the arm leg were rendered by
two different `soffice` invocations. Re-rendering both legs through one identical invocation erased
every one of those wins. They are withdrawn in the finding. The page-count refutation is unaffected and
reproduces on the clean instrument.

## What the next run should take

1. **The size term is solved; the line box is not.** `getYScale()` is the correct size expression and
   it is free on 227 of 244. The fix has to move the size *and* the line geometry in one change —
   `Line.bottom = g.py + g.size` and the row pitch — and it has to be judged on the page count first.
2. **`Prakashan_Print_Fidelity_Handbook` is not an arm.** The 24 to 37 was the instrument; on one
   instrument it is 24 to 25 with three new failing checks. Withdrawn, so nobody spends a run on it.
3. **Instrument discipline.** Diffing against the committed `benchmarks/gverify-lo` rows invented 46
   regressions, almost all `54_image_dpi` and `35_rotation`, on documents whose bytes never changed:
   that store was rendered by a different `soffice` invocation. Any before/after must be
   same-instrument — and the two legs of one arm must share one invocation, which is the mistake this
   run made and then caught.

What remains: **178 pending rows**, of which 151 are closeable by a patch. The tree is back on
`bd92cc904b0c3beb` with the corpus and the store measured on it, so every number above describes the
engine that is actually in the tree. Committed: the finding and the attempt record, pushed to `main`.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-22 03:29** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 03:05 → running · 44 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 49 |
| Longest silence | **25.2 min** — from 03:11:33, after `relay: writing the report` |
| Silences over 2 min | 2 |
| Time with no tool call | **28 min of 33 = 86%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `##` |
| build - compiling the engine | **4 min** | `###` |
| fix - diagnose and change the engine | **6 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **18 min** | `############` |
