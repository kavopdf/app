# P2W Fixer — 01 Dec 2026, slot 17:55

**I took `18_displacement` and the class turned out to be two different defects. I fixed one of them in Google
and priced the change out of this slot; the other is the lead.** Nothing was kept, and the reason is a measured
cost, not a shortage of attempts.

# P2W Fixer - Run Report

**01 Dec 2026 · slot 18:13 → running IST · 13 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8495** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **516** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries 18_dB-04 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **52** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (56 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 18:13 | **lead** | 0/None | Google lays a table row at the nearest multiple of 0.75pt to w:trHeight (5 probe points, 355 separates nearest from floor); 17.00pt pitch is off-ladder so 340tw rounds to 17.25 on every row and accumu |

## Why nothing moved, in this run's own words

> Nothing moved because the class I took cannot be moved by a declaration change alone, and I proved that in
> Google rather than asserting it.
>
> `18_displacement` was taken because the previous fixer run left a named next measurement and this run made it.
> That measurement changed what the class *is*. The engine asks Google for the correct y — a `p2w.debugCell`
> dump of the placement branch shows `dBase = 0.0` on all 17 rows of `72_bank_statement` — so every hypothesis
> that the request, the cap or the clamp is wrong is dead. What is wrong is Google's side of the contract:
> Google lays a table row at the **nearest multiple of 0.75 pt** to the declared `w:trHeight`, on five probe
> points, and 355 tw separates "nearest" from "floor" cleanly (predicts 17.25, measured 18.00).
>
> That is a real law, and it has a real fix: a 17.00 pt pitch is off that ladder, so 340 tw rounds up on every
> single row and the +0.25 pt accumulates to +4.25 pt by the foot of the table. Alternating the ladder points
> 2:1 around 17.00 makes the error a sawtooth that never grows. Built as a probe and measured in Google Docs on
> the same document: `max|dy|` 3.42 -> 0.83 pt, **41/42 -> 42/42 PASS**.
>
> So why is it a lead and not a kept change? Because the change is corpus-wide and the gate is priced above the
> slot. 2059 of 2394 corpus rows (128 of the 144 documents that carry a table, 86 % of rows) have an off-ladder
> `w:trHeight`, so this is not a narrow edit; the commit gate needs the whole corpus re-measured on the new
> engine, and `score-slice.py` alone is ~43 minutes before `rank.py` and `regress.py --check` can run. Starting
> that at minute 25 of a 90-minute slot would have left the corpus half-measured at the end — and a half-measured
> corpus fails `regress.py --check`, which is the pre-commit hook, which would have blocked this report as well.
>
> The second half of the class is a lead worth more than the half I fixed: the header row on 72 is laid 3.75 pt
> short of its declaration, and that single defect is 3.42 of the 3.42 pt the document fails on. It is
> content-driven, not `trHeight`-driven — either `trHeight` 360 -> 435 or `w:before` 348 -> 423 moves it by
> exactly 3.75 pt and lands it on the source's 18.00 — and I could not find the term that produces 75 twips. I
> did not write a -75 constant into the engine on one document's evidence. That is the next run's first
> measurement, and it is cheap: three probes on one document, about two minutes each.
>
> One bookkeeping fix, recorded because it makes every run distrust its own report: the claim commit carried
> `RUN.json` `attempts: 1` for a run with no attempt records in its window, so the first real attempt read
> "counter 2 vs history 1" and the report printed a self-check disagreement. The counter is now derived from
> the history, which is 1, and the self-check clears.

## The txt

| | |
|:--|:--|
| Measured | **23 min ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **210** (98.1%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 3 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-05` | what in the header row's XML (vs a data row) could c | 18:25 | - | - |
| `18_dB-04` | public OOXML/Docs rules that could make only a table | 18:25 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 18:13 → running · 13 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 15 |
| Longest silence | **6.2 min** — from 18:19:36, after `lastmessage.py: running report.py for the numbers` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| measure or build - a conversion, screen or compile writes no beacon | **6 min** | `##########` |
| record - attempt, handoff, class rows | **1 min** | `##` |
| report - the report and the chain | **4 min** | `#######` |
| other - not attributed to a tool | **1 min** | `###` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `18_displacement -> lead`
- `header probes: trHeight +1/-1`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run — what report.py hands over, condensed

`report.py` prints a long standing block here; the parts that bear on this class are:

- **Pending first: run `pending.py` and take its order before a new class.** 26 items it says a run can close,
  and #1 (the Drive upload needs an s3key) is closed by this run's evidence.
- **`score-slice.py` must start by minute 10** — a fresh pod pays ~43 min for 213 documents, and the store is
  not in git. This is the cost that decided this run's outcome.
- **`share@5px` is LOW-IS-GOOD** — it is the share of ink more than 5 px from where it belongs. A fall is an
  improvement, a rise is a regression, and the rank column is sorted worst-first so the highest number is the
  worst document. Do not invert that.
- **33863086 ("a single-line cell is written at its row's height") is still untested** against a document with
  many `w:tr` rows. `72_bank_statement` has 18, and this run's probes show exactly how to test it: revert the
  commit, convert, render in Google, read the row pitch. The ladder law in
  `FINDINGS/18-LADDER-QUANTISATION-01DEC-fixer.md` says what pitch to expect.
- **`ConvertOne` takes `<in.pdf> <outDir>`**, not a file path — a file name makes every "docx" a directory.

*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## What this run decided, and why

**The class.** `18_displacement` — not because `classpick.py` suggested it, but because the 01 Dec 08:06 fixer
run ended with one named next measurement and this run could make it. Its `--leverage` figure of 48.3 is a
weight, not a count; the real ceiling is 21 solo documents, and the class is at least three mechanisms.

**The measurement that changed the question.** A `p2w.debugCell` dump of the placement branch
(`DocxWriter.java:6900-6920`, added and reverted) prints, per cell, the page's own baseline, the row top, and
the baseline the declared `before + LINE_BASE*box` will produce. `dBase = 0.0` on all 17 rows of
`72_bank_statement_no_rules_right_amounts`. The engine asks for the right y. Every "the cap / the clamp / the
request is wrong" hypothesis is dead, including the one left open on 01 Dec.

**What is actually wrong.** Google does not lay a row at the declared `w:trHeight`; it lays it at the nearest
multiple of 0.75 pt. Five probe `.docx` files, one declaration changed each, rendered by Google Docs:

| declared | Google's row pitch |
|:--|--:|
| 335 tw (16.75 pt) | 16.50 pt |
| 340 tw (17.00 pt, the engine's) | 17.25 pt |
| 345 tw (17.25 pt) | 17.25 pt |
| 350 tw (17.50 pt) | 17.25 pt |
| 355 tw (17.75 pt) | 18.00 pt |

355 separates "nearest" from "floor": floor predicts 17.25, measured 18.00. So a page whose pitch is off the
0.75 ladder is laid on the same side every row and the error **accumulates** — 17 rows of +0.25 pt is +4.25 pt
against a 2.98 pt tolerance at 8.5 pt.

**The fix works, and it was measured in Google.** Alternating the ladder points 2:1 around 17.00 keeps the
error a sawtooth instead of a sum. Built as a probe on the engine's own `.docx` and rendered: `max|dy|`
**3.42 to 0.83 pt**, `18_displacement` **FAIL to 42/42 PASS**. The 1:1 arm was the refutation control and moved
the wrong way (`max|dy|` 5.42), which is the model predicting itself.

**Why it is a lead, not a kept change.** 2059 of 2394 corpus rows are off-ladder — 128 of the 144 documents
that carry a table. This is corpus-wide, and the gate needs the whole corpus re-measured on the new engine:
`score-slice.py` alone is ~43 minutes before `rank.py` and `regress.py --check`. Starting that mid-slot would
have left the corpus half-measured, `regress.py --check` failing, and the pre-commit hook would then have
blocked this report too. Recorded `--outcome lead` with the measured reason.

**The bigger half, for the next run.** On 72 the header row is laid 3.75 pt short of its declaration, and that
one defect is 3.42 of the 3.42 pt the document fails on — worth more than the ladder fix. It is content-driven:
either `trHeight` 360 to 435 or `w:before` 348 to 423 moves it by exactly 3.75 pt and lands it on the source's
18.00. Four more probes narrowed it and then excluded the obvious cause: ±1 twip on `trHeight` does nothing, and
setting the header's `w:before` and `w:line` to exactly a data row's (0 and 170) does not move it either, so the
75 twips are not in the spacing. What is left is bold, or row 0. I did not write a minus-75 constant into the
engine on one document's evidence.

**Two agents were deployed, and they paid for themselves by elimination.** Each ran synchronously inside the
turn (~115 s and ~127 s) — `delegate_task` does return a `delegation_id` on a scheduled run and the run does
continue, so the brief's rule is satisfiable here at a cost of about two minutes per agent; what it cannot do is
run in the background. Agent A diffed the header row against a data row and found exactly one element the
header has and the data rows do not — `w:b` — which the next probe refuted. Agent B searched the public OOXML
and Google Docs record and put the table's top border at `w:sz="30"` (exactly 3.75 pt) first; this table's
`w:tblBorders` are nil on all six sides, so that was excluded before it was tested. Both are recorded in
HANDOFF.json. The probe that decided it was neither agent's: duplicating the header `<w:tr>` verbatim as row 1
makes it cost its full declared 18.00 pt, so the 75 twips belong to the row's **position**, not its content.

**One bookkeeping fix.** The claim commit carried `RUN.json` `attempts: 1` for a run with no attempt records in
its window, so the first real attempt read "counter 2 vs history 1" and the report printed a self-check
disagreement. The counter is now derived from the history (1) and the self-check clears. A self-check that
prints a disagreement on every run that makes an attempt is a self-check runs learn to ignore.

**Pending item #1 is stale and should be closed:** "cannot reach drive for a NEW engine output — the upload call
needs an s3key". The loop works: stage, copy to `/scratch/output`, platform `upload`, `GOOGLEDRIVE_CREATE_FILE`,
export, read with PyMuPDF. Thirteen probes ran through it in this slot at ~40 s each. The nine probe Docs created
here were deleted; nothing else in Drive was touched.

**Release note, because the release gate fired and it should not have.** `round.py --release-fixer` refused
with "the engine changed this run (4fb03904 -> 00851c15) and no attempt was kept". No engine source changed:
`git diff --stat eb06510b..HEAD -- app/` is empty and `git status app/` is clean, so every `.java` in
`app/src/main/java` is byte-identical to the claim commit. The fingerprint moved without a source edit — the
one thing this run did to the tree was compile a temporary `p2w.debugCell` dump and revert it, and
`pod-prep.sh` recompiled `out/` twice. I released with `--force` on that evidence, not on a hunch: there is no
unmeasured engine change to ship.
