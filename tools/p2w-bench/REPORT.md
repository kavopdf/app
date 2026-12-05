# Fixer report - 2026-12-05 14:25

```
# P2W Fixer - Run Report

**05 Dec 2026 · slot 14:25 → running IST · 26 min**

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
| Kept attempts vs documents clean | **0** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries txt-B-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  219 clean of 236 in txt vs the stores say: ['today       71 clean of 236 scored in Google;  220 clean of 236 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **47** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.01%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **34** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (56 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> No engine change was kept because the commit gate has two refusals and only one of them was the
> engine's. The first - "ENGINE CHANGED (txt): table measured on 6d0837da, the tree is ef0f3dc7" - was
> unsatisfiable: I re-converted all 244 documents on the tree's engine, re-scored them in 36 s, and
> `--report` said "244 scored | 244 unchanged", so `--apply` wrote a byte-identical RANKING-TXT.csv and
> `--stamp` still refused because the table's last COMMIT predated the engine's last change. A
> measurement that agrees with the table could never be seen by the gate. Fixed in regress.py by
> reading STATE-TXT.json, the record restamp_txt.py --apply already writes, and falsified twice (bogus
> engine -> REFUSED, real engine -> stamped).
>
> Clearing that exposed the second refusal, and it is real: the carrier mark (04 Dec 14:47) predates
> three PdfToWord.java commits (04 Dec 17:19, 04 Dec 23:13, 05 Dec 03:41), and today's corpus carries
> +51 w:drawing, +44 w:before-any, +9 w:spacing-letter. The leg that checks this only runs when a
> corpus exists, so it was SKIPPED on every run that actually moved PdfToWord and fired only now, on a
> run that changed no docx byte. It cannot name the document that gained them because the mark stores
> totals, not per-document counts - that is the work the next run must do before any engine change can
> land again.

### The run before this one said

>
>
>
>
>
>
>
>
> Three measurements, and the first one is why no patch landed.
>
> **1. The gate's one regression is the engine, not the baseline artifact the last commit called it.**
> `regress.py --check` refuses every commit today on `price-list-2col-dense-right-aligned`, `t13` going
> pass -> fail. Commit `67c9e5dc` calls it "one baseline artifact left". A 2x2 experiment separates the
> ruler from the output: baseline engine + old ruler **PASS**, baseline engine + current ruler **PASS**,
> HEAD engine + old ruler **FAIL**, HEAD engine + current ruler **FAIL**. Changing the ruler never moves
> the verdict; changing the output moves it in both. It is a real regression from the row-format rewrite
> `b8447c4a`, and the baseline row is correct. Method and all four cells in
> `FINDINGS/TXT-T13-IS-AN-ENGINE-REGRESSION-NOT-A-BASELINE-ARTIFACT-05DEC-fixer.md`. **This is why the
> 4 `[unlanded-finding]` patches could not land: the gate that refuses them is this row.**
>
> **2. Eight of the 71 "clean" documents are clean because 32 of their 41 checks compared nothing.**
> The eight image-only documents have no text layer, so `04_chars_missing`, `18_displacement`,
> `23_line_pitch`, `25`-`28`, `34a/b/c` and 22 others pass on an empty denominator. `41/41 passed` is 32
> empty comparisons plus 6 real ones. Across the corpus this is the instrument's normal state, not its
> edge case: `40_link_targets`, `52_outline` and `60_text_column_right_edge` each passed comparing
> nothing on **235 of the 236** scored documents, and the median document carries 16 vacuous passes. Census in
> `FINDINGS/VACUA-01-VACUOUS-PASS-CENSUS-236-OF-236-05DEC-fixer.md`.
>
> **3. All eight `[txt-unmeasured]` documents are engine defects, not unmeasurable rows.** Each is one
> page, one full-page image, 0 fonts, 0 text characters; OCR at 300 DPI recovers 272-658 characters at
> 0.95-0.98 confidence. `TxtWriter` keeps only text blocks (`TxtWriter.java:152`), so the engine writes a
> 0-byte `.txt`. The remedy is not "OCR, then re-measure": `applicable` is computed from the SOURCE PDF,
> so OCR written into the `.txt` still scores 0/12 - the OCR has to reach the source side. Verdicts in
> `FINDINGS/TXT-A-01-SCAN-8-ARE-ENGINE-DEFECTS-05DEC-fixer.md`.

Accounts share 14% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2.5 h ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-03` | 13 documents fail ONLY 18_displacement (52.9 clean d | 14:27 | - | - |
| `txt-B-01` | the txt table is stamped on engine 6d0837da and the  | 14:27 | 14:50 | 23 min |

## Timing

| | |
|:--|:--|
| Slot window | 14:25 → running · 26 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 23 |
| Longest silence | **12.8 min** — from 14:27:56, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **22 min** | `####################` |
| report - the report and the chain | **0 min** | `#` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 107 item(s) you can close - run pending.py and take them in its order before the class below. gate: give GOOGLE-SAFE-MARK.json per-document carrier counts, then attribute the +51 w:drawing / +44 w:before-any / +9 w:spacing-letter that three PdfToWord commits (5f025c38, f4fc9555, 2f2def0e) added after the 04 Dec mark - no commit can pass until it is attributed or fixed

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
