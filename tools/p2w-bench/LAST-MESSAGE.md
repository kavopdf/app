# P2W Fixer - Run Report

**06 Dec 2026 · slot 14:31 → running IST · 24 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **71** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **9671** of 10283 (94.0%) on 236 documents |
| Check-instances still failing | **612** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  231 clean of 244 in txt vs the stores say: ['today       71 clean of 236 scored in Google;  224 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (54 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 14:53 | **lead** | 0/14 | prescribed last-row guard measured on the 6 broken docs: all 6 still regress (one worse), and the fire condition's deficit/rowH, before/rowH and lines-per-cell distributions are identical between the |

## Why nothing moved, in this run's own words

> Nothing moved because the change this run was told to make does not exist, and I measured that rather than
> assuming it.
>
> `pending.py` item 3 and the 06:56 finding both prescribed the same third attempt: take the whole-row-charge
> patch and add a guard so it stops firing where it breaks six documents - "refuse to fire when the cell is
> the LAST row's content or when `deficitTw` is more than half `rowHeightTw`". I built that guard and measured
> it on exactly the six documents the corpus pass says it breaks.
>
> The control came first, and it reproduced the published numbers to the decimal (10.71 -> 17.93, 5.29 ->
> 9.60, 2.45 -> 4.04, 2.38 -> 3.81, 14.34 -> 15.14, 51.25 -> 51.95), so the instrument is the one that
> produced the corpus pass and the comparison is real.
>
> With the guard: 17.93 -> 16.80, 9.60 -> 9.31, 4.04 -> **4.11 (worse)**, 3.81 -> 3.62, 15.14 -> 15.14,
> 51.95 -> 51.95. All six still regress. `purchase-order` and `600_reviewed_invoice_with_annotations` did not
> move at all, because they never fired on a last row. The second half of the prescription - a deficit above
> half the row - cannot fire: the branch already carries `deficitTw * 4 <= rowHeightTw`, so a deficit above a
> quarter never reaches it.
>
> I then instrumented the fire condition and printed every cell it fires on, for the six broken documents and
> for the two largest winners. The distributions are the same. Median shortfall 0.19 of the row on both sides,
> median `w:before` 0.77 of the row on both sides, one paragraph per cell on both sides, last-row cells a
> minority on both sides (17 of 141 fires broken, 11 of 410 fixed). There is no threshold on any number that
> branch can see that separates +25.20 from +7.22.
>
> So the honest answer to "why did nothing move" is that the direction is closed: the discriminator is not in
> the fire condition, it is downstream of it, and a fourth attempt built on a guard there would be refuted the
> same way. That is written up in
> `FINDINGS/18-WHOLE-ROW-CHARGE-FIRE-CONDITION-HAS-NO-DISCRIMINATOR-06DEC-fixer.md` with the three candidates
> that are actually downstream - the row's `w:trHeight` rule, the row's position at a page foot, and the one
> line in the diff that changes `lastRowContentTw`, a decision input rather than the XML.
>
> And the second answer: even a working patch could not have landed this slot. `measure_gate.py` prints NOT
> READY on a tree whose engine has moved, and closing that is a 43-minute `score-slice.py` pass against ~30
> minutes left after the claim, the pod-prep corpus fill and the gate. A run that had started the corpus pass
> instead of the guard test would have ended with the same zero and no evidence.

## The txt

| | |
|:--|:--|
| Measured | **4.4 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **224** (91.8%) |
| Failing at least one check | **20** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 15 documents |

## Subagents

*None deployed this run, and that is a decision with a number behind it.* `FIXER-BRIEF.md` records that
`delegate_task` blocks a scheduled run rather than backgrounding it: measured at 27 min (23 Nov), 38.7 min
(26 Nov), 30.6 min (30 Nov 03:57) and 49 min (30 Nov 05:51) of wall clock held, against a 90-minute slot.
This slot had about 30 minutes of usable time after the claim, the pod-prep corpus fill and the gate, and a
delegated agent costs 25-49 of them. The guard measurement that closed the whole-row-charge direction would
not exist. Recorded here rather than skipped silently, which is what the brief asks for when a run deploys
fewer than the brief's default.

## Timing

| | |
|:--|:--|
| Slot window | 14:31 → running · 24 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 29 |
| Longest silence | **5.8 min** — from 14:47:35, after `18disp: testing the last-row guard (prediction: 6 broken go to ~0 delt` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `###` |
| build - compiling the engine | **2 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **5 min** | `#####` |
| record - attempt, handoff, class rows | **1 min** | `##` |
| other - not attributed to a tool | **10 min** | `##########` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `18_displacement: applying whole-row-charge patch to add the narrower guard (last-row / deficit>half rowheight)`
- `18disp: control probe - 14 docs, unmodified patch, expecting 8 better / 6 worse`
- `18disp: control probe part 1 (6 regressed docs)`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 55 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

