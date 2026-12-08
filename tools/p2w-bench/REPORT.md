# Fixer report - 2026-12-09 03:10

```
# P2W Fixer - Run Report

**09 Dec 2026 · slot 03:10 → 03:38 IST · 27 min**

> **3 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **4** documents - one class fix finishes each outright |
| 2 checks from clean | 3 documents |
| 3 or more | 47 documents |

## Progress

| Check-instances passing | **2059** of 2322 (88.7%) on 54 documents |
| Check-instances still failing | **263** |
| Kept attempts vs documents clean | **10** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **3** — 2 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **72** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+25.18%** — mean 6.71 → 5.02 |
| Regressions | **38** (a rise over 0.05 on share5) — salary-slip-factory-wages, 41_coloured_headings_white_bg, 365_recipe_card |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **54** re-measured on this engine - **0** of the 54 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **190** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **47** — improved, not fixed |
| Classes solved | 0 of 29 clear — 29 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `t16_columns` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 03:34 | **reverted** | 3/8 | one-line table cell box, hairline -> min(rowLineTw, LINE_FACTOR*cellSz), so a renderer with no exact line spacing lays before+natural instead of before+a hairline. 8 table documents vs HEAD: better 36 |
| 03:34 | **kept** | 3/3 | the 0.5 prose-column edge test (eeab1df6e) measured as a trade over the whole corpus: it buys one t16_columns pass (magazine-2col-pullquote-spanning) and breaks the rows of three documents - 315_gazet |

## Why nothing moved, in this run's own words

> Nothing moved in Google because this run spent its engine time on one document, and that document's
> remaining defect is not in the construct the model can change.
>
> `364_event_ticket` sits at `share5 0.25` in the LibreOffice proxy and 37/42 in Google. Its 5 failures
> are two constructs: `04_chars_missing` + `45_char_accuracy` from the 52-character rotated sidebar
> line written as a floating `wps:txbx` that Google rasterises, and `18_displacement` +
> `23_line_pitch` + `59_shape_anchor` from 44 floating `wp:anchor` drawings. The one construct a
> `w:before` / `w:line` change can reach is the second, and it was measured twice in LibreOffice
> (8 table documents, 3 better and 2 worse) and once in Google (37/42, the identical five checks). So
> the box is not the lever, and the other construct has no representation Google reads at the position
> the page drew it — that is a renderer limit, not a patch.
>
> The run's two landed patches are instruments, not documents: `docpick.py` could not see any of the
> 244 Google verdicts, and the `.txt` rows gate was red at HEAD. Both now read what they claim to read,
> which is what lets the next run pick a document that CAN go clean — `docpick.py --next` says
> `18_displacement` closes 4 documents that fail nothing else.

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

Accounts share 7% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2 min ago** |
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
| Slot window | 03:10 → 03:38 · 27 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 127 |
| Longest silence | **5.2 min** — from 03:13:40, after `attempt.py: recording an attempt` |
| Silences over 2 min | 5 |
| Time with no tool call | **17 min of 26 = 68%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `##` |
| build - compiling the engine | **7 min** | `########` |
| fix - diagnose and change the engine | **3 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **5 min** | `######` |
| other - not attributed to a tool | **2 min** | `###` |

The unattributed row is 9 distinct beat(s) that matched no phase. They said:

- `baseline released (forced)`
- `docpick.py engine key fixed: store had 244 records, tool said empty; committing`
- `attempt 1 on 364_event_ticket: one-line cell box = page line advance; corpus pass running`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `itr-computation-with-slab-table` | 68.82 | 17.08 | -51.74 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |
| `eq-fraction-03` | 31.73 | 2.75 | -28.98 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | page count did not match |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 301 item(s) you can close - run pending.py and take them in its order before the class below. pending.py row 1 is still 364_event_ticket, 2 of 3 attempts left. The cell box is CLOSED (LibreOffice and Google both negative). Next construct: 59_shape_anchor - the document carries 44 wp:anchor floating drawings and 1 wps:txbx holding the 52-char rotated sidebar line; Google does not lay floating drawings out from the anchor. Try the scoped textbox hoist first (single-line, no fill, no border) - the blanket hoist was reverted 07 Dec for regressing 12 documents. Then t16_columns: the 0.5 relaxation must carry the rows test with it (a prose column passes at 0.5 only where no left line shares a baseline with a right line), not be relaxed for every document whose right side looks like prose.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
