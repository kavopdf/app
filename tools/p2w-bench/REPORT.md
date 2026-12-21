# Fixer report - 2026-12-21 21:13

```
# P2W Fixer - Run Report

**21 Dec 2026 · slot 21:13 → running IST · 5 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Clean across **all** engines | **21** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **70** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 49 documents |
| 3 or more | 126 documents |

## Progress

| Check-instances passing | **9741** of 10590 (92.0%) on 243 documents |
| Check-instances still failing | **849** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 155 restamped row(s): 155 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | gverify: 1 row(s) on an older engine, queued for re-measure (243 current: 243 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-18T08:55:19 (79 h ago); gate watermark: 25 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `regression:05_round_company_seal_curved_text` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 21:16 | **reverted** | 0/42 | EXPERIMENT: does the ring's <a:xfrm rot> cause Google's PDF export to rasterise the 70 ring text boxes? Ring boxes emitted with angle 0 (upright) instead of the tangent angle. Measured on 05 through Drive, both builds, same corpus PDF: HEAD 36/42 (17_matched_runs 83->20, 59_shape_anchor 63->0, 04_ch |

## Why nothing moved, in this run's own words

> Nothing became clean because the one thing this run measured was a refutation, and a refutation
> does not move a document. That was the decision, not an accident.
>
> Both refusal counts read zero on both renderers before this slot opened (`gverify.py --report`:
> `0 refused (page count)` for Google, `0 of 244` for LibreOffice), so the stage is B and the work is
> `pending.py`'s list in its own order. Row 1 is `regression:05_round_company_seal_curved_text`.
>
> The row's Google verdict was already true of the build in the tree - the .docx's
> `word/document.xml` sha256 `ece5b4a8…` is the hash the store's record names - so 36/42 needed no
> re-measure and the instrument was not the question. What the export actually contains was: 70
> images, one vector drawing, and no ring text. The source PDF carries that ring as 69 single-character
> spans at 7.0 pt. The engine writes those 69 characters as 70 anchored `wps:wsp` text boxes, each
> with its own `<a:xfrm rot>`, and the `ringW` comment in `DocxWriter` records this construct as
> measured at 41/43.
>
> So the hypothesis was narrow and worth one Drive round trip: the angle is what makes Google turn
> each box into an image. Emitting the same boxes with the angle forced to 0 tests exactly that, and
> nothing else changes. Measured, same source PDF, both builds through Drive: HEAD 36/42, upright
> 35/42. `17_matched_runs` stays 83 -> 20, `59_shape_anchor` stays 63 -> 0, `04_chars_missing` stays
> `render=86`, the export still carries 70 images, and the upright build adds `35_rotation` 57 -> 0.
> The angle is not the cause; Google does not export the text of a `wps:txbx` drawing at all.
>
> That is why the attempt was reverted and why no document moved: the four failing text-and-geometry
> checks cannot be satisfied by anything written inside a floating drawing, and `05`'s seal is
> nothing but floating drawings. The next attempt on this row is a different question - carry the 69
> ring characters as inline text the export keeps, without adding characters the source does not
> have - and it is not measured yet. Recording it as a win would have been the lie; recording it as
> a refutation with both builds' numbers is what the next run needs to not rebuild it.

### The run before this one said

> Nothing moved in the clean count because nothing this run touched a document, and that was the
> decision, not an accident. Both refusal counts read 0 on both renderers, so the stage was B and the
> work was the pending list - and the first item the previous run left was not a pending row at all: the
> docx leg of the commit gate could not see an engine change, so every attempt this pipeline makes was
> unlandable whatever it did.
>
> Measured on one tree, one build, one pod: with the rowgap post-pass on, 61 of 244 documents moved and
> the pre-fix gate printed PASS. With this run's gate on the same tree it refuses and names 61. That is
> the whole delivery. It buys no document today and it is worth a slot because the next attempt on
> 18_displacement will now be refused if it lands unmeasured documents instead of passing on a table
> that compared the store with itself.
>
> The class itself was not attempted, on purpose: 18_displacement's two live routes are both closed by
> measurement, not by opinion - the rung is a per-renderer trade, and the rowgap arm makes 25 of the 61
> it moves worse. Re-running either would have burned the slot and produced the same table.

Accounts share 15% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-21 20:35** |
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
| Slot window | 21:13 → running · 5 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 14 |
| Longest silence | **2.9 min** — from 21:13:23, after `slot claimed, taking pending row 1 (regression:05_round_company_seal_c` |
| Silences over 2 min | 1 |
| Time with no tool call | **2 min of 3 = 76%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#####` |
| fix - diagnose and change the engine | **2 min** | `#################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 177. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 177 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
