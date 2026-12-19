# P2W Fixer - Run Report

**19 Dec 2026 · slot 16:19 → running IST**

## Which stage, and the two numbers that decide it

**STAGE B.** Stage A is finished, and this run read that from the tools rather than from a brief:

| | |
|:--|--:|
| Google page-count refusals | **0 of 244** |
| LibreOffice page-count refusals | **0 of 244** |
| `gverify.py --report`, first line | `244 verified | 13 pass every check offered | 231 fail at least one | 0 refused (page count)` |

Both refusal counts are zero, so the order moves to Stage B: the pending list. `pending.py` prints
**PENDING (195)** - 228 of them closeable by a patch, 0 blocked on a Google measurement. Row 1 is
`regression:eq-fraction-03`, which had 3 of its 5 attempts spent when this run started.

## Clean count

Google first, LibreOffice second, both from the tools:

| renderer | clean, every check offered | of | refused |
|:--|--:|--:|--:|
| **Google Docs (primary)** | **13** | 244 | 0 |
| LibreOffice (secondary) | 62 | 244 | 0 |

The two halves are now on one engine: `gverify.py --report` reads `google 244 of 244, libreoffice
244 of 244` current against the engine in the tree (`76ea28c21e01ef34`), up from 239 and 243 when
the run began, because this run rebuilt the corpus from the tree's own source.

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 45 documents |
| 3 or more | 137 documents |

## What was tried - one attempt, row 1, measured and refused

**Attempt 4 of 5 on `regression:eq-fraction-03`: the charge cap (`-Dp2w.gxcap`).**

`googleLineExcessTw` charges one 1.18 em box per **mixed-size auto line**, and on a display-equation
sheet every line is one. A probe over 606 pages found **exactly four pages** whose charge exceeds
their own written content; `eq-fraction-03` is the worst at `extra=13277` against `written=12551` on
a `budget=16836` page.

| arm | what it does | eq-fraction-03 | verdict |
|:--|:--|--:|:--|
| `gxcap=1` clamp to written | `13277 -> 12551`, measured on the page | 57.10 -> **57.10** | **no-op**: the `.docx` is byte-identical, every zip entry compared by content. The page-end arms read the charge as a threshold, not a dose - which closes every dose, scope and clamp arm on this class |
| `gxcap=2` drop the charge when it exceeds written | corpus converted, **exactly 4 of 244** bodies change | 57.10 -> 49.42 | **refused**, see the table below |

The four documents that move, scored both ways on one pod, one engine, property on/off only:

| document | HEAD | `gxcap=2` | delta |
|:--|--:|--:|--:|
| `newsletter-3col-header-footer` | 6.31 | **89.67** | **+83.36** |
| `eq-fraction-03` | 57.10 | 49.42 | -7.68 |
| `eq-mixed-06` | 70.67 | 66.01 | -4.66 |
| `product-catalogue-code-left-price-right` | 70.44 | **0.47** | **-69.97** |

Three better, one destroyed by 83 points. `OWNERSHIP.md` §4d takes no regression of any type, so the
arm came out in the run that made it: engine reverted, corpus rebuilt on the tree's engine (244 of
244, stamp written), **`regress.py --check` PASS**.

## Progress

| Check-instances passing | **9759** of 10639 (91.7%) on 244 documents |
| Check-instances still failing | **880** |
| Kept attempts vs documents clean | **14** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - .txt age: measured 8.1 h ago vs nothing re-measures it on a schedule; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it; restamped rows: 215 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **37** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.57%** — mean 6.71 → 14.94 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **27** — improved, not fixed |
| Classes solved | 0 of 39 clear — 39 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## The txt

| | |
|:--|:--|
| Measured | **2026-12-19 09:16** - 8.1 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 16:19 → running · 1h 02m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 302 |
| Longest silence | **11.3 min** — from 16:27:01, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
| Time with no tool call | **22 min of 59 = 38%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **30 min** | `###########` |
| measure or build - a conversion, screen or compile writes no beacon | **24 min** | `#########` |
| other - not attributed to a tool | **2 min** | `#` |

The unattributed row is 9 distinct beat(s) that matched no phase. They said:

- `heartbeat from a run that does not hold fixer: relay: cloned, slot stale 51 min, releasing`
- `fixer: dead claim cleared by a new claim - ran 28 min, last heartbeat`
- `stage B: pending 195, row 1 = regression eq-fraction-03`

## Two things measured that the next run must not re-learn

1. **`measure1.py` is not an instrument for this document.** Raw `ConvertAll` scores the arm at
   **2.75**; the corpus path, which applies the merge step after `ConvertAll`, scores the same arm at
   **49.42**. A 46-point gap, and 2.75 is the best this document has ever scored - a run that reports
   it has scored a document the pipeline does not ship.
2. **`benchmarks/RANKING.csv` does not reproduce on a fresh pod.** Three documents whose `.docx` is
   byte-identical to the bytes the Google store's verdicts were measured on (all 244 compared:
   244 same, 0 different) read 24 to 39 points worse here than the table says -
   `very-long-single-column-table` 2.36 -> **41.32**, `table-across-page-break-repeated-header`
   2.01 -> **32.40**, `one-page-rotated-180-degrees` 43.32 -> **67.85**. Reproducible on this pod,
   and **not the fonts**: `fonts-fetch.sh` was run and not one of those numbers moved. The shape is a
   uniform sub-line shift (`median_pt` 3.36, 3.36), i.e. renderer-side. Stage B is 89 `[regression]`
   rows and every one of them is a comparison against that table, so the census in the finding has to
   run before 89 attempts are spent on what may be the instrument.

## Landed

| | |
|:--|--:|
| engine patches in hand | 1 built (both modes), **0 landed** - refused by §4d |
| commits pushed | 2 |
| rows closed | **0** - row 1 stays open at 4 of 5 attempts |
| attempts made | **1**, on `regression:eq-fraction-03` |
| pending rows remaining | **195** |

The two commits are the finding
(`FINDINGS/19DEC-THE-CHARGE-CAP-IS-A-TRADE-AND-THE-TABLE-DOES-NOT-REPRODUCE-ON-A-FRESH-POD-19DEC-relay.md`)
plus its attempt record, and a state-file fix: this run first wrote `last_attempt` as a top-level key
in `ATTEMPTS.json`, which made `pending.py` raise `AttributeError: 'str' object has no attribute
'get'` on every invocation. Caught by running the tool straight after writing the record, fixed, and
re-run clean - `PENDING (195)` again.

## What remains

Row 1 has **one attempt left**, and it must not be another dose of the charge, another scope on it,
or another clamp: `gxcap=1` proves those cannot see a charge's size once it crosses the budget. The
direction left is the one the 17 Dec finding named and nobody has built - **count lines, not boxes**.
`-Dp2w.debugFlow` already prints the fitted line count per page, and the Google render's line count
is readable from the PDF the store keeps.

**This run took 62 minutes** - claimed 16:19 IST, released 17:21 IST.
