# Fixer report - 2026-12-21 12:17

```
# P2W Fixer - Run Report

**21 Dec 2026 · slot 12:17 → running IST · 17 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **18** |
| Clean, but the .docx is NOT BUILT on this pod | **3** - the comparison could not be made, which is not a zero: run `corpus-convert.py --ensure` |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **37** documents - one class fix finishes each outright |
| 2 checks from clean | 45 documents |
| 3 or more | 98 documents |

## Progress

| Check-instances passing | **7992** of 8625 (92.7%) on 198 documents |
| Check-instances still failing | **633** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - gverify engines: 1 engine over the 46 row(s) that are not this tree's document vs 198 row(s) are the tree's document and were measured for it (182 by the byte proof, the rest on the engine stamp because the document is not built on this pod); gverify-lo engines: 2 engines over the 180 row(s) that are not this tree's document: 52aee07e3fb0f26f=178, 7cef7b3b4a2da27c=2 vs those rows are a sum across builds; 64 row(s) are the tree's document (8 by the byte proof, the rest on the engine stamp because the document is not built on this pod); restamped rows: 3 of 158 restamped row(s) do NOT carry the tree's document bytes: newspaper-2col-fullwidth-headline, 417_rotate180_and_mirrored, 400_comic_page_speech_bubbles vs those verdicts are inherited for a DIFFERENT document and are not true of this engine - re-measure them |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **18** of the **198** re-measured on this engine - **46** of the 244 scored are still on an older engine, and **3** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 46 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> **The stage is B, and the two numbers that put it there are `0` and `0**: `gverify.py --report`
> reads Google refused **0 of 244** and LibreOffice refused **0 of 244**, both measured on the engine
> in the tree (`52aee07e3fb0f26f`, 244 of 244 pairs). Stage A is closed, so the pending list is the
> work and `pending.py` printed **183** when this run claimed.
>
> **Clean counts, side by side, on both bases.** Google **21 of 244** and LibreOffice **70 of 244**;
> and because 244 of 244 rows carry a verdict on the engine in the tree, the across-all-engines figures
> are the same two numbers, not a mix of two engines. Google first, always.
>
> **One row taken, row 1 of the pending list: `[regression] 07_stamp_over_table`**, 3 of 5 attempts,
> share5 1.82 on 15 Nov -> 4.05, Google 35/42. It is a one-page job-work invoice, and the defect is in
> the emitted XML: the summary row writes each label/amount pair into the **middle** cell of a
> 3-column row (2747 tw = 137.35 pt) as one paragraph split by a tab stop, with the stop written at
> **2747** for "Total job work charges", **2889** for CGST and SGST (past the cell's own width) and
> **2562** for Grand Total. A left stop at the cell's edge leaves no room behind it, so every amount
> wraps to a second line, and the row is `trHeight 1806 hRule="exact"`, so the extra lines are not paid
> for — they are **clipped**. 30 characters are gone in LibreOffice, 29 in Google, and the whole
> "Grand Total 3,14,854.40" line with them. The row's third cell is an empty paragraph with `w:line 1`.
>
> **The arm**: inside a cell, when `stop + field width > cell text width`, emit `w:tab w:val="right"`
> at the field's own right edge instead of `w:val="left"`. 25 lines, guarded by `ctx.inColumn`.
>
> | | HEAD | arm |
> |---|---:|---:|
> | **Google** (two real Drive round trips, both byte sets, same folder, same hour) | **35/42** | **35/42** |
> | 04_chars_missing | 29 | 29 |
> | 43_within_10pt_x | 95 | 95 |
> | 47_margins | 4 | 4 |
> | 59_shape_anchor | 1 | 1 |
> | **LibreOffice** | **37/42** | **37/42** |
> | 04_chars_missing | 30 | **0 — PASS** |
> | 43_within_10pt_x | 97 | 95 (newly fails) |
> | 47_margins | 2 | 4 |
> | max body `dy` (18_displacement) | +43.81 | **-6.09** |
>
> **LibreOffice honours the construct and Google does not.** Every one of Google's seven failing
> checks reads the identical value on both byte sets, to the character, while LO recovers the 30
> characters and collapses the vertical cascade the wraps caused from +43.81 pt to -6.09 pt. A
> construct Google ignores is not a fix whatever LO says, so the arm is **reverted**: engine rebuilt,
> `document.xml` byte-identical to HEAD's, the LO verdict re-measured back to 37/42 with its original
> fail set, `regress.py --check` **PASS**, debt **170 -> 170**.
>
> **What it proves, so the next run does not pay for it twice.** The wrap in Google is not caused by
> the tab stop at all. The faithful fix is the table-inference one: the source draws those amounts
> ending at page x 552 pt, inside the **third** column (494..595 pt), not the second, and the third
> cell is emitted empty. Assigning the amount to the third cell is the only arm on this document that
> can fix `43_within_10pt_x` as well as `04_chars_missing`.
>
> **Two things about the slot, and neither is a document.** The :50 run that held it died mid-report
> (last beat 05:06:45Z, last commit 05:18:33Z) and this relay waited out the full 45-minute window
> rather than steal a live slot, then force-released it with the reason in `BLOCKERS.md`. And a second
> run was then alive and committing without ever beating — 48 minutes of real work, zero heartbeats —
> so two runs wrote to one tree for three minutes before it released the claim. Nothing was corrupted
> (the engine arm was already reverted, and the histories were integrated by rebase with the gate
> PASS), but the rule that is meant to prevent a double run is a timestamp on a call nobody makes. The
> fix is a heartbeat written by the tools themselves, and it is written into `BLOCKERS.md`.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-21 09:35** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `corpA-01` | how to build the converted corpus on a fresh pod: fe | 12:27 | 12:31 | 4 min |
| `60_cB-01` | measure why the Google render's left text column is  | 12:31 | 12:32 | 1 min |

## Timing

| | |
|:--|:--|
| Slot window | 12:17 → running · 17 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 16 |
| Longest silence | **2.7 min** — from 12:20:31, after `corpus-slice: 20 of 156 converted` |
| Silences over 2 min | 1 |
| Time with no tool call | **2 min of 5 = 47%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `##` |
| build - compiling the engine | **4 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **12 min** | `###############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 190. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 190 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
