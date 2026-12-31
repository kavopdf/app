# Fixer report - 2027-01-01 01:59

```
# P2W Fixer - Run Report

**01 Jan 2027 · slot 01:59 → running IST · 34 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **46** |
| **Clean - every check offered, derived by truthnow.py** | **46** of 244 |
| Engine the count describes | 0bb317f05f7da4c8 |
| Age of that measurement | 192 min |
| Clean across **all** engines | **46** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **80** on the engine in the tree, **80** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **46** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9923** of 10639 (93.3%) on 244 documents |
| Check-instances still failing | **716** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **46** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **46** of those 46 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (105 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-112.38%** — mean 6.71 → 14.26 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **46** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 02:30 | **reverted** | 33/None | attempt 107 (1 Jan, this run): THE AUTO-LINE OVER-READ, SCOPED TO THE PAGE WHOSE SQUEEZE IT ALONE DECIDES. spacingTw() reads w:line=240 as 240 tw whatever lineRule says; under lineRule=auto the reader lays AUTO_LINE_EM*size (6..8 pt -> 138..184 tw). New autoLineOverTw(pg)/autoLineOverOfParagraph sum |

## Why nothing moved, in this run's own words

> One arm this run, on 18_displacement, measured on the whole corpus in Google, reverted.
> Google clean 46 of 244 before and after, LibreOffice 80, refused 0/0.
>
> Attempt 107 is the auto-line over-read, scoped to the page whose squeeze it alone decides.
> spacingTw() reads a rewritten page's w:line="240" as 240 twips whatever lineRule says, and under
> lineRule="auto" the reader lays the face's own box, AUTO_LINE_EM * size - 138 to 184 tw for the
> 6 to 8 pt lines on 334_patent_document's page, against the 240 the writer charges itself. The
> arithmetic was checked against the writer's own debug trace before it was built: 1622 tw summed
> from the built word/document.xml against the 1621 the instrumented run printed for auto-exact.
>
> Attempt 74 took the same correction at all ten spacingTw sites and was refuted (35 moved, 3 new
> page-count refusals). This form takes it at ONE site - the rewrite pass's own page sum - and only
> when autoTw > pageBudgetTw and autoTw - over <= pageBudgetTw, i.e. only where the phantom height is
> the whole overrun and is therefore what fires the squeeze ladder. The census predicted 2 documents
> in that scope; measured, it was 33.
>
> Measured on engine a4c4f1ea2c592d12, 244/244 converted, 33 of 244 word/document.xml moved, all 33
> measured in Google: Google clean 46 -> 46, 0 gained, 5 NEW page-count refusals
> (041122-Account_Opening_Form, 332_bom_on_drawing, Account_Opening_Form_Fillable_filled,
> Prakashan_Print_Fidelity_Handbook, itr-computation-with-slab-table), 3 checks lost
> (334_patent_document 59_shape_anchor, 382_architecture_diagram 59_shape_anchor,
> journal-2col-with-footnotes 47_margins).
>
> The lever is real and lands where it is aimed: two documents gained 18_displacement outright
> (boq-horizontal-rules-only, itr-computation-with-slab-table), and 334's w:before went 4938 -> 5493
> tw, repairing the 25.93 pt gap it was built for. It still went 41/42 -> 40/42, because re-laying
> the page moves the page-anchored shapes with it. Removing the squeeze and re-laying the page are
> the same event, and no scope was found that separates them. Reverted: DocxWriter.java and both
> stores restored from git, engine 0bb317f05f7da4c8 rebuilt, 244/244 reconverted, regress.py --check
> PASS, txt gate PASS.
>
> Two sub-agents, both read-only research, both new evidence and neither an attempt.
> A: the residual census of the 46 solo-18_displacement documents. No mechanism in the class has an
> expected gain above 2 documents: 35 of 46 are a contiguous-suffix offset of +2.8 to +33.3 pt whose
> boundary is one table row, and every lever on that shape is refuted with "no docx-visible predicate
> separates the losers from the keepers"; only 334 fails clause 3 alone; 15 of the 46 carry phantom
> 100-566 pt "block moves" that are a <=3-char token mispairing in the instrument, not a displacement.
> B: the regress gate audit. regress.py's "loses fidelity" refusal compares one report-only integer
> (displacement.n_out, verify_google.py:6522 "It is a report and never a verdict") against HEAD with
> no tolerance and one-sidedly, so a single extra out-run refuses even when the same document gained
> a check. Three named false-refusal mechanisms exist and all three are latent today: 0 of 244.
> Nothing was changed on the strength of it.

### The run before this one said

> Two arms on 18_displacement, both on the whole corpus, both in Google and in LibreOffice, both
> reverted. Google clean 46 of 244 before and after.
>
> Attempt 105 dropped the auto-dominance clause from the attempt-104 face-box document scope. A
> census over the 46 documents that fail ONLY 18_displacement said 37 of them are excluded ONLY by
> that clause and 16 of those would move at least one paragraph. They did move - 29 of 244
> word/document.xml changed, all 29 measured - and the face box shifted their paragraphs by +5 to
> +10 twips each. That is not the size of their error: sub-agent B classified the same 46 from the
> store and found only 4 are a per-line pitch drift at all. 21 are table-ROW displacement stepping a
> constant 0.15-1.45 pt per row, 7 a constant block offset, 10 a block move of 102-566 pt. Two
> documents lost 44_header_footer, both of them the ones whose face box flips a paragraph across a
> page boundary (w:before 4591 -> 1303 twips).
>
> Attempt 106 went after the row, on the repo's own measured law that Google lays a declared
> w:trHeight at (round(d/15)+1)*15 - a staircase, so a declaration is a bucket and not a value.
> 393_spectrum_peak_table declares 280 tw and is laid 300 tw: exactly the 1.00 pt per row the store
> measures, and the fixed 10-twip rung is withheld there because rungRepairs(280,280) is false.
> Declaring 277 instead of 280 lands the laid height on 285, cutting the error from 20 to 5 twips a
> row. 34 of 244 documents moved, all measured: 2 checks gained, 2 lost (eway-bill 25_invisible_text,
> purchase-order 59_shape_anchor), no document reached clean, LibreOffice clean fell 80 -> 78. A row
> declared into the bucket BELOW the pitch is a row whose text then sits inside its own rule, and no
> guard was measured that separates the two gains from the two losses.
>
> The single number that explains both: 46 documents are one check from clean and ALL 46 of them
> fail 18_displacement and nothing else, so the class is the whole of the next 46 documents - but the
> residual inside it is at least five different causes, and the two constructs the class has been
> worked with for a month reach only the 4 that are a line-pitch drift.

Accounts share 18% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2027-01-01 00:38** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-05` | residual census of the 46 solo-18_displacement docum | 02:33 | - | - |
| `18_dB-09` | regress.py gate audit - is the no-document-gets-wors | 02:33 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 01:59 → running · 34 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 48 |
| Longest silence | **13.7 min** — from 02:16:39, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **25 min of 34 = 74%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **25 min** | `################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 20.68 | -60.96 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 106 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. 18_displacement: the cell Google-box arm is refuted (attempt 100, 16 docx moved, all 16 measured in Google: 0 clean, 2 checks gained, 3 lost, med_dy worse on 12 of 16) - do not re-widen DocxWriter's googleBoxTw arm past ctx.autoPage. NEW LAW measured by sub-agent B this round (its finding file is not in the repository; the measurement is quoted here): Google lays a table row at max(w:trHeight, cell content) + the border strokes and in a cell it IGNORES w:line, charging w:before + its own box; eway-bill's 27.1 pt = ~+12.1 pt of exact-line spacer over-charge + ~+9 pt of 0.5 pt border strokes over 18 ruled rows - 7 pt rung, and NOT row pitch. The border stroke is a renderer disagreement (LibreOffice charges 0) so it cannot come out of w:trHeight without shortening LibreOffice's row. The build-time proxy for the attempt-98 face-box predicate does NOT exist (sub-agent A, same round, no finding file in the repository).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
