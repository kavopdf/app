# Fixer report - 2026-12-21 07:57

```
# P2W Fixer - Run Report

**21 Dec 2026 · slot 07:57 → running IST · 44 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 49 documents |
| 3 or more | 127 documents |

## Progress

| Check-instances passing | **9785** of 10637 (92.0%) on 244 documents |
| Check-instances still failing | **852** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - gverify-lo engines: 1 engine over the 234 row(s) that are not this tree's document vs 10 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-18T08:55:19 (66 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: 29 of 68 frozen row(s) still open (taken 2026-12-07 17:06) vs the watermark is what blocks a new class, and it is not clear |
| Restamp proof | 158 restamped row(s), and 158 of them carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 08:30 | **reverted** | None/None | attempt 2: went at 18_displacement from ABOVE the table, not from the row height. Google's own verdict on 16_right_aligned shows the first data row already out by a rigid +11.26 pt and only +0.46/row after - a line above the table, not a row. The pre-table spacer (DocxWriter.java:9184-9200, before+l |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
>
>
> **The row rung is a per-renderer trade, and that is a measurement, not a suspicion.**
>
> The rung exists because Google lays a declared `w:trHeight` one 15-twip bucket ABOVE the
> declaration, so the writer declares 10 tw less and Google lands on the page's pitch. LibreOffice
> lays the declaration exactly, so on every document whose LO layout is already right the rung is a
> 0.5 pt-per-row cost paid to Google. Attempt 2 (`laidTw → round(d/15)*15`) moved 72 documents and
> read WORSE 26 / BETTER 30 / SAME 15; it was reverted and nobody established why.
>
> Attempt 1's three data points say why, and the arithmetic is exact: the bucket above is the row's
> own RULE. `laid(d) = round((d + borderTw)/15)*15`, `borderTw` = 15 ruled, 0 unruled — and for a
> ruled row that is algebraically HEAD's law. Attempt 2 applied the unruled form to ruled rows too,
> lowering every ruled row by one bucket. Built with `t.ruled` threaded to all three `rungRepairs()`
> call sites, the law moved **46 of 244** (attempt 2 moved 72) and the row landed on **4.21**,
> exactly attempt 1's prediction from Google's own export. **The law is real.** It is also not
> landable: the eight unruled documents it broke are identical to the hundredth to the eight
> attempt 2 broke (payslip 9.27 → 31.07, 74_balance_sheet 0.23 → 18.15, 71_invoice 11.19 → 23.02,
> 36_embedded 0.01 → 11.47, 80_gstin 5.41 → 15.95, 52_one_cm 0.01 → 7.68, 42_table_coloured
> 0.00 → 7.15, 79_inr 2.12 → 8.87). **The border term diagnoses attempt 2 and does not rescue it.**
>
> Narrowed to the one case where withholding the rung is not a trade — an unruled row declared
> exactly at the page's pitch, which both renderers lay at the pitch — it moved **21 of 244** and
> still read **WORSE 5 / BETTER 13 / SAME 3**. `03_stamp_vertical_90deg` (22.64 → **34.45**) and
> `71_invoice_space_aligned_no_rules` (11.19 → **23.02**) block it. The informative one is
> `03_stamp_vertical_90deg`: it is worse under the *narrowed* law than under the *wide* one, so the
> predicate "declared exactly at the page's pitch" is true on rows that did have an overshoot after
> all. The only quantity that decides it is `pitchTwHere`, and it is an estimate read off the page.
>
> **Conclusion for the next run: do not rebuild either form.** What would land is a gate on the
> page's pitch being MEASURED rather than estimated.
>
> **And do not expect the rung to close this row even if it lands.** At 4.21 the row is still above
> its 3.89 baseline and still fails `04_chars_missing`, `13_text_colours`, `18_displacement`,
> `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` in Google. Its stamp is a
> `wps:txbx` at 7 degrees and Google's export of this document contains **no stamp text at all** on
> either build — measured on both exports this run.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-21 07:34** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `debtA-01` | read the 20DEC debt finding and bisect which of a0fb | 08:31 | - | - |
| `18_dB-01` | asked for the construct gate the reverted spacer arm | 08:40 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 07:57 → running · 44 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 23 |
| Longest silence | **24.5 min** — from 08:05:24, after `measuring the 18_displacement rigid offset above tables; testing the o` |
| Silences over 2 min | 4 |
| Time with no tool call | **38 min of 43 = 90%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **10 min** | `######` |
| fix - diagnose and change the engine | **24 min** | `#############` |
| measure or build - a conversion, screen or compile writes no beacon | **5 min** | `###` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 184. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 184 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
