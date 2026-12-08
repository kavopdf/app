# P2W Fixer - Run Report

**09 Dec 2026 · slot 00:16 → 00:49 IST · 32 min**

> No change was kept this run. Two attempts on row 1, both measured on the full corpus; the second improved two documents and Google refused the page it made.

## What this run did - row 1, `regression:eq-inline-01`

**Two attempts, both measured on the full corpus, neither kept.** The row is still open at 2 of 5.

The defect is not the superscript fold. `eq-inline-01`'s first body line is drawn as ONE baseline at
y=116.27 (x 72.0 -> 523.3) with the exponent "2" at x 228.5..233.0 raised 3.77 pt; the clustering
correctly puts the "2" on its own line, and then the **segment pass** reads the 9.26 pt hole it leaves
between "r" (ends 228.01) and "and" (starts 237.27) as a field boundary and cuts. The clause "and the
circumference is C = 2pi r, so the ratio A/C = r/2" was written as a paragraph of its own, indented 237 pt.

* **Attempt 1** - a look-back in the clustering loop so a glyph joins any line whose baseline it shares.
  It works and changes nothing: eq-inline-01 6.16 -> 6.16, eq-matrix-05 23.67 -> 23.87. The cut is
  downstream of the clustering. Reverted.
* **Attempt 2** - the wide-gap cut ignores a gap that holds a SCRIPT mark (a line <= 0.9x the host size,
  0.2..0.55 em off its baseline, at most three glyphs) and still cuts any gap wider than 1.5 em. Full
  corpus, 244 converted / 243 scored on engine `668c411aa45e6bb8`: **eq-inline-01 6.16 -> 4.86** (text
  recall 96.83 -> 98.41), **eq-display-02 2.35 -> 1.66**, eq-matrix-05 unchanged at 23.67, and
  eq-mixed-06 / eq-fraction-03 / eq-integral-04 within +0.06. `regress.py --check` PASSED both formats.

**Why it did not land: Google.** `google_safe.py` refused it - `eq-inline-01: w:drawing 28 now, the mark
has 15`, `wp:anchor 28 now`, and 23 of the drawings sit in one paragraph: with the clause back in its
line the writer takes the page's positioned path and emits one anchored text box per line, which Google
does not read. The numbers are in `FINDINGS/09DEC-EQ-INLINE-01-THE-CUT-NOT-THE-FOLD-fixer.md`, with the
next question: why the merged paragraph trips that path.

**A tool defect met on the way:** `pending.py` hands the row out as `regression:eq-inline-01` and tells
the run to record attempts with `attempt.py --class`, but `attempt.py`'s CLASS_RE rejects both the
prefixed id and the bare document name, even with `--force`. The attempts are in the ledger through
`skip.py` (2 of 5); `ATTEMPTS.json` carries the count but no history entries, which is why the Progress
row above reads 0 attempts for a run that made two.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |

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
| **Fixed - Google, every applicable check** | **0** of the **54** scored re-measured on this engine (8ed6314ca0c29f8c) - every row was measured on `a0b1b9d305c45a43` (29 of 54), newest 2026-12-08T18:27:20. **0** of the 54 were usable on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 54 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **190** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **47** — improved, not fixed |
| Classes solved | 0 of 28 clear — 28 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> Row 1 was `regression:eq-inline-01`, and the run did not land it. Two attempts, both measured
> on the full corpus, and the second is the reason this is not a blank run: suppressing the cut
> that puts a clause on its own row moves eq-inline-01 6.16 -> 4.86 and eq-display-02 2.35 -> 1.66,
> with nothing else outside +0.06 and regress.py --check passing both formats.
>
> It did not land because Google refuses the page it makes. With the clause back in its line the
> writer takes the page's positioned path and writes 23 anchored text boxes - w:drawing and wp:anchor
> 15 -> 28 on that one document - and Google does not read the text of a floating drawing. The
> LibreOffice gate cannot see this: share5 improved by 1.30. That gap between the proxy and the
> renderer the user opens is exactly what google_safe.py exists to catch, and it caught it.
>
> So the row is not "cannot be fixed" - it is "this construct fixes the layout and breaks the
> container". The next attempt has one question to answer and it is not about the cut at all:
> why does the merged paragraph trip the writer's positioned path on this page. That is in
> FINDINGS/09DEC-EQ-INLINE-01-THE-CUT-NOT-THE-FOLD-fixer.md, with the numbers a later run needs.
>
> The 23 minutes of "measure or build" are the honest cost of one full-corpus measurement:
> 244 converted in 1.3 min, then 243 scored in three slices, then rank.py. No document became
> CLEAN in Google this run, in either format, because no patch landed.

### The run before this one said


Accounts share 4% of their significant words - a different account (the cut is 50%).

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
| Slot window | 00:16 → 00:49 · 32 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 198 |
| Longest silence | **11.0 min** — from 00:19:23, after `attempt.py: recording an attempt` |
| Silences over 2 min | 2 |
| Time with no tool call | **13 min of 32 = 43%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **2 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **23 min** | `#################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 111 to go`
- `score-slice: slice 1 starting, 3 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `itr-computation-with-slab-table` | 68.82 | 17.08 | -51.74 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |
| `eq-fraction-03` | 31.73 | 2.75 | -28.98 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | page count did not match |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 276 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
