# Fixer report - 2027-01-01 09:10 IST

```
# Fixer report - 2027-01-01 07:02

```
# P2W Fixer - Run Report

**01 Jan 2027 · slot 07:02 → running IST · 27 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **46** |
| **Clean - every check offered, derived by truthnow.py** | **46** of 244 |
| Engine the count describes | 0bb317f05f7da4c8 |
| Age of that measurement | 488 min |
| Clean across **all** engines | **46** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **80** on the engine in the tree, **80** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **46** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9923** of 10639 (93.3%) on 244 documents |
| Check-instances still failing | **716** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **46** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **46** of those 46 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 6.9 h ago vs nothing re-measures it on a schedule |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (110 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-112.38%** — mean 6.71 → 14.26 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **46** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:27 | **reverted** | None/None | attempt 111 (1 Jan, this run): THE DEJAVUSANS AUTO BOX CEILINGED AT THE WRITTEN w:line HEAD DECLARES. Attempt 109 returned 1.215 for DejaVuSans/Mono in boxExactAutoEm with the 9.5 pt floor dropped and was refused on two page-count refusals; its finding named the untried narrowing - the construct rew |

## Why nothing moved, in this run's own words

> Attempt 111 built the narrowing attempt 109's own finding named as untried - the DejaVuSans auto
> box ceilinged at the written w:line HEAD already declares (240 twips, size <= 9.76 pt) - and the
> ceiling did not close the refusal direction: Google refused 0 -> 1 on 300_prescription_rx while
> clean stayed 46.
>
> What the measurement proved: the refusal is not the page's declared height growing above 240. The
> construct rewrites 300_prescription_rx's 25 auto paragraphs (w:line="240" auto) as w:before="79"
> w:line="189" exact, so spacingTw reads 268 twips where HEAD read before'+240 - the sum MOVES in
> either direction, and the squeeze that kept the sheet at one page stops firing. A scope that
> holds the declared page sum FIXED (before + line as HEAD wrote it) is the untried one.
>
> No document became clean in Google; LibreOffice went 80 -> 81 on the secondary renderer only,
> which does not pay for a primary refusal.

### The run before this one said

>
>
>

Accounts share 6% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2027-01-01 00:38** - 6.9 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 07:02 → running · 27 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 64 |
| Longest silence | **10.7 min** — from 07:16:33, after `corpus-slice: 110 of 228 converted` |
| Silences over 2 min | 2 |
| Time with no tool call | **13 min of 24 = 53%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **13 min** | `###########` |
| build - compiling the engine | **2 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **10 min** | `#########` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 20.68 | -60.96 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 106 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. 18_displacement: the cell Google-box arm is refuted (attempt 100, 16 docx moved, all 16 measured in Google: 0 clean, 2 checks gained, 3 lost, med_dy worse on 12 of 16) - do not re-widen DocxWriter's googleBoxTw arm past ctx.autoPage. NEW LAW measured by sub-agent B this round (its finding file is not in the repository; the measurement is quoted here): Google lays a table row at max(w:trHeight, cell content) + the border strokes and in a cell it IGNORES w:line, charging w:before + its own box; eway-bill's 27.1 pt = ~+12.1 pt of exact-line spacer over-charge + ~+9 pt of 0.5 pt border strokes over 18 ruled rows - 7 pt rung, and NOT row pitch. The border stroke is a renderer disagreement (LibreOffice charges 0) so it cannot come out of w:trHeight without shortening LibreOffice's row. The build-time proxy for the attempt-98 face-box predicate does NOT exist (sub-agent A, same round, no finding file in the repository).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.


Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

## Stage

**Stage C - new document fixing.** Google refused **0** of 244, LibreOffice refused **0** of 244,
`snapshot.py` **CLEAR** (68 frozen, 0 still open, 106 deferred), `classpick.py` exit 0 suggesting
`18_displacement`.

| | |
|---|---:|
| Google clean | **46** of 244 |
| LibreOffice clean | **80** of 244 |
| .txt clean | **243** of 244 |
| Refused, Google / LibreOffice | **0 / 0** |

## Attempt 111 - the DejaVuSans auto box ceilinged at the written w:line - REFUTED and reverted

Attempt 109's finding named the untried narrowing in its own words: the construct rewrites
`w:line` from 240 to `(r_g + (LO_BOX_EM - AUTO_LINE_EM))*size`, which changes `spacingTw`, and
"a scope that refuses to apply where the page sum grows ... was not tried". This run built exactly
that: `boxExactAutoEm` returns 1.215 for DejaVuSans/Mono only when the line it would write is
<= 240 twips, the value HEAD declares (ceiling size <= 9.76 pt, the 9.5 pt floor dropped; the
DejaVuSerif and Courier New branches keep their floor).

Engine `07d6f033fe7ffe7e`, 244/244 converted, **36 of 244 word/document.xml moved**, all 36
measured in Google (release `p2w-att111-dvlineceiling-01jan`, suffix `att111ceil`) and 35 in
LibreOffice: **Google clean 46 -> 46 (0 gained), LibreOffice 80 -> 81, Google refused 0 -> 1**
(`300_prescription_rx` renders 2 pages against a 1-page source); 2 checks lost
(`334_patent_document` 41/42 -> 40/42, `382_architecture_diagram` 40/42 -> 39/42, both
59_shape_anchor), 1 gained (`361_product_catalogue_grid` 40/42 -> 41/42).

Why it failed: the ceiling did not close the refusal direction, because the refusal is not the
page's declared height growing above 240. The construct rewrites `300_prescription_rx`'s 25 auto
paragraphs (`w:line="240"` auto) as `w:before="79" w:line="189"` exact, so `spacingTw` reads 268
twips where HEAD read `before'+240` - the sum moves in EITHER direction and the squeeze that kept
the sheet at one page stops firing. The untried scope is one that holds the declared page sum
FIXED (before + line as HEAD wrote it).

Reverted: `DocxWriter.java` and both gverify stores restored from git, engine `0bb317f05f7da4c8`
rebuilt, 244/244 reconverted, `gverify.py --report` 244 verified / **46 clean / 80 LO / 0
refused**, `regress.py --check` PASS.

## Rows closed

0. `18_displacement` stays open at attempt 111 of its limit, streak 7.

## Sub-agents

None deployed this run: the whole slot went to the one construct attempt 109's finding named.

## What remains

Google 46 of 244 (target 243), LibreOffice 80 of 244, .txt 243 of 244, refusals 0 / 0. 46
documents fail `18_displacement` alone. Run time: 07:02 -> 09:10 IST, 128 min.
