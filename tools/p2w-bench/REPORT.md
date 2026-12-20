# Fixer report - 2026-12-20 11:14

```
# P2W Fixer - Run Report

**20 Dec 2026 · slot 11:14 → 11:51 IST · 37 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **8** documents - one class fix finishes each outright |
| 2 checks from clean | 20 documents |
| 3 or more | 29 documents |

## Progress

| Check-instances passing | **9717** of 10591 (91.7%) on 243 documents |
| Check-instances still failing | **874** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - gverify engines: 1 engine over the 1 row(s) that are not this tree's document vs 243 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 234 row(s) that are not this tree's document vs 10 row(s) are the tree's document and were measured for it; restamped rows: 162 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **36** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-124.41%** — mean 6.71 → 15.07 |
| Regressions | **144** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **26** — improved, not fixed |
| Classes solved | 0 of 39 clear — 39 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 11:27 | **reverted** | 0/None | spacer w:line charged 170pc not 21.6pc: dose 0.70->1.00 moves 362_price_list_dense med_dy 7.7->4.4 (predicted 3.18pt) on 131 of 244 docs; no document became clean and Account_Opening_Form_Fillable_fil |
| 11:51 | **reverted** | 0/None | spacer hairline 20tw (1pt) with dose 1.00: Account_Opening_Form_Fillable_filled still 26/47 with 46_text_crossing_rule - a floor on an exact line box is REFUTED as the cause |
| 11:51 | **reverted** | 0/None | page-top narrowing (a spacer that is the first flow on its page keeps the old 0.70 split) at dose 1.00: Account_Opening_Form_Fillable_filled still 26/47 with 46_text_crossing_rule - w:before suppresse |
| 11:51 | **reverted** | 0/None | dose 1.00 + 40tw hairline: the LO cost is CLEARED (Account_Opening_Form_Fillable_filled 26/47 -> 27/47, HEAD's number) and Google keeps the full gain (362 med_dy 4.3 at hair=40 vs 4.4 at hair=1 vs 7.7 |

## Why nothing moved, in this run's own words

> One patch was built, converted, and measured on both renderers. It did not land, and the reason is
> measured rather than argued.
>
> **What was tested.** `18_displacement` fails on 217 of 244 documents and is the SOLE failing check on
> 47 of them, so it is the largest lever in the pipeline. The engine splits every table spacer's gap
> 70 % into `w:before` and 30 % into `w:line`, on the law written at `DocxWriter.java:160` that Google
> draws an `sz=2` exact line at 21.6 % of its declaration. A two-arm measurement on
> `362_price_list_dense` (spacer `before="212" w:line="92"`, a 304-twip gap) solves
> `charge = a·before + b·line` at **a = 1.00, b = 1.70** - Google charges that line at **170 %**, not
> 21.6 %. So the spacer is charged 1.21 of its gap and every table sits 0.21 of its gap lower in Google
> than the page drew it: a constant downward step at every table top, which is the constant offset the
> 20 Dec residual finding measured there (signed median +3.91 pt, 213 of 215 pairs inside a 2.25 pt
> spread, largest at the top of the table).
>
> **What it measured.** Dose 0.70 -> 1.00 (`before + line` unchanged to the twip, so no reader that
> honours both can move). Built, 244 converted, 131 of 244 documents carry a spent spacer. In Google,
> `362_price_list_dense` went med_dy **7.7 -> 4.4**, worst **11.1 -> 7.9** - 3.3 pt against a predicted
> 3.18. On LibreOffice the whole corpus was re-measured, 244 of 244: **243 unchanged, 0 better, 1 worse**
> - `Account_Opening_Form_Fillable_filled` 27/47 -> 26/47, gaining `46_text_crossing_rule`.
>
> **Why it came out of the tree.** Two measured reasons and no third. It cleared no document on any
> check - 3.18 pt was 3.18 of 7.67, and `362` still fails `18_displacement` at 4.4 pt. And it costs one
> document one check on the secondary renderer. OWNERSHIP §4d has no exception for a change that also
> improves something else, so the engine is reverted to HEAD, the corpus rebuilt at the default dose and
> `benchmarks/` restored; the tree this report describes is the tree the run found.
>
> **And the run found the narrowing that unblocks it.** On the one document that refused the arm,
> `Account_Opening_Form_Fillable_filled`, built at each dose and rendered in LibreOffice: HEAD 27/47,
> dose 1.00 with a 1-twip hairline 26/47 (`46_text_crossing_rule`), with a 1 pt hairline 26/47, and with
> a **2 pt hairline 27/47 - HEAD's number exactly**. It is the spacer's paragraph MARK: an `exact` line
> box smaller than the `sz=2` mark lays the mark outside its own box, where LibreOffice draws it across a
> rule. A page-top narrowing was built and measured too and does NOT clear it. And the 2 pt hairline
> costs the arm nothing in Google - `362_price_list_dense` reads med_dy **4.3** at a 2 pt hairline
> against **4.4** at 1 twip and **7.7** at HEAD. So the construct is `SPACER_SPEND_FRAC` 0.70 -> 1.00
> plus a 40-twip hairline, measured on both renderers, and what is left is the full-corpus pass on the
> 131 documents the arm touches - which is calls, not a question.
>
> **What the run leaves.** The 21.6 % law is refuted and β = 1.70 is the correct constant; the construct
> is 131 documents wide; the intersection of the 13 Google-clean documents with those 131 is EMPTY, so
> the arm cannot break a document that is currently clean in Google. And the narrowing is FOUND, not
> guessed: `SPACER_SPEND_FRAC` 0.70 -> 1.00 **plus a 40-twip spacer hairline**, both measured on both
> renderers. What is left is the full-corpus pass on the 131 documents the arm touches - calls, not a
> question.
>
> The second lever is named by the second agent. Of the 47 documents whose only failure is
> `18_displacement`, **22 are not a constant offset at all - they are a per-line pitch shortfall** that
> accumulates down the page (0.017-0.070 em per line), against 13 constant over the page, 5 constant from
> a table top and 7 localised. On `legal-pleading-us-01` the slope is -0.716 pt per 100 pt at R² = 1.0000
> and the construct - the source's own measured baseline pitch carried in `w:spacing w:before` on every
> flow paragraph - predicts 7.67 -> 3.02 pt at the foot with `n_out` 25 -> 0. That is
> `tools/p2w-bench/FINDINGS/18-DISPLACEMENT-RESIDUAL-CLASSES-22-OF-47-ARE-A-PER-LINE-PITCH-SHORTFALL-20DEC-agent.md`,
> committed and pushed.
>
> Both findings are committed with this report.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-20 11:26** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-02` | read every finding on 18_displacement and 23_line_pi | 11:43 | 11:43 | not recorded |
| `18_dB-02` | decompose the residual on the 47 sole-18 documents i | 11:50 | 11:50 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 11:14 → 11:51 · 37 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 48 |
| Longest silence | **12.2 min** — from 11:15:01, after `corpus-slice: 16 of 16 converted` |
| Silences over 2 min | 4 |
| Time with no tool call | **31 min of 37 = 83%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **3 min** | `###` |
| fix - diagnose and change the engine | **12 min** | `#########` |
| measure or build - a conversion, screen or compile writes no beacon | **6 min** | `#####` |
| record - attempt, handoff, class rows | **4 min** | `####` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 153. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 153 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
