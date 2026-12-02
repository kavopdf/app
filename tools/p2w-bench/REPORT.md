# Fixer report - 2026-12-02 20:23

```
# P2W Fixer - Run Report

**02 Dec 2026 · slot 20:23 → 20:37 IST · 13 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8495** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **516** |
| Kept attempts vs documents clean | **0** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - attempts: RUN.json counter 3 vs ATTEMPTS.json history 2 |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **52** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (58 still open), not a new class |
| Findings vs landing | **83** finding(s) on this class and **0** documents moved - writing is cheaper than landing, and nothing else says so |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 20:34 | **lead** | 0/None | cold-pod conversion measured at 5.2 s/doc (-j 4): a full corpus conversion is 19 min, not the 1.2-2.0 min the 18:56 finding carried, so an A/B side costs ~68 min (convert 19 + score 49) and no 90-min |
| 20:36 | **lead** | 0/None | cold-pod conversion 5.4 s/doc: the cellbox A/B costs 137.6 min on 214 docs and 14.1 min on the 20 solo-18 docs; convert the twenty, not the corpus |

## Why nothing moved, in this run's own words

> **The one thing this run measured is why no run lands anything, and it was cheap.**
>
> The handoff said the first attempt was a same-pod A/B of the cell-box patch on the twelve documents where
> it fires. The 18:56 finding said the revert/apply cycle costs "1.2-2.0 min each way" for 214 documents at
> `-j 4`, which makes an A/B look like a ten-minute job with a 49-minute score pass behind it. So I did the
> cheap half first: apply, build, convert, and time it.
>
> The build is 39 s. The conversion is **not** 2 minutes: one 290 s call converted **54 of 214** documents
> and reported `resuming`, which is 5.4 s/document and **19.2 minutes for the corpus**, paid twice for an
> A/B. Add the 49-minute score pass and one side of the A/B is **68.8 minutes**; both sides is **137.6
> minutes**, and a 90-minute slot cannot hold that. That is the arithmetic, and it is the first time it has
> been done on a cold pod rather than inherited from a warm one.
>
> **So the run did not spend the rest of the slot on a half-measurement.** It reverted the engine change so
> the tree carries no unlanded patch, wrote the arithmetic into
> `FINDINGS/18-DISPLACEMENT-COLD-POD-CONVERSION-IS-19-MIN-02DEC-relay.md`, and recorded the attempt as a
> lead with 0 moved. A measured construct, no document moved - stated plainly rather than dressed up.
>
> **The correction matters more than the complaint, and it is arithmetic, not opinion.** The 18:56 finding
> converted all 214 documents to answer "which documents does the patch move?". The question that decides a
> landing is narrower: the **20 documents whose only stored Google failure is `18_displacement`**, read
> straight out of `benchmarks/gverify/*.json`. Nineteen of them converted on the patched engine inside this
> slot at 5.4 s each. Twenty documents is **1.8 minutes to convert and 4.6 to score**, so both sides of that
> A/B plus a report is **24 minutes** - not 137. Convert the twenty, not the corpus, and the experiment four
> runs have called unaffordable fits in a third of a slot with room for a second attempt.
>
> **Two agents were deployed, and the deployment claim in the pending list needs correcting.** Both were
> asked for with `background=true` and both came back **inside the turn**: 8.9 s and 12.9 s. So a scheduled
> run still gets no background delegation - the pending row is right about that - but "25 minutes of a
> 90-minute slot" is the cost of a *heavy* agent, not of delegation. Two small, tightly scoped agents cost
> under 25 seconds between them. The second one independently recomputed the conversion and scoring
> arithmetic above and found my first draft wrong by one claim: I had written that one A/B side does not fit
> in a slot; 78.8 minutes with a report does fit. Both sides does not. The report says so.
>
> **One more correction to the carried handoff.** It says the 17:00 run measured the patch at "54 documents
> better, 6 worse, and the 6 are causal". That number appears only in the previous run's own report; the
> per-document list of the six is not in the tree, so a run cannot go straight at them as instructed. The
> falsifier the 00:14 finding wrote - re-measure the 20 solo documents in Google, both sides, require no
> document worse - does not need the six named, and it is the better test.

## The txt

| | |
|:--|:--|
| Measured | **5.1 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **211** (98.6%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 3 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-01` | timing probe: does delegate_task return in the backg | 20:36 | - | - |
| `18_dB-01` | independent arithmetic check of the A/B conversion a | 20:36 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 20:23 → 20:37 · 13 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 37 |
| Longest silence | **5.4 min** — from 20:28:15, after `relay: converting corpus on patched engine (slice 2)` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `###` |
| fix - diagnose and change the engine | **5 min** | `#########` |
| measure or build - a conversion, screen or compile writes no beacon | **2 min** | `####` |
| record - attempt, handoff, class rows | **1 min** | `##` |
| report - the report and the chain | **1 min** | `###` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `relay: measuring cellbox blast radius, building HEAD`
- `18_displacement -> lead`
- `fixer released (forced)`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 27 item(s) you can close - run pending.py and take them in its order before the class below. Land the single-line cell-box patch: git apply tools/p2w-bench/patches/18-displacement-SINGLE-LINE-CELL-BOX-HALF-ROW-02DEC.patch, build (engine ffff788a45e8e14f), corpus-convert --ensure, score-slice the full corpus (~28 min), regress.py --stamp, then attempt.py --moved <n> --outcome kept. Both content legs already PASS on that engine (FINDINGS/18-displacement-CELLBOX-PATCH-GATE-VERIFIED-ON-TODAYS-TREE-02DEC-relay.md). Do NOT open 59-C as written - falsified 29 Nov.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
