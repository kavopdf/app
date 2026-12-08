# Fixer report - 2026-12-09 01:22

```
# P2W Fixer - Run Report

**09 Dec 2026 · slot 01:22 → running IST · 41 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |

## Patches in hand, and what landed

**One patch was in hand. None landed.**

| | |
|:--|:--|
| In hand | the superscript-fold width gate in `PdfToWord.java:4344` — `max(4 em, half the host's width)` was wide enough to fold a 2.0-2.3 em fragment of a stacked inline fraction into a prose line |
| Landed | **0** |
| Why not | it fixes the `.docx` and breaks one `.txt` row on one document; the txt gate refuses, so it was reverted |
| Documents that became CLEAN, `.docx` | **0** |
| Documents that became CLEAN, `.txt` | **0** |
| Attempts made | **3** (attempts 3, 4 and 5 of 5 on `regression:eq-inline-01`, each a different discriminator) |

## The blocker, measured

`bash tools/p2w-bench/txt-gate/regress-txt-gate.sh` **fails on an unmodified HEAD.** Two runs minutes
apart, same pod, same baseline: HEAD with the patch stashed calls `315_gazette_notification`,
`62_two_col_newsletter_pull_quote` and `magazine-2col-pullquote-spanning` worse than baseline. The
patched tree adds exactly one name to that list. For `magazine-2col-pullquote-spanning` the patched
engine wrote a `.txt` byte-identical to HEAD's and the gate still failed it, which is what says the
three are a baseline problem and not a code problem. `regress.py --check` passes on both trees.
Written up in `FINDINGS/09DEC-TXT-GATE-IS-RED-AT-HEAD-relay.md`.

## What the reverted patch measured, so the next run does not re-derive it

| | before | after |
|:--|--:|--:|
| `eq-inline-01` share5 (LibreOffice, full corpus, 243/243) | 6.16 | **3.61** |
| `eq-inline-01` chars missing | 30 | **3** |
| Google `04_chars_missing` render value | 301 | **1** |
| Google pass count | 32/42 | 32/42 (one check gained, `45_char_accuracy`; one lost, `05_chars_extra` at 1 char) |
| corpus verdict (`rank.py`) | — | `OK: no regressions against baseline` |
| txt gate | 3 documents | 4 documents (`Prakashan_Print_Fidelity_Handbook` 381/471 -> 380/471) |

Two discriminators were tried to keep the fix and drop that one row, and both failed:
a **glyph count** (strict width only for a multi-glyph raised line) left the `.txt` regression in
place; a **size uniformity** test (>20% size spread) removed the regression and removed the fix with
it, because a stacked fraction's numerator and denominator are the same size.


## Progress

| Check-instances passing | **not measured on this engine yet** - no Google result carries the engine in the tree, so there is no population to score |
| Check-instances still failing | **unknown** - the same reason |
| Kept attempts vs documents clean | **10** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **72** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+25.18%** — mean 6.71 → 5.02 |
| Regressions | **38** (a rise over 0.05 on share5) — salary-slip-factory-wages, 41_coloured_headings_white_bg, 365_recipe_card |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 54 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **190** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **47** — improved, not fixed |
| Classes solved | 0 of 28 clear — 28 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **51 min ago** |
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
| Slot window | 01:22 → running · 41 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 157 |
| Longest silence | **9.5 min** — from 01:50:52, after `pending.py: reading the pending gate` |
| Silences over 2 min | 6 |
| Time with no tool call | **24 min of 41 = 59%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **38 min** | `####################` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 1 distinct beat(s) that matched no phase. They said:

- `relay: size-uniformity discriminator holds eq-inline fix and leaves Prakashan txt at HEAD; running full corpus`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `itr-computation-with-slab-table` | 68.82 | 17.08 | -51.74 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |
| `eq-fraction-03` | 31.73 | 2.75 | -28.98 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | page count did not match |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 275 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
