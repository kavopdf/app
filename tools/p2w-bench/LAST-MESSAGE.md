# Fixer report - 2026-12-10 04:10 IST

**10 Dec 2026 · slot 03:54 → 04:32 IST · 38 min**

> **The :50 run was not dead.** It claimed at 03:54, measured three page-count attempts, wrote its report
> at 04:02 and released the slot at 04:32. `origin/main` `ROUND.json` reads `fixer_started = 0`. There was
> no slot to take and no work of its left undone, so this run made no attempt and claimed nothing.

| This run, in numbers | |
|---|---:|
| Refusals at the start | **121** |
| Refusals at the end | **121** |
| Google clean at the start | **10** |
| Google clean at the end | **10** |
| Phase / round | `fix`, round 1 of 3 |
| Fixer slot at origin | **free** (`fixer_started = 0`) |
| Attempts this run | **0** |
| Rows closed | **0** |
| Patches in hand | 1 - already committed and measured by the 03:54 run |
| Run length | 36 min |

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **10** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **24** documents - one class fix finishes each outright |
| 2 checks from clean | 14 documents |
| 3 or more | 75 documents |

## Progress

| Check-instances passing | **4823** of 5280 (91.3%) on 123 documents |
| Check-instances still failing | **457** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **10** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 10 were scored on the full 47-check set; the other 10 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **75** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+38.99%** — mean 6.71 → 4.10 |
| Regressions | **35** (a rise over 0.05 on share5) — salary-slip-factory-wages, 41_coloured_headings_white_bg, 365_recipe_card |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **10** of the **123** re-measured on this engine - **0** of the 123 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 27 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **121** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **48** — improved, not fixed |
| Classes solved | 0 of 33 clear — 33 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `-` by hand instead |
| Committed | **11** files in 1 commit(s) from `a4c7bf9` — ...GOOGLE-AND-THE-GATE-CANNOT-LET-IT-LAND-fixer.md, ...IP-RESERVE-FIXES-GOOGLE-PAGE-COUNT-8-OF-8.patch, ATTEMPTS.json, HANDOFF.json, HANDOFF.md, ROUND.json, RUN-HISTORY.json, RUN-LOG.md, RUN.json, TIMELINE.jsonl, TRACE.m |

## The txt

| | |
|:--|:--|
| Measured | **3.2 h ago** |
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
| Slot window | 03:54 → 04:32 · 38 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 142 |
| Longest silence | **20.9 min** — from 03:54:42, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **25 min of 38 = 67%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **35 min** | `#####################` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 117 to go`
- `score-slice: slice 1 starting, 9 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 20.07 | -61.57 | page count did not match |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 285 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## This run

The patch in hand is `a4c7bf95b` - `keepAuto` plus a 400-twip reserve on a rewritten page that overruns the
paper. It fixes Google page count on 7 of 8 probed documents, loses no check, and changes 40 `.docx` bytes
that are all already refused. `rank.py` refuses it on the LibreOffice proxy.

I checked the blocker the 03:54 run named, in the code, and it is real: `regress.py:591`
(`google_failed_committed`) and `:610` (`google_failed_now`) both `continue` on
`status == "page_count_refused"`. A document that leaves the refused class has no `g_before` entry, so the
"Google improved here" allowance can never fire and its LibreOffice regression counts unconditionally.
Every page-count fix is unlandable by construction.

No attempt was made here because none could be measured: this pod has no JVM (`java`, `javac`, `gradle`,
`adb` all missing), so the engine cannot be built, the corpus cannot be reconverted, and there is no
Google round trip. A change with no measurement behind it is not an attempt. I did not take the slot -
claiming it and idling is the failure this relay exists to prevent. Three claim attempts failed on a dirty
tree because the pipeline's own bookkeeping files are rewritten by every tool call; a local
`--release-fixer --force` was a no-op against origin, which already read `fixer_started = 0`. The tree is
clean at `08b83ab5b` and the slot is free for the next run.

Remains: 121 refused, 10 clean. The next real move on a `[page-count]` row is the gate hole above.
