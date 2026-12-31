# Fixer report - 2026-12-31 07:22

```
# P2W Fixer - Run Report

**31 Dec 2026 · slot 07:22 → running IST · 38 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **43** |
| **Clean - every check offered, derived by truthnow.py** | **43** of 244 |
| Engine the count describes | 6ba4baa7553355bf |
| Age of that measurement | 120 min |
| Clean across **all** engines | **43** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **77** on the engine in the tree, **77** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **48** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9919** of 10639 (93.2%) on 244 documents |
| Check-instances still failing | **720** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **43** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **43** of those 43 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (87 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.50%** — mean 6.71 → 14.67 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **43** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:54 | **reverted** | 30/None | attempt 91 (31 Dec, this run): THE SPACER FOLD SCOPED TO DOCUMENTS WHOSE SHAPES ARE ALL HAIRLINES. Attempt 90's fold (spacer before = spacerTw-1, line = 1; Google charges the exact line at 1.49x, measured 31 Dec on 303) lost 59_shape_anchor on 306 because a fold moves flow text relative to a page-an |

## Why nothing moved, in this run's own words

> The run made one attempt, on `18_displacement`, and it was reverted by the gate.
>
> What it did: attempt 90 measured that Google charges the table spacer's exact line at 1.49x its
> declaration, and that folding the gap into `w:before` cleared `29_dot_leaders_txtpos` but lost
> `59_shape_anchor` on `306_clinical_protocol_synopsis`. This run kept the fold and scoped it to
> documents whose every drawn shape is a hairline (nothing taller than 2 pt can enclose text, so
> `59_shape_anchor` has no subject there). 30 of 244 documents moved; all 30 were rendered in Google
> and LibreOffice. `29_dot_leaders_txtpos` became CLEAN (Google 43 -> 44), 3 checks were gained, 0
> lost on either renderer, 0 refused.
>
> The gate refused it anyway: three documents lose Google fidelity without gaining a check -
> `eq-fraction-03` runs out 74 -> 75, `form16-part-b` 98 -> 99, `table-with-no-header-row` 196 -> 200.
> No docx-visible predicate separates 29 (shift 7.08 pt) from those three (6.71 / 7.45 / 5.51 pt).
>
> Why nothing landed: the fold removes a real 1.49x overcharge and it is right on 29, but the same
> shift pushes 1-4 runs out of budget on three documents that are already 74-196 runs out and gain no
> check, and `regress.py`'s displacement rule refuses that trade. The change was reverted in full
> (source, store, corpus reconverted to 6ba4baa7553355bf, 43 clean / 0 refused, regress PASS).
>
> Stage D: `classpick.py` still sent every fourth slot to the `.txt` half after that half met its own
> goal (243 of 244 clean). Fixed: a half at its goal is no longer suggested, and the rotation label
> says so.

### The run before this one said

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

Accounts share 5% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-31 07:18** |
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
| Slot window | 07:22 → running · 38 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 75 |
| Longest silence | **21.3 min** — from 07:30:38, after `Stage C: reading state, planning 18_displacement spacer-fold scope` |
| Silences over 2 min | 2 |
| Time with no tool call | **24 min of 37 = 64%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **12 min** | `#######` |
| fix - diagnose and change the engine | **24 min** | `##############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 109 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 109 item(s) you can close - run pending.py and take them in its order before the class below. Stage C. 47_margins: three of the four lead-tab guards (!ctx.inColumn, p.align==0, i==0 floor) are now MEASURED to exclude 0 of 244 docxml (FINDINGS/30DEC-47_MARGINS-THREE-OF-THE-FOUR-GUARDS-EXCLUDE-NOTHING-MEASURED-30DEC-fixer.md) - do not re-run them; the only unprobed guard is tickStopTw<0 (needs the tick stop and the lead tab merged into one w:tabs). 18_displacement: the insideH three-term arm (26 solo documents, FINDINGS/30DEC-18_DISPLACEMENT-ONE-CHECK-AWAY-CENSUS-51-DOCS-30DEC-agent.md). Do not retry trHeight tuning, footer parts, or the wrap-charge family.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
