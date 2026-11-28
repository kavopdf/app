# Fixer report - 2026-11-28 17:41

```
# P2W Fixer - Run Report

**28 Nov 2026 · slot 17:41 → running IST · 1 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8480** of 9011 (94.1%) on 213 documents |
| Check-instances still failing | **531** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - kept change: 2 code commit(s) in this window, first: fixer 28 Nov: rung is per-row amplified (4.6-6.7 vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; run window: RUN.json says this run began at 17:41 vs TIMELINE.jsonl records the claim at 17:02, so the window was reset and the duration is short |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **48** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (63 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 17:41 | **lead** | 0/None | ROW_RUNG_UNDER_TW=0 tested in Google on 306_clinical_protocol_synopsis and eway-bill: 306 goes 41/42 -> 40/42 (med_dy -0.4 -> +6.3, worst 6.6 -> 56.3), eway median -2.7 -> +1.9 but worst 4.7 -> 6.6. R |

## Why nothing moved, in this run's own words

> The run's one hypothesis was refuted in Google rather than in a proxy, and the refutation is worth more
> than a kept change would have been: it kills a change that a local measurement had already half-approved.
>
> The 18_displacement subagent grouped the class into four shapes and named shape B (five documents, a
> constant per-row ramp) as the one with an arithmetic cause: the engine declares a row 0.50 pt under the
> source pitch, and the ramp equals the shortfall to the twip. The proposed change was to fire the 10-twip
> pitch rung only where the declaration exceeds the source pitch.
>
> Tested in Google on the document the hypothesis was built from - 306_clinical_protocol_synopsis - by
> setting ROW_RUNG_UNDER_TW to 0: it goes 41/42 -> 40/42, med_dy -0.4 -> +6.3, worst_dy 6.6 -> 56.3. The
> rung is load-bearing. Reverted.
>
> The two points that refutation produced are the finding. 10 twips of declaration is worth 4.6 pt of page
> on eway-bill and 6.7 pt on 306, because the rung is applied per ruled row and Google lays ~0.75 pt of row
> per 10 twips. The correction each document needs is +1.9 pt and +6.3 pt - different amounts. So no
> constant rung, and no row-count-scaled rung either, can zero both: the rung is a 9x-13x amplifier being
> used as a fine trim. The residual belongs at the row's declaration, where one twip buys one twip, and
> that is the next run's first test, stated so it can fail.
>
> Nothing was committed to the engine. What was committed is the measurement, the two agent findings, and
> the proof that a fixer run CAN measure an engine change in Google inside its own slot - the blocker that
> said it could not is wrong, and six renders this run are the evidence.

### The run before this one said

>
>
> `18_displacement` is a **ladder bias**, and this run walked it from both ends. Google lays a declared
> `w:trHeight` on `laid(d) = 0.75*(round(d/0.75)+1)`, so a 14.00 pt row can only be declared to land at
> **+0.25 pt** (275 tw) or **-0.50 pt** (255/260 tw) - nothing in between. Sixteen rows of +0.25 is the
> `worst_dy 4.5` that still fails. Cancelling it with -0.50 rows closes the check (`worst_dy 2.8`) and pays
> `46_text_crossing_rule` and `59_shape_anchor`, because the rows that must give up the rung have only 4.25 pt
> and 3.75 pt of clearance and a -0.50 row is a 1.25 pt shrink.
>
> **So the declaration arithmetic is spent.** The next lever is the **rule**: if a row's bottom rule is drawn
> from the row's own box instead of the page's edge, a shorter row moves its rule with its text and 46 stops
> charging the shrink. That is a different construct in a different place, and it should be proved on `320` with
> the three-call loop before anything else is built.
>
> **The tool that was lying is fixed.** Every report since the row was written printed the three biggest
> IMPROVEMENTS as its "Regressions" examples, next to a count of the real regressions. Measured on the two
> documents it named every time: `415_inline_images` 89.04 -> 0.00 and `411_nested_xobject_transforms`
> 31.05 -> 0.00, where 0.00 is the best possible share5, and `415` is CLEAN at 42/42 in Google. `report.py` now
> lists the regressed documents, largest first - verified independently against `RANKING.csv`:
> `table-with-no-header-row` 0.61 -> 47.48, `boq-tender-bill-of-quantities` 7.10 -> 41.95,
> `very-long-single-column-table` 6.87 -> 41.14.
>
> **And check 60 was measuring the wrong edge.** The agent's own measurement over the 56 store-failing
> documents: the produced `.docx` table is a median **1.000x** the source's (max 1.342x, none at 2.0x). The
> "2.4x" is the source's masthead edge being filed into a table column by the check's left-edge clustering.
> Ceiling if fixed: **5** documents. Do not spend a run on table geometry for that class.
>
> The Google loop is cheap and proven: stage into `/scratch/output`, mint the `s3key` with the platform `upload`
> tool, `GOOGLEDRIVE_CREATE_FILE`, export, `gverify.py --collect`. One document is ~90 s of Drive calls, so an
> engine change is measurable inside a slot - this run did it three times.

Accounts share 15% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **3.9 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-03` | is the class one construct or many, and which single | 17:42 | - | - |
| `60_tB-01` | can a locally built .docx be rendered in Google and  | 17:42 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 17:41 → running · 1 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 18 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| other - not attributed to a tool | **0 min** | `######################` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `18_displacement -> lead`
- `writing the report`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 35 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
