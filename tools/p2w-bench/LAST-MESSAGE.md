# P2W Fixer - Run Report

**04 Dec 2026 · slot 19:15 → 20:13 IST · 58 min**

> **3 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **71** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **30** documents - one class fix finishes each outright |
| 2 checks from clean | 34 documents |
| 3 or more | 101 documents |

## Progress

| Check-instances passing | **177** of 178 (99.4%) on 4 documents |
| Check-instances still failing | **1** |
| Kept attempts vs documents clean | **7** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **13** of those 71 were scored on the full 47-check set; the other 58 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - attempts: RUN.json counter 3 vs ATTEMPTS.json history 2 |
| Document-moves this run | **3** — 3 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.44%** — mean 6.71 → 7.62 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **3** of the **4** re-measured on this engine - **232** of the 236 scored are still on an older engine, and **68** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 232 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (50 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 19:26 | lead | 0/None | agent `boq-A-01`: the rung `8fb4f503` (27 Nov) is the whole rise on `boq-tender-bill-of-quantities` - 7.10 / 0.62 / 41.95 / 41.48 across baseline, pre-rung, rung, HEAD, instrument calibrated at both ends against the published table. |
| 19:52 | lead | 0/None | agent `veryB-02`: of the top 40 share5 regressions, 15 worse in Google, 13 neutral, 12 better since the rung. The share5 list is the wrong work list at 62%. |
| 19:46 | **kept (instrument)** | 0/None | `pending.py`: a share5 regression that lost no Google check since `8fb4f503` is a proxy row, not first work. PENDING 90 -> 52, regression rows 67 -> 29, 0 promoted, every remaining row lost a check. Commit `bd43857e`. |
| 20:38 | **kept (instrument)** | 0/None | its guard measurement: the reference must have been offered no more checks than today (0 documents hit it); a shallow clone returns `{}` and every row behaves as before; 6.3 s against 9.2 s for all 244. |

## The change that landed

`tools/p2w-bench/pending.py`, commit `bd43857e`, finding
`FINDINGS/REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md`.

`pending.py` put 67 `[regression]` rows at the top of the work, each justified by "share5 rose against
the 15 Nov baseline". share5 is a LibreOffice measurement, and the charter's first rule is that Google is
the truth and LibreOffice is a proxy. The list could not separate a document whose Google render got
worse from one whose proxy number got worse while Google did not notice: the existing code closed a row
only when the document was fully CLEAN in Google, so a document that still failed three checks - but the
same three as before the rise - stayed at the top, indistinguishable from one that had lost a check.

`git log` on the engine between the baseline and HEAD, plus a render at each candidate commit and its
parent, gives the rise one cause: `8fb4f503` (27 Nov), the table-row rung. The last Google verdict
committed before 27 Nov 02:13:46 is therefore a well-defined reference for every row. Of 73 share5
regressions, 45 lost no Google check since it and 28 lost at least one. A second, independent reading of
the same history (count-based, top 40) splits 15 worse / 13 neutral / 12 better; on the 41 documents both
methods cover they agree on 38, and all 3 disagreements are mine-says-worse, so the change errs toward
keeping work.

| | before | after |
|---|---:|---:|
| `PENDING` | **90** | **52** |
| `[regression]` rows | **67** | **29** |
| closed by a measurement (proxy, listed not deleted) | 17 | 55 |
| newly promoted to regression | — | **0** |

Nothing was deleted: the 38 demoted rows are still printed, at the end, as `regression-proxy`, exactly as
the existing fully-clean rows were. The rung is not wrong - `mobile-bill` and `electricity-bill` went
46/47 -> 47/47 across it and `boq` went 45/47 -> 46/47. It is right for Google and ~0.5 pt/row wrong for
LibreOffice, which lays a declared `trHeight` ~1:1. A renderer disagreement, not a defect in either.

## What this run did not do

No engine attempt of its own: 0 documents moved by this run's own hand. The slot went to the instrument,
because 38 rows were being handed to future runs as work the renderer the user opens does not see as
worse. The 29 rows that remain are not uniform - `59_shape_anchor` x6, `27_text_off_page` x5,
`18_displacement` x4, `46_text_crossing_rule` x4, `04_chars_missing` x3, `44_header_footer` x3 - and
several are single-check moves inside the +/-1 band the store shows between consecutive builds.


| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 19:34 | **kept** | 3/4 |  |
| 20:13 | **kept** | 3/None | commit accfd263 (14:03 UTC, authored outside this run) makes the pitch rung a table-level decision. ATTEMPTS.json was empty: the change was committed and never recorded. Measured on this tree at relea |

## Why nothing moved, in this run's own words

> No document moved because no engine change was attempted: the slot went to the instrument that
> chooses the work. `pending.py` was handing 38 documents to future runs as regressions whose Google
> render had not lost a check - measured against the last verdict committed before `8fb4f503` (27 Nov),
> the single commit that raised share5 on the documents at the top of the list. Working those 38 in
> share5 order would have spent runs trading a Google number for a LibreOffice number, which is the
> trade `regress.py` exists to refuse. The list went 90 -> 52, 67 regression rows -> 29, 0 promoted,
> and every row that remains has lost at least one Google check.

## The txt

| | |
|:--|:--|
| Measured | **1.9 h ago** |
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
| Slot window | 19:15 → 20:13 · 58 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 83 |
| Longest silence | **22.0 min** — from 19:34:09, after `attempt.py: recording an attempt` |
| Silences over 2 min | 6 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **23 min** | `#########` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| report - the report and the chain | **30 min** | `############` |
| other - not attributed to a tool | **3 min** | `#` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `corpus rebuild slice (new engine)`
- `stamping regression table on new engine`
- `committed attempt 1; recording`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 105 item(s) you can close - run pending.py and take them in its order before the class below. land the 18-displacement cellBaseY-rowTopPagePt lead (FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md) - it is a bounded change on the single-paragraph cell path with two falsifiers named

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
