# P2W Fixer - Run Report

**01 Dec 2026 · slot 02:54 → running IST · 52 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 213 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; kept change: 1 code commit(s) in this window, first: findings: f6814b7a is falsified - 9 of 9 documen vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; run window: RUN.json says this run began at 02:54 vs TIMELINE.jsonl records the claim at 00:25, so the window was reset and the duration is short |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **48** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (55 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 03:44 | **lead** | 0/9 | f6814b7a falsified by a 9-of-9 paired measurement on one pod: the reverted engine reproduces the 28 Nov table to two decimals on every one of the 9 regressions, and 74_balance_sheet_indented_subitems |

## Why nothing moved, in this run's own words

> Nothing moved because the engine change at HEAD is a genuine trade, not a win, and the trade
> was invisible until this run built the corpus.
>
> The corpus is not in the repository. Every run for the last three days started on a pod with no
> PDFs, so `regress.py --check` printed `corpus: could not be built (1)` and `docx: no document got
> worse` in the same breath - a pass it had not earned. `corpus-fetch.sh` writes the six minutes
> down and it worked: 214 PDFs, 213 scored, 0 missing. Converted 214/214 in two slices (163 already
> done by `install-gate.sh`, 51 in 92 s), scored 213/213 in five `benchmarks/p2w.py` slices,
> `rank.py` published, `measure_gate.py` stopped refusing. All of that is roughly 40 minutes and it
> is the difference between a run that can measure an engine change and one that cannot.
>
> The first thing the earned measurement said was that the tree at HEAD is in violation: 9 docx
> regressions against the 28 Nov table. The commit that put it there, f6814b7a, says "corpus
> measured, no regression" in its own message - and it could not have been right, because
> RANKING.csv was last published 28 Nov 01:22, seven hours before that commit.
>
> So the question was cross-pod drift or the commit. I answered it the expensive way, because the
> cheap way would have been a guess: converted the nine documents twice on this one pod, once on the
> tree as committed and once with the single line reverted, and scored both against the same source
> PDF with `measure_doc`. All nine reverted values reproduce the 28 Nov table to two decimals
> (2.15, 1.12, 14.34, 7.63, 38.49, 6.25, 5.29, 61.86, 2.45) and all nine committed values reproduce
> today's. That is a paired experiment with a perfect match on both arms - the instrument is stable
> across pods, and the commit is the cause.
>
> It is not a pure loss. `74_balance_sheet_indented_subitems` goes 4.80 -> 0.03, which is why the
> commit exists and why its author believed it. The trade is one document near-clean against nine
> documents worse by 0.30 to 6.80. The rule "no document gets worse" refuses that trade, correctly.
>
> I did not land it, and I did not land a revert either. A revert throws away the one real win, and
> the right answer is a discriminator, not a coin. The branch fires on `deficitTw > 0 &&
> deficitTw*4 <= rowHeightTw`; the discriminator that separates 74_balance_sheet from the nine is
> not yet measured, and guessing it would have been the padding this slot is not for.
>
> One thing I found that nobody was looking for: with the stamp earned and RANKING.csv restored to
> its committed content, `regress.py --check` prints PASS on an engine that regresses nine
> documents. The stamp certifies that the corpus was measured, not that the table carries the
> measurement. That is a way to a green gate on a red engine, and the next run should close it.

### The run before this one said

> Its one ask was to finish the corpus pass - 206 measured against the 213 the gate expects, 7 short - and it named the
> 7 as "the whole of the work between this patch and a commit". **This run finished them: the whole 213 scored, and the first thing the completed table said was that the patch on the shelf does not
> pass the gate.** Its other ask, land `ROW-BORDER-PAIR-GUARDED-30NOV.patch`, is now behind the
> nine regressions below, not behind the stamp.

> Its full reasoning is in the previous `LAST-MESSAGE-fixer*.md` and in `HANDOFF.json`.

## The txt

| | |
|:--|:--|
| Measured | **4.5 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dR-01` | 18_displacement root cause: definition, 111-document | 03:45 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 02:54 → running · 52 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 168 |
| Longest silence | **8.4 min** — from 02:54:49, after `fetching the 213-doc corpus (corpus-fetch.sh)` |
| Silences over 2 min | 5 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **8 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **41 min** | `##################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| report - the report and the chain | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

**START HERE: the tree at HEAD is in violation and this is measured, not suspected.** `f6814b7a` moves nine documents up in `share@5` against the 28 Nov table, and a paired test on one pod reproduces both arms exactly - see `FINDINGS/f6814b7a-falsified-9of9-paired-01DEC.md`. The engine as committed cannot pass `regress.py --check` once the table is republished, so no engine work lands until that branch is guarded or reverted.

1. **Guard the deficit branch, do not guess the guard.** The ten documents that decide it are named in the finding: the nine that must return to their table values, and `74_balance_sheet_indented_subitems`, which must keep `share@5` 0.03 (it is 4.80 without the change). Convert all ten under both engines and score them with `p2w.measure_doc` - 20 calls, about four minutes, and no corpus pass. That pair is the whole test.
2. **The corpus is now cheap and it works on a cold pod.** `corpus-fetch.sh` (214 PDFs, 213 scored, 0 missing, under a minute), then `install-gate.sh` (which converts most of it itself), then `corpus-slice.py --budget 250` once or twice, then `benchmarks/p2w.py --budget 258` five times until it prints `remaining 0`. Budget ~40 minutes. Do it before any engine edit, not after: a run that edits first has nothing to compare against.
3. **Close the gate hole this run found.** With the stamp earned and `RANKING.csv` restored to its committed content, `regress.py --check` prints PASS on an engine that regresses nine documents, because the stamp certifies the corpus was measured, not that the table carries that measurement. Reproduce it in two commands, then make the check reconcile the table against the fresh measurement.
4. **Do not re-verify `PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch` in Google** - it is already measured at 46/47 -> 47/47 on two documents. But it lands on top of a tree that is currently in violation, so it waits behind item 1.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
