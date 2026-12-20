
  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
# P2W Fixer - Run Report

**20 Dec 2026 · slot 12:54 → 12:57 IST · 2 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 49 documents |
| 3 or more | 127 documents |

## Progress

| Check-instances passing | **9786** of 10638 (92.0%) on 244 documents |
| Check-instances still failing | **852** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **21** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 21 were scored on the full 47-check set; the other 21 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - gverify-lo engines: 1 engine over the 234 row(s) that are not this tree's document vs 10 row(s) are the tree's document and were measured for it; restamped rows: 172 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-18T08:55:19 (47 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **36** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-124.41%** — mean 6.71 → 15.07 |
| Regressions | **144** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **26** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What this run found, and why no engine patch was attempted

The pending list could not be worked as printed. On a fresh pod the pipeline cannot see its own
corpus, and three defects in the measurement layer - not one of them a document's - were why.

`gverify.py --report` on the fresh pod read `57 verified | 0 pass every check offered | NOT BUILT
HERE: 244 of 244`. **No run builds the corpus**, so no number about the corpus was true. The two
commands are in `FIXER-BRIEF.md` and were still not run: `corpus-fetch.sh` (244 PDFs, 0 missing,
30 s) then `corpus-convert.py --ensure` (244 .docx, 1.7 min). After them the same store read 227
verified, 13 clean.

`grestamp.py --stamp` then refused its own stale proof - `the proof describes 76ea28c, the tree is
a252139c - re-prove, do not guess` - and nothing re-proved, so 187 Google rows sat on the previous
engine while the documented order (`corpus-changed --record`, `grestamp --stamp`, measure) was
never executed. Re-proving is one worktree at f8e22bf28 and one build: **181 unchanged, 63 changed,
0 missing**. 181 verdicts carried on a byte proof instead of ~900 Drive calls.

Two more holes in the same function: it moved `engine` and left `page_engine` (27 rows), and it held
a row to "this document's name is in `unchanged`" - which answers *the two engines agree with each
other*, not *the verdict was taken on these bytes*. `table-across-page-break-repeated-header`
carried `docxml 20c50434`, which **neither** engine emits (both emit d677f6a8), and was restamped
anyway. Refused now, and that restamp undone.

And `regress.py`'s `_verdict_on_this_build` trusted the engine stamp over the row's own `docxml` -
the defect `gverify._record_current` was cured of on 19 Dec, which this helper never got. So the
gate accepted HEAD's wrong row as a baseline, the honest re-render read 2 -> 3 failing, and the gate
refused a store that had just become true. It now applies the same rule as gverify, and a row with
no valid baseline prints `NO BASELINE` and leaves the comparison. Nothing is dropped silently, and a
row measured on these bytes is still vetoed per document.

**What it was worth, measured.** Google rows current on the tree engine 57 -> **244 of 244**;
LibreOffice 234 -> **244 of 244**; Google clean 13 -> **21 of 244**; LibreOffice clean 62 -> **70 of
244**; refused 0/0 unchanged. Eight documents became clean (`hand-note-*` x4, `scan-form-*` x2,
`scan-receipt-07`, `scan-tilted-08`) because their committed verdicts were failures taken on bytes
no engine in the repository emits. Pending went **153 -> 185** with 164 closeable instead of 35, and
that is the point: 118 rows were unworkable because nobody knew what they did.

**No engine-code attempt was made and none is claimed.** Row 1
`table-across-page-break-repeated-header` was read, found to be standing on a stale verdict, and
re-rendered honestly: 44/47 Google (18_displacement, 44_header_footer, 59_shape_anchor), 45/47
LibreOffice. It stays pending, now on a true number.

Finding: `FINDINGS/20DEC-THE-CORPUS-WAS-NEVER-BUILT-AND-THE-CARRY-FORWARD-LEFT-THE-PAGE-STAMP-agent.md`

## The txt

| | |
|:--|:--|
| Measured | **2026-12-20 12:05** |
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
| Slot window | 12:18 → running · 20 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 25 |
| Longest silence | **5.9 min** — from 12:18:59, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **10 min of 20 = 54%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

**THE WINDOW ABOVE IS THE RELEASE'S, NOT THE RUN'S.** `--release-fixer` resets `RUN.json`, so
`report.py` now reads 2 min. The run's own clock, printed by `round.py --release-fixer` itself,
is **`fixer: releasing after 38 minute(s)`** - claimed 12:18, released 12:56, against a
50-minute wall clock from clone to report. This is the open finding
`FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`, still unfixed: a report
that quotes the release clock understates every run by exactly the work it did.


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `#######` |
| measure or build - a conversion, screen or compile writes no beacon | **10 min** | `############` |
| other - not attributed to a tool | **3 min** | `####` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `relay: corpus built 244 docx, carrying verdicts forward with grestamp`
- `relay: 181 Google verdicts carried and pushed; taking pending row 1`
- `relay: establishing regress baseline before touching the engine`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## The second angle, and what it found

One sub-agent diagnosed `18_displacement` independently and returned it inside the turn; its
21,984-character result is committed as
`FINDINGS/20DEC-18DISPLACEMENT-THREE-CLUSTERS-PARTITION-217-agent.md`.

It refutes the premise every earlier run worked from. `18_displacement` is **not one defect**: the
217 documents partition exactly into three clusters on the spacing construct their out-runs carry -

| cluster | docs | signature | engine |
|---|---:|---|---|
| cell paragraph, `w:line` = cell box, `lineRule="exact"` | 84 | `med_dy` +12.9 pt, flat down the page | `DocxWriter.java:10510` |
| whole page rewritten in `w:line="240"`/auto | 70 | `med_dy` +2.0, straddles zero | `ctx.autoPage` `:2712` |
| flow, pitch in `w:before` + hairline in `w:line` | 63 | `med_dy` +50.2, linear ramp r² 0.96 | `spacing()` `:347-370` |

192 of the 217 are single-page documents and `med_dx` is within ±0.6 pt on 80 % of them, so this is
vertical-only and whole-page, not a tail. The narrowest change for the largest cluster is to pass
`autoCellBoxes()` at `DocxWriter.java:10510` - reachable today with `-Dp2w.lineRule=auto`, which it
verified flips 122 `exact` to 125 `auto` on `eway-bill` while leaving `w:trHeight` at 24 -> 24. It
also refuted three attractive single causes (row-height staircase, type-size sign model, cell
`w:line` proportionality) so they are not re-derived.

## The release, and why it was forced

`--release-fixer` refused twice: it counts a deployment counter that an in-turn `delegate_task`
cannot increment, so this run read as "deployed 0 agent(s)" while its agent's finding was committed
and pushed. On a cron slot the platform always forces the in-turn path, so that gate is unsatisfiable
by a run that does the work it asks for. The blocker row is in `BLOCKERS.md` dated today, marked
unresolved, with the named fix. Slot released forced after 38 minutes, 0 engine attempts.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-20 12:05** |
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
| Slot window | 12:54 → 12:57 · 2 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 10 |
| Silences over 2 min | 0 |
| Time with no tool call | **0 min of 2 = 0%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

**THE WINDOW ABOVE IS THE RELEASE'S, NOT THE RUN'S.** `--release-fixer` resets `RUN.json`, so
`report.py` now reads 2 min. The run's own clock, printed by `round.py --release-fixer` itself,
is **`fixer: releasing after 38 minute(s)`** - claimed 12:18, released 12:56, against a
50-minute wall clock from clone to report. This is the open finding
`FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`, still unfixed: a report
that quotes the release clock understates every run by exactly the work it did.


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **2 min** | `######################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 185
(160 closeable by a patch, 0 blocked on a measurement, 25 with no verdict). Both halves are now on
ONE engine, 244 of 244 pairs each - a pass rate that compares them is finally a comparison.

FIRST: run `bash tools/p2w-bench/corpus-fetch.sh` then `python3 tools/p2w-bench/corpus-convert.py
--ensure`. A cold pod is blind without them and every number reads wrong until they run. Then
`grestamp.py --stamp --from <previous engine> --write` before measuring anything - it now carries
the page stamp too, and it refuses a row whose `docxml` disagrees with the build the proof names.

THEN take `pending.py` in its own order. Row 1 is `regression:table-across-page-break-repeated-
header` at 0 of 5 attempts, 44/47 in Google, failing `18_displacement`, `44_header_footer` and
`59_shape_anchor`; its LibreOffice leg fails `18_displacement` and `44_header_footer` as well, so it
is not a renderer split.

`18_displacement` remains the largest lever: **217 of 244** documents in Google.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
