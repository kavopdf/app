# P2W Fixer - Run Report

**30 Nov 2026 · slot 11:16 → running IST · 1h 16m**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 213 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - kept change: 2 code commit(s) in this window, first: 30 Nov fixer report: the state could not be comm vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; run window: RUN.json says this run began at 11:16 vs TIMELINE.jsonl records the claim at 10:05, so the window was reset and the duration is short |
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
| Working on | `-` - taken from the pending list (56 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 11:16 | **lead** | 0/0 | measured the byte-level instrument itself: the .docx is not reproducible (11/11 zip entries carry the wall clock, payload identical, digest bdde6b09a33263e1), so the changed-bytes shortcut reports 129 |
| 12:44 | **lead** | 0/0 | the same construct, localised and patched: `new ZipEntry` -> the wall clock in every part. Before: one PDF, two runs, adff1f74 vs e61430cc (.txt identical, 0c1ba36a). After: 08c511e2 twice, and the unzipped payload is `diff -r` identical to the pre-patch build. 214/214 converted on the patched engine, 0 failed; 79/213 scored, 134 left, so the docx stamp was not earned and the patch is parked in FINDINGS/ |

## Why nothing moved, in this run's own words

> Nothing moved because the thing I fixed cannot move a document, and I knew that before I built it.
>
> The run opened on a gate that refused every commit: three orphaned `>>>>>>>` conflict markers and one
> line holding two JSON objects concatenated, all committed, all in TIMELINE.jsonl. Repaired and committed
> as b6b1f881 - that is the state being able to land at all, not a document.
>
> Then I took the lead the 11:16 run left: the .docx is not reproducible. Confirmed and localised it -
> `DocxWriter` writes a bare `new ZipEntry(name)`, so every part carries `System.currentTimeMillis()`. Two
> conversions of one PDF two seconds apart gave adff1f74... and e61430cc...; the .txt was identical both
> times, so the difference is the package, not the conversion. Patched to a fixed 1980-01-01 zip time: two
> runs now agree (08c511e2... twice), and the unzipped payload is byte-identical to the pre-patch build
> (diff -r, no difference in any part). Metadata only - it cannot reach a Google render, so it cannot make
> a document clean, and I am not going to claim it did.
>
> Why it is still worth the run: every cheap "what moved?" answer in this bench is a byte answer, and the
> clock made all 214 documents look changed on every build. The 11:16 run could not get past it (a
> 129-document "change" that was one clock). One `cmp` now answers it.
>
> It is not landed because the docx stamp needs RANKING.csv committed after the engine, and RANKING.csv
> needs a full 213-document score (~43 min). I had 21 minutes when the conversion finished and scored 79 of
> 213, 134 remaining. So the patch is parked as FINDINGS/docx-zip-clock-reproducibility-30NOV.patch with
> the landing order and the expected result written down before it is run: the table's numbers must not
> move, because the payload does not.

### The run before this one said

>
>
>
>
> The run opened the lead the previous report left: a 29 Nov patch that took `16_right_aligned_amounts_txtpos`
> and `22_invoice_four_columns_txtpos` from 41/42 to 42/42 in Google, blocked only by a table measured on an
> older engine. The table was the excuse, so this run cleared it - a full 213-document score, five slices,
> 23 minutes - and then measured the patch properly instead of trusting the two documents it was proved on.
> =======
> | 09:00 | **lead** | 2/3 | guarded row-pitch correction measured in Google: 303 46/47->47/47, 342 46/47->47/47, 314 44/47 unchanged (same three checks). Unlanded: the patch moves 129 docx and 3 of them exceed the 120KB upload c |

Accounts share 12% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **3.8 h ago** |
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
| Slot window | 11:16 → running · 1h 16m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 99 |
| Longest silence | **43.0 min** — from 11:18:19, after `lastmessage.py: running report.py for the numbers` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **14 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **52 min** | `###############` |
| record - attempt, handoff, class rows | **2 min** | `#` |
| report - the report and the chain | **2 min** | `#` |
| other - not attributed to a tool | **4 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `18_displacement -> lead`
- `gate unblocked: repaired 3 committed conflict markers in TIMELINE.jsonl + 1 concatenated line; committing`
- `score-slice: slice 1 starting, 213 to go`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 26 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*


Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
