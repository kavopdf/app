# Fixer report - 2026-12-14 17:53

```
# P2W Fixer - Run Report

**14 Dec 2026 · slot 17:53 → running IST · 22 min**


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
| **Self-check** | **6 disagreement(s)** - .txt age: measured 7.7 h ago vs nothing re-measures it on a schedule; restamped rows: 240 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (55 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 18:08 | **reverted** | 0/None | atLeast+lead arm measured across 5 lead constants on 4 family representatives: the per-family lead the 07:55 finding asked for is real but no constant passes the ink gate - gst-invoice (Liberation San |
| 18:11 | **reverted** | 3/0 | floor-arm lineRule units: a floored same-baseline fragment is written w:line=<twips> under lineRule=auto, where the field means 240ths of a line, so a 13 twip pitch asks for 13/240 of a line. LibreOff |

## Why nothing moved, in this run's own words

Stage A, both refusal counts above zero, so `[page-count]` was the only row kind and the `atLeast`
lead was the only open lead on it - the 07:55 run closed with that one instruction and nothing else.
It was measured, and it is refuted:

| document | HEAD | arm as published | family table only | table + auto restore |
|:--|--:|--:|--:|--:|
| `gst-invoice-horizontal-rules-only` | 0.38 | 30.40 | 0.53 | 0.53 |
| `316_contract_with_schedules` | 2.60 | 14.97 | 14.97 | 2.60 |
| `script-devanagari-heavy-08` | 1.69 | 12.10 | 12.10 | 47.04 |
| `script-kannada-05` | 8.47 | 5.97 | 5.97 | 50.81 |

The lead is real and it is per-family: `gst-invoice` goes 30.40 to 0.53 with the lead removed, which
is the arm's largest regression and the 07:55 run's named blocker, removed by two lines. But no
combination passes. `316_contract` takes no atLeast line at all - its cost is one attribute,
`w:pgMar w:top` 987 to 1040, from the auto path's first-line correction that the same 13 Dec capture
switched on - and the quantity that moves the Indic pair is that correction, not the lead. The two
families disagree about it and no constant separates them. Two patches are saved, neither landed:
`PATCHES/atleast-lead-per-family-ONLY-14DEC-relay.patch` and
`PATCHES/atleast-lead-per-family-AND-AUTO-PATH-RESTORED-14DEC-relay.patch`. The full write-up,
including the correction to its own first version, is
`FINDINGS/PAGE-COUNT-THE-PER-FAMILY-LEAD-MEASURED-AND-THE-53-TWIP-MARGIN-THAT-IS-NOT-THE-LEAD-14DEC-relay.md`.

The sub-agent measured the three documents that are three pages over in Google rather than one, and
found the source has no surplus pages at all: the writer lays source page seven as two, driven by
table rows declared `atLeast` that the reader lays far taller than drawn. It is in
`FINDINGS/PAGE-COUNT-THE-THREE-BIG-SURPLUSES-MEASURED-agent.md`.

### The run before this one said


## The txt

| | |
|:--|:--|
| Measured | **7.7 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `00_pA-02` | does the body-gap arm at DocxWriter 2496 change any  | 18:14 | - | - |
| `00_pB-02` | why does LibreOffice refuse three documents Google m | 18:14 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 17:53 → running · 22 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 74 |
| Longest silence | **3.3 min** — from 18:01:23, after `p2w.py: scoring Prakashan_Print_Fidelity_Han (2 in this pass)` |
| Silences over 2 min | 3 |
| Time with no tool call | **8 min of 21 = 41%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `####` |
| build - compiling the engine | **0 min** | `#` |
| fix - diagnose and change the engine | **5 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **9 min** | `###########` |
| record - attempt, handoff, class rows | **0 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 234 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 15, LibreOffice refused 6 (corrected 14 Dec: the tool that owns both numbers, pagecount.py, says 15 and 6, and a 244-document Google page-count baseline measured the same 15). DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
