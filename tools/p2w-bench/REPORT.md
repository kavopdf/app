# Fixer report - 2026-12-22 09:54

```
# P2W Fixer - Run Report

**22 Dec 2026 · slot 09:54 → running IST · 41 min**

> **7 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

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
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       0 clean of 28 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       0 clean of 29 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Restamp proof | 154 restamped row(s): 154 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | gverify: 1 row(s) on an older engine, queued for re-measure (243 current: 243 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-18T08:55:19 (92 h ago); gate watermark: 24 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **7** — 2 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 10:13 | **kept** | 7/None | linebox tier 2 was DEAD CODE (debt set to 0 after the loop, never incremented); implemented it: a paragraph whose w:before cannot pay now raises its box and its surplus is added to a debt taken off w:pgMar/@w:top, limited to one-page sources. Corpus census: 7345 paragraphs in 112 of 244 docs carry a |
| 10:31 | **reverted** | 0/None | attempt 42: tier 2 with the top-margin CEILING, then the FULL CORPUS measured, not a sample. 244 documents each rendered twice through soffice and scored by verify_google.py: 29 LibreOffice documents LOSE a check, 7 gain one, net -29. Worst: table-with-rotated-header 47->45 (18_displacement + 46_tex |

## Why nothing moved, in this run's own words

> # Why no document became clean in Google this run
>
> `415_inline_images` DID become clean in Google - 41/42 FAIL (`18_displacement`) to 42/42 PASS,
> measured in the same run with a base control that reproduces the stored verdict exactly. It is not
> in the clean count because the pass that did it is dormant by default and the corpus was not
> rebuilt with it on: turning it on moves `word/document.xml` in 112 of 244 documents, and that
> needs a whole-corpus Google pass this run did not have.
>
> The reason the arm was not landed is a measurement, not a missing lever. This run implemented the
> tier-2 payment that `linebox.py` documented and never coded, added the top-margin ceiling that
> implementation turned out to need, and then measured the whole corpus in LibreOffice - not a
> sample: **29 of 244 documents lose a check and 7 gain one, net -29.** `table-with-rotated-header`
> 47 -> 45, `23_timetable_grid_txtpos` 47 -> 45, `318_court_summons_form` 47 -> 45,
> `legal-lineno-table-04` 44 -> 42, `08_two_overlapping_stamps` 40 -> 38. One clean Google document
> bought with 29 checks in the renderer the user opens as a Word proxy is the trade `regress.py`
> exists to refuse.
>
> So the arm is landed behind its own switch (`P2W_LINEBOX_TIER2`, off even when `P2W_LINEBOX` is on)
> rather than reverted, so the next run starts from the number instead of re-deriving it, and so a
> run that switches the pass on does not silently inherit a -29.
>
> And the class is smaller than the last handoff said. Of the 47 documents that fail `18_displacement`
> and nothing else, **19 carry the construct at all** - the other 28 either have no exact line box in
> the document (15) or have one that is already at or above Google's floor (13: `341_shipping_manifest`
> 300 of 301, `table-with-no-header-row` 208 of 209, `bus-timetable` 165 of 166). Diagnosed paragraph
> by paragraph on `table-with-no-header-row`: 0 of its 209 paragraphs are the defect. Its displacement
> is the table-row family, not the line box.
>
> That is why nothing moved in the count: the largest lever in the corpus is now measured to be one
> document wide in this construct, and its repair costs the secondary renderer 29 documents.

### The run before this one said

>
>
>
>
> No document became clean this run, and the reason is not that the lever was missing — it is that the
> lever is wider than one run's evidence can authorise.
>
> `18_displacement` fails on 217 of 244 documents and is the ONLY failing check on 47 of them. This run
> found the construct behind it and proved it on one document, in Google, with a same-run control:
> the writer emits body paragraphs as `w:line="13" w:lineRule="exact"`, a 13-twip line box that
> LibreOffice honours and Google does not. Google lays its own 1.18 em box, so every body baseline sits
> 1.18*size below where the page drew it and the error accumulates down the page. Declaring Google's own
> box and giving the same twips back to the gap that places each line moved 415_inline_images from
> 40/42 to 41/42 in Google, cleared 18_displacement, and left LibreOffice at 41/42 on both arms.
>
> That is one document. The same paragraphs number 8 002 across 164 of the 244 documents. The commit gate
> refused the writer-side version for exactly the right reason - "An unmeasured change is not a pass" -
> and this run had no full Google pass left after four corpus conversions. So the change is committed as
> a gated patch, built, and proven content-identical when off (243 of 244 document.xml hashes match the
> stored verdicts), and the tree is reverted to the engine the table describes.
>
> The honest summary: the run built the corpus that 59 documents were missing from, and it turned the
> largest class in the corpus from "unknown cause" into a measured, reproduced, one-line arithmetic
> defect with a switch and a guard. It did not land it, because landing it needs a measurement this run
> could not finish.

Accounts share 22% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-22 10:28** |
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
| Slot window | 09:54 → running · 41 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 43 |
| Longest silence | **13.8 min** — from 10:13:23, after `classrow.py: refreshing the class file` |
| Silences over 2 min | 4 |
| Time with no tool call | **32 min of 39 = 82%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `###` |
| build - compiling the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **25 min** | `###############` |
| record - attempt, handoff, class rows | **2 min** | `#` |
| other - not attributed to a tool | **2 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `18_displacement -> kept`
- `heartbeat from a run that does not hold fixer: gverify: whole remaining corpus through Google`
- `18_displacement -> reverted`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 176. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 176 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
