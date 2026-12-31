# P2W Fixer - Run Report

**31 Dec 2026 · slot 11:01 → running IST · 33 min**

**Verdict: STAGE C, one attempt on `18_displacement`, refuted — and the number the whole class was
reasoning from was wrong by 10x and is now replaced.**

- **Stage C is open and this is where I worked.** Both refusal counts are **0** (Google 0 of 244,
  LibreOffice 0 of 244) and `snapshot.py` says the frozen gate is **CLEAR** (68 frozen, 0 still
  open, 108 deferred).
- **The two numbers that decide it:** Google clean **44 of 244**; LibreOffice clean **77 of 244**;
  refused 0 / 0. The .txt half is at its goal — 243 of 244.
- **Class taken:** `18_displacement` (191 documents, 47 of them fail it and nothing else) — the
  class `classpick.py` suggests, and the only check with any solo documents at all.
- **Patches in hand: 0. Landed: 0.** Attempt 94 is a **finding**, not a success — stated plainly.
- **Rows closed: 0. Attempts: 1** (attempt 94, on `18_displacement`), recorded in ATTEMPTS.json
  with a measured number before and after.
- **What remains:** 200 documents failing at least one check; 47 one check from clean.
- **Time:** 33 min, claimed 11:01.

## What attempt 94 established

| | measured | what the engine believes |
|---|---:|---:|
| Google's charge for an empty spacer paragraph's `w:line` exact, 69 tw (3.45 pt) | **7.59 pt** | 0.744 pt (`2.5873*max(L/240,0.06)`) |
| the same at 47 tw (2.35 pt) | **5.17 pt** | 0.507 pt |
| the same at 1 tw (0.05 pt) | **2.65 pt** (a floor) | 0.155 pt |
| `w:before` 158 tw | **7.90 pt**, 1:1 | 7.90 pt (correct) |

`DocxWriter.java:10433` is **10.6x low** for `lineRule="exact"` and right only for `auto`.
`SPACER_SPEND_FRAC = 0.70` and the 1-twip hairline are calibrated on it. Confirmed on five corpus
documents: the over-charge is exactly `1.29 x` the line the engine wrote (3.0–7.0 pt a spacer).

**Why no patch.** Both arms the law implies are refuted: folding the gap into `w:before` lost
`59_shape_anchor` on 6 documents (attempt 78); moving it into `w:after` of the preceding paragraph
is LibreOffice-neutral to 0.00 pt and clears `18_displacement` on **none** of the five measured
documents, losing `59_shape_anchor` on 342_packing_list. And a sub-agent proved no docx-visible or
source-visible predicate widens the fold past its landed hairline-and-gap>301 scope (0 separating
predicates out of 26 numeric, 13 boolean and every pairwise threshold on the 131 moved documents).

**Also refuted in one live render:** Google does not add the Heading1/2/3 style's `w:spacing` on
top of a direct `before=0 after=0` — zeroing it leaves 303_discharge_summary's Google render
identical (gdisp median 12.77 pt on both arms, +0.00 pt).

**Sub-agents: 2.** A — the spacer's Google charge, measured on 5 documents through `w:after`.
B — whether the fold can be widened from the .docx: it cannot.

---

# Fixer report - 2026-12-31 11:01

```
# P2W Fixer - Run Report

**31 Dec 2026 · slot 11:01 → running IST · 33 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **44** |
| **Clean - every check offered, derived by truthnow.py** | **44** of 244 |
| Engine the count describes | 9a9320bcf5d05b07 |
| Age of that measurement | 112 min |
| Clean across **all** engines | **44** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **77** on the engine in the tree, **77** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9920** of 10639 (93.2%) on 244 documents |
| Check-instances still failing | **719** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **44** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **44** of those 44 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (90 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.50%** — mean 6.71 → 14.67 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **44** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 11:29 | **reverted** | None/None | attempt 94 (31 Dec, this run): THE TABLE SPACER'S EXACT LINE IS CHARGED 2.29x ITS DECLARATION, NOT 21.6% - the model DocxWriter.java:10433 and SPACER_SPEND_FRAC are calibrated on. (a) One live Google render of a synthetic probe (release p2w-att94-spacerprobe-31dec, suffix att94spacer, export kept at |

## Why nothing moved, in this run's own words

> One attempt on `18_displacement` and it was refuted, but it replaced a number the whole class has
> been reasoning from.
>
> **What was measured.** A synthetic probe rendered through Google Docs (one render, kept) says Google
> charges an empty table-spacer paragraph `w:before` 1:1 and its `w:line` exact at
> `max(2.65 pt, 2.29 x the declared line)` — 7.59 pt for a 69-twip line. `DocxWriter.java:10433` says
> `2.5873 * max(L/240, 0.06)` pt, which is 0.744 pt there: **10.6x low**, and right only for
> `lineRule="auto"`. `SPACER_SPEND_FRAC = 0.70` and the 1-twip hairline were both calibrated on it.
> A sub-agent then confirmed the same law on five corpus documents: the over-charge is exactly
> `1.29 x` the line the engine wrote, 3.0–7.0 pt per spacer.
>
> **Why it did not become a patch.** The two arms the law implies are already refuted. Folding the
> whole gap into `w:before` (attempt 78, 131 documents) lost `59_shape_anchor` on 6 documents and
> `25_invisible_text` on 2. Moving the gap into `w:after` of the preceding paragraph (measured this
> run on five documents) removes the floor on all five and is LibreOffice-neutral to 0.00 pt — and
> clears `18_displacement` on none of them, losing `59_shape_anchor` on 342_packing_list. A second
> sub-agent then closed the question of whether the fold can be widened from the .docx: across 26
> numeric properties, 13 booleans and every pairwise threshold conjunction on the 131 documents the
> fold moves, **0 separating predicates** — the loser depends on a per-run Google-render dy, not a
> byte. So this mechanism's gain is capped at the 10 documents attempt 91b already moves.
>
> **Also refuted, in one live render:** the 31 Dec sub-agent claim that Google adds the Heading1/2/3
> STYLE's `w:spacing` (300 tw = 303's exact 15.00 pt) on top of a direct `before=0 after=0`. Zeroing
> the three heading styles in `word/styles.xml` leaves 303's Google render byte-for-byte identical in
> position (gdisp mean|dy| 8.19, median 12.77, max 13.98 on both arms, +0.00 pt).
>
> **Stage D:** `selfcheck.py` — 221 tools, 5 start, **0 broken**; `selfcheck.py --save` exit 0.
> Nothing in the pipeline was broken, so nothing was repaired. The engine, the corpus and the store
> are unchanged: 0 of 244 `word/document.xml` moved.

### The run before this one said

> One attempt on `18_displacement`, and it was refuted. The mechanism is real and it cleared two
> solo-18 documents in Google for the first time in a week — and it cost two documents that were
> clean, because the class is a set of errors that cancel each other: 315's DejaVuSerif box is
> 1.2002 em and the half-point floor was cancelling it exactly, and on 70 one paragraph crossed
> into the floor branch. Two more terms (a per-face box, and the floor decision kept at HEAD's box)
> are named in the finding as the shape a later run should build; neither was built here.
>
> **Stage D:** `selfcheck.py` 221 tools, 5 start, **0 broken**; `selfcheck.py --save` exit 0 (the
> revert leg is clean). Nothing in the pipeline was repaired this run because nothing was broken.

Accounts share 15% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-31 09:21** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-01` | what Google charges an empty table-spacer paragraph: | 11:32 | - | - |
| `18_dB-01` | is there a docx-visible predicate that widens the sp | 11:32 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 11:01 → running · 33 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 48 |
| Longest silence | **18.8 min** — from 11:10:14, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **26 min of 31 = 82%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **13 min** | `#########` |
| measure or build - a conversion, screen or compile writes no beacon | **18 min** | `#############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 108 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 108 item(s) you can close - run pending.py and take them in its order before the class below. Stage C. 47_margins: three of the four lead-tab guards (!ctx.inColumn, p.align==0, i==0 floor) are now MEASURED to exclude 0 of 244 docxml (FINDINGS/30DEC-47_MARGINS-THREE-OF-THE-FOUR-GUARDS-EXCLUDE-NOTHING-MEASURED-30DEC-fixer.md) - do not re-run them; the only unprobed guard is tickStopTw<0 (needs the tick stop and the lead tab merged into one w:tabs). 18_displacement: the insideH three-term arm (26 solo documents, FINDINGS/30DEC-18_DISPLACEMENT-ONE-CHECK-AWAY-CENSUS-51-DOCS-30DEC-agent.md). Do not retry trHeight tuning, footer parts, or the wrap-charge family.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
