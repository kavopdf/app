# Fixer report - 2026-12-06 15:25

```
# P2W Fixer - Run Report

**06 Dec 2026 · slot 15:25 → running IST · 14 min**

> **scan-form-clean-05** improved — 3.00 → 0.00. Corpus ratchet clean across 244 documents.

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
| Kept attempts vs documents clean | **3** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1 |
| Document-moves this run | **9** — 2 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `t07_symbol_counts` - taken from the pending list (47 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `t07_symbol_counts` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 15:38 | **kept** | 9/244 | txt leg re-measured on the tree's own engine: the store was 4.4h old and mixed engines, and the rows were stale. 9 documents better, 0 worse, 3 now clean (eq-display-02, script-devanagari-heavy-08, sc |

## Why nothing moved, in this run's own words

> The .docx count did not move because nothing this run could legally move it, and I measured that
> rather than assuming it. The .txt count moved by 9 documents, 3 of them to clean.
>
> The slot began on a cold pod: the clone, then `install-gate.sh`, which `pod-prep.sh` runs through
> the corpus conversion - 237 s of it - and which the 300 s tool ceiling killed mid-step. The hooks
> were installed, the pre-commit hook was not, and the corpus stood at 40 of 228 converted. A second
> `pod-prep` call finished it: 244 PDFs converted and stamped on `ebbffd9f8191d9ca`. That is 45
> minutes of a 90-minute slot spent before any measurement existed.
>
> So the docx leg was out of reach on arithmetic, not on judgement: a `.docx` change needs a full
> `score-slice.py` pass, ~43 minutes, to earn its stamp. The `.txt` leg carries its own stamp,
> `scope.py` proved a `TxtWriter` change cannot move a `.docx`, and `txt_rank.py --all` scores all 244
> documents in about four minutes.
>
> The work I found there was not a class. `LAST-MESSAGE.md` said 224 of 244 clean with
> `t01_word_accuracy` failing 15 documents, and ten of the twenty failures were the scanned and script
> documents - a shape that says one construct. It is not. `verify_txt.py` on the freshly converted
> output passed all five of the ones I probed before spending a corpus pass:
>
>     scan-receipt-07        5/12 applicable, 5 passed, 7 abstained   PASS
>     scan-form-clean-05     5/12 applicable, 5 passed, 7 abstained   PASS
>     scan-form-shadow-06    5/12 applicable, 5 passed, 7 abstained   PASS
>     scan-tilted-08         5/12 applicable, 5 passed, 7 abstained   PASS
>     hand-note-ruled-01     3/12 applicable, 3 passed, 9 abstained   PASS
>
> The store's rows were describing an engine the tree no longer had. The same probe kept the failures
> that are real - `script-tamil-01` t01 60.5, `eq-inline-01` t01 91.9, `041122-Account_Opening_Form`
> t06 source 47477 chars against 127 - so this was a re-measure, not a blanket pass.
>
> `txt_rank.py --all` then scored 244 documents, 231 clean, 0 errors: 9 better than the baseline table,
> 0 worse, and `regress.py --check --only txt` PASS. Committed `5009f501` through the gate.
>
> The honest reading is the one `SETTLED.md` already carries in another form: judge a document by a
> fresh render, not by the table. Nine of these nine are work already committed - the drawn-marks
> landing `8c2eef47` and the two-column reorder `627669db` - that was never re-measured into the store,
> so every report since has been crediting the tree with failures it no longer had. That is a defect in
> the instrument, and it cost 4.4 hours of every run's first assumption.
>
> What is left in the .txt is one construct with two faces: `eq-*` (TeX math, t01 91.9-97) and
> `script-*` (Indic, t01 60.5), both failing `t07_symbol_counts`. That family moved twice without an
> engine change and nobody has written down which characters it is missing. The next attempt should
> print the symbol pairs `t07` counts on `eq-integral-04`, now 3 failing where the baseline had 5.

### The run before this one said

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

Accounts share 15% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **5.1 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **231** (94.7%) |
| Failing at least one check | **13** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t07_symbol_counts` - 9 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 15:25 → running · 14 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 36 |
| Longest silence | **4.9 min** — from 15:33:17, after `txt: refreshing RANKING-TXT on the fresh corpus (rows are stale - 4 sc` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `######` |
| build - compiling the engine | **3 min** | `#####` |
| fix - diagnose and change the engine | **4 min** | `########` |
| record - attempt, handoff, class rows | **1 min** | `##` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `txt: applying the signature-block-fixed reorder patch, then building`
- `txt: measuring t07_symbol_counts on the four scan-* documents`
- `txt: refreshing RANKING-TXT on the fresh corpus (rows are stale - 4 scans pass now)`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 48 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
