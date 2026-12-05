# Fixer report - 2026-12-05 21:27 (relay) - slot 21:27 -> 22:57 IST

```
# P2W Fixer - Run Report

**05 Dec 2026 · no run record**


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
| Kept attempts vs documents clean | **1** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Documents improved this run | no run record |
| Documents improved, round total | **47** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.01%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **34** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (57 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

The queue said the same thing three times over: `pending.py` items 5 and 6 and `classpick.py --leverage`
all point at `TXT-RESIDUAL`, a `.txt` column-cut patch measured on the `.txt` leg and never landed because
"`regress.py --check` needs ~43 min of `score-slice.py` and this slot had ~35 left". Four runs in a row
have written that sentence. This run paid the 43 minutes instead of writing it again.

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 22:15 | **lead** | 0/1 | TXT-RESIDUAL patch, full corpus 243/243 on the patched engine: **3 documents worse, 0 better** in the `.docx` leg - `checkbox-mixed-07` 0.00 -> 14.99, `70_magazine_drop_cap_photo_caption` 1.16 -> 13.98, `eq-mixed-06` 8.25 -> 11.24 share5. `rank.py`: REGRESSION: 2 document(s) worse than baseline. |

## Why nothing moved, in this run's own words

> The patch is **not landable**, and the reason is the one nobody had measured. Its `.txt` evidence is real
> and was independently reproduced this run by a second agent that rebuilt the engine and the corpus from
> scratch: rows intact 8,419 -> 8,556 (+137), no non-space character lost, the corpus's only `t08` FAIL
> removed, all seven affected documents LEGITIMATE at the `.txt` level.
>
> But the same guard that joins rows in the `.txt` also deletes a load-bearing column structure from the
> `.docx` on three pages. Both legs are true; the docx leg is the binding constraint. Non-negotiable 3
> settles it: no document gets worse, so the patch stays in `FINDINGS/` and the construct goes back to the
> guard, not the writer.
>
> Landed instead: `FINDINGS/18-TXT-RESIDUAL-DOCX-LEG-MEASURED-THREE-REGRESSIONS-05DEC-relay.md` (commit
> `fb07952b`, pushed as `42999c7e`). It names the three regressions, the guard to narrow - `proseGutter()`,
> `PdfToWord.java:3681` - and the two discriminators to test next: left band ending at the gutter with a
> value token on the right, or restrict the drop to a pure counter / page-number stub on the left.
>
> This is not a stopped run. The corpus score is the prerequisite every prior run skipped; it is now spent,
> and the rate is known - the whole corpus in eight slices, each on a 240-second budget. The next attempt
> does not re-measure the patch, it changes the guard and measures the guard, which fits inside one slot.
>
> Engine source back at HEAD, the benchmark tables restored from HEAD, `regress.py --check` PASS before the
> commit and the commit went through the hook. Nothing deleted.

## The txt

| | |
|:--|:--|
| Measured | **10.6 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **221** (93.6%) |
| Failing at least one check | **15** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t07_symbol_counts` - 12 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dB-01` | build the cheapest-route table from DOCS-RANKING-GOO | 14:20 | - | - |
| `tablExplore-01` | which engine commit caused the 68 share5 regressions | 14:52 | - | - |
| `rungExplore-01` | what separates the rows the rung helps from the ones | 14:52 | - | - |
| `18_dA-02` | digest of the 15 built patches: what is proven, refu | 15:41 | - | - |
| `18_dB-02` | locate the emitter line that compresses an empty spa | 15:41 | - | - |
| `regrA-01` | which engine commit raised share5 on the 66 regressi | 16:37 | - | not recorded |
| `one-B-01` | which single check finishes the most of the 33 docum | 16:37 | - | not recorded |
| `reseA-01` | which single construct finishes the most one-check d | 23:37 | - | - |
| `reseB-01` | which commit caused the worst share5 regression and  | 23:37 | - | - |
| `eq-rA-01` | root-cause the three equation regressions to a commi | 00:22 | - | not recorded |
| `txt-A-01` | which of the six txt rows are writer damage and whic | 00:59 | - | not recorded |
| `One--01` | One-check clusters: 36 docs fail exactly one check;  | 02:25 | - | - |
| `Txt -01` | Txt regressions: all five rows measured; one guard T | 02:25 | - | - |
| `rc2A-01` | find the exception behind error:rc2 on 600_reviewed_ | 02:41 | - | - |
| `t13A-01` | fix t13_amount_columns on three documents with the p | 02:41 | - | - |
| `t13 -01` | t13 reflow patch: wrote and measured the TxtWriter r | 06:55 | - | - |
| `6FVPWECFTV83GVP9N314GQK4P5` | bus-timetable rule crossing | 07:50 | - | - |
| `5T0WWAKNGZ8TX9PPZ8ZA5ZB040` | anchored drawing position | 07:50 | - | - |
| `TXT-A-01` | why 8 scan documents have 0 applicable txt checks an | 09:27 | - | - |
| `VACUA-01` | how many scored documents pass a check that compared | 09:27 | - | - |
| `18_dA-03` | 13 documents fail ONLY 18_displacement (52.9 clean d | 14:27 | - | - |
| `txt-B-01` | the txt table is stamped on engine 6d0837da and the  | 14:27 | 14:50 | 23 min |
| `stagA-01` | per-document share5 diff vs RANKING-BASELINE: 243 co | 16:48 | - | - |
| `TXT_paths-01` | are the tick marks separate stroke paths inside the  | 22:31 | - | not recorded |

## Timing

| | |
|:--|:--|
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 110 item(s) you can close - run pending.py and take them in its order before the class below. gate: give GOOGLE-SAFE-MARK.json per-document carrier counts, then attribute the +51 w:drawing / +44 w:before-any / +9 w:spacing-letter that three PdfToWord commits (5f025c38, f4fc9555, 2f2def0e) added after the 04 Dec mark - no commit can pass until it is attributed or fixed

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
