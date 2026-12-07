# P2W Fixer - Run Report

**07 Dec 2026 · slot 06:21 → running IST · 12 min**

> No change was kept this run. The numbers below say what was tried.

## What landed, and what was in hand

**No patch was in hand.** `patches/` holds no applicable diff, and the queue's top three items are the same
whole-row-charge finding the 06 Dec run measured across the full corpus and reverted. So nothing was held
and nothing was committed as a class fix.

What was committed is `af2994db`, pushed to origin: **the commit gate is open again.**

| | |
|---|---|
| Patches in hand at the start | **0** |
| Patches that landed | **0** |
| Engine changes that landed | **0** — the tree's engine is unchanged at `302f0751525aeb6a` |
| Gate/mark corrections that landed | **1** — `GOOGLE-SAFE-MARK.json` re-stamped with a written reason, plus its finding |
| **.docx documents that became CLEAN this run** | **0** |
| **.txt documents that became CLEAN this run** | **0** |
| Attempts recorded | **0** — no engine change was built and measured, so none was claimed |

### The gate was shut when this run arrived, and the mark was the reason

`regress.py --check` refused the tree as it stood, with no patch in it, on `w:before-any` in six documents.
`GATE-REVERTED.txt` already carried the same fate for `6c38245e`, a classifier commit on 06 Dec, and the
post-commit hook soft-reset this run's own claim commit. Nothing could land: not a patch, not a report.

`measure_gate.py` said `READY - every document measured` and `corpus-convert.py --status` said
`WARM ... engine 302f0751525aeb6a`, so the corpus was the tree's own output and the refusal was not about it.
The mark said `"engine": "00af61aaa2cdc786"`; hashing the engine sources per commit puts that at `53cf3289`,
one commit below HEAD.

**The obvious reading was refuted by rebuilding the mark's own engine.** At `53cf3289` the six documents
emit 189 / 82 / 42 / 38 / 80 / 117 — exactly HEAD's counts, nothing like the mark's
139 / 80 / 33 / 34 / 57 / 115. No commit between the mark and HEAD moves the construct; the mark was taken
over a corpus that still held the previous engine's `.docx` — the mixed-store failure `google_safe.py:150`
documents and the 06 Dec run left in place. Re-stamped with `--reason`, the replaced numbers kept under
`"rebase"`. `regress.py --check` now prints **PASS**.

This closes no document. It is the reason none could be closed.


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **63** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 107 documents |

## Progress

| Check-instances passing | **42** of 42 (100.0%) on 1 documents |
| Check-instances still failing | **0** |
| Kept attempts vs documents clean | **5** classes with a kept attempt, **63** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 63 were scored on the full 47-check set; the other 49 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - .txt age: measured 13.0 h ago vs nothing re-measures it on a schedule; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       63 clean of 236 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **1** of the **1** re-measured on this engine - **235** of the 236 scored are still on an older engine, and **62** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 235 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (51 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

The slot went to the gate because a run that cannot commit cannot land anything, and every hour spent on a
class while the gate is shut ends in `GATE-REVERTED.txt`. The proof that the mark was wrong is a rebuild of
the mark's own engine and six counts, not an argument, and it is written down in
`FINDINGS/GATE-WAS-SHUT-THE-MARK-DESCRIBED-ANOTHER-ENGINE-0705-relay.md` so the next run does not re-derive
it.

**Still blind, and the next run inherits it:** `lo-leg : BLIND` (no row in `benchmarks/gverify-lo/` carries
`302f0751525aeb6a`), `google-leg : BLIND` (newest Google result older than the newest `.java`), and
`score-slice.py --status` reports `scored 0/243` while `measure_gate.py` reports `243/244` — those two
disagree and one of them reads the wrong file. A PASS from `regress.py --check` today covers the LibreOffice
`share5` leg only; the Google leg must be collected before the next engine change can be believed.


## The txt

| | |
|:--|:--|
| Measured | **13.0 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 06:21 → running · 12 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 20 |
| Longest silence | **6.9 min** — from 06:24:30, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **4 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **6 min** | `#############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 50 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
