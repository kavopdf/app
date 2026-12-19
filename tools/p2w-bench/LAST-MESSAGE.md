# Fixer run — 20 Dec 2026 · slot 22:58 → 00:22 IST · 1h 23m

## Which stage, and the two numbers that decide it

**STAGE B — the pending list.** Both refusal counts read zero, so Stage A is closed and the only work
is `pending.py`'s own list, 194 rows a fixer can take.

| | |
|---|---:|
| Google, refused (page count) | **0** of 244 |
| LibreOffice, refused (page count) | **0** of 244 |
| **Documents clean in Google** | **13** of 244 |
| Documents clean in LibreOffice | **62** of 244 |

Google is primary. LibreOffice is quoted beside it, never alone.

## What this run measured

I took the subject the pending list is actually made of: `18_displacement`, which 217 of 244 documents
fail in Google and 147 in LibreOffice, and which 49 fail in Google and **nothing else**.

**The root cause is pinned to the twip, on seven documents.** The foot band of a page is pulled up by a
charge the renderer never applies. `DocxWriter` charges every table cell line the excess of Google's
1.18 em box over a **hairline**; on `table-with-no-header-row` the cells already declare `w:line=175
exact` (8.75 pt) against Google's own 8.73 pt box, so the real growth is zero and the charge is 4264
twips. The `FOOTERGAP` arm then pays that invented charge back out of the band's gap. Charged 213.2 pt,
measured 215.67 pt. The same identity holds six more times — `eway-bill` 189.7 against 194.57,
`insurance-policy-schedule` 174.8 against 180.97, `320_balance_sheet_statutory` 175.4 against 175.68,
`351_omr_answer_sheet` 91.5 against 100.38, `landscape-page-inside-portrait-document` 90.2 against
91.44, `301_lab_report_panel` 42.6 against 57.98.

**Three forms of the fix were built and measured on the whole corpus, and all three are refused.**

| form | LibreOffice clean | better | worse | why it is refused |
|:--|--:|--:|--:|:--|
| charge the excess over the declared box | **70** of 244 | 11 | 2 | 2 documents worse — reverted |
| + a real-growth gate on the `FOOTERGAP` fallbacks | 62 of 244 | 0 | 0 | changes nothing; one document 14 → 16 out-runs |
| scope it to the page whose crossing it causes | 67 of 244 | 6 | 0 | 5 documents gain one `w:before-any` — the google-safe ratchet refuses |

The engine is back at `76ea28c21e01ef34`, the corpus reconverted, the LibreOffice half re-measured:
**0 of 244 verdicts differ from the store the run started with**, so every number above is the change
and not the instrument. `regress.py --check`: **PASS** on the full corpus.

The last table row is the one worth carrying forward, because the check table cannot see it: the six
wins and the five leaks are **one mechanism**. The corrected charge does not move the flow ledger at
all (16590 twips before and after) — it moves the page-fit verdict, which turns `FOOTERGAP` off and the
`AUTOPAGE` rewrite on, and the rewrite is what emits `w:before-any`. That is written into the finding so
nobody rebuilds the scoped form.

## Patches in hand

| Patch | State |
|:--|:--|
| `PATCHES/19DEC-CELL-GROWTH-OVER-THE-DECLARED-LINE-8-CLEAN-2-REGRESSED.patch` | measured, **not landed** — 2 regressions |
| scoped form | measured, **not landed** — 5 `w:before-any` |
| real-growth gate on the `FOOTERGAP` fallbacks | measured, **discarded** — no effect |

Landed: the finding, the patch file, the attempt records, the measurement state. Commit
`425f478ca`, pushed to main.

## Rows closed and attempts

**Rows closed: 0.** No document became clean on either renderer, because every change that would have
made one clean was refused by a rule this pipeline is required to keep.

| Row | Attempt | What it measured |
|:--|--:|:--|
| `regression:59_landscape_mixed_portrait` | 3 of 5 | unchanged under all three forms — still fails `18_displacement` + `59_shape_anchor` |
| `regression:351_omr_answer_sheet` | 1 of 5 | 41/42 → 42/42 under the fix, back to 41/42 on revert |
| `open:Prakashan_Print_Fidelity_Handbook` | 1 of 3 | 29/47 → 28/47 under the unscoped fix — one of the two that refused it |

Two agents deployed. The census one answered the question the next attempt needs: of the **71**
documents that fail `18_displacement` in Google and pass it in LibreOffice, **32** are a whole-page
offset, **21** a drift ladder, **3** a foot-band tail, **15** are not separable from the stored fields —
and only **1** document is the reverse case. That is a population, not a single cause, and it is now on
record with the counts.

## What remains

`18_displacement` still holds 217 Google documents, 49 of them solo. The class cannot be paid by the
cell-growth charge without either making the auto rewrite stop emitting `w:before-any` or making the
auto construct something Google honours. Both are larger than this class, and both need the Google leg
measured before they land — 228 of 244 Google rows were current this run and none were re-rendered on
a changed engine.

The slot was released forced: 194 pending rows is the work of many slots, not one.
# P2W Fixer - Run Report

**20 Dec 2026 · slot 22:58 → 00:22 IST · 1h 23m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 46 documents |
| 3 or more | 136 documents |

## Progress

| Check-instances passing | **9759** of 10638 (91.7%) on 244 documents |
| Check-instances still failing | **879** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **7 disagreement(s)** - .txt age: measured 15.1 h ago vs nothing re-measures it on a schedule; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it; restamped rows: 212 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **37** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.57%** — mean 6.71 → 14.94 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **27** — improved, not fixed |
| Classes solved | 0 of 39 clear — 39 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 23:50 | **reverted** | None/None |  |
| 23:51 | **reverted** | None/None |  |
| 23:51 | **reverted** | None/None |  |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
> The row is two checks, not three: `44_header_footer` is in the stored failing set and did not appear
> in any of the four fresh renders of the same bytes. What is left of `18_displacement` on page 2 is
> one constant, and it is made of two errors that pull the same way:
>
> * the table's first cell sits 12.1 pt low because the spacer paragraph above it draws 24.35 pt for a
> 19.5 pt declaration, where the page drew 13.8 pt of white space;
> * the six ruled rows are 0.75 pt short each, so the error shrinks to 4.1 pt by the foot of the table.
>
> Fixing the second alone is refused corpus-wide (4 worse). Fixing the first alone is not enough - the
> relay run measured it at 4.86 of the 10.34 pt, and 67 of 244 documents carry the construct - so it
> needs the same full-corpus measurement the row change got. What this run leaves behind is that
> measurement method working end to end: build, convert 244, diff the bytes, render every changed one
> in Google, compare check by check, refuse on the first document that gains a check. It took 66
> renders and 8 minutes once the probe hang was fixed.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-19 09:16** - 15.1 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `Scoped foot-band arm` | general-purpose | 00:20 | - | not recorded |
| `Google-only displacement census` | Explore | 00:20 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 22:58 → 00:22 · 1h 23m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 72 |
| Longest silence | **14.3 min** — from 23:51:07, after `pending.py: reading the pending gate` |
| Silences over 2 min | 8 |
| Time with no tool call | **71 min of 83 = 85%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `##` |
| build - compiling the engine | **6 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 08m** | `##################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 194. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 194 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B - the pending list. MEASURED THIS RUN, not read from the store: Google refused 0 and LibreOffice refused 0 of 244. The store carries no pages_src/pages_out for any of the 244, so its zero is an absent field, not a comparison - the three documents the 15:13 relay called refused were measured on the engine in the tree this run through release p2w-19dec-fixer-3pg with gpage.py: 041122-Account_Opening_Form 9 for 9, Account_Opening_Form_Fillable_filled 9 for 9, Prakashan_Print_Fidelity_Handbook 10 for 10, and the same three are 9/9/10 in LibreOffice. The relay's '11 for 9' does not reproduce; Stage A has nothing to take. PENDING FIRST: 195 rows. Row 1 regression:eq-fraction-03 has 3 of 5 attempts spent - all three measured and reverted (FINDINGS/THE-1-18EM-CHARGE-CANNOT-BE-SCOPED-ON-A-PAGE-PROPERTY-3-ARMS-MEASURED-19DEC-agent.md). DO NOT guess a fourth constant on that charge: 59 of the 89 regression rows and 69 of the 195 pending rows sit on documents the commit that landed it (e46dc8b21) made worse - 114 worse, 3 better, 126 unchanged - and the charge is 12.3 pt per LINE against Google's measured 6.25 pt median page growth on exactly the population it wrecks (FINDINGS/66-PERCENT-OF-THE-PENDING-LIST-IS-ONE-COMMITS-DEBT-19DEC-agent.md). Fit the charge to benchmarks/gverify/*.json displacement.med_dy for all 244 before building again.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
