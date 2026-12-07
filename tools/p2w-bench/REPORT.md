# Fixer report - 2026-12-07 06:21

```
# P2W Fixer - Run Report

**07 Dec 2026 · slot 06:21 → running IST · 46 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **63** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 107 documents |

## Progress

| Check-instances passing | **not measured on this engine yet** - no Google result carries the engine in the tree, so there is no population to score |
| Check-instances still failing | **unknown** - the same reason |
| Kept attempts vs documents clean | **5** classes with a kept attempt, **63** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 63 were scored on the full 47-check set; the other 49 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; .txt age: measured 13.6 h ago vs nothing re-measures it on a schedule; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       63 clean of 236 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **236** scored re-measured on this engine (fcd536d1c5423b13) - every row was measured on `00af61aaa2cdc786` (235 of 236), newest 2026-12-07T00:18:09. **63** of the 236 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 236 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `content-present-wholly-displaced` - taken from the pending list (51 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `content-present-wholly-displaced` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:06 | **lead** | 0/50 | 18_displacement / the pre-table spacer: the gap is declared as before+line and Google draws only 0.765 of it, so every block under a spacer sits 0.235*gap high. HEAD spends a fixed 70% into w:before a |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> The slot went to the gate because a run that cannot commit cannot land anything, and every hour spent on a
> class while the gate is shut ends in `GATE-REVERTED.txt`. The proof that the mark was wrong is a rebuild of
> the mark's own engine and six counts, not an argument, and it is written down in
> `FINDINGS/GATE-WAS-SHUT-THE-MARK-DESCRIBED-ANOTHER-ENGINE-0705-relay.md` so the next run does not re-derive
> it.
>
> **Still blind, and the next run inherits it:** `lo-leg : BLIND` (no row in `benchmarks/gverify-lo/` carries
> `302f0751525aeb6a`), `google-leg : BLIND` (newest Google result older than the newest `.java`), and
> `score-slice.py --status` reports `scored 0/243` while `measure_gate.py` reports `243/244` — those two
> disagree and one of them reads the wrong file. A PASS from `regress.py --check` today covers the LibreOffice
> `share5` leg only; the Google leg must be collected before the next engine change can be believed.

## The txt

| | |
|:--|:--|
| Measured | **13.6 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 06:21 → running · 46 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 66 |
| Longest silence | **11.1 min** — from 06:34:42, after `lastmessage.py: checking a tool's output` |
| Silences over 2 min | 5 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **22 min** | `###########` |
| measure or build - a conversion, screen or compile writes no beacon | **18 min** | `#########` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **3 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `gate unblocked and pushed; writing the full report`
- `corpus rebuild on the merged engine fcd536d1 before re-marking`
- `attempt 1: spacer takes the whole gap when the page has the room (before+line unchanged, so LO cannot move)`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 52 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
