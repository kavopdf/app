# P2W Fixer - Run Report

**04 Dec 2026 · slot 09:59 -> running IST · one attempt would not have found this**

> **`313_power_of_attorney` is CLEAN** — 41/42 to **42/42 in Google** on this engine. It was convicted of a column 61.11 pt too narrow; the column never moved, the typeface did.

## What the run found

`313_power_of_attorney` had one check left, `60_text_column_right_edge`, and the guard added yesterday refused it. The guard was right in principle and wrong in its test.

| renderer | widest body line, right edge | face drawn |
|---|---:|---|
| source PDF | 538.63 pt | DejaVuSerif |
| **LibreOffice** (has DejaVu Serif) | **539.85 pt (+1.22)** | DejaVuSerif |
| **Google Docs export** | **480.14 pt (-58.5)** | **ArialMT** |

LibreOffice renders the same `.docx` to within one word of the source. Google substitutes ArialMT for DejaVuSerif and every line shrinks by one advance ratio.

The guard requires the widest line's face group to have scaled by ONE ratio, `p10-p90 <= 0.10`. On 313 that group is 27 lines with `p10-p90 = 0.287`, so it refused. The spread is **glyph mix** — ArialMT runs 0.69 for `i,l,r,t` and 1.11 for `_`, so `1. ______` reads 1.091 and `written.` reads 0.803 — plus the **source's own justification**, 7 of 27 lines word-space-stretched 1.5-9.0 %. Neither is a wrap.

**The change:** the group's `p10-p90` gate becomes the widest line's own ratio against its group's median. The prediction still uses the median, so the clause is not self-fulfilling.

## Measured, Google exports, before -> after

| document | before | after |
|---|---|---|
| `313_power_of_attorney` | 41/42, fails `60_text_column_right_edge` | **42/42 PASS** |
| `302_radiology_report` (control) | 42/42 | **42/42 PASS** |
| `363_warranty_card` (control) | 41/42, fails `18_displacement` | 41/42, fails 18 |
| `341_shipping_manifest` | 46/47, fails 18 | 46/47, fails 18 |
| `303_discharge_summary` | 46/47, fails 18 | 46/47, fails 18 |
| `320_balance_sheet_statutory` | 46/47, fails 18 | 46/47, fails 18 |

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **51** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **30** documents - one class fix finishes each outright |
| 2 checks from clean | 30 documents |
| 3 or more | 73 documents |

## Progress

| Check-instances passing | **2709** of 2884 (93.9%) on 66 documents |
| Check-instances still failing | **175** |
| Kept attempts vs documents clean | **4** classes with a kept attempt, **51** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **9** of those 51 were scored on the full 47-check set; the other 42 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - attempts: RUN.json counter 4 vs ATTEMPTS.json history 3 |
| Document-moves this run | **1** — 4 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.44%** — mean 6.71 → 7.62 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **19** of the **66** re-measured on this engine - **170** of the 236 scored are still on an older engine, and **46** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **3** run(s) for the 170 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (6 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 10:21 | **kept** | 1/None | The guard's p10-p90 spread test read glyph mix and source justification as a wrap. Replaced with the widest line's own ratio against its face group's median (prediction still uses the median). 313_pow |
| 10:24 | **lead** | 0/None | The 03 Dec census's clipped-line-box model tested on 8 documents and refuted on three measured in Google: dy is a ramp in page position (303 +0.3->+5.9, 320 +0.2->+20.9, 341 +0.3->-13.0), not the cons |
| 10:24 | **lead** | 0/None | Two probe arms on 341 built from its own .docx and measured in Google: trHeight 260->250 and cell w:before 165->150. Both render 13.5 pt row pitch, unchanged from control. Neither knob moves the rende |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>

## The txt

| | |
|:--|:--|
| Measured | **4.7 h ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

*None deployed this run.*

## The controls, which are the point

- **Independent renderer.** LibreOffice, which has DejaVu Serif, puts 313's widest line at 539.85 pt against the source's 538.63 — +1.22 pt, inside the check's one-word tolerance, on the same `.docx`. Google's export draws ArialMT at 480.14. The column geometry was always right.
- **Negative control.** `302_radiology_report`, the document the guard was built on, still passes 42/42 after the change.
- **The change cannot add a failure.** Every early return in `_subst_explains` is unchanged and the guard can only replace a conviction with a pass, so no document can get worse in any check.
- `test_checks.py` **44/44** · `regress.py --check` **PASS** in both formats, google-safe clean.

## Subagents

Two, in the first ten minutes, both landed as measurements rather than reports:

- **18_displacement mechanism** (330 s): built the per-document table of line box, declared pitch and source pitch on 8 documents. Its central prediction — a constant `0.86 * size` offset with the pitch preserved — is **refuted** by this run's Google render, which shows a ramp. Its geometry (all 8 carry `w:line = round(1.38 * size)`, the offset carried in `w:before`) reproduced exactly.
- **60 guard on 313/301** (275 s): produced the LibreOffice-vs-Google control this run's change rests on, and the `r0`-against-median replacement. Its `301_lab_report_panel` half could not be measured — 301 is not in the local converted corpus — and is left standing.

## Next run

**The `18_displacement` lead is now a row-height question, not a line-box one.** Three documents with one check left drift by exactly their `trHeight`, and Google renders that row 0.5-1.0 pt taller while `trHeight` and `w:before` are inert (two probe arms, both unchanged at 13.5 pt). The next experiment is `w:tblCellMar` and the row's border (`insideH` is `sz=3`, 0.375 pt, on all three tables), on the same one-document, one-variable probe that refuted the first two knobs.

**`301_lab_report_panel`** also fails 60 and its widest-line group is 2 lines, so the guard still abstains below 3. Falling back to the column-wide median instead of abstaining is the next change to measure, on 301 specifically.

**Do not regenerate `DOCS-RANKING-GOOGLE.md` until this is explained:** `docs-rank.py`'s store count moved from 244 to 192 between two runs on the same tree, and the 52 records with no `status` field are the difference. The table is left at HEAD rather than published on a number the run could not account for. See FINDINGS.

## Timing

| | |
|:--|:--|
| Slot window | 09:59 → running · 26 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 40 |
| Longest silence | **10.7 min** — from 09:59:56, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **2 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **15 min** | `#############` |
| record - attempt, handoff, class rows | **2 min** | `##` |
| report - the report and the chain | **2 min** | `##` |
| other - not attributed to a tool | **2 min** | `##` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `gate installed, starting regress check`
- `guard changed; 313 42/42, 302 still 42/42; running tests`
- `60_text_column_right_edge -> kept`

---
*Every number in the tables above read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
