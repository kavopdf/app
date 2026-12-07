# P2W Fixer - Run Report

**07 Dec 2026 · slot 06:21 → running IST · 45 min**

> No change was kept this run. The numbers below say what was tried.

## What landed, and what was in hand

| | |
|---|---|
| Patches in hand at the start | **0** |
| Engine patches built and measured this run | **1** — the pre-table spacer takes the whole gap where the page has room |
| Engine patches that landed | **0** — the 92-document change has no Google measurement, so the engine is reverted to `fcd536d1` |
| Gate corrections that landed | **2** — `GOOGLE-SAFE-MARK.json` re-stamped with proof (`af2994db`), then re-marked on the engine now in the tree (`10f41d7e`) |
| **.docx documents that became CLEAN this run** | **0** |
| **.txt documents that became CLEAN this run** | **0** |
| Attempts recorded | **1**, outcome **lead** (`content-present-wholly-displaced`) |

### 1. The commit gate was shut when this run arrived — and the mark was the reason

`regress.py --check` refused the tree as it stood, with no patch in it, on `w:before-any` in six documents,
and the post-commit hook was soft-resetting every commit including this run's own claim. `GATE-REVERTED.txt`
already carried the same fate for `6c38245e` on 06 Dec. Nothing could land: not a patch, not a report.

`measure_gate.py` said `READY` and `corpus-convert.py --status` said `WARM`, so the refusal was not about the
corpus. The mark said engine `00af61aaa2cdc786`; hashing the engine sources per commit puts that at
`53cf3289`, one commit below HEAD. **Rebuilding the mark's own engine refuted the obvious reading**: at
`53cf3289` the six documents emit 189/82/42/38/80/117 — exactly HEAD's counts, nothing like the mark's
139/80/33/34/57/115. The mark was taken over a corpus that still held the previous engine's `.docx`, the
mixed-store failure `google_safe.py:150` documents and the 06 Dec run left in place. Re-stamped with
`--reason`; the gate now prints **PASS**.

### 2. A 92-document spacer patch, built and measured, deliberately not landed

`roomTw` — the space the source page leaves below its lowest ink — was computed and **dead**, so every
pre-table spacer spent a flat 70 % into `w:before` and Google drew only `0.765` of the gap. Spending the
whole gap where the page has the room is **one line**, keeps `before + line` unchanged, and therefore
cannot move LibreOffice. Measured across all 244 documents: **92 change `document.xml`**, median rise
**76 tw = 3.8 pt**, **26 move more than 5 pt**, largest `eq-matrix-05` at 31.5 pt.

`regress.py --check` **PASSES** on it — but `google-leg : BLIND`, and 92 documents is not a sample. Rule 2
says nothing changes without a measurement before and after, so the engine is reverted, the corpus restored
and re-stamped on `fcd536d1`, and the patch saved at
`patches/18-spacer-takes-whole-gap-when-page-has-room-0707.patch`.

**The next run measures twelve documents, not ninety-two.** The finding names the 12 currently-CLEAN
documents the patch moves — the entire regression set — and the ten one-check documents that are the
upside.



## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **63** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 107 documents |

## Progress

| Check-instances passing | **not measured on this engine yet** - no Google result carries the engine in the tree, so there is no population to score |
| Check-instances still failing | **unknown** - the same reason |
| Kept attempts vs documents clean | **5** classes with a kept attempt, **63** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 63 were scored on the full 47-check set; the other 49 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; .txt age: measured 13.6 h ago vs nothing re-measures it on a schedule; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       63 clean of 236 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **236** scored re-measured on this engine (fcd536d1c5423b13) - every row was measured on `00af61aaa2cdc786` (235 of 236), newest 2026-12-07T00:18:09. **63** of the 236 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 236 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `content-present-wholly-displaced` - taken from the pending list (51 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `content-present-wholly-displaced` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:06 | **lead** | 0/50 | 18_displacement / the pre-table spacer: the gap is declared as before+line and Google draws only 0.765 of it, so every block under a spacer sits 0.235*gap high. HEAD spends a fixed 70% into w:before a |

## Why nothing moved, in this run's own words

Two things blocked a document from becoming clean and only one of them was mine to choose.

The gate was shut, and a run that cannot commit cannot land anything. That took the first half of the slot
and is now fixed with a rebuild of the mark's own engine as the proof, not an argument.

Then the spacer patch: it is structurally the safest kind of change this pipeline has — one line, no
LibreOffice movement by construction, a mechanism measured twice before — and it still could not land,
because it moves 92 documents in the renderer that counts and this slot had no way to measure 92. Landing
it on the LibreOffice leg alone is exactly the trap `google_safe.py` exists to catch. So it is a lead with
its falsification set named, and the next run spends its Google loop on twelve documents rather than
rediscovering the mechanism.


## The txt

| | |
|:--|:--|
| Measured | **13.6 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 06:21 → running · 45 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 66 |
| Longest silence | **11.1 min** — from 06:34:42, after `lastmessage.py: checking a tool's output` |
| Silences over 2 min | 5 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **22 min** | `###########` |
| measure or build - a conversion, screen or compile writes no beacon | **18 min** | `#########` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **3 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `gate unblocked and pushed; writing the full report`
- `corpus rebuild on the merged engine fcd536d1 before re-marking`
- `attempt 1: spacer takes the whole gap when the page has the room (before+line unchanged, so LO cannot move)`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 52 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
