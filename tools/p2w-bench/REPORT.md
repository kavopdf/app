# Fixer report - 2026-11-30 00:53

```
# P2W Fixer - Run Report

**30 Nov 2026 · slot 00:53 → running IST · 44 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 213 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - kept change: 4 code commit(s) in this window, first: 18-page-count: the fit reserve was tested in Goo vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **48** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (55 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 01:36 | **lead** | 0/None | 8 page_count_refused documents re-rendered in Google at HEAD: 6 refuse again with the page-2 content listed, so the row was not stale. Three distinct causes found (anchored-shape overflow, real text o |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> No document moved this run, and the reason is arithmetic, not effort.
>
> **The gate is not the obstacle any more.** I converted the whole corpus on HEAD (three
> `corpus-slice.py` slices, 440 s measured) so that the third leg could actually run instead of
> skipping with "no .docx output directory". `regress.py --check` now reports all three legs and
> **PASSES** in 15 s. The carried blocker that said the gate was starved is closed.
>
> **What is left is the price of an engine change, and it is ~50 minutes.** `corpus-slice.py` keys
> each document on *(engine fingerprint, pdf content hash)*, so one engine edit makes all 214
> documents stale - there is no "only the affected ones" shortcut. Re-converting them cost 440 s
> measured this slot. Then `score-slice.py --status` reads `scored 0/213, 213 to go`, and a full
> score pass is ~43 minutes. Only after that can `rank.py` publish, `--stamp` be earned and the
> commit land. 50 minutes does not fit beside a report inside the slot, and a run that loses its
> report loses everything it learned. I chose not to start a 43-minute scoring pass at minute 55.
>
> **So I spent the remaining time on the one thing that could move a document for free: the Google
> truth.** I re-measured all eight residual `18_displacement` documents in real Google Docs at HEAD,
> through `probe-docx.sh` (13-25 s each). The prior run's table reproduced exactly - and then I
> proved part of its conclusion wrong:
>
> - `31_times_body_arial_headings` is **42/42 PASS** in Google, *and* `benchmarks/gverify-lo/` already
> carries it at `"passed": 42, "total": 42, "ok": true` on this engine. The prior run wrote "the
> store does not know it"; the live store does know it. The stale row it was reading is in
> `benchmarks/RANKING-25NOV.csv`, a 25 November snapshot that is historical by construction.
> - The other seven genuinely fail, 35/42 to 41/42, with real one-signed vertical errors. None of
> them is recoverable by bookkeeping.
>
> **Which means `18_displacement` has 7 real residuals, not 8, and not one of them can be moved
> without the engine change that the 50-minute measurement gates.** That is the whole finding of
> this slot, and it is written down in
> `FINDINGS/18-DISPLACEMENT-RESIDUAL-8-REMEASURED-AND-GATE-WHOLE-29NOV-2345.md` with every number
> and the commands that produced it. `HANDOFF.md` now carries the exact seven-command sequence the
> next run must spend its slot on, including the two prepared patches that apply clean and the
> warning that step 4 must start by minute 25 or not at all.
>
> **What I did not do:** I did not hand-edit a measurement store to turn a failing verdict into a
> passing one. A store written by hand is not a measurement.

## The txt

| | |
|:--|:--|
| Measured | **2.1 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 00:53 → running · 44 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 80 |
| Longest silence | **13.3 min** — from 00:58:32, after `pending.py: reading the pending gate` |
| Silences over 2 min | 6 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **8 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **20 min** | `###########` |
| record - attempt, handoff, class rows | **4 min** | `##` |
| report - the report and the chain | **0 min** | `#` |
| other - not attributed to a tool | **4 min** | `##` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `probing 60_page_border in real Google at HEAD`
- `probing 4 more page_count_refused docs in Google at HEAD`
- `probing remaining page_count_refused docs`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 25 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
