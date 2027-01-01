# Fixer report - 2027-01-02 03:52

```
# P2W Fixer - Run Report

**02 Jan 2027 · slot 03:52 → 04:36 IST · 44 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **48** |
| **Clean - every check offered, derived by truthnow.py** | **48** of 244 |
| Engine the count describes | 67b6838169db6e7a |
| Age of that measurement | 260 min |
| Clean across **all** engines | **48** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **78** on the engine in the tree, **81** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **44** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9265** of 9912 (93.5%) on 228 documents |
| Check-instances still failing | **647** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **48** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **48** of those 48 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 19 restamped row(s): 19 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (132 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-112.40%** — mean 6.71 → 14.26 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **48** of the **228** re-measured on this engine - **16** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 16 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 04:30 | **reverted** | None/None | attempt 129 (2 Jan, this run): DIAGNOSIS PLUS ONE MEASURED POST-PASS ARM, nothing landed. THE FIRST PER-RUN GOOGLE RENDER OF A SOLO-18 DOCUMENT. Uploaded the tree's own insurance-policy-schedule.docx to Drive (release p2w-att129-diag-02jan), converted to a Google Doc, exported the PDF, matched all 1 |

## Why nothing moved, in this run's own words

> No engine patch landed this run, and that is the honest headline. One attempt (129) on
> `18_displacement`, 44 documents still one check from clean, Google 48 of 244, LibreOffice 81 of 244,
> refused 0/0, snapshot CLEAR.
>
> **What the run actually got, that no run before it had: the first per-run Google render of a
> solo-18 document.** Attempts 126, 127 and 128 all ended with "the residual is a law nobody has
> measured", because every Google number a fixer can read comes from `benchmarks/gverify/*.json`, which
> stores only `med_dy`, `worst_dy`, the page budget and the top 40 `out_runs` — never the render's own
> y. This run uploaded the tree's own `insurance-policy-schedule.docx` to Drive as a Google Doc,
> exported the PDF, and matched all **107** source spans to their render spans with PyMuPDF.
>
> | measured on the real render | value |
> |---|---:|
> | `med_dy` | **19.77 pt** |
> | min dy (title, page top) | **−2.41 pt** |
> | max dy | **23.52 pt** |
> | foot line `Page 1 of 1` | **−0.96 pt** |
> | table 2 rows laid | 209.0 pt against the source's 202.4 pt |
> | table 1 rows laid | 93.0 pt against the source's 92.0 pt |
>
> **1. The page is not shifted at the top.** `dy_first` is −2.41 on this document and −2.2 … −4.8 on
> all 44 (sub-agent reading), so the offset is acquired below line 1 and a `w:pgMar/@w:top` construct
> cannot remove it. Slope of dy against source y: median +0.028 pt/pt. No docx-visible quantity carries
> it — r with `med_dy` is −0.018 for `w:pgMar/@w:top`, +0.099 for the summed box excess, −0.190 for
> Σ`w:trHeight`, −0.129 for `dy_first`. A per-document uniform shift would optimistically clear **19 of
> the 44** (`|dy − c| ≤ tol` over the stored out-runs, c ∈ [−7.4, +22.4]; 8 of 44 if every stored
> out-run must be inside tolerance) — a ceiling with no construct behind it.
>
> **2. A +10.7 pt step sits at the caption → table boundary.** Source: caption baseline 184.52 → table
> 2's first rule 190.52 = 6.00 pt. Render: 190.83 → 201.50 = 10.67 pt. The paragraph between them is an
> **empty `w:lineRule="exact"` spacer** (`w:before="89" w:line="39"`, `w:sz 2`): declared 1.95 pt,
> Google lays `max(2.65, 2.29 × 1.95) = 4.47 pt`. One paragraph, **+2.52 pt**.
>
> **3. That spacer is the median residual over the whole class.** Summing `max(2.65, 2.29d) − d` over
> every empty exact paragraph of the built `.docx` gives a **median of 9.8 pt across the 44**
> (balance-sheet-and-profit-loss 101.23 over 39 paragraphs, purchase-order 74.37, 306 72.81, 320 46.74,
> insurance-policy-schedule 18.31 over 6) — the same size as the **+10.11 pt** median residual the
> sub-agent's layout walk could not explain over 844 runs.
>
> **The arm, built and measured, not landed.** The engine already has this form (`spacerAutoOk`,
> `DocxWriter.java:10688`, attempt 114) but gates it at `:2696` to documents with no `<w:drawing` and no
> `<w:pict` — and **39 of the 44 solo-18 documents carry one**, so the form never reaches them. Applied
> by post-pass to insurance-policy-schedule's 3 empty `w:sz 2` spacers, rendered in Google and read
> again: **med_dy 19.77 → 8.05**, max 23.52 → 13.32, 107 of 107 spans matched, 1 page either way.
> **−11.7 pt from three paragraphs and 0 documents cleared** — at 8.05 pt the page is still outside a
> 2.5 pt tolerance. It reproduces attempt 122 at a larger magnitude: the form is right and it is not
> sufficient. Committing it would have moved no document, so it was not committed.
>
> **Two sub-agents, 2 of 2, both read-only, both committed under FINDINGS.**
>
> - **Page-foot trailing gap.** Suppressing the FOOTERGAP shave inside `inFootBand` was compiled and
>   rendered: the foot line moves **−215.5 → −1.01 pt** on 5 of 6 documents and **1 of 6 clears** in the
>   LibreOffice leg (2 of 44). But the stored Google verdicts of those documents carry **72–196
>   out-runs of which only 2–5 are negative** — the positive runs are the table rows growing — so the
>   predicted Google clears are **0 of 44**. Not attempted, on the prompt's own test.
> - **Constant page offset.** The decomposition above; it refutes the top-of-page constant and the
>   uniform-shift construct.
>
> **What remains.** `18_displacement` is the only class in the .docx half with a document its check
> alone can finish (44 alone → clean, share 88.8); every other class has alone → clean 0. No single term
> clears it: the exact-line family's ceiling was measured at 1 of 44 (attempts 127/128), the row
> staircase at 0 of 44, the page-foot gap at 0 of 44, and this run's spacer form at 0. The question
> handed to the next run: the remaining 8.05 pt is the 95 run-bearing exact paragraphs (`w:sz 14`,
> declared ≈0.5 pt, Google lays 8.05 pt) plus the ~0.6 pt/row staircase, and what has never been
> measured is the exact-line-box pass restricted to the cell paragraphs whose box actually **drives a
> row** — the only place a hairline can move a run.

## The txt

| | |
|:--|:--|
| Measured | **2027-01-02 01:22** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dpage-foot trailing gap-01` | whether the engine spends the page-foot gap before t | 04:34 | 04:36 | 2 min |
| `18_dconstant page offset-01` | where the per-document med_dy of +10..20 pt comes fr | 04:34 | 04:36 | 2 min |

## Timing

| | |
|:--|:--|
| Slot window | 03:52 → 04:36 · 44 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 80 |
| Longest silence | **24.9 min** — from 04:02:33, after `corpus-slice: 228 of 228 converted` |
| Silences over 2 min | 4 |
| Time with no tool call | **33 min of 44 = 76%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **10 min** | `######` |
| build - compiling the engine | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **28 min** | `###############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 20.68 | -60.96 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 105 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. Stage C, class 18_displacement. The exact-line lever family is now MEASURED TO ITS CEILING: removing all of it clears 1 of the 44 solo docs (303_discharge_summary). Do NOT build another spacer/cell-box/face-box arm - the ceiling is proved in FINDINGS/02JAN-EXACT-LINE-LEVER-CEILING-IS-1-OF-44-RESIDUAL-IS-TABLE-ROW-PITCH-02JAN-agent.md. The residual on the table documents is a Google TABLE-ROW-PITCH law: merged-cells advances 38.05 pt/row against a source pitch of 36.8 with trHeight 18 and content 11.9, and none of the three exact-line terms explains it. Measure that law with a probe before building anything.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
