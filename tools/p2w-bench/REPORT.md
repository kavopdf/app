# Fixer report - 2026-12-22 03:05

```
# P2W Fixer - Run Report

**22 Dec 2026 · slot 03:05 → running IST · 34 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Clean across **all** engines | **21** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **70** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 49 documents |
| 3 or more | 127 documents |

## Progress

| Check-instances passing | **9785** of 10637 (92.0%) on 244 documents |
| Check-instances still failing | **852** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 154 restamped row(s): 154 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-18T08:55:19 (85 h ago); gate watermark: 26 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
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
| 03:36 | **reverted** | None/None | the text-matrix size arm (g.size from tp.getYScale()) fixes the 1 pt body and 8 checks on the form, but renders 11 pages against the source's 9 - a NEW page-count refusal on the very document the row is about. Refuted. Full-corpus control: 17 of 244 document.xml changed, 227 byte-identical; of the 1 |

## Why nothing moved, in this run's own words

> No patch could be committed, and this is the reason in this run's own words.
>
> The run went to pending row 1, `regression:041122-Account_Opening_Form`, and it found a real
> defect that no earlier attempt had named: the document's entire body is emitted at 1 pt. Measured
> on the committed corpus build, 1174 of 1174 text runs carry `w:sz="2"`. Corpus-wide it is exactly
> 2 documents of 244 - the two Account Opening Forms - and every other document's dominant size is
> 6.5 to 11 pt. It is not a corpus-wide catastrophe; it is these two forms.
>
> The cause is measured, not reasoned. A debug print in `PdfToWord.java:2257` on the real PDF:
>
>     fs=1.0 inPt=6.0 trmY=6.0 sizePt=6.0 size=1.0
>
> The page sets `Tf 1.0` and carries the drawn size in the text matrix. `getFontSize()` returns the
> raw Tf operand, 1.0. `getFontSizeInPt()` and `getYScale()` return 6.0. The emitted `w:sz` comes
> from `g.size` (`Line.size = g.size`, then `new Run(..., size, ...)`), so the run is written at 1 pt
> while the layout model is already at 6 pt.
>
> So the arm was: `g.size` from `tp.getYScale()`. It fixes the body. On LibreOffice, same instrument
> both legs, the form goes 26 to 27 and clears `10_font_sizes`, `23_line_pitch`, `25_invisible_text`,
> `34a_span_size_match` and `42_justification_edges`. And it renders 11 pages against a source of 9.
>
> That is the refutation, and it is the useful part. HEAD renders this document at exactly 9 pages
> because 1 pt glyphs fit inside a 6 pt layout model. Draw them at the size the page names and the
> document runs two pages long. Fixing the size without re-fitting the line box adds a page-count
> refusal on the primary renderer, on the document the row exists for - which Stage A forbids and
> which `regress.py` refuses by name. The narrow version that skips the `Tf=1.0` case is no better:
> of the 17 documents whose `word/document.xml` the change moves, 5 get better, 5 get worse and 7 are
> unchanged, and two of the worse lose a check each. A trade is not a fix.
>
> Two things came out of it that the next run can use. `getYScale()` is the correct size expression
> and it is free on 227 of 244 documents, so it belongs in whatever the real fix is. And
> `Prakashan_Print_Fidelity_Handbook` moves 24 to 37 on the same term, its largest single-document
> move in months, blocked only by `61_blank_not_filled` - that document is worth an arm of its own.
>
> The instrument lesson is the third result. Diffing this run's renders against the committed
> `benchmarks/gverify-lo` rows produced 46 phantom regressions, almost all `54_image_dpi` and
> `35_rotation`, on documents whose bytes never changed. The store was rendered by a different
> `soffice` invocation. Any before/after has to be same-instrument, and where 227 documents are
> byte-identical, that argument is stronger than re-rendering them.

### The run before this one said

> No engine or writer patch could be committed this run, and this is the reason in the run's own words.
>
> The slot went to the two things that decide whether any later patch can land at all, and both came
> back negative on measurement.
>
> **Row 1, `041122-Account_Opening_Form`.** Attempt 1's `tmScale` size fix is real — it clears
> `10_font_sizes` and takes the document 29/47 to 30/47 — and it takes the page count 9 to 13. The tree
> blamed Google's ~2.25 pt minimum font size. That cannot be the cause, because the 9 to 13 reproduces
> under LibreOffice, which honours 1 pt. The declared vertical grows +2672.1 pt of the 3367 pt that four
> extra sheets cost, and the largest single term is not the line box but the LINE COUNT: the fix lays
> 669 lines where the source drew 586, +14 %, because at true size the substituted face wraps more. I
> then built the two obvious repairs and refuted both on that geometry — moving the whole pitch into
> `w:line` with `w:before=0` is a no-op at 13 pages because `before+line` is the same sum, and dropping
> `w:before` reaches 11 pages at 26/47, four checks BELOW HEAD. Spacing decides where a line sits, not
> how many there are, so the page count cannot be recovered by any `before`/`line` construct. The
> attempt is recorded as refuted, 3 of 5.
>
> **`18_displacement`, worth 99 clean documents.** The 20 Dec finding predicted that carrying the source
> baseline pitch in `w:spacing w:before` takes `legal-pleading-us-01` from `n_out` 25 to 0. That is the
> one document in the set where the prediction can be stated exactly, so I tested it on a real Google
> Docs render, three builds. The dose law `dy_per_line = (r - autoEm)*size` is confirmed exact to the
> digit, but `med_dy` crossing zero at `autoEm` 1.166 does not bring `n_out` to zero: at 1.10 it is 63,
> at 1.15 it is 25, at 1.20 it is 100. The residual is a spread of +-7.7 pt against a 3.5-4.2 pt
> tolerance, not an offset, so no value of the constant clears the page. The second angle then censused
> all 217 failing documents and found 31 flat offsets, 0 accumulating ramps and 186 localised scatters —
> no ramp left to fix, which is exactly why the pitch arm had to fail.
>
> A patch I cannot measure on the full corpus is a patch I must not commit, and the gate would refuse
> it anyway: it refuses a change that leaves documents unmeasured on the new engine. Both of this run's
> candidates moved `word/document.xml` on far more than the handful of documents they were aimed at
> (the size fix on 230 of 244, until the `|tmScale-1| > 1e-4` gate brings it to 4), and neither improved
> Google. So the run's product is the two findings, the working Google measurement path, and a corrected
> charter line — not a patch.

Accounts share 14% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-22 03:29** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `regrA-01` | diagnose the +83 line wrap and the 1 pt body, and pr | 03:38 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 03:05 → running · 34 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 11 |
| Longest silence | **30.9 min** — from 03:05:57, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **30 min of 33 = 93%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **31 min** | `####################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 179. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 179 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
