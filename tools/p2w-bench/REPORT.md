# Fixer report - 2026-11-30 13:01

```
# P2W Fixer - Run Report

**30 Nov 2026 · slot 13:01 → running IST · 1h 03m**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8496** of 9011 (94.3%) on 213 documents |
| Check-instances still failing | **515** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - kept change: 1 code commit(s) in this window, first: finding: the guarded row-pitch patch costs 15 of vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change |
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
| Working on | `-` - taken from the pending list (58 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> # Why nothing moved
>
> **Because the one change the last three runs carried was measured this run, and it is a trade, not a
> fix. The run was not blocked and it did not stop early.**
>
> The lead was the guarded row-pitch correction (`PATCHES/ROW-BORDER-PAIR-GUARDED-30NOV.patch`): four
> documents Google-proven CLEAN, corpus cost never measured in either renderer. Measured here, end to
> end, on engine `072b500a4f61de28` against the committed table on `f4ce54f257d15f1c`:
>
> * the population is **31 of 214** documents, settled by hashing zip **entries** - not the 34 of the
>   census, not the 78 engaged, not the 129 the byte-hash reported (that was the zip wall clock);
> * **15 of those 31 get worse** in the LibreOffice proxy by more than the noise floor, up to
>   **+12.63 pt** on `370_offer_letter` and +10.38 on `23_timetable_grid_txtpos`;
> * one gets better (`333_datasheet_spec_tables`, 1.23 -> 0.32).
>
> Rule 3 is "no document gets worse" and the gate's second leg reads `share@5px` going up. It goes up
> on 15. Two of the four Google-proven CLEANs (`342_packing_list`, `320_balance_sheet_statutory`) are
> among them, so the Google evidence was not wrong - it was measured on 9 documents and is true of
> those 9. The population was never measured, and the population says no.
>
> **Why the number is trusted.** A regression claim is worthless if the instrument cannot reproduce a
> document it did not touch. Six unchanged documents were rescored on the patched engine: three
> reproduce to the digit, none moves more than 0.45 pt. The noise floor is ±0.5 pt and every regression
> but one (+0.53) is far outside it.
>
> The patch was reverted and the engine rebuilt back to the committed fingerprint. Nothing was
> committed with it and no document was deleted.
>
> **What the run kept.** `tools/p2w-bench/docx-content-changed.py` - a content hash (zip entries, not
> file bytes) driving `P2W_CHANGED_ONLY`. The 31-document restamp scored in **9 minutes across three
> slices instead of 43**. That is the wall that has cost this pipeline three runs, turned into a door:
> the next run can afford four attempts where this one could afford one.
>
> **What the next run starts from.** The 31-document list is committed beside the finding. The only
> version of this patch still worth measuring is one guarded on the corrected table's **page position**
> (last block of the last page) rather than on "no table follows" - `370_offer_letter` and
> `23_timetable_grid_txtpos` have no following table and still lose 10+ points. With the new hash that
> measurement costs 9 minutes, not a slot.

### The run before this one said

> # Why nothing moved
>
> Because every change that would move a document requires a full 214-document restamp, and this slot
> spent the only window it had finding that out to the minute.
>
> The chain is arithmetic, not opinion, and each number was measured here or is cited with its source:
>
> 1. A `.docx` fix needs a field on `Para`, which lives in `PdfToWord.java`. `corpus-convert.py:134`
> excludes exactly one engine file — `DOCX_EXCLUDES = ("TxtWriter.java",)`. `PdfToWord.java` is not
> in it, so the docx fingerprint moves and all 214 `.docx` go stale.
> 2. The restamp is `corpus-slice.py` (~440 s, measured 29 Nov) + `p2w.py` completing all 213 documents it measures + the Google
> score pass (23 min in the run before this one, 43 min in the 29 Nov measurement) + `rank.py` +
> `regress.py --stamp`. **~50 minutes before a commit is even legal.**
> 3. The diagnosis that a document-moving `.txt` fix was possible closed at 12:53. The slot had 60
> minutes then, and 50 of them were the restamp — with no room for the measurement of the restamp
> itself, which is the one thing that cannot be skipped.
>
> So the run did not stop early and it did not guess. It measured the construct exactly, wrote down the
> expected after-number, and left the patch and its price for the run that has the 50 minutes.
>
> **What was measured instead, and it is not nothing:**
>
> * `600_reviewed_invoice_with_annotations` fails `t12_word_invention` by **83 characters, not 30** —
> the 29 Nov finding is short by 53. The extra 53 are a sentence the page already draws through a
> `/FreeText` annotation's `/AP /N`, appended a second time by `PdfToWord.java:956` because that
> loop is missing the `drawnByAppearance(apDrawn, …)` guard the form-value loop two lines above it
> has. That is a real fidelity defect: the same sentence twice, in the `.docx` as well as the `.txt`.
> * The **expected after-number was measured, not assumed**: deleting the three annotation paragraphs
> from the `.txt` re-verifies **8/8 applicable, PASS**. `600` becomes CLEAN and the `.txt` table goes
> **209 → 210 of 214**.
> * The **population was measured over all 214 PDFs**: exactly **one** document carries a `/FreeText`,
> `/Stamp` or `/Text` annotation. So the annotation door is worth 1 document, and the one-liner alone
> is worth 0 — it should be bundled with the row-pitch patch (2 documents, already measured in
> Google 30 Nov at 46/47 → 47/47) into one restamp that pays for three.
>
> The gate was checked before blaming it: `regress.py --check` **PASS** on this tree, all three legs,
> including `google-safe`, which used to skip. The wall is the cost of the stamp, not a broken gate.
>
> **One deviation, disclosed:** the state files under `tools/p2w-bench/` were stashed to rebase past a
> push that landed while this run held the claim, and restored after. No tracked content was rewritten;
> `git stash pop` reported no conflicts.
>
>
>
> # Why nothing moved
>
> Because every change that would move a document requires a full 214-document restamp, and this slot
> spent the only window it had finding that out to the minute.
>
> The chain is arithmetic, not opinion, and each number was measured here or is cited with its source:
>
> 1. A `.docx` fix needs a field on `Para`, which lives in `PdfToWord.java`. `corpus-convert.py:134`
> excludes exactly one engine file — `DOCX_EXCLUDES = ("TxtWriter.java",)`. `PdfToWord.java` is not
> in it, so the docx fingerprint moves and all 214 `.docx` go stale.
> 2. The restamp is `corpus-slice.py` (~440 s, measured 29 Nov) + `p2w.py` completing all 213 documents it measures + the Google
> score pass (23 min in the run before this one, 43 min in the 29 Nov measurement) + `rank.py` +
> `regress.py --stamp`. **~50 minutes before a commit is even legal.**
> 3. The diagnosis that a document-moving `.txt` fix was possible closed at 12:53. The slot had 60
> minutes then, and 50 of them were the restamp — with no room for the measurement of the restamp
> itself, which is the one thing that cannot be skipped.
>
> So the run did not stop early and it did not guess. It measured the construct exactly, wrote down the
> expected after-number, and left the patch and its price for the run that has the 50 minutes.
>
> **What was measured instead, and it is not nothing:**
>
> * `600_reviewed_invoice_with_annotations` fails `t12_word_invention` by **83 characters, not 30** —
> the 29 Nov finding is short by 53. The extra 53 are a sentence the page already draws through a
> `/FreeText` annotation's `/AP /N`, appended a second time by `PdfToWord.java:956` because that
> loop is missing the `drawnByAppearance(apDrawn, …)` guard the form-value loop two lines above it
> has. That is a real fidelity defect: the same sentence twice, in the `.docx` as well as the `.txt`.
> * The **expected after-number was measured, not assumed**: deleting the three annotation paragraphs
> from the `.txt` re-verifies **8/8 applicable, PASS**. `600` becomes CLEAN and the `.txt` table goes
> **209 → 210 of 214**.
> * The **population was measured over all 214 PDFs**: exactly **one** document carries a `/FreeText`,
> `/Stamp` or `/Text` annotation. So the annotation door is worth 1 document, and the one-liner alone
> is worth 0 — it should be bundled with the row-pitch patch (2 documents, already measured in
> Google 30 Nov at 46/47 → 47/47) into one restamp that pays for three.
>
> The gate was checked before blaming it: `regress.py --check` **PASS** on this tree, all three legs,
> including `google-safe`, which used to skip. The wall is the cost of the stamp, not a broken gate.
>
> **One deviation, disclosed:** the state files under `tools/p2w-bench/` were stashed to rebase past a
> push that landed while this run held the claim, and restored after. No tracked content was rewritten;
> `git stash pop` reported no conflicts.
>
>
>
>
>
>
>
> The run opened the lead the previous report left: a 29 Nov patch that took `16_right_aligned_amounts_txtpos`
> and `22_invoice_four_columns_txtpos` from 41/42 to 42/42 in Google, blocked only by a table measured on an
> older engine. The table was the excuse, so this run cleared it - a full 213-document score, five slices,
> 23 minutes - and then measured the patch properly instead of trusting the two documents it was proved on.
> =======
> | 09:00 | **lead** | 2/3 | guarded row-pitch correction measured in Google: 303 46/47->47/47, 342 46/47->47/47, 314 44/47 unchanged (same three checks). Unlanded: the patch moves 129 docx and 3 of them exceed the 120KB upload c |

Accounts share 17% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **5.3 h ago** |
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
| Slot window | 13:01 → running · 1h 03m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 74 |
| Longest silence | **26.2 min** — from 13:01:14, after `pending.py: reading the pending gate` |
| Silences over 2 min | 6 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **12 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **37 min** | `#############` |
| report - the report and the chain | **1 min** | `#` |
| other - not attributed to a tool | **10 min** | `####` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `row-pitch applied; rebuilding engine`
- `score-slice: slice 1 starting, 213 to go`
- `score-slice: slice 1 starting, 189 to go`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 27 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
