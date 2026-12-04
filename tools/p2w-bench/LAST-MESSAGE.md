# Fixer report - 2026-12-04 21:59

```
# P2W Fixer - Run Report

**04 Dec 2026 · slot 21:59 → 22:47 IST · 48 min**

> No change was kept this run. The numbers below say what was tried.

**This run landed no engine change. It unblocked the phase machine and it attributed the worst
regression in the corpus with a measurement, leaving the landing as a one-pass job.**

1. **The phase machine was stopped in front of finished work.** `measure_gate.py` printed `READY - every
   document measured` (243 of 244 scored, 1 exempt, 0 blocking) while `ROUND.json` still read
   `phase: measure`. `round.py --advance` was gate-proved and had never been called, so every fixer run
   that reads `--phase` first and stops on "not fix" was stopping in front of a finished phase. Advanced
   `measure -> classify`. The next blocker is the classifier's: `classify_gate.py` refuses because
   `DEFECT-CLASSES.md` covers 213 documents against 243 scored - 30 scored documents (the `checkbox-*`
   and `eq-display-*` families) are in no class.

2. **The worst regression is attributed: commit `8fb4f503`, 27 Nov - ten twips off every pitch-bound
   table row.** `table-with-no-header-row` 0.61 (15 Nov) -> 46.58 (today). Two patches written, both
   measured on this pod against HEAD on the same instrument that writes RANKING.csv:

   | document | 15 Nov | HEAD | P1 narrow guard | P2 full revert |
   |---|---:|---:|---:|---:|
   | table-with-no-header-row | 0.61 | 46.58 | 35.67 | **0.85** |
   | boq-tender-bill-of-quantities | 7.10 | 41.48 | 31.43 | **0.69** |
   | very-long-single-column-table | 6.87 | 38.84 | 41.50 | **3.00** |
   | balance-sheet-and-profit-loss | 6.20 | 36.69 | 25.90 | **0.52** |

   Not landed, because it changes the layout of `mobile-bill` and `electricity-bill`, which are 47/47 in
   Google today, and the Google re-take does not fit the slot. P1 is refuted as the answer - it makes
   `very-long-single-column-table` worse. Both patches, the mechanism and the landing path are in
   `tools/p2w-bench/FINDINGS/REGRESSION-PITCH-RUNG-04DEC-fixer.md`.

3. **The commit gate is right, not dead.** An engine change needs the corpus re-measured on the new
   engine: convert ~13 min + `score-slice.py` until DONE ~43 min. That is a 55-minute pass and it did not
   fit what was left. Recorded as `lead`, 0 moved.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **72** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 33 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **4432** of 4671 (94.9%) on 107 documents |
| Check-instances still failing | **239** |
| Kept attempts vs documents clean | **7** classes with a kept attempt, **72** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **13** of those 72 were scored on the full 47-check set; the other 59 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  220 clean of 236 in txt vs the stores say: ['today       72 clean of 236 scored in Google;  220 clean of 236 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.44%** — mean 6.71 → 7.62 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **34** of the **107** re-measured on this engine - **129** of the 236 scored are still on an older engine, and **38** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **3** run(s) for the 129 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (51 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 22:46 | **lead** | 0/None | 27nov pitch rung (8fb4f503) attributed by measurement across three engines; patch 0002 restores 4 docs (46.58->0.85, 41.48->0.69, 38.84->3.00, 36.69->0.52) but changes mobile-bill/electricity-bill lay |

## Why nothing moved, in this run's own words

> The slot went to the state machine and to the worst regression, and neither produced a landed change.
>
> **1. The phase machine was sitting in `measure` with its work finished.** `measure_gate.py` printed
> `READY - every document measured` (243 of 244 scored, 1 exempt, 0 blocking) while `ROUND.json` still
> read `phase: measure`. `round.py --advance` was gate-proved and had simply never been called, so every
> fixer run that reads `--phase` first and stops on "not fix" has been stopping in front of a finished
> phase. Advanced measure -> classify this run. It is now the classifier's turn, and `classify_gate.py`
> refuses: `DEFECT-CLASSES.md` covers 213 documents, `RANKING.csv` scores 243, and 30 scored documents
> (the `checkbox-*` and `eq-display-*` families) are in no class at all. That is the next blocker and it
> is a classifier job, not a fixer one.
>
> **2. The worst regression is attributed and measured, and it is blocked by Google, not by LibreOffice.**
> `table-with-no-header-row` 0.61 -> 46.58 is commit `8fb4f503` (27 Nov): 10 twips off every pitch-bound
> table row. `FINDINGS/0002-revert-the-27nov-pitch-rung.patch` restores it to 0.85 and restores three more
> of the top regressions (41.48 -> 0.69, 38.84 -> 3.00, 36.69 -> 0.52), measured on this pod against HEAD
> on the same instrument that writes RANKING.csv. It is not landed because it changes the layout of
> `mobile-bill` and `electricity-bill`, which are 47/47 in Google today on an older engine, and the Google
> re-take cannot be run inside this slot. Landing it on proxy evidence would risk two clean documents to
> fix four.
>
> **3. The commit gate is right.** An engine change needs the corpus re-measured on the new engine:
> pod-prep convert (~13 min) + `score-slice.py` until DONE (~43 min). That does not fit the remaining
> slot, and the gate refuses the commit until it is done - correctly, because otherwise "no document got
> worse" is a sentence rather than a measurement.

### The run before this one said

>
>
> No document moved because no engine change was attempted: the slot went to the instrument that
> chooses the work. `pending.py` was handing 38 documents to future runs as regressions whose Google
> render had not lost a check - measured against the last verdict committed before `8fb4f503` (27 Nov),
> the single commit that raised share5 on the documents at the top of the list. Working those 38 in
> share5 order would have spent runs trading a Google number for a LibreOffice number, which is the
> trade `regress.py` exists to refuse. The list went 90 -> 52, 67 regression rows -> 29, 0 promoted,
> and every row that remains has lost at least one Google check.

Accounts share 12% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **4.4 h ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 21:59 → 22:47 · 48 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 29 |
| Longest silence | **24.6 min** — from 22:07:25, after `corpus-slice: 20 of 98 converted` |
| Silences over 2 min | 6 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `##` |
| build - compiling the engine | **7 min** | `###` |
| fix - diagnose and change the engine | **3 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **28 min** | `#############` |
| report - the report and the chain | **0 min** | `#` |
| other - not attributed to a tool | **3 min** | `##` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `measuring 7 docs on HEAD (harness check vs RANKING.csv)`
- `18_displacement -> lead`
- `writing the report`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 107 item(s) you can close - run pending.py and take them in its order before the class below. land the 18-displacement cellBaseY-rowTopPagePt lead (FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md) - it is a bounded change on the single-paragraph cell path with two falsifiers named

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
