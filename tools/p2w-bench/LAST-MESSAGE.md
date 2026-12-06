# P2W Fixer - Run Report

**06 Dec 2026 · slot 07:16 → running IST · 1h 07m**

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
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 3; .txt age: measured 8.8 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `04_chars_missing` - taken from the pending list (49 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `04_chars_missing` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:35 | **failed** | 0/244 | attempt 2 of TXT_WORD_PLACEMENT: both blockers closed - TXT_CHARW=3.60 on 406 (was 4.8), space-glyph trigger fires; 406 line 0 OF 20->27 (expected 27), INDIA 23->32 (expected 33); displaced_gt3 17->15 on 406, 393->387 journal, 163->158 66_two_col, 14->10 361; identical on 09_stamp and 400_comic; wor |
| 07:40 | **failed** | 0/244 | corpus-wide measurement, engine a2d2f9e350011f02, 243/243 scored: fixes price-list 27.89->2.69, bus-timetable 11.40->0.27, 74_balance_sheet 4.80->0.03, but regresses 6 vs the last commit: marksheet-subject-left-marks-right 10.71->17.93, 68_journal_wide_table_spanning 5.29->9.60, salary-slip-corporat |
| 07:55 | **lead** | 0/2 | U+FFFD census: exactly 2 documents (041122-Account_Opening_Form and its fillable twin) carry U+FFFD - 254 chars in the .txt, 282 in the .docx. PyMuPDF reads the same glyph as U+0124 while the engine w |

## The queue, in numbers

| | |
|---|---:|
| Queue item worked | the whole-row-charge corpus pass (pending item 5, `18_displacement`) and word placement (pending item 2) |
| Rows closed | **0** |
| Attempts made | **2** - one on `18_displacement` (corpus-wide), one on `TXT_WORD_PLACEMENT` (6 documents) |
| Rows skipped this run | **0** - neither row reached its cap through this run's work |
| Pending rows remaining | **52** (`pending.py`) |
| Structure rows still failing | **33** of **244** measured - t15 22, t16 7, t17 5, t18 2 (`STRUCTURE-LAST.json`) |

## Per-document share5 diff against RANKING-BASELINE.csv

Measured on the patched engine, 243 of 243 scored, then the patch was reverted and the published table
restored to HEAD:

| | |
|---|---:|
| Better than 15 Nov | **59** documents |
| Worse than 15 Nov | **55** documents |
| Unchanged | **130** documents |
| Corpus mean share5 | 6.687 -> **6.999** |

The six documents that moved worse *because of this run's diff*, proved against a HEAD re-measure rather
than assumed: `marksheet-subject-left-marks-right` 10.71 -> 17.93, `68_journal_wide_table_spanning` 5.29 ->
9.60, `salary-slip-corporate` 2.45 -> 4.04, `326_itr_computation` 2.38 -> 3.81, `purchase-order` 14.34 ->
15.14, `600_reviewed_invoice_with_annotations` 51.25 -> 51.95.

## Why nothing moved, in this run's own words

> Two attempts, both measured, both refused - and each refusal is a fact the next run can use.
>
> **The whole-row charge was the run's real shot, and it was paid for.** The relay had proved it on 12
> documents and could not afford the corpus pass. This run converted all 244 and scored all 243 on the
> patched engine. The patch does what it promised: price-list 27.89 -> 2.69, bus-timetable 11.40 -> 0.27,
> 74_balance_sheet 4.80 -> 0.03, eight documents better. But it regresses six, and the two large ones are
> not drift: the HEAD engine, rebuilt and re-scored on this pod, gives marksheet 10.71 and 68_journal 5.29
> exactly - so 10.71 -> 17.93 and 5.29 -> 9.60 belong to the diff. `regress.py --check` refused, and the
> patch has no sub-part to drop, so it was reverted rather than half-landed. The discriminator is already
> in the numbers: both broken documents are cells where the trailing paragraph pushes content past the row
> height, and both fixed ones are not.
>
> **Word placement was closed on both named blockers and still cannot pay.** TXT_CHARW now measures 3.60
> (the glyph-count prescan gave 4.8), the space-glyph trigger fires, and 406's own header lands OF at 27
> and INDIA at 32 where the page drew 27 and 33. displaced_gt3 falls on four of six documents and no
> document's words change. It closes no document because no check charges word position - the same
> finding the relay wrote on 05 Dec - and the change sits in `PdfToWord.textOf`, which `scope.py` maps to
> "both", so it would demand a docx corpus pass for a .txt-only gain.
>
> The pattern is the one the handoff names: the number that decided each attempt was the one printed
> before the change was trusted - TXT_CHARW=3.6000001, OF@27, marksheet HEAD=10.71.

### The run before this one said

> The repair this run reached is in the shared glyph -> character path, so `scope.py` puts it in
> **docx** scope, and a docx commit needs a full-corpus re-measure. The census that bounded the
> class finished at 08:20; the 06 Dec finding measured that pass at ~43 minutes and the slot had
> 28. An unmeasured engine change is not landable, so none was made.
>
> `regress.py --check` and `measure_gate.py` were both run first, at 07:52, and both pass - the
> gate is not what refused this run. `regress.py --check` prints PASS (nothing worse in the .txt,
> the table matches engine `ebbffd9f8191d9ca`); `measure_gate.py` prints READY, 243 of 244 scored.
>
> **The U+FFFD class is worth exactly 2 documents, and its premise was wrong.** Every one of the
> 244 converted `.txt` and `.docx` was read and counted: 2 documents carry U+FFFD, 254 characters
> in the `.txt` and 282 in the `.docx`, 127 and 141 each, both the account-opening form pair, both
> already at 8/10 in the `.txt` store. The 03 Dec finding says the writer fails to turn an `fi`
> ligature back into two letters; the source PDF does not declare an `fi` ligature at all. PyMuPDF
> reads that glyph as **U+0124** and the engine writes **U+FFFD** - three answers for one glyph,
> and neither reader is authoritative. Expanding on one side only moves the defect into
> `t01`/`t03`/`t07`, which is what the 03 Dec run measured when it stripped the character. The
> independent evidence is the glyph name in `Effra-Regular`'s embedded font, and this run did not
> extract it. Write-up: `FINDINGS/FFFD-CENSUS-IS-TWO-DOCUMENTS-AND-BOTH-READERS-DISAGREE-06DEC-relay.md`.
>
> **The whole-row-charge patch was re-tested at HEAD and its blast radius refuted.** It still
> applies cleanly and compiles, but it changes `word/document.xml` on **58 of 244** documents, not
> the 12 the 06 Dec finding sampled, and no AFTER score was produced, so "nothing got worse" is
> unmeasured across 58 documents while `benchmarks/RANKING.csv` still holds the pre-patch number.
>
> **The class ledger has no txt in it.** `attempt.py` refused `FFFD_LIGATURE`: the ledger is keyed
> by `benchmarks/DEFECT-CLASSES.md`, built from `RANKING.csv` (docx, 243 of 244). No `.txt` check is
> a class there, so the 13 failing `.txt` documents can never be recorded as an attempt on their own
> class and never reach `classpick.py`'s rotation. This attempt was filed under `04_chars_missing`,
> the Google check the same U+FFFD damages - a misfiling the ledger forced.

Accounts share 13% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **8.8 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **231** (94.7%) |
| Failing at least one check | **13** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t07_symbol_counts` - 9 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-01` | Does the whole-row-charge patch still move the corpu | 07:27 | - | - |
| `18_dB-01` | What exact procedure gives a trustworthy full-corpus | 07:27 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 07:16 → running · 1h 07m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 179 |
| Longest silence | **5.2 min** — from 07:33:15, after `corpus-slice: 70 of 244 converted` |
| Silences over 2 min | 5 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `##` |
| build - compiling the engine | **17 min** | `#######` |
| measure or build - a conversion, screen or compile writes no beacon | **31 min** | `############` |
| other - not attributed to a tool | **5 min** | `##` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 185 to go`
- `score-slice: slice 1 starting, 119 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 50 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
