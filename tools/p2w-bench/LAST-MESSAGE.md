# P2W Fixer - Run Report

**19 Dec 2026 · slot 16:19 → running IST**

## Which stage, and the two numbers that decide it

**STAGE B.** Stage A is finished, and this run read that from the tools rather than from a brief:

| | |
|:--|--:|
| Google page-count refusals | **0 of 244** |
| LibreOffice page-count refusals | **0 of 244** |
| `gverify.py --report`, first line | `244 verified | 13 pass every check offered | 231 fail at least one | 0 refused (page count)` |

Both refusal counts are zero, so the order moves to Stage B: the pending list. `pending.py` printed
**PENDING (195)** when the run began - 228 of them closeable by a patch, 0 blocked on a Google
measurement - and prints **194** now, because row 1 is closed.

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

## What was tried - three arms, row 1, all measured

**`regression:eq-fraction-03`, the Google line-box charge (`GOOGLE_LINE_EM = 1.18`).**
`googleLineExcessTw` charges one 1.18 em box per **mixed-size auto line**, and on a display-equation
sheet every line is one. A probe over 606 pages found **exactly four pages** whose charge exceeds
their own written content; `eq-fraction-03` is the worst at `extra=13277` against `written=12551` on
a `budget=16836` page. Three arms, each built, converted, measured before and after, compared with
HEAD:

| arm | what it does | changed | result | verdict |
|:--|:--|--:|:--|:--|
| clamp the charge to `written` | `13277 -> 12551`, measured firing | 0 of 244 (byte-identical) | 57.10 -> **57.10** | **no-op**: the page-end arms read the charge as a threshold, not a dose. Closes every dose, scope and clamp arm on this class |
| drop the charge when it exceeds `written` | 4 of 244 bodies move | 4 | newsletter-3col-header-footer 6.31 -> **89.67** (+83.36), product-catalogue 70.44 -> 0.47, eq-fraction-03 57.10 -> 49.42, eq-mixed-06 70.67 -> 66.01 | **refused** - one document destroyed by 83 points |
| drop it only where the page has **no table rows** | 2 of 244 bodies move | 2 | eq-mixed-06 70.67 -> **66.01** (-4.66), product-catalogue 70.44 -> 70.44, the other two unchanged | **no regression, not landable** - see below |

The third arm is the first on this class with no regression. It could not be landed, and the reason
is not the arm.

## The thing that actually blocks this pipeline today

With that arm as the default, corpus rebuilt and scored 243 of 243, `rank.py` refused to publish:

```
rank.py: verdict 'REGRESSION: 3 document(s) worse than baseline'
         very-long-single-column-table 2.36 -> 41.32
         table-across-page-break-repeated-header 2.01 -> 32.40
         one-page-rotated-180-degrees 43.32 -> 67.85
```

Those three documents were **not touched by any arm in this run**. Their `word/document.xml` is
byte-identical to the bytes the store's verdicts were measured on - all 244 compared, 244 same, 0
different. They simply read 24 to 39 points worse on this pod. Reproducible here (each measured
twice, same answer), and **not the fonts**: `fonts-fetch.sh` was run and not one number moved. The
shape is a uniform sub-line shift (`median_pt` 3.36, 3.36), i.e. renderer-side, not a reflow.

Consequence: **no commit can be made from a fresh pod** while that stands - the gate refused even the
reverted tree until `benchmarks/` was restored to the committed tables. Stage B is 89
`[regression]` rows and every one of them is a comparison against that table, so this is a candidate
explanation for runs that spend a slot and land nothing. `benchmarks/` was restored, the engine
reverted, the corpus rebuilt on the tree's engine, and `regress.py --check` **PASS** - the tree is
left committable.

## Progress

| Check-instances passing | **9759** of 10639 (91.7%) on 244 documents |
| Check-instances still failing | **880** |
| Kept attempts vs documents clean | **14** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **7 disagreement(s)** - .txt age: measured 8.6 h ago vs nothing re-measures it on a schedule; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it; restamped rows: 215 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **37** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.57%** — mean 6.71 → 14.94 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **27** — improved, not fixed |
| Classes solved | 0 of 39 clear — 39 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `regression:eq-fraction-03` by hand instead |

## The txt

| | |
|:--|:--|
| Measured | **2026-12-19 09:16** - 8.6 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 16:19 → running · 1h 29m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 381 |
| Longest silence | **11.3 min** — from 16:27:01, after `pending.py: reading the pending gate` |
| Silences over 2 min | 8 |
| Time with no tool call | **33 min of 88 = 38%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **51 min** | `#############` |
| fix - diagnose and change the engine | **5 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **27 min** | `#######` |
| other - not attributed to a tool | **3 min** | `#` |

The unattributed row is 11 distinct beat(s) that matched no phase. They said:

- `heartbeat from a run that does not hold fixer: relay: cloned, slot stale 51 min, releasing`
- `fixer: dead claim cleared by a new claim - ran 28 min, last heartbeat`
- `stage B: pending 195, row 1 = regression eq-fraction-03`

## Landed

| | |
|:--|--:|
| engine patches in hand | 3 arms built, **0 landed** - two refused by §4d, the third blocked by the gate |
| commits pushed | 3 |
| rows closed | **1** - `regression:eq-fraction-03` closes at its 5-attempt budget with the dose axis eliminated by measurement; pending 195 -> 194 |
| attempts made | **3**, all on `regression:eq-fraction-03` |
| documents improved | 1 (`eq-mixed-06` -4.66, on the unlanded arm) |
| pending rows remaining | **194** |

The commits are the finding
(`FINDINGS/19DEC-THE-CHARGE-CAP-IS-A-TRADE-AND-THE-TABLE-DOES-NOT-REPRODUCE-ON-A-FRESH-POD-19DEC-relay.md`),
the attempt records, and a state-file fix: this run first wrote `last_attempt` as a top-level key in
`ATTEMPTS.json`, which made `pending.py` raise `AttributeError: 'str' object has no attribute 'get'`
on every invocation. Caught by running the tool straight after writing the record, fixed, re-run
clean.

## What remains, in order

1. **Explain the three documents** - `soffice --version` and a page-geometry diff between the source
   PDF and this pod's render of the same `.docx`. Until then nothing lands from a fresh pod.
2. **Land the third arm** once (1) is answered: 2 documents' bytes, one better by 4.66, none worse.
3. **Row 2** of the pending list, and the direction the 17 Dec finding named and nobody has built -
   **count lines, not boxes**: `-Dp2w.debugFlow` prints the fitted line count per page, and the
   Google render's line count is readable from the PDF the store keeps.

**This run took 89 minutes** - claimed 16:19 IST.
