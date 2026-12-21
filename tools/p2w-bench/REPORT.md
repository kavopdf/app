# Fixer report - 2026-12-21 11:53

```
# P2W Fixer - Run Report

**21 Dec 2026 · slot 11:53 → running IST · 29 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Clean across **all** engines | **21** of 244 - the tree-engine number above plus 8 row(s) still carrying an older engine |
| Clean on an engine that is not in the tree | **8** - not counted above, and not this engine's number |
| **Documents clean in LibreOffice** | **63** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 49 documents |
| 3 or more | 126 documents |

## Progress

| Check-instances passing | **9413** of 10262 (91.7%) on 235 documents |
| Check-instances still failing | **849** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 158 restamped row(s), and 158 of them carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | gverify: 9 row(s) on an older engine, queued for re-measure (235 current); oldest Google verdict 2026-12-18T08:55:19 (70 h ago); gate watermark: 27 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **235** re-measured on this engine - **9** of the 244 scored are still on an older engine, and **8** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 9 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `regression:balance-sheet-two-columns-of-figures` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 12:20 | **reverted** | None/None |  |
| 12:20 | **reverted** | 0/42 | the pre-table spacer's w:line is a real line box in Google: 5 Google renders of this document measured med_dy 13.4 -> 11.65(line 76->1) ... no form reaches 42/42 and none is corpus-measured, so no engine change lands |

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

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 11:53 → running · 29 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 22 |
| Longest silence | **12.1 min** — from 11:53:45, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **26 min of 27 = 95%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| fix - diagnose and change the engine | **4 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **21 min** | `################` |
| record - attempt, handoff, class rows | **2 min** | `##` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 187. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 187 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
