# Fixer report - 2026-11-29 02:22

```
# P2W Fixer - Run Report

**29 Nov 2026 · slot 02:22 → 02:49 IST · 27 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8482** of 9011 (94.1%) on 213 documents |
| Check-instances still failing | **529** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **58** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 5 vs ATTEMPTS.json history 3; kept change: 7 code commit(s) in this window, first: fixer 29 Nov: 600 page-shift root-caused and fix vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change |
| Document-moves this run | **0** — 5 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **50** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (61 still open), not a new class |
| Findings vs landing | **79** finding(s) on this class and **0** documents moved - writing is cheaper than landing, and nothing else says so |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 02:41 | **lead** | 0/None | measured the 4 zero-word extra pages (05_round_company_seal, 60_page_border, 401_trifold_brochure, 350_question_paper): FALSIFIED the picture-overflow hypothesis - no anchored picture's bottom crosses |
| 02:41 | **lead** | 0/None | re-verified the carried recommendations against HEAD: the 25 Nov 59-C item (extent-only _box_moved, worth 15.1 clean) is STALE - _box_moved at HEAD:2471-2505 is a size-class population test that alrea |
| 02:48 | **lead** | 0/None | agent 0K3CZA5V1E9A5AT051CEY213Z3 root-caused 47_margins: it is a left-edge horizontal test (verify_google.py:4305-4538, LM_TOL 3.0) over the source PDF and Google's export, and the engine writes no ma |
| 03:02 | **lead** | 1/None | 600: annotation /Contents paragraphs hoisted to the top of w:body charged the page ~102 pt before its first own line (PdfToWord.readPage 956-990, p.top=0, no w:spacing, inheriting heading w:before). F |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Nothing moved, and the engine did not stop me. `regress.py --check` PASSES on this tree and the pod
> was built from cold inside the slot: 214 corpus PDFs, the JDK, the libs, the engine compiled, and the
> corpus converted in four slices (53 + 53 + 53 + 6, 0 failures). The gate was open the whole time.
>
> The slot went on reading before writing, and the reading changed the answer. Three items the pending
> list carries forward as work are wrong at HEAD:
>
> - `59-C` ("first thing to do, worth 15.1 clean documents") describes `_box_moved` as comparing
> extents and never position. At HEAD (`verify_google.py:2494-2496`) it is a size-class population
> test that already carries position. The 2/45 -> 44/45 number was measured against a function that
> is no longer there.
> - The annotation `/Contents` instrument fix is already landed (`verify_txt.py:735-760`), so the 25 Nov
> patch is half-done, not pending.
> - The 8 page-count refusals looked like a picture overflowing the page box. I measured every anchored
> picture in the four zero-word cases: none crosses the page box, worst case 22.8 pt inside. That
> hypothesis is dead.
>
> I chose not to start the one change I could name and measure (`PdfToWord.writeTxt()` dropping the
> `/Text` sticky note's body, worth 1 `.txt` document) because it needs a `--force` re-convert of the
> whole corpus `.txt` plus a 214-document re-verify, and a change I cannot measure inside the slot is
> worth exactly nothing - non-negotiable 2. The diagnosis is written down with its line numbers instead,
> which is the part the next run cannot re-derive cheaply.

## The txt

| | |
|:--|:--|
| Measured | **3.1 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `72WHVVHM1G8J9A44JC9K8F8VZX` | root-cause the 5 txt-failing documents on a real bui | 02:30 | - | - |
| `0K3CZA5V1E9A5AT051CEY213Z3` | root-cause 47_margins: what the check compares, whic | 02:47 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 02:22 → 02:49 · 27 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 72 |
| Longest silence | **5.3 min** — from 02:34:04, after `relay: corpus slice 3` |
| Silences over 2 min | 4 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `#######` |
| build - compiling the engine | **2 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **5 min** | `####` |
| record - attempt, handoff, class rows | **2 min** | `##` |
| report - the report and the chain | **7 min** | `######` |
| other - not attributed to a tool | **1 min** | `##` |

The unattributed row is 11 distinct beat(s) that matched no phase. They said:

- `relay: corpus fetch`
- `relay: corpus slice 2`
- `relay: corpus slice 3`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 33 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/29NOV-RELAY-THREE-CARRIED-CLAIMS-RE-VERIFIED-AND-ONE-FALSIFIED.md. IT CORRECTS THREE CARRIED ITEMS. (1) Do NOT open 59-C as the 25 Nov file writes it: _box_moved at HEAD (verify_google.py:2494-2496) is a size-class population test, not the extent test the note describes, so 2/45 -> 44/45 says nothing about this code. 59 is still worth 15.6 clean documents and its lever is unknown again. (2) The annotation /Contents instrument fix HAS ALREADY LANDED (verify_txt.py:735-760, FreeText+Stamp). The only open door on 600_reviewed_invoice_with_annotations is its /Text sticky note's 30 characters, and the fix CANNOT be txt-only: PdfToWord.writeTxt (10013-10015) is a one-line delegate with no PDPage, so the comment flag must be set in pageText (scope both), proven docx-byte-identical by scope.py --prove (4 corpus slices, ~450 s) before the .txt re-convert. Filtering annotationRuns() is still wrong - it would remove the string the .docx check 50_annotation_text asks for. Worth 1 document. (3) The 8 page_count_refused documents are two signatures: four add a page with 0 words + 1 drawing + 16-29 images, four are real text overflow. FALSIFIED: no anchored picture crosses the page box (worst 22.8 pt inside). The one live suspect is 401_trifold_brochure, whose picture is exactly page height (595.3 pt on a 595.3 pt page) - one Google round trip on that one document settles it. ALSO TRUE AT HEAD: 206 scored, 50 clean, 31 documents fail exactly one check (19 on 18 alone, 5 on 60 alone, 3 on 47 alone, 2 on 59 alone). 12 of those 31 are one check from clean on a class that is not 18. POD: a cold pod costs 4 corpus slices (53+53+53+6, ~450 s) after corpus-fetch + jdk-fetch + pod-prep; regress.py --check PASSED on this tree (b030e6edde531cbf).

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
