# Fixer report - 2026-12-30 16:19

```
# P2W Fixer - Run Report

**30 Dec 2026 · slot 16:19 → running IST · 26 min**


## Stage

| | |
|---|---:|
| Stage | **C** (new document fixing — both refusal counts 0, snapshot CLEAR) |
| Google refused (page count) | **0** of 244 |
| LibreOffice refused (page count) | **0** of 244 |
| GATE-SNAPSHOT.json | **CLEAR** — 68 frozen, 0 still open, 112 deferred |
| Patches in hand | 0 — the one change measured this run was refused by the gate and reverted |
| Rows closed | 0 (18_displacement stays open, attempt 72 recorded against it) |

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **40** |
| **Clean - every check offered, derived by truthnow.py** | **40** of 244 |
| Engine the count describes | 617f6a1e08ffe11c |
| Age of that measurement | 89 min |
| Clean across **all** engines | **40** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **76** on the engine in the tree, **76** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **50** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 103 documents |

## Progress

| Check-instances passing | **9914** of 10639 (93.2%) on 244 documents |
| Check-instances still failing | **725** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **40** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **40** of those 40 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | gverify-lo: 6 row(s) on an older engine, queued for re-measure (238 current: 238 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-27T11:38:06 (72 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.90%** — mean 6.71 → 14.70 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **40** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 16:41 | **reverted** | None/None | attempt 72 (30 Dec, this run): THE BOX-EXACT FLOW ARM'S FACE TABLE WIDENED TO THE SUBSTITUTED FACES THE CORPUS CARRIES - Arial 1.1499, Times New Roman 1.1499, Courier New 1.1328 (the 03 Dec measured Google line boxes; attempt 67's cell-arm whitelist used the same three). DocxWriter.boxExactExactEm n |

## Why nothing moved, in this run's own words

> # Why nothing moved this run
>
> One attempt, measured end to end, reverted: attempt 72 widened the box-exact FLOW arm's face
> table from the DejaVu three to the substituted faces the corpus carries (Arial 1.1499, Times New
> Roman 1.1499, Courier New 1.1328, the 03 Dec measured Google line boxes).
>
> The census that motivated it (sub-agent A, 1629 listed out_runs over the 50 documents that fail
> ONLY 18_displacement) found Arial 700 runs, DejaVuSans 502, Times New Roman 340, DejaVuSerif 36,
> Courier New 35, DejaVuSansMono 16, other 0 - so 32 of those 50 carry their out-of-tolerance runs
> on a face the arm's table never returned an em for.
>
> Measured: 16 of 244 word/document.xml moved, all 16 through Google and LibreOffice. 8 gained a
> check, checkbox-blank-05 went 39/42 -> 42/42 CLEAN, and THREE documents got worse:
> 600_reviewed_invoice_with_annotations 39/44 -> 38/44 (+59_shape_anchor),
> 65_two_col_full_width_figure_caption 34/42 -> 33/42 (+23_line_pitch),
> magazine-2col-pullquote-spanning 33/42 -> 32/42 (+47_margins). regress.py --check REFUSED.
>
> Nothing could be narrowed out: the losers span both document scopes the arm has (wide and
> excluded), three face combinations (Arial-only, TNR+Arial, TNR+Courier) and 6.5-20 pt, while the
> winners span the same three axes. So the change is one indivisible thing that costs as much as it
> buys, and the engine is back at 617f6a1e08ffe11c with 0 of 244 documents differing from HEAD.
>
> What the next run should take from it: the face table is a real lever but the construct's
> first-line shift is not one-directional, so the next attempt at this arm needs a per-paragraph
> direction guard (does HEAD put the paragraph's first line BELOW the source position?) rather than
> a wider table.

### The run before this one said

>

Accounts share 3% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-30 16:21** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-01` | which face carries the out-of-tolerance runs of the  | 16:45 | - | - |
| `18_dB-01` | why 300_prescription_rx grew 1->2 pages under attemp | 16:45 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 16:19 → running · 26 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 49 |
| Longest silence | **16.8 min** — from 16:24:23, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **19 min of 26 = 73%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **9 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **16 min** | `##############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 112 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 112 item(s) you can close - run pending.py and take them in its order before the class below. Stage C. 47_margins: three of the four lead-tab guards (!ctx.inColumn, p.align==0, i==0 floor) are now MEASURED to exclude 0 of 244 docxml (FINDINGS/30DEC-47_MARGINS-THREE-OF-THE-FOUR-GUARDS-EXCLUDE-NOTHING-MEASURED-30DEC-fixer.md) - do not re-run them; the only unprobed guard is tickStopTw<0 (needs the tick stop and the lead tab merged into one w:tabs). 18_displacement: the insideH three-term arm (26 solo documents, FINDINGS/30DEC-18_DISPLACEMENT-ONE-CHECK-AWAY-CENSUS-51-DOCS-30DEC-agent.md). Do not retry trHeight tuning, footer parts, or the wrap-charge family.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
