# Fixer report - 2026-12-20 08:24

```
# P2W Fixer - Run Report

**20 Dec 2026 · slot 08:24 → running IST · 10 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 46 documents |
| 3 or more | 136 documents |

## Progress

| Check-instances passing | **9759** of 10638 (91.7%) on 244 documents |
| Check-instances still failing | **879** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it; restamped rows: 211 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-18T08:55:19 (42 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **37** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.57%** — mean 6.71 → 14.94 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **27** — improved, not fixed |
| Classes solved | 0 of 39 clear — 39 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `regression:payslip-label-left-amount-right` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 08:30 | **reverted** | 0/38 | ATTEMPT 4 (20 Dec relay): executed the previous run's section-6b probe and refuted the foot-band premise. The band is grey #5C5C5C(92) and position()'s ink mask is <68, so the source carries 0 ink px |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Nothing moved a document this run, and the reason is deliberate, not idle.
>
> Both refusal counts are already zero, so the work is Stage B — the 195-row pending list. A sub-agent
> digest of the top 25 rows found that rows 1–14 and 24–25 are `regression` rows whose `share5` is a
> **LibreOffice** measurement, and that a 20 Dec provenance analysis sorted all 86 regression rows by
> whether `word/document.xml` actually changed: only 10 are real damage, 46 are instrument artifacts
> that can only be closed by **re-measuring**, not by changing the engine. Eleven of the top 25
> therefore have no build to do at all.
>
> So the highest-leverage thing available was not a document fix, it was the instrument. And the
> instrument was broken in a way that destroys measurements: `p2w.py`'s isolated retry was handed as
> little as 12 s while `_never_ran()` judged that launch against a 10 s floor, so a document needing
> 24.6 s was charged as a document failure, and two charges retire it permanently with no score. That
> is the starvation that has blocked `patches/18-displacement-PGMAR-TOP-ONE-PAGE-GUARD-07DEC.patch`
> — screened 8 measured / 8 same / 0 worse — and it is why the 07 Dec `CHUNK 12 -> 3` workaround threw
> its own pass away.
>
> That fix landed as `fffc0fd77` with both full-corpus gates passing, and the scoring pass it unblocks
> is running: 56 of 243 scored at the checkpoint, remaining slices are the next run's first job.
>
> The cost is stated plainly: this run closed **0 pending rows** and made **0 documents clean**. It
> fixed the thing that was preventing rows from closing. A run that reports a clean count it did not
> move is the failure mode; a run that says so and fixes the instrument is the work.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-20 05:43** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `regrA-04` | audit the metric arithmetic: grey ink, the 2.40 pt t | 08:34 | - | - |
| `regrB-03` | audit the two-renderer geometry decomposition and na | 08:34 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 08:24 → running · 10 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 21 |
| Longest silence | **5.9 min** — from 08:24:20, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **8 min of 10 = 82%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `###` |
| fix - diagnose and change the engine | **5 min** | `#############` |
| record - attempt, handoff, class rows | **2 min** | `######` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 193. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 193 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
