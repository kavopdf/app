# Fixer report - 2026-11-29 04:00

```
# P2W Fixer - Run Report

**29 Nov 2026 · slot 04:00 → running IST · 55 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8482** of 9011 (94.1%) on 213 documents |
| Check-instances still failing | **529** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **58** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **50** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (61 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 04:51 | **lead** | 0/None | ROOT CAUSE OF ALL 84 REGRESSIONS, two commits, no third mechanism. Cell w:before raised to fill the row (33863086, DocxWriter.java:7010-7014): fires on 74 docs, 58 regressed, 53 in the pure-A cluster, |
| 04:51 | **lead** | 0/None | DejaVuSansMono->Courier New in DocxWriter.faceName (BASE14). MEASURED IN GOOGLE via Drive round trip on the patched engine: 380_runbook_terminal_output 41/42 (47_margins) -> 42/42, 392_statistical_con |

## Why nothing moved, in this run's own words

> # Why no document moved this run
>
> Two attempts, both measured, neither landed. The reason is the same for both and it is a property of
> the gate, not of the evidence.
>
> **Attempt 1 — 47_margins, `DejaVuSansMono` -> `Courier New`.** Nine lines in
> `DocxWriter.faceName()`'s `BASE14`, the map that already sends `liberationmono` to `Courier New` for
> exactly this reason. The change is **measured in Google**, not proxied: engine rebuilt, three
> documents converted, each uploaded and created as a Google Doc, exported to PDF and scored.
> `380_runbook_terminal_output` 41/42 (`47_margins`) -> **42/42**;
> `392_statistical_console_output` 41/42 (`47_margins`) -> **42/42**; the clean control
> `362_price_list_dense` 42/42 -> **42/42** with 84 runs moved to the new face. That is 50 -> 52 clean
> documents.
>
> It did not land because `regress.py` refuses any `.docx` change until the whole corpus is re-measured
> on the new engine - `engine_fingerprint()` hashes every `.java` in the engine, so nine added lines
> move the stamp - and `gverify.py --collect` writes the 42-check verdicts but **not** `share5`, the
> column the `.docx` table is built from. The blast radius is measured, not guessed: `pymupdf` over all
> 214 PDFs shows **15** declare a DejaVu mono face, so 15 Google renders would settle it, not 214. The
> re-measure did not fit in what was left of the slot. Patch reverted, probe rows restored, evidence in
> `FINDINGS/29NOV-MONO-FACE-TO-COURIER-MEASURED-IN-GOOGLE-2-CLEAN-0545-fixer.md`.
>
> **Attempt 2 — 18_displacement, the 84 regressions.** Root-caused, completely. Every one of the 84
> `.docx` regressions against the 15 Nov baseline falls into two commits, and the partition is exact:
> raising a cell's `w:before` to fill the row (`33863086`, `DocxWriter.java:7010-7014`) fires on 74
> documents and 58 of them regressed; declaring `trHeight` 10 tw under the pitch (`8fb4f503`) fires on
> 62 and 31 regressed; on the 96 documents where neither fires, **zero** regressed. Reverting the cell
> fill alone restores 53/53 to 15 Nov geometry with no page-count change in 214, but it also moves 13
> documents that are not regressions - so the falsification test the previous runs never ran is now
> run, and it says "this is a trade, not a revert". The direction of that trade is not stated by
> anything in the repo: there is no committed 15 Nov `gverify` baseline to compare the 34 collateral
> documents against. Landing it blind would be gambling 34 documents to win 29.
>
> So: one class is diagnosed to the line and one document pair is proven in the renderer the user
> opens, and neither is committed, because committing either needs a measurement that costs more than
> the slot had left. That is what the next run inherits, with the blast radius already counted.

### The run before this one said


Accounts share 2% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **4.9 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

```

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 04:00 → running · 55 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 39 |
| Longest silence | **39.5 min** — from 04:00:57, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **1 min** | `#` |
| fix - diagnose and change the engine | **44 min** | `##################` |
| record - attempt, handoff, class rows | **3 min** | `#` |
| other - not attributed to a tool | **5 min** | `##` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `mono face mapped, rebuilding engine`
- `47_margins -> lead`
- `18_displacement -> lead`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Subagents

Two, deployed in the first ten minutes, both returned inside the slot with a root cause and a
falsification test rather than a grep.

| Agent | What it settled |
|:--|:--|
| Root-cause the 82 regressions | All **84** measured `.docx` regressions belong to two commits and nothing else: cell `w:before` raised to fill the row (`33863086`, `DocxWriter.java:7010-7014`; fires on 74, 58 regressed) and `trHeight` 10 tw under the pitch (`8fb4f503`; fires on 62, 31 regressed). On the 96 documents where neither fires, **0** regressed. The isolated revert restores 53/53 to 15 Nov geometry with 0 page-count changes in 214 - and moves 13 documents that are not regressions, so it is a trade, not a revert. |
| Single-check leverage | Reproduced the census (206 scored, 50 clean, 31 failing exactly one check) and ranked the unblocked checks. `60` is a trap: all five of its documents are drawn in DejaVu, Google carries no DejaVu, and the rename that fixes 60 costs 53 on all five. `47_margins` is 3 documents, and two of them are one defect. |

## Next run

**Do this first - it is 25 minutes and worth 2 clean documents, measured.** The evidence is in
`FINDINGS/29NOV-MONO-FACE-TO-COURIER-MEASURED-IN-GOOGLE-2-CLEAN-0545-fixer.md`.

1. Add to `BASE14` in `DocxWriter.faceName()`: `dejavusansmono` and `dejavu sans mono` -> `"Courier New"`.
   Rebuild (`javac`, 25 s). `corpus-convert.py --force -j 6` needs its **own** call - it is killed at
   290 s in a 300 s call, and a killed run leaves no stamp.
2. `pymupdf` over the 214 PDFs says **15** documents declare a DejaVu mono face. That is the whole
   blast radius; the other 199 cannot change a byte. 380, 392 and 362 are already known 42/42 - 42/42 -
   42/42 on the patched engine, so **12** remain.
3. Measure those 12 in Google (the round trip is
   `FINDINGS/GOOGLE-LOOP-UNBLOCKED-COPY-TO-OUTPUT-FIRST-26NOV-fixer.md`: copy to `/scratch/output`
   first, or `upload` 403s), write their `share5` into `benchmarks/RANKING.csv`, then
   `regress.py --stamp` and `regress.py --check`. Commit.

**Then, and only with a Google re-measure in hand, the 84.** The two hunks are
`DocxWriter.java:7010-7014` (disable the cell-fill guard) and `ROW_RUNG_UNDER_TW = 0`. Do not land
them on the XML argument alone: the combined revert restores 84/84 but touches 34 currently-passing
documents and nothing in the repo says whether those 34 were better on 15 Nov. Measure those 34
first - that is the one number nobody has.

**The instrument gap worth fixing next.** `scope.py` can prove a `.txt` change cannot reach a
`.docx` byte, and `regress.py` honours that proof - it is how the 20 Nov per-table-column fix landed.
There is no equivalent for `.docx`, so every `.docx` fix costs a full-corpus `share5` re-render
however narrow it is. The 15-of-214 font census above is exactly the shape such a proof would take,
and without it this pipeline will keep producing measured, Google-verified, uncommittable fixes.
