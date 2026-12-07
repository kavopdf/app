# P2W Fixer — Relay Run Report

**07 Dec 2026 · slot 20:57 → running IST · 18 min**

> The header and the slot-window row are report.py's, and they name the :50 run's 20:57
> claim. This relay claimed the slot at 19:24 and held it from 19:17 to 21:15 IST, about
> 1 h 59 min. Every other number in the tool-backed tables is read from the tools.

```
# P2W Fixer - Run Report

**07 Dec 2026 · slot 20:57 → running IST · 18 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **18** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **18** documents - one class fix finishes each outright |
| 2 checks from clean | 17 documents |
| 3 or more | 75 documents |

## Progress

| Check-instances passing | **not measured on this engine yet** - no Google result carries the engine in the tree, so there is no population to score |
| Check-instances still failing | **unknown** - the same reason |
| Kept attempts vs documents clean | **6** classes with a kept attempt, **18** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **8** of those 18 were scored on the full 47-check set; the other 10 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - .txt age: measured 11.7 h ago vs nothing re-measures it on a schedule; charter: FIXER-BRIEF says: today       41 clean of 187 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       18 clean of 128 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **67** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+14.13%** — mean 6.71 → 5.77 |
| Regressions | **61** — price-list-2col-dense-right-aligned, salary-slip-factory-wages, 360_restaurant_menu |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **128** scored re-measured on this engine (08755fe5a1d35dd9) - every row was measured on `fcd536d1c5423b13` (97 of 128), newest 2026-12-07T15:31:03. **18** of the 128 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **3** run(s) for the 128 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **116** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **42** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |
| Committed | **11** files in 2 commit(s) from `236510a` — ATTEMPTS.json.bak, CLASS-HISTORY.jsonl, DEFECT-CLASSES.md, DocxWriter.java, ENGINE-STAMP.json, HANDOFF-ARCHIVE.jsonl, RESTAMP-TXT.jsonl, RUN-LOG.md, STATE-TXT.json, STATE.json, TIMELINE.jsonl |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 21:10 | **reverted** | 17/244 | Attempt 1: guard the pitch rung so it fires only where it moves the laid height closer to the page pitch. Full corpus re-measured on ab454eb0aaf2faa6: 17 improved, 18 worse (itr-computation-with-slab- |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **11.7 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 20:57 → running · 18 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 33 |
| Silences over 2 min | 0 |
| Time with no tool call | **0 min of 11 = 0%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `###` |
| build - compiling the engine | **7 min** | `##############` |
| measure or build - a conversion, screen or compile writes no beacon | **1 min** | `###` |
| record - attempt, handoff, class rows | **1 min** | `##` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `itr-computation-with-slab-table` | 68.82 | 17.16 | -51.66 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | page count did not match |
| `two-tables-stacked-with-no-gap` | 17.20 | 0.77 | -16.43 | 46/47, failing 18_displacement |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 194 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.


## Patches in hand

Two, both aimed at `regression:41_coloured_headings_white_bg` — 0.00 on the 15 Nov
baseline, 2.16 after the 27 Nov cell-box change, 14.14 after `accfd263` ("the pitch
rung is a table-level decision"), which also took it 42/42 → 41/42 in Google on
`18_displacement`, worst_dy 8.58, 20 of its runs out.

| # | patch | measured | verdict |
|---|---|---|---|
| 1 | rung fires only where it moves the laid height closer to the page pitch, within half a bucket | full corpus, engine `ab454eb0aaf2faa6`, 244 converted, 243 scored | **refused** — 17 improved, 18 worse, and this document did not move at all |
| 2 | rung fires only where the row is laid a bucket too tall to begin with | full corpus, engine `08755fe5a1d35dd9`, 244 converted, 243 scored, .txt 244 | **landed** — 0 improved, 0 worse, mean share5 identical at 5.765 |

Attempt 1's worst rises were `itr-computation-with-slab-table` 17.16 → 32.80 and
`marksheet-subject-left-marks-right` 10.71 → 23.23; its best drop was
`price-list-2col-dense-right-aligned` 27.89 → 2.69. It moved 129 documents and
`41_coloured_headings_white_bg` was not one of them.

Attempt 2 is HEAD's own gate with one requirement added, so it can only fire where
the unconditional gate fired — and the corpus says that is every row it fires on.
0 documents moved, `benchmarks/RANKING.csv` is byte-identical to HEAD.

**The finding.** On every row where the engine takes the rung, the row was already
laid a bucket too tall. The rung never fires on a row laid at the page pitch, so it
cannot be what took this document from 2.16 to 14.14. The 129 documents attempt 1
moved all moved because the looser guard refused rungs that were genuinely repairing
a row. `18_displacement` on `41_coloured_headings_white_bg` is unexplained and open.

## Landed

`b98dad1b` — the attempt-2 guard, with both tables re-measured and re-stamped on the
engine the tree contains:

    docx   no document got worse; 63 still worse than the 15 Nov baseline
    txt    233 of 244 clean (95.5%), no document worse than baseline
    gate   PASS — nothing got worse in both formats, and the table matches this engine

The tree at HEAD could not pass its own gate before this: the `.docx` and `.txt`
tables were stamped for an engine the tree does not contain, and `regress.py --check`
refused on a clean tree with nothing changed. That is why the first four minutes of
this run were a refusal, not a patch.

## This run, in numbers

| | |
|---|---:|
| `.docx` documents that became CLEAN | **0** |
| `.txt` documents that became CLEAN | **0** |
| `.docx` clean, before → after | 56 → 56 |
| `.txt` clean, before → after | 233 → 233 |
| mean share@5, before → after | 5.765 → 5.765 |
| attempts made | **2** |
| attempts landed | 1 |
| full-corpus measurements | 2 |
| documents converted and scored | 244 × 2 |

## What the next run should know

* `18_displacement` is skipped at its attempt limit, and the row for
  `41_coloured_headings_white_bg` now stands at attempt 1 of 5. The pitch rung is
  eliminated as a cause; the 27 Nov step (0.00 → 2.16) and the 04 Dec step
  (2.16 → 14.14) are still unattributed to a mechanism.
* A document LibreOffice cannot render will eat a whole 90 s per-document slot on
  every call and stall the corpus pass at a fixed count. `table-inside-two-column-page`,
  `Account_Opening_Form_Fillable_filled` and `Prakashan_Print_Fidelity_Handbook` all did
  this today. Seeding `pre/.soffice-fail` with the document's `<name>@<size>:<mtime>`
  key at `SOFFICE_FAIL_LIMIT` is the engine's own skip path and took the pass from
  205/243 stuck to 243/243.
* `regress.py --stamp --only docx` is not enough for a `DocxWriter` change: `scope.py`
  puts `DocxWriter.orderStamps()` in the `.txt` fingerprint, so the `.txt` half needs
  `restamp_txt.py --run` then `--apply` before the gate will pass.
