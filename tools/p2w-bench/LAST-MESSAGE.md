# P2W Fixer - Run Report

**06 Dec 2026 · slot 07:16 → running IST · 40 min**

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
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; .txt age: measured 8.3 h ago vs nothing re-measures it on a schedule; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  221 clean of 241 in txt vs the stores say: ['today       71 clean of 236 scored in Google;  231 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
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
| Working on | `04_chars_missing` - taken from the pending list (50 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `04_chars_missing` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:55 | **lead** | 0/2 | U+FFFD census: exactly 2 documents (041122-Account_Opening_Form and its fillable twin) carry U+FFFD - 254 chars in the .txt, 282 in the .docx. PyMuPDF reads the same glyph as U+0124 while the engine w |

## Why nothing moved, in this run's own words

The repair this run reached is in the shared glyph -> character path, so `scope.py` puts it in
**docx** scope, and a docx commit needs a full-corpus re-measure. The census that bounded the
class finished at 08:20; the 06 Dec finding measured that pass at ~43 minutes and the slot had
28. An unmeasured engine change is not landable, so none was made.

`regress.py --check` and `measure_gate.py` were both run first, at 07:52, and both pass - the
gate is not what refused this run. `regress.py --check` prints PASS (nothing worse in the .txt,
the table matches engine `ebbffd9f8191d9ca`); `measure_gate.py` prints READY, 243 of 244 scored.

**The U+FFFD class is worth exactly 2 documents, and its premise was wrong.** Every one of the
244 converted `.txt` and `.docx` was read and counted: 2 documents carry U+FFFD, 254 characters
in the `.txt` and 282 in the `.docx`, 127 and 141 each, both the account-opening form pair, both
already at 8/10 in the `.txt` store. The 03 Dec finding says the writer fails to turn an `fi`
ligature back into two letters; the source PDF does not declare an `fi` ligature at all. PyMuPDF
reads that glyph as **U+0124** and the engine writes **U+FFFD** - three answers for one glyph,
and neither reader is authoritative. Expanding on one side only moves the defect into
`t01`/`t03`/`t07`, which is what the 03 Dec run measured when it stripped the character. The
independent evidence is the glyph name in `Effra-Regular`'s embedded font, and this run did not
extract it. Write-up: `FINDINGS/FFFD-CENSUS-IS-TWO-DOCUMENTS-AND-BOTH-READERS-DISAGREE-06DEC-relay.md`.

**The whole-row-charge patch was re-tested at HEAD and its blast radius refuted.** It still
applies cleanly and compiles, but it changes `word/document.xml` on **58 of 244** documents, not
the 12 the 06 Dec finding sampled, and no AFTER score was produced, so "nothing got worse" is
unmeasured across 58 documents while `benchmarks/RANKING.csv` still holds the pre-patch number.

**The class ledger has no txt in it.** `attempt.py` refused `FFFD_LIGATURE`: the ledger is keyed
by `benchmarks/DEFECT-CLASSES.md`, built from `RANKING.csv` (docx, 243 of 244). No `.txt` check is
a class there, so the 13 failing `.txt` documents can never be recorded as an attempt on their own
class and never reach `classpick.py`'s rotation. This attempt was filed under `04_chars_missing`,
the Google check the same U+FFFD damages - a misfiling the ledger forced.

## Next attempt, in order

1. Extract the glyph name for the byte behind U+0124 in `Effra-Regular`, page 1 of 041122.
   `/fi` means a ligature defect; `/uni0124` means a 2-document OCR artifact. One fact decides it.
2. If it is a ligature, expand it in the glyph -> character path **and** in
   `verify_txt.glyph_truth` in the same change, so both sides agree on `fi`.
3. `t09_page_furniture` (owed 29, present 68) on the same two documents is a second, independent
   defect. A perfect `t06` still closes nothing without it.
4. Before the whole-row-charge patch is attempted again, score all 58 documents - the sample of
   12 is not the blast radius.

## The txt

| | |
|:--|:--|
| Measured | **8.3 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **231** (94.7%) |
| Failing at least one check | **13** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t07_symbol_counts` - 9 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-01` | Does the whole-row-charge patch still move the corpus at HEAD | 07:27 | 07:51 | 24 min |
| `18_dB-01` | registered 07:27, **never deployed** - A returned inline and used 24 min of the slot | no | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 07:16 → running · 40 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 49 |
| Longest silence | **24.8 min** — from 07:27:13, after `handoff.py: reading or writing the handoff` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `##` |
| build - compiling the engine | **2 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **24 min** | `################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **2 min** | `#` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `relay: pending gate`
- `checking the gate at HEAD`
- `txt: re-measuring the 13 failing docs with the current verifier`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 50 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
