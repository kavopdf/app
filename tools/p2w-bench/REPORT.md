# Fixer report - 2026-12-01 03:19

```
# P2W Fixer - Run Report

**01 Dec 2026 · slot 03:19 → running IST · 0 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 213 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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

> **The last run asked for one thing and it was the right thing: name the five `01_page_count` documents.**
> It said nobody had, and it said the answer was one Drive round trip over the 31. Two agents and a full
> render later, the answer is that **there are no five**. Measured on all 31 documents the patch changes, in
> Google, with a HEAD control on six of them: page count is identical to HEAD on every one, and the only two
> documents that mismatch their source PDF mismatch it at HEAD too - they are the two the store already
> carries as `page_count_refused`.
>
> **That contradicts the 20:02 finding, and the contradiction is worth more than a fix.** That finding is what
> has kept this patch on the shelf for four runs: 515 → 545 failing check-instances, `01_page_count` 0 → 5,
> `55_orientation_mix` 0 → 5. I could not reproduce any of it. Against the store as baseline, the 29
> comparable documents go **1261 → 1266 passing**, five checks stop failing, **none start failing**, and 24 of
> the 29 reproduce their stored failing set exactly - which is what says my render and scoring path is the
> store's instrument and not a lookalike. Two documents reach 47/47: `303_discharge_summary` and
> `342_packing_list`, the two the earlier run also found.
>
> **I did not land the patch, and the reason is the gate, not the evidence.** `regress.py --check` refuses an
> unmeasured engine, and the corpus table is still stamped `cb087222b584f145` against a tree at
> `f4ce54f257d15f1c`. I spent the middle of the slot finding out why that stamp could never be earned: a
> `sys.path` insert in `benchmarks/p2w.py` pointed at `<root>/p2w-bench`, a directory that does not exist.
> One line, and the stamp writes. The corpus pass then reached **206 documents measured, 7 short of the 213 the gate expects** before the slot ran out;
> `rank.py` will not republish the table on a partial pass, so `measure_gate.py` still says NOT READY and
> `regress.py --check` still refuses. **Those 7 documents are the whole of the work between this patch and a
> commit**, and they are named as the first job below.
>
> **Two refutations I got for free, before they cost a run.** The 30 Nov relay's next idea was to gate the
> correction on `ctx.flowTw` against `ctx.budgetTw`. A sub-agent read the code: `budgetTw` is the paper's
> height, not remaining space; a table is charged to `flowTw` at line 7206, after the row loop; and line 6606
> sums `rowLineTw`/`rowTwHere` and never `rowHeightTw`, so the ledger cannot see the correction at all. The
> gate as stated is a tautology for a shortening. Measured over all 31 documents, the correction also **never
> makes a row taller** - every corrected row is 15 or 0 twips shorter, 31 of 31 documents net shorter - so a
> page-count *increase* was never available to it. Both go into FINDINGS.
>
> **What the next run should do.** (1) Finish the 7: `benchmarks/p2w.py --budget 200` until it prints
> `remaining 0`, then `rank.py`, then `measure_gate.py`, then `regress.py --stamp --only docx`. (2) With the
> stamp earned, commit `ROW-BORDER-PAIR-GUARDED-30NOV.patch` - the blast radius is exactly 31 documents,
> 29 of them measured here with 0 regressions. (3) Before committing, settle the contradiction the cheap way:
> re-render 5 of the 29 on the *store's* path (`gh-to-drive.py`, release asset + `UPLOAD_FROM_URL`) and see
> whether page count moves. If it does, the difference is the render path and this run's number is the one to
> trust; if it does not, the 20:02 table is wrong and every run that deferred to it lost a day.

## The txt

| | |
|:--|:--|
| Measured | **4.1 h ago** |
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
| Slot window | 03:19 → running · 0 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 4 |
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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 26 item(s) you can close - run pending.py and take them in its order before the class below. LAND THE GUARDED PATCH — it is Google-verified and nothing else is this close. 30 Nov 22:18 run measured PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch in Google on 4 documents (FINDINGS/18-DISPLACEMENT-GUARDED-PATCH-MEASURED-IN-GOOGLE-30NOV-fixer-2300.md): 303_discharge_summary 46/47 -> 47/47 CLEAN, 342_packing_list 46/47 -> 47/47 CLEAN, 314_tender_rfp_boq 44/47 -> 44/47 UNCHANGED (the regr-01 claim that it falls to 41/47 is refuted for this patch - it measured the unguarded one), boq-tender-bill-of-quantities unchanged. Do NOT spend the slot re-verifying it. The price is the local rescore and nothing else: apply patch, build 53 s, corpus-slice 214 (~9.5 min, 3 slices), then score-slice.py until DONE (~43 min) starting by minute 10, then rank.py, regress.py --stamp --only docx, regress.py --check, commit, push. The Google leg needs NO corpus pass: regress.py:213/255 compare per-document failure COUNTS between HEAD and the working tree and never read the engine field, so an unmeasured document is neutral. If the slot cannot hold the 43 min, do not start it - a rescore killed mid-flight leaves the tree unmeasured.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
