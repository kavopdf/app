# P2W Fixer - Run Report

**30 Nov 2026 · slot 09:10 → running IST · 4 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 213 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - kept change: 1 code commit(s) in this window, first: p2w: the 15-twip unruled snap buys 2 Google docu vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; .txt age: measured 9.7 h ago vs nothing re-measures it on a schedule; run window: RUN.json says this run began at 09:10 vs TIMELINE.jsonl records the claim at 08:04, so the window was reset and the duration is short |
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
| Working on | `-` - taken from the pending list (58 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 09:10 | **lead** | 0/None | 15-twip unruled row snap: 51 documents move, 8 worse in LibreOffice on the guarded variant, 5 still worse on the down-only variant - net negative, reverted, finding written |

## Why nothing moved, in this run's own words

> The run opened the lead the previous report left: a 29 Nov patch that took `16_right_aligned_amounts_txtpos`
> and `22_invoice_four_columns_txtpos` from 41/42 to 42/42 in Google, blocked only by a table measured on an
> older engine. The table was the excuse, so this run cleared it - a full 213-document score, five slices,
> 23 minutes - and then measured the patch properly instead of trusting the two documents it was proved on.
>
> | variant | documents whose bytes move | 16 | 22 | worse in LibreOffice |
> |---|--:|:--:|:--:|--:|
> | 29 Nov, unguarded | 51 | 42/42 | 42/42 | not measured |
> | guarded, `snapTw >= typeFloorTw` | 45 | moves | **no longer moves** | **8** |
> | down-only, never lengthen | fewer | moves | moves | 5 of the 8 remain |
>
> `rank.py` on the guarded engine returned `REGRESSION: 8 document(s) worse than baseline`:
> `68_journal_wide_table_spanning` 5.29 to 12.09, `marksheet-subject-left-marks-right` 2.15 to 7.93,
> `purchase-order` 14.34 to 16.80, `76_devanagari_table` 6.25 to 8.04, `itr-computation-with-slab-table`
> 38.49 to 39.93, `salary-slip-corporate` 2.45 to 3.75, `370_offer_letter` 7.63 to 8.58,
> `600_reviewed_invoice_with_annotations` 61.86 to 62.38.
>
> Two guards were built and both were refuted. The first, refusing the snap when it falls under the type's own
> line, removes only 6 of the 51 documents and removes `22`, one of the two the patch was proved on. The
> second, snapping only downward, restores `22` and reverts three of the eight regressions, and still leaves
> five worse. The engine was reverted to HEAD, `regress.py --check` PASSes, and nothing was committed to
> `app/`. The finding is `FINDINGS/18-DISPLACEMENT-UNRULED-SNAP-COSTS-8-IN-LIBREOFFICE-30NOV-fixer.md`, with
> both diffs beside it as `.patch` files.
>
> **The construct is not in doubt.** A 15-twip grid for unruled rows was measured in Google on two documents
> and moved both to clean. What is wrong is the SCOPE: it is applied to every unruled pitch-binding row of
> every table, and 51 documents move for the 2 that are known to gain. A per-row decision has now been tried
> three ways and costs more than it buys. The untried narrowing is per-TABLE - snap only when a table's pitch
> is one repeated value off the grid and the drift returns to zero across it - and that is the next run's
> first attempt, aimed at a measurement rather than a guess.
>
> **The instrument is the real cost, and it is worth more than this patch.** `p2w.py` will measure only the
> documents whose bytes moved: `P2W_CHANGED_ONLY=1`, 45 documents, 3 minutes. `rank.py` then refuses to
> publish it - *"measured 45 document(s), the corpus expects 212"* - so the shortcut that exists to make a
> 90-minute slot afford an attempt cannot produce the table the commit gate wants, and the full 23-minute
> pass still has to happen first. That gap is why the changed-only path has never landed a change, and it is
> the one thing here that would pay for itself on every future run.


## The txt

| | |
|:--|:--|
| Measured | **9.7 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dblast-radius-01` | diff the emitted w:trHeight for all 214 documents un | 09:13 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 09:10 → running · 4 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 15 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **0 min** | `###` |
| record - attempt, handoff, class rows | **1 min** | `########` |
| report - the report and the chain | **2 min** | `###########` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 28 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
