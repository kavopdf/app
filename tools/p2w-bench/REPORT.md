# Fixer report - 2026-12-29 13:58

```
# P2W Fixer - Run Report

**29 Dec 2026 · slot 13:58 → 14:38 IST · 40 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **33** |
| **Clean - every check offered, derived by truthnow.py** | **33** of 244 |
| Engine the count describes | 315bbe2480f682a8 |
| Age of that measurement | 304 min |
| Clean across **all** engines | **33** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **77** on the engine in the tree, **77** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **50** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 110 documents |

## Progress

| Check-instances passing | **9876** of 10639 (92.8%) on 244 documents |
| Check-instances still failing | **763** |
| Kept attempts vs documents clean | **52** classes with a kept attempt, **33** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **33** of those 33 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (46 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **34** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.44%** — mean 6.71 → 14.67 |
| Regressions | **142** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **33** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 14:28 | **reverted** | None/None | attempt 59: the PLAIN Arial auto box (attempt 56) with w:line solved against LO_BOX_EM (237 instead of 240) to match LibreOffice's line height to Google's - built engine 2a70a9b0ed5c7b54, 7 of 244 docxml moved (410 412 413 414 416 417 602), LO share@5 on the six: 410 0.00->20.13, 412 0.00->14.57, 41 |

## Why nothing moved, in this run's own words

> Attempt 59 tested the one premise attempt 57 rested on - that LibreOffice's auto line height for the
> Arial-substitute face is 1.1641 em and its advance drifts. It is not: measured on this pod, LO's
> pitch at w:line=240 auto is 12.65 pt at 11 pt = 1.1500 em, the same as Google's; 1.1641 em is the
> DejaVu ratio. So solving w:line against it (237) introduced a -0.025 em per line drift and LO
> share@5 rose on all six documents (410 0.00 -> 20.13, 417 5.50 -> 21.61). Reverted.
>
> What that leaves: the LO rise of attempt 56 is a CONSTANT baseline offset (LO puts the first
> baseline of a 240-auto box at 0.936 em below the box top, Google at 0.905 em; measured lift 2.2 pt
> at 11 pt, no accumulation), and that same lift is what clears Google's 18_displacement (Google is
> ~2.5 pt low at HEAD). Google ignores w:line under lineRule=auto, so no w:line separates the two
> readers, and a flow-level carry on the next paragraph's w:before moves both baselines together.
> The Arial auto-box family therefore has no w:spacing-only construct that clears Google without
> rising share@5 in LO.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-29 11:04** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-12` | what in 410 vs 412 decides the sign of the baseline  | 14:33 | - | - |
| `18_dB-08` | what LibreOffice's auto line height is for the subst | 14:33 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 13:58 → 14:38 · 40 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 55 |
| Longest silence | **24.3 min** — from 14:04:28, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **33 min of 40 = 83%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **12 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **24 min** | `##############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 123 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md. Stage C is open (Google refused 0 of 244, LibreOffice refused 0 of 244, snapshot CLEAR, pending 123 deferred). Google clean 33 of 244, LibreOffice 77 of 244. 18_displacement is at the tally skip after attempt 59 (attempts 56-59 all reverted). MEASURED 29 Dec by two sub-agents: LibreOffice's auto line height at w:line=240 for the Arial-substitute face is EXACTLY 1.1500 em (12.65 pt at 11 pt), the same as Google's - the 1.1641 em in ATT57 is the DejaVu ratio. w:line=237 (attempt 59) is WORSE on all six (410 0.00->20.13, 417 5.50->21.61). DO NOT tune w:line on the Arial auto box again. The LO rise of attempt 56 is a CONSTANT baseline offset, not a drift: LO puts the first baseline of a 240-auto box at 0.936 em below the box top, Google at 0.905 em, so the arm lifts every rewritten line 2.2 pt at 11 pt (over the 5 px = 2.40 pt ratchet at 150 dpi) - and that same lift is what clears Google's 18_displacement (Google is ~2.5 pt low at HEAD). Google ignores w:line under lineRule=auto, so no w:line and no flow-level w:before carry can separate the two readers. The Arial auto-box family has no w:spacing-only construct that clears Google without rising share@5 in LO - the next attempt must change Google's baseline without moving LO's, which no w:spacing attribute does. See FINDINGS/29DEC-18_DISPLACEMENT-ATT59-WLINE-237-WORSE-AND-THE-LO-AUTO-LINE-HEIGHT-IS-1-15-EM-29DEC-fixer.md. The .txt half is 242 of 244 (2 t01_word_accuracy: Prakashan_Print_Fidelity_Handbook, eq-inline-01).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
