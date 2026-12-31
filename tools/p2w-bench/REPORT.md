# Fixer report - 2026-12-31 22:17

```
# P2W Fixer - Run Report

**31 Dec 2026 · slot 22:17 → running IST · 1h 34m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **45** |
| **Clean - every check offered, derived by truthnow.py** | **45** of 244 |
| Engine the count describes | 7e2fef3ec862abd5 |
| Age of that measurement | 682 min |
| Clean across **all** engines | **45** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **79** on the engine in the tree, **79** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9922** of 10639 (93.3%) on 244 documents |
| Check-instances still failing | **717** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **45** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **45** of those 45 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (103 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-114.18%** — mean 6.71 → 14.38 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **45** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 23:45 | **reverted** | 11/244 | attempt 103 (31 Dec, this run): THE PITCH-EXACT FACE BOX SCOPED THREE WAYS. Attempt 102 (pitchExact = /beforeTw+lineTw-round(pitch*20)/ <= 2 tw after fitPage, face box where ctx.inColumn // pitchExact) moved 70 of 244: 61_two_col_abstract_spanning CLEAN, 70_magazine_drop_cap_photo_caption LOST CLEAN |

## Why nothing moved, in this run's own words

> # Why no document became clean this run
>
> **Stage C** (Google refused 0 of 244, LibreOffice refused 0 of 244, gate snapshot CLEAR: 68 frozen,
> 0 still open, 107 deferred). Google clean **45 of 244**, LibreOffice **79 of 244**, .txt **243 of 244**.
>
> ## What the slot went to
>
> One real attempt, **attempt 103**, on `18_displacement` - the only class that can move the clean
> count. It takes attempt 102's pitch-exact face box (`pitchExact = |beforeTw + lineTw - round(pitch*20)|
> <= 2 tw` after the fit clamp in `flowFromBox`, the face box passed where `ctx.inColumn || pitchExact`)
> and scopes it at the DOCUMENT level, one scope at a time, each built, converted (244/244) and
> measured in Google on every document it moved:
>
> 1. **tallest source run <= 18 pt** (`WIDE_MAX_PT`; 70 is a 34 pt drop cap, 61 is 13 pt) - 62 of 244
>    moved: `61_two_col_abstract_spanning` 41/42 -> **42/42 CLEAN**, 70 stays 42/42, but
>    `balance-sheet-and-profit-loss` 46/47 -> 45/47 (`44_header_footer`, its page-1 foot row's
>    `w:before` 530 -> 3353 tw through the page shave). regress REFUSED.
> 2. **+ no page shaved to fit at HEAD, and the arm introduces no shave** (new `Ctx.shaveTw`, counted at
>    `shaveToFit` / `shaveEvenly` / `shaveLastGap` / `shaveFootRow`) - 19 of 244 moved, balance-sheet
>    back to 46/47, but `68_journal_wide_table_spanning` lost fidelity (runs out 59 -> 60, worst
>    55.90 -> 56.30 pt). regress REFUSED.
> 3. **+ at most 1 table row in the source** - 11 of 244 moved, 61 CLEAN, no Google check or fidelity
>    loss anywhere, **Google clean 45 -> 46**. The LibreOffice table was then re-scored 243/243 on
>    engine `3bd8fc3cd7889061` and read `39_small_caps_letter_spacing` **DEEPENED 57.37 -> 59.03**.
>    regress REFUSED.
>
> All three builds were reverted: `DocxWriter.java`, `benchmarks/` and state restored to HEAD, engine
> `7e2fef3ec862abd5` rebuilt, 244/244 reconverted, `gverify.py --report` reads 244 verified / 45 clean
> Google / 79 LibreOffice / 0 refused, `regress.py --check` PASS.
>
> ## What is left for the next run
>
> The arm is one document from landing: scope 3 gives Google clean 45 -> 46 with no Google regression
> and is blocked only by `39_small_caps_letter_spacing` on the LibreOffice pixel table. 39 is max w:sz
> 15.0, 1 table row, no shave; 61 is 13.0, 1 table row, no shave - no principled docx-visible feature
> separates the two yet. Do not fit a fourth threshold to one document; the next question is what in
> 39's own layout the face box moves.

### The run before this one said

> # Why no document became clean this run
>
> **Stage C** (Google refused 0 of 244, LibreOffice refused 0 of 244, gate snapshot CLEAR: 68 frozen,
> 0 still open, 107 deferred). Google clean **45 of 244**, LibreOffice **79 of 244**, .txt **243 of 244**.
>
> ## What the slot went to
>
> One real attempt, **attempt 102**, on `18_displacement` — the only class that can move the clean
> count (47 documents are one check from clean and every one of them fails `18_displacement` alone).
>
> Attempts 97/98 widened the attempt-95 face box (`autoBoxFaceEm`) from the table-cell scope to every
> paragraph and cost 4 then 3 clean documents. The 31 Dec finding `18_dB-98-GAIN-LOSS-PREDICATE` said
> the discriminating variable is not the box but whether the engine's own pitch model
> (`beforeTw + lineTw`) equals the pitch the page drew — a quantity the writer has at solve time.
>
> So attempt 102 gated the face box on exactly that: `pitchExact = |beforeTw + lineTw - round(pitch*20)|
> <= 2 tw` after `fitPage` in `flowFromBox`, and the face box passed where `ctx.inColumn || pitchExact`.
>
> **Measured in Google on all 70 documents it moved:** `61_two_col_abstract_spanning` 41/42 -> 42/42
> **CLEAN**; `70_magazine_drop_cap_photo_caption` **LOST CLEAN** (42/42 -> 41/42);
> `balance-sheet-and-profit-loss` 46/47 -> 45/47; 0 refused. Clean 45 -> 45 — a net zero that a
> regression refuses, so the arm was reverted: `DocxWriter.java` and both stores restored, engine
> `7e2fef3ec862abd5` rebuilt, 244/244 reconverted, `gverify.py --report` reads 244 verified / 45 clean
> / 0 refused again, `regress.py --check` PASS.
>
> ## What two sub-agents established (read-only)
>
> * **A** — no docx-visible predicate separates attempt 98's 2 winners from its 3 losers; every
> structural separator found (`w:tbl == 1` and its variants) also admits documents attempt 98 hurt.
> * **B** — no narrow scope of `shaveToFit` or the squeeze puts 334_patent_document inside tolerance:
> skipping the shave leaves it at -5.93 pt (2.42 x tolerance, still fails) because the shave's whole
> contribution is 400 tw = 20.00 pt and the deficit is 21.03 pt; the remaining 155 tw is a page-level
> squeeze scalar with no per-paragraph hook.
>
> ## What is left for the next run
>
> The same pitch-exact arm with a DOCUMENT-level cap excluding a document whose tallest run is far
> above its body size — `70` is a 34 pt drop cap over 9 pt body, `61` is 13 pt throughout, and the
> box-exact arm already carries `WIDE_MAX_PT = 18`. Not tried this run.
>
>
> # Why nothing moved: no document became clean this run
>
> **Stage C** (Google refused 0 of 244, LibreOffice refused 0 of 244, gate snapshot CLEAR: 68 frozen,
> 0 still open, 107 deferred). No engine change was built this run: the slot went to measuring the one
> document whose single failing run is a single number.
>
> Accounts share 13% of their significant words - a different account (the cut is 50%).

Accounts share 35% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-31 20:40** |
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
| Slot window | 22:17 → running · 1h 34m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 162 |
| Longest silence | **30.9 min** — from 22:21:14, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **37 min of 90 = 41%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 17m** | `###################` |
| other - not attributed to a tool | **8 min** | `##` |

The unattributed row is 12 distinct beat(s) that matched no phase. They said:

- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 219 to go`
- `score-slice: slice 1 starting, 191 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 20.68 | -60.96 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 107 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. 18_displacement: the cell Google-box arm is refuted (attempt 100, 16 docx moved, all 16 measured in Google: 0 clean, 2 checks gained, 3 lost, med_dy worse on 12 of 16) - do not re-widen DocxWriter's googleBoxTw arm past ctx.autoPage. NEW LAW measured by sub-agent B this round (its finding file is not in the repository; the measurement is quoted here): Google lays a table row at max(w:trHeight, cell content) + the border strokes and in a cell it IGNORES w:line, charging w:before + its own box; eway-bill's 27.1 pt = ~+12.1 pt of exact-line spacer over-charge + ~+9 pt of 0.5 pt border strokes over 18 ruled rows - 7 pt rung, and NOT row pitch. The border stroke is a renderer disagreement (LibreOffice charges 0) so it cannot come out of w:trHeight without shortening LibreOffice's row. The build-time proxy for the attempt-98 face-box predicate does NOT exist (sub-agent A, same round, no finding file in the repository).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
