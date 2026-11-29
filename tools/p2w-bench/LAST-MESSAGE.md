# P2W Fixer - Run Report

**29 Nov 2026 · slot 09:05 → running IST**

> The gate's cost was measured instead of assumed, and it is not one number: **43 s** to build the
> patched engine, **~9 minutes** to convert all 214 documents on it, and a **third leg that has no
> producer in this repo** - nothing writes `benchmarks/RANKING.csv`, the docx score table, so no
> engine change can ever earn its stamp. P-A passed both content legs and was still refused.
> `18_displacement`'s 49.5 leverage is a weight, not a count: 17 of its 23 solo documents are
> renderer-side.

## Progress

| Check-instances passing | **2821** of 3015 (93.6%) on 69 documents |
| Check-instances still failing | **194** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - .txt age: measured 9.1 h ago vs nothing re-measures it on a schedule; run window: RUN.json says this run began at 09:05 vs TIMELINE.jsonl records the claim at 08:21, so the window was reset and the duration is short |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **13** of the **69** re-measured on this engine - **137** of the 206 scored are still on an older engine, and **35** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **3** run(s) for the 137 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `00_page_count` - taken from the pending list (67 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 09:05 | **lead** | 0/1 | P-A applied, engine built 43s, full corpus converted on the patched engine (214/214, 3 slices, ~9 min). Gate passed both content legs - no document worse, google-safe clean - refused only on the RANKI |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **9.1 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18d-01` | which of `18_displacement`'s solo documents an engine change can reach | 08:22 | 08:46 | 23 min |

It answered with a census and no landed patch: **17 of 23** solo documents are renderer-side
(their emitted `w:trHeight` is already the page's own pitch, LibreOffice reproduces them to
≤ 1.2 pt, Google still reads −7.7 to +8.0 pt), **6** carry `ROW_RUNG_UNDER_TW` and accumulate
exactly −0.50 pt per row, and removing the rung flips **4** clean in LibreOffice with a blast
radius of **61** documents corpus-wide of which **15** currently pass. It also found that
`GOOGLEDRIVE_UPLOAD_FILE` with a sandbox path returns `403 file key does not belong to this
project` unless the platform `upload` step runs first - which is why its Google arm looked dead
and the previous run's Google arm worked.

## Timing

| | |
|:--|:--|
| Slot window | 09:05 → running · 0 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 6 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 40 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
