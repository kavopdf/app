# P2W Fixer - Run Report

**11 Dec 2026 · slot 20:06 -> running IST · 27 min**


## Stage, and the two numbers that decide it

**STAGE A.** Google refuses **26** and LibreOffice refuses **8**, both above zero, so a `[page-count]`
row was the only work this slot.

| renderer | refused (page count) | clean, every check offered |
|---|---:|---:|
| **Google (primary)** | **26** of 244 | **13** of 244 (`gverify.py --report`) |
| LibreOffice (secondary) | **8** of 244 | **64** against the 218 documents scored on both renderers (`gverify.py --matrix`) |

29 distinct documents across the two gates - 5 are refused by both, which is why the two counts do
not add up to the document count. Google is quoted first because Google is the renderer the user
opens.

## What landed, and what was reverted

Landed: **the refusal count printed 34 over 29 documents because it summed two stores** (`ae0c96f62`,
state file `10b9f9e65`). `attempt.py` and `skip.py` each added `benchmarks/gverify` to
`benchmarks/gverify-lo`, so a document refused by both renderers was counted twice, and the 16:11
finding read that 34 against `gverify.py`'s 26 as a tool disagreement to investigate. There was no
disagreement. Both halves are printed now, because Stage A needs both at zero and this is the number
that decides which rows a run may take.

Reverted: **the floored auto box is written in twips under `lineRule="auto"`** - attempt 25 on
`00_page_count`, recorded as a **lead**. Measured on the three documents the AUTOPAGE rewrite fires
on and Google already renders at the source page count: script-tamil-01 2 -> 1,
78_mixed_english_devanagari_line 2 -> 1, legal-indian-court-03 3 -> 2 in LibreOffice, with the floor
written as `exact`. It closes three LibreOffice refusals and it was still reverted, because the same
change rewrites `document.xml` on **99 of 244** documents (measured by converting the corpus on HEAD
into a scratch directory and diffing the part per document) and the Google leg cannot be re-measured
inside a slot. Full corpus, both renderers, never a sample.

A second measurement, in the same finding: the AUTOPAGE rewrite fires on **174** of the 244
documents while only 11 of the 26 Google refusals are rewritten pages, and on script-tamil-01 its own
model reads `google=23794` against `exact=13680` - a Google height 1.74x the exact one - on a
document Google renders at one page.

The `.txt` gate is red at HEAD and this run proved it is not this run's doing: stashed, it fails on
601_fillable_admission_form, Account_Opening_Form_Fillable_filled and checkbox-acroform-07; applied,
it fails on exactly the same three. Recorded, not silenced.


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **33** documents - one class fix finishes each outright |
| 2 checks from clean | 35 documents |
| 3 or more | 137 documents |

## Progress

| Check-instances passing | **8702** of 9482 (91.8%) on 218 documents |
| Check-instances still failing | **780** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - run window: RUN.json says this run began at 20:06 vs TIMELINE.jsonl records the claim at 19:14, so the window was reset and the duration is short |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **39** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-119.99%** — mean 6.71 → 14.77 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **218** re-measured on this engine - **0** of the 218 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **26** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **28** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 20:33 | **lead** | None/None | the floored auto box is written in twips under lineRule=auto: 3 LibreOffice refusals close (script-tamil-01 2->1, 78_mixed_english_devanagari_line 2->1, legal-indian-court-03 3->2) but the change rewr |

## Why nothing moved, in this run's own words

> The refusal counts are the gate: Google refuses 26 of 244, LibreOffice 8 of 244, so Stage A is the
> only work and a `[page-count]` row the only row. This run took the floor case in `spacing()`.
>
> `spacing()` solves a twip advance for a paragraph whose pitch is under one box and then writes that
> number into `w:line` under `w:lineRule="auto"`, where `w:line` is 240ths of a line. Measured on the
> three documents the AUTOPAGE rewrite fires on and Google already renders at the source page count,
> writing the floor as `exact` closes three LibreOffice refusals: script-tamil-01 2 -> 1,
> 78_mixed_english_devanagari_line 2 -> 1, legal-indian-court-03 3 -> 2.
>
> It was reverted because the same change rewrites `document.xml` on 99 of 244 documents, measured by
> converting the corpus on HEAD into a scratch directory and diffing the part per document. The
> LibreOffice leg of the full corpus was not re-measured and the Google leg cannot be re-measured
> inside a slot - 244 documents is 732 Drive calls - and the rule is full corpus, both renderers,
> never a sample. An engine change with a 99-document radius measured on three documents is not
> landable, so the tree and the corpus are back on 318146e030145fdf.
>
> The one patch that landed moves no document: the refusal count printed 34 over 29 documents because
> it summed the two stores, and the 16:11 finding read that 34 as a tool disagreement. It was not.

## The txt

| | |
|:--|:--|
| Measured | **13 min ago** |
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
| Slot window | 20:06 → running · 27 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 104 |
| Longest silence | **5.1 min** — from 20:16:45, after `attempt.py: recording an attempt` |
| Silences over 2 min | 4 |
| Time with no tool call | **14 min of 21 = 69%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **1 min** | `##` |
| fix - diagnose and change the engine | **2 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **11 min** | `############` |
| other - not attributed to a tool | **4 min** | `####` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `relay: page-count arm - the Google line charge model`
- `relay: writing the report`
- `00_page_count -> lead`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 250 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## Slot

The :50 fixer claimed at 19:57 and had neither committed nor beaten by 20:06 - no process in the pod,
no beat on origin, no commit past its claim - so this relay took the slot and refreshed the claim. A
baseline run was live in parallel and pushed a `.txt` restamp and its release at 20:31; its rebase left
a conflict marker in `ROUND.json`, resolved from HEAD with both sides kept and the file re-parsed
before pushing. Slot released at the end of this run.
