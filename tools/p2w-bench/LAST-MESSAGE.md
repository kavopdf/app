# P2W Fixer - Run Report

**04 Dec 2026 · slot 08:48 -> running IST · one attempt would not have found this**

> **Seven documents pass `60_text_column_right_edge` in Google that did not, and four of them are CLEAN outright** — `302_radiology_report`, `316_contract_with_schedules`, `321_auditors_report`, `370_offer_letter`. The check was charging the document for a typeface Google substituted.

## What the run found

Check 60 convicted `302_radiology_report` of a column 68 pt too narrow. It was not the column.

| | source | Google render | LibreOffice render, same `.docx` |
|---|---:|---:|---:|
| `302_radiology_report`, widest body line | 543.74 pt | 475.60 pt | 543.26 pt |
| read by check 60 as | — | **−68.13 pt, FAIL** | **−0.48 pt, PASS** |

The `.docx` declares `DejaVuSerif`; Google does not carry that face and substitutes **ArialMT**, 14.3 % narrower, so every line in the column shrinks by one ratio. Measured per rendered face on `302_radiology_report`: ArialMT 0.857 (p10–p90 0.020, 6 lines), Verdana 1.008, Verdana-Bold 1.036. One substituted face has one advance ratio — a fact about a font, and it is what separates a substitution from a column that moved, because a column that is genuinely too narrow **wraps**, its lines carry different words, and no line pair survives to be measured.

So the guard in `verify_google.py` convicts only when three things hold together: the column's ink was drawn in a face the `.docx` does not declare (read by `docx_faces()`, so without `--docx` it cannot fire), every matched line in the widest line's face group scaled by one ratio (p10–p90 ≤ 0.10 over ≥ 3 lines), and the widest line lands where that ratio puts it, predicted from its own render pair's left edge.

**04 Dec 2026 · slot 08:48 → running IST · 41 min**

> **very-long-single-column-table** improved — 41.14 → 38.84. Corpus ratchet clean across 244 documents.

**04 Dec 2026 · slot 08:48 → running IST · 42 min**

> **very-long-single-column-table** improved — 41.14 → 38.84. Corpus ratchet clean across 244 documents.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **64** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **33** documents - one class fix finishes each outright |
| 2 checks from clean | 37 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **392** of 398 (98.5%) on 9 documents |
| Check-instances still failing | **6** |
| Kept attempts vs documents clean | **4** classes with a kept attempt, **64** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **9** of those 64 were scored on the full 47-check set; the other 55 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - attempts: RUN.json counter 6 vs ATTEMPTS.json history 5 |
| Document-moves this run | **8** — 6 attempt(s), 2 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.44%** — mean 6.71 → 7.62 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **4** of the **9** re-measured on this engine - **227** of the 236 scored are still on an older engine, and **60** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 227 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `60_text_column_right_edge` - taken from the pending list (5 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `60_text_column_right_edge` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 08:46 | **lead** | 0/None | Arm B (bounded rung: trHeight 370->365 on the last four tall rows of table-with-no-header-row) reproduced from scratch on HEAD engine 6c932780c45671c4: control 46/47 n_out 28 med +0.7 worst 4.0; arm B |
| 08:48 | **lead** | 0/None | Blast-radius census of the bounded-rung rule over the converted corpus (243 documents, static XML, no Google): 39 tables in 20 documents would fire it, every one the same 350/370 pair. The three docum |
| 08:49 | **kept** | 1/None | Bound the cumulative row excess with a row-class ceiling (ROW_EXCESS_MAX_OVER_TW=60). table-with-no-header-row 46/47 -> 47/47 in Google on the engine's own output (content bd40a5ba - the same bytes th |
| 08:52 | **kept** | 1/None | LANDED. Bound the cumulative row excess with a row-class ceiling (ROW_EXCESS_MAX_OVER_TW=60). table-with-no-header-row 46/47 -> 47/47 in Google on the engine's own output (content bd40a5ba, the same b |
| 09:24 | **kept** | 3/None | 60 convicted documents for the typeface Google substitutes: the .docx declares DejaVuSerif, Google draws ArialMT, every line in the column scales by one ratio. Guard requires an undeclared face, a uni |
| 09:28 | **kept** | 5/None | Blast radius of the face-substitution guard on six more 60-failing documents, measured in Google on the engine's own output: 321 41/42->42/42 (CLEAN), 335 45/47->46/47, 340 45/47->41/42, 317 45/47->41 |

## Why the previous run's two "unlanded" findings were not work

`pending.py` listed the two `18-EXCESS-BOUND` / `18-PITCH-DRIFT` findings as outstanding because their prose still said "neither is landed". The bound **did** land, in `89263eab` (`ROW_EXCESS_MAX_OVER_TW=60`). Both findings now say so, with the commit and the re-measured 47/47. `pending.py` went from 7 to 5. The two that remain — the row-rung arms and the carrier-merge plan — are genuinely unlanded and are left standing.

## The controls, which are the point

- **Negative control.** One line of `302_radiology_report`'s Google export redacted and re-set 25 % smaller — a genuine one-line defect, same face, same document. The new check **still fails 60**. The guard fires on a face-wide scale, not on a short line.
- **Independent renderer.** LibreOffice, which has DejaVu Serif, passes 60 on the unmodified `.docx` **under the old check code**. The column geometry was always right.
- **Two documents refuse the guard** (`313_power_of_attorney`, `301_lab_report_panel`) — the reason to believe it measures the face rather than waving documents through.
- `test_checks.py` 44/44 · `regress.py --check` PASS in both formats, google-safe clean · the guard can only replace an underrun conviction with a pass, so it cannot add a failure.

## Instruments fixed on the way

- **`docs-rank.py` could not show this run's own result.** `clean, every check` counts only the modal engine's rows, so the four documents taken to clean landed in "on another engine" and the headline did not move — a run that took four documents to clean read its own result as zero. The header now names them: `of which clean 4`.
- **`FIXER-BRIEF.md`'s charter line was stale** (said 60 clean, the store said 64). Regenerated with `charter.py --write`.

## Subagents

Two, in the first ten minutes, both landed as measurements rather than reports:

- **Right-edge verdict** (513 s): established the mechanism this run is built on — Google substitutes ArialMT for DejaVu Serif — and measured the LibreOffice side that makes the column geometry's correctness a fact rather than an opinion. Its one open question ("the `.docx` has no `fontTable.xml`") is the probe this run then refuted.
- **18_displacement one-check census** (391 s): corrected the population (21, not 22 — `table-with-no-header-row` was missing from the brief's list) and refuted the two known mechanisms as the cause: `w:before` after a page break is material in **1** of 21, the exact-line-height spacer in **1** of 21 (`403_crossword_puzzle`, 17.5 pt → 9.03 pt predicted against 10.6 measured). What reaches **21 of 21** is a third cause: a clipped exact line box on text paragraphs (`w:line` 9–13 tw under 8–13 pt text, offset carried in `w:before`), 2,038 of 2,243 text paragraphs. That is the next run's lead and it is written down.

## Next run

**Ratchet what landed before taking anything new.** The guard has never been seen at corpus scale: `attempt.py --class 60_text_column_right_edge --ratchet <docs>`. Then re-measure `313_power_of_attorney` and `301_lab_report_panel`, the two that refuse it.

**And do not revert the guard.** The previous handoff says "60 is CLOSED — the face rename is a regression — do not reopen it". The **rename** is still a regression and still closed; the **instrument** is a different thing, and it was wrong. A rename cannot pass both 60 and 53 (`Libre Baskerville` measures −0.6 % against DejaVu Serif and then 53 reads `dejavuserif kept 0 %`), which is exactly why the resolution belongs in the check and not in the engine.

**The `18_displacement` lead, from the census:** the clipped exact line box on text, not the spacer and not `w:before`. Read the census finding before spending another attempt on 18.


## The txt

| | |
|:--|:--|
| Measured | **3.8 h ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |


## Timing

| | |
|:--|:--|
| Slot window | 08:48 → running · 42 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 54 |
| Longest silence | **7.1 min** — from 09:04:10, after `pending.py: reading the pending gate` |
| Silences over 2 min | 6 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **5 min** | `###` |
| fix - diagnose and change the engine | **5 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **13 min** | `#######` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| report - the report and the chain | **10 min** | `#####` |
| other - not attributed to a tool | **5 min** | `###` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `18_displacement -> lead`
- `installing gate`
- `probing fontTable hypothesis on 302`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 5 item(s) you can close - run pending.py and take them in its order before the class below. Land nothing new before measuring what 60 now closes at corpus scale. The face-substitution guard in verify_google.py (commit a234812c) took 302, 316, 321 and 370 to CLEAN in Google and cleared 60 on 335, 340, 317, 343 as well - SEVEN documents, measured on the engine's own output, not a probe. It refuses 313 and 301 (their ArialMT groups span 0.803-1.091, not one ratio) and those two are the reason to believe it. NEXT: run the ratchet - attempt.py --class 60_text_column_right_edge --ratchet <docs> - because the guard has never been seen at corpus scale, and re-measure the remaining 60-failing documents (313, 301) plus any of the 227 rows still on the old engine that carry 60. CORRECTION TO THE PREVIOUS HANDOFF: it says '60 is CLOSED - the face rename is a regression - do not reopen it'. The RENAME is still a regression and still closed; the INSTRUMENT is not the rename, and the instrument was wrong: it charged the document for a typeface Google substituted. Do not revert the guard. Its refutation is also measured: word/fontTable.xml declaring DejaVuSerif (family roman, panose1) plus its content-type and rels entries renders the identical ArialMT face list and the identical -68.13 pt, so no .docx construct stops the substitution. SEE FINDINGS/60-FACE-SUBSTITUTION-NOT-COLUMN-MOVE-04DEC-fixer.md.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
