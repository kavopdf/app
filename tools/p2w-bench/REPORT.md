# Fixer report - 2027-01-02 05:54

```
# P2W Fixer - Run Report

**02 Jan 2027 · slot 05:54 → running IST · 26 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **48** |
| **Clean - every check offered, derived by truthnow.py** | **48** of 244 |
| Engine the count describes | 67b6838169db6e7a |
| Age of that measurement | 49 min |
| Clean across **all** engines | **48** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **81** on the engine in the tree, **81** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **44** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9925** of 10639 (93.3%) on 244 documents |
| Check-instances still failing | **714** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **48** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **48** of those 48 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries 18_d303-decomp-0, 18_dclean-vs-sol - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 19 restamped row(s): 19 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (133 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-112.40%** — mean 6.71 → 14.26 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **48** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 06:14 | **reverted** | 1/44 | attempt 131: the empty exact-line table spacer laid as an auto line, hand-applied to 303_discharge_summary (before=200/line=27 auto) and rendered in Google (release p2w-sp303-02jan, Drive copy 13XyiUOOgNwkOOeBNtyNLvZNQ-frYZDb2NchbAoSlhAY): med_dy 15.0 -> 9.5, worst_dy 15.65 -> 10.2, n_out 37 -> 37,  |

## Why nothing moved, in this run's own words

> No engine patch landed this run, and that is the honest headline. Google 48 of 244, LibreOffice 81 of
> 244, refused 0 of 244 on both renderers, snapshot CLEAR, 44 documents still one check from clean.
> One attempt on `18_displacement`, measured in Google and not landed, because it cleared nothing.
>
> **What the run settled: the +15 pt shift on 303_discharge_summary is one paragraph, and the
> attempt-114 auto spacer is not enough to clear it.** A real Google render (upload → copy → export →
> `verify_google.py`) put the whole shift in a single **+6.909 pt jump** at the body-level empty spacer
> immediately before the `w:tbl`, and three probe renders put Google's exact-line charge at **2.348x**
> the declared `w:line` (8.100 pt for 3.450; 28.100 for 12.000). Applying the auto-spacer construct by
> hand moved `med_dy` 15.0 → **9.5** and `worst_dy` 15.65 → 10.2, and left `n_out` at **37 of 45** -
> the document still fails `18_displacement` with 46 of 47 checks passing and no check lost.
>
> **Why it is not landed.** The unscoped arm was already measured and refused (attempt 112: +2 clean,
> 22 documents lose 59_shape_anchor, 21 of them for a drawing). A scope that admits 303 and excludes
> the losers was looked for and does not exist: a drawing-size predicate (no drawing ≥ 20×4 pt) admits
> 65 documents and excludes 303, whose bands are 595×40 and 510×15 pt; a drawing-count cap would be
> fitted to the 23-vs-24 gap between 303 and the smallest loser - a threshold, not a mechanism.
>
> **What is left on 303 is a ramp, not a constant.** After the spacer the dy runs −1.21 pt at source
> y 22 to +10.21 pt at y 734 (slope 0.016 pt/pt), so the remaining term is the per-line pitch and the
> only docx-visible lever on it is the face box. `faceBoxNegOk` caps that arm at `tallestWrittenPt ≤
> 9 pt`; 303's tallest written size is 13 pt, and raising the cap re-admits the four debt-deepeners
> attempt 124 measured (302 1.75→6.44, 315 5.71→6.11, 340 27.67→27.69, 350 58.84→63.81). A body-size
> predicate was measured and rejected: it admits 55 of 244 documents and 303's own body max is 9.5 pt.
>
> **The class signature, measured on the 40 documents whose .docx hash matches the stored verdict:**
> 22 of 22 solo-18 documents carry `w:lineRule="exact"` on ≥ 50 % of their paragraphs (median 0.92) and
> 0 of 18 clean documents do (max 0.04); 22 of 22 solo-18 are tables with `w:trHeight` on 100 % of
> rows against 2 of 18 clean. Convicted by the budget clause 44 of 44, by the 2x-tolerance clause alone
> 0 of 44; median `n_out/runs_matched` 0.913 - a whole-page drift, not a few far-out runs.
>
> **Two sub-agents deployed**, both on questions this run could not answer alone: one decomposed the
> 303 shift from a real render (finding committed), one separated the clean 48 from the solo-18 44 on
> docx-visible features (finding committed).

## The txt

| | |
|:--|:--|
| Measured | **2027-01-02 05:24** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_d303-decomp-01` | where is the +15 pt shift on 303_discharge_summary a | 06:20 | - | - |
| `18_dclean-vs-solo18-01` | what separates the 48 clean documents from the 44 so | 06:20 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 05:54 → running · 26 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 38 |
| Longest silence | **13.5 min** — from 05:58:12, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **19 min of 25 = 78%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `#####` |
| fix - diagnose and change the engine | **2 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **12 min** | `############` |
| record - attempt, handoff, class rows | **1 min** | `##` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 20.68 | -60.96 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 104 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. Stage C, class 18_displacement. Google 48 / LibreOffice 81 of 244, refused 0/0, snapshot CLEAR. THE w:trHeight LAW IS NOW MEASURED AND THE ENGINE'S IS WRONG: Google lays round(d/15)*15 (nearest), the +1 bucket the engine's laidTw() carries is the table's insideH sz=3 rule (15 tw). Correcting it was attempt 130 - built, 63 docx moved, 12 of the 44 solo-18 - and REFUTED in Google on two real renders (365_recipe_card med_dy 1.2->6.1 n_out 17->40; 41_coloured_headings_white_bg med_dy 10.0->19.8 worst 15.0->33.5 and gained 23_line_pitch). The rung's 0.75 pt/row was COMPENSATING an unattributed offset - do NOT retry the row law alone. w:before IS honoured 1:1 at every value 1..300 tw (synthetic probe), so 365_recipe_card's 35-tw before that the real render did not apply has another cause and is still open. The real render of 365_recipe_card is fully decomposed in FINDINGS/18_d365-render-01: +4.18 pt/step = 2x(11pt space run x 1.1499) + 7.808 (155 tw before); the ingredient block is the engine's own declaration 14.0 against a 15.0 source pitch. Next: name and fix the +10..+20 pt offset (constant-offset decomposition could not attribute it to any docx-visible quantity) BEFORE any further row/spacer arm.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
