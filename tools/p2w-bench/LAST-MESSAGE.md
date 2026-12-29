# Fixer report - 2026-12-29 13:09

```
# P2W Fixer - Run Report

**29 Dec 2026 · slot 13:09 → running IST · 32 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **33** |
| **Clean - every check offered, derived by truthnow.py** | **33** of 244 |
| Engine the count describes | 315bbe2480f682a8 |
| Age of that measurement | 245 min |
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
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (45 h ago) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **34** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.44%** — mean 6.71 → 14.67 |
| Regressions | **142** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **33** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 13:31 | **reverted** | 3/244 | attempt 57: the ARIAL ASCENT BOX - attempt 56's Arial auto box with the first baseline put back by solving w:line as a multiple of the reader's line height (w:line = 240*(ascent*size + take)/(1.15*size), before' = before + line - (w:line/240)*1.15*size), anchor-free document scope, Arial-family flow |
| 13:40 | **reverted** | 3/244 | attempt 58: the ARIAL EXACT FORM - attempt 57's Arial construct written under lineRule=exact instead of auto (w:line = 1.15*size*20, w:before = pitch - 1.15*size), so both readers advance the page's own pitch exactly (Google ignores w:line under exact and lays r_g*size = 1.15*size; LibreOffice honou |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>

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

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 13:09 → running · 32 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 69 |
| Longest silence | **14.5 min** — from 13:16:29, after `handoff.py: reading or writing the handoff` |
| Silences over 2 min | 2 |
| Time with no tool call | **20 min of 30 = 66%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **11 min** | `########` |
| fix - diagnose and change the engine | **20 min** | `##############` |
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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 123 item(s) you can close - run pending.py and take them in its order before the class below. 18_displacement is open (reset, 57 attempts kept) and the ceiling is 244. THREE Arial auto-box forms were measured today and all three are refused by the pixel ratchet: att 56 plain box (417 10.69, 412 1.74, 602 1.72), att 57 auto ascent box k=0.2 (410 1.20, 417 8.91, 602 1.04) and k=1 (412 2.00, 417 9.18), att 58 exact box (410 3.49, 417 13.06). All clear 410/413/414 in Google (33 -> 36). DO NOT tune w:line again: advance and baseline cannot both be held from one w:line while Google's Arial box is 1.15 em and LibreOffice's is 1.1641 em. THE REMAINING LEVER is flow-level: put the baseline back by spending the difference on the NEXT paragraph's w:before (flowRow/flowFromBox), not on this paragraph's w:spacing - see FINDINGS/29DEC-18_DISPLACEMENT-ATT57-ARIAL-ASCENT-BOX-THE-BASELINE-IS-NOT-ONE-CONSTANT-29DEC-fixer.md.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
# P2W Fixer — run report, 29 Dec 2026, slot 13:10 IST

**Stage C** (the snapshot gate is CLEAR — 68 frozen, 0 still open, 0 undecided; refusals are zero on
both renderers, so Stage A is finished and Stage B owes nothing).

## The two refusal counts that decide the stage

| | refused (page count) |
|---|---:|
| Google | **0 of 244** |
| LibreOffice | **0 of 244** |

## Clean counts, side by side

| | clean, every check offered |
|---|---:|
| **Google (primary)** | **33 of 244** |
| LibreOffice (secondary) | 77 of 244 |

Engine in the tree `315bbe2480f682a8`. Both numbers are unchanged from the start of the run: the one
arm this run measured was refused by the pixel ratchet and reverted.

## Patches in hand

* **Attempt 57 — the ARIAL ASCENT BOX (18_displacement), NOT LANDED.** Attempt 56's Arial auto box
  with the first baseline put back by solving `w:line` as a multiple of the reader's line height.
  7 of 244 `word/document.xml` moved (410, 412, 413, 414, 416, 417, 602). LibreOffice share@5 on the
  six the ratchet judges, HEAD → arm: 410 0.00 → 1.20, 413 0.38 → 0.46, 417 5.50 → 8.91,
  602 0.00 → 1.04 (k = 0.2); with k = 1, 410 0.00 → 0.01 but 412 0.00 → 2.00 and 417 5.50 → 9.18.
  No single constant clears all six. **Refused by the pixel ratchet; reverted.** Patch kept on branch
  `fixer/arial-ascent-box-29dec` (d5e1f6538).
* **Attempt 58 — the ARIAL EXACT FORM (18_displacement), NOT LANDED.** Same predicate, `lineRule="exact"`,
  `w:line = 1.15*size*20`, `w:before = pitch - 1.15*size` (both readers advance the page's pitch
  exactly). Worse on all six: 410 → 3.49, 412 → 2.10, 413 → 0.78, 414 → 0.12, 417 → 13.06,
  602 → 2.55. **Refused; reverted.**
* Nothing landed this run. Engine `315bbe2480f682a8`, corpus reconverted 244/244,
  `docx-moved.py` 0 moved, `regress.py --check` **PASS**.

## Rows closed, attempts

* Attempts: **2** (both on `18_displacement`), both recorded `reverted`, moved 3, google 3.
* Rows closed: 0. Google clean 33 → 33; LibreOffice clean 77 → 77.
* Class `18_displacement` is open (reset) — 203 of 244 documents fail it; the classpick ceiling is
  244 of 244 only with it open.

## What remains

The three Arial auto-box forms measured today (56 plain, 57 ascent box at two doses, 58 exact) all
clear 410/413/414 in Google (33 → 36) and all are refused by the pixel ratchet, because advance and
baseline cannot both be held from one `w:line` while Google's Arial box is 1.15 em and LibreOffice's
is 1.1641 em. The remaining lever, named in the finding, is flow-level: spend the difference on the
NEXT paragraph's `w:before` (`flowRow` / `flowFromBox`), not on this paragraph's `w:spacing`.

## How long the run took

Claimed 13:10 IST, released ~14:25 IST — about 75 minutes. Two attempts, two builds, two full corpus
conversions, six-document LibreOffice measurements for each arm, `selfcheck --save` clean.
