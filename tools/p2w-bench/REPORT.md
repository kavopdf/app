# Fixer report - 2027-01-02 09:04

```
# P2W Fixer - Run Report

**02 Jan 2027 · slot 09:04 → running IST · 43 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **48** |
| **Clean - every check offered, derived by truthnow.py** | **48** of 244 |
| Engine the count describes | 67b6838169db6e7a |
| Age of that measurement | 90 min |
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
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries 18_dvertprof-01, 18_dcompen-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 19 restamped row(s): 19 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (137 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-112.40%** — mean 6.71 → 14.26 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **48** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 09:43 | **reverted** | None/None | attempt 135 (2 Jan): the spacer-auto construct's document scope widened from 'no drawing' to 'anchored shapes <= 2 AND spacer gap > 200 tw' - the 44 solo-18 documents all carry a w:drawing, so the landed arm never fired on the class. 7 of 244 word/document.xml moved (25_signature_block, 40_devanagar |

## Why nothing moved, in this run's own words

> **Stage C, class `18_displacement`. Google refused 0 of 244, LibreOffice refused 0 of 244, the
> snapshot is CLEAR, and 44 documents fail `18_displacement` and nothing else. Google clean 48 of
> 244, LibreOffice clean 81 of 244; the .txt half is at its goal, 243 of 244.**
>
> **One attempt, measured in both renderers, improving, and NOT LANDED.** The landed spacer-auto
> construct (attempt 112/114) writes the body-level empty exact-line spacer as an AUTO line so
> Google's 2.65 pt floor charge is not paid; it is neutral in LibreOffice by construction. Its
> document scope was "no `w:drawing` and no `w:pict`" - and all 44 solo-18 documents carry a
> `w:drawing`, so it never fired on the class it was built for. This run widened the scope by one
> docx-visible predicate - **anchored shapes <= 2 AND spacer gap > 200 tw** - rebuilt, converted the
> corpus, and measured the 7 documents whose `word/document.xml` moved through Google and
> LibreOffice (release `p2w-att135b-02jan`, suffix `att135b`):
>
>     73_marksheet_subject_marks_grade      runs out 54 -> 6  (budget 4), med_dy 4.1 -> 0.3, worst 8.0 -> 4.3
>     table-with-no-header-row              196 -> 180, med_dy 11.1 -> 6.5
>     72_bank_statement_no_rules_right_amounts 73 -> 68, 17.1 -> 13.3
>     itr-computation-with-slab-table       114 -> 108
>     25_signature_block_underscores_txtpos  26 -> 24, 9.8 -> 6.5
>     text-held-twice-shadow-text            43 -> 43, 40.2 -> 36.5
>     40_devanagari_shaping_font             50 -> 50, 17.6 -> 13.9
>
> **0 checks lost; `regress.py --check` says "docx: no document got worse, and no new one joined the
> debt".** A first build without the gap floor cost two documents (74_balance_sheet 44 -> 45 runs
> out, report-2col 19 -> 38) - the 200 tw floor is what that measurement set.
>
> **Why it is not committed.** The gate refuses an engine change until the docx table is
> re-measured on the new engine ("ENGINE CHANGED (docx): table measured on 67b6838169db6e7a, the
> tree is 8eaed717a7692fbb ... Re-measure, then --stamp"), and `--stamp` refuses because
> `benchmarks/RANKING.csv` has not been re-published from a full-corpus LibreOffice render on this
> engine - this pod was cold, `/scratch/work/p2w/dist2` was empty, and the LO render of 244
> documents is longer than the slot. The patch is saved at
> `PATCHES/ATT135-SPACER-AUTO-WIDENED-ANCHORS-LE2-GAP200-02JAN.patch` and the tree is back at HEAD
> with the gate PASSING. A patch in hand that could not be committed this run is a finding, not a
> success, and it is recorded as one.
>
> **The next construct is named by the measurement.** 73_marksheet_subject_marks_grade is two runs
> from CLEAN: its six remaining out-runs are the table's HEADER row at +4.3 pt (row `trHeight 400
> atLeast` laid 20.25 pt against cell content 20.35; source pitch from the last flow line to the
> header baseline 32.0 pt against Google's 36.01). One construct on that row makes a document clean.
>
> **Two sub-agents, both measurement-only, both landed.** (1) The complete vertical profile of a
> live Google render on 3 solo-18 documents - the store's `out_runs` is capped at the 40 worst, so
> the dy of in-tolerance runs was unknown. The offset is a per-paragraph sum, not one term (73: the
> empty exact spacer +11.56 of its dy; 16: table-row pitch +8.59; 342: auto-line pitch +7.73);
> Google substitutes **Verdana** for DejaVuSans, which is why the face table's 1.2153 em is right
> and the 1.2946 em block reading was an artefact; no single construct change clears any of the
> three. (2) The compensation ceiling: if the engine pre-compensated in every `w:before` the
> overcharge the three measured Google laws predict, 2 of 44 would clear (16, 73) - the drift
> cannot be paid out of `w:before` on the rest because clamping binds. Both are model or render
> numbers as labelled, and both are written up in FINDINGS.

### The run before this one said

> Stage C. Google refused 0 of 244 and LibreOffice refused 0 of 244, the snapshot is CLEAR (68 frozen,
> 0 still open, 104 deferred), and 44 documents fail `18_displacement` and nothing else. Google clean
> 48 of 244, LibreOffice clean 81 of 244. The .txt half is at its goal: 243 of 244.
>
> **Nothing landed, and that is the honest headline.** One attempt was recorded (attempt 133) and it
> built no engine change, because both of the measurements it produced came back negative and neither
> leaves a construct to build. No patch was committed because none was found, not because none was
> looked for.
>
> **A - the engine's own DECLARED layout is already at the source position, so the ~+11 pt is acquired
> in Google, not in the .docx.** Walked `word/document.xml` of all 44 solo-18 documents (42 of 44
> docxml hashes equal the stored verdict's) and compared the declared baseline y (pgMar top +
> `w:before` + exact box `w:line/20` with baseline `0.8 x box`; auto box `w:line/240 x 1.15 x size`
> with baseline `0.936 x size`; row height `max(w:trHeight, tallest cell)`) against the source PDF
> span `origin[1]`, 3368 matched runs: **pooled median (declared - source) = -1.72 pt**, IQR
> -3.05..0.00, **24 of 44 within +-2 pt**, correlation with the stored Google `med_dy` **+0.18**.
> Google's stored `med_dy` median on the same 44 is **+10.95 pt**. Any further docx-side pitch arm is
> therefore aimed at the wrong quantity. One exception: `table-with-merged-cells` declares +14.28 pt
> (Google +15.5) - there a docx-side fix would help both renderers.
>
> **B - Google does not honour `w:trHeight hRule="exact"`, so that arm is closed.** A synthetic probe
> rendered through Drive (2 documents, 32 rows, bordered `insideH sz=3` and borderless) gives
>
> laid pt = max( round(trHeight_tw/15)*15/20 , content_pt )  +  0.75 pt if the row carries borders
>
> and it is identical for `exact` and `atLeast` at every value, to 0.0001 pt. A Google Doc round-tripped
> back to `.docx` shows Google rewriting all 16 `w:hRule="exact"` to `w:hRule="atLeast"` - its model
> has no exact-row-height state - and a row declared below its content is not clipped, it is laid at
> the content height. It also CONFIRMS the engine's own `laidTw(d) = (round(d/15)+1)*15` for bordered
> rows: attempt 130's "border-aware nearest bucket" correction went the wrong way, which is exactly
> why `365_recipe_card` went 1.2 -> 6.1 there.
>
> What is left of the class, after this run, is the two arms already measured and already negative
> alone: the empty-exact spacer charge (median 9.8 pt over the 44, 0 of 44 cleared) and the +0.75 pt
> per-row border staircase (0 of 44 cleared per-row). The one construct family nobody has built -
> carrying the table's horizontal rule on a zero-height paragraph BETWEEN rows so Google's border
> charge leaves the `trHeight` box - is still untried and still predicted by its own 30 Dec reading to
> clear nothing (303_discharge_summary 37 -> ~33 out against a budget of 3). The next run should not
> re-run either of this run's two measurements; both are recorded in HYPOTHESES.md and in FINDINGS/.

Accounts share 20% of their significant words - a different account (the cut is 50%).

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
| `18_dvertprof-01` | complete per-run vertical profile of a live Google r | 09:46 | - | - |
| `18_dcompen-01` | compensation ceiling: how many of the 44 clear if th | 09:46 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 09:04 → running · 43 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 28 |
| Longest silence | **35.8 min** — from 09:07:07, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **39 min of 42 = 92%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **9 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **30 min** | `#################` |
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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md. CORPUS: regress.py --check builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls). Stage C, class 18_displacement. Google 48 / LibreOffice 81 of 244, refused 0/0, snapshot CLEAR. The .txt half is at its goal (243 of 244). TWO MEASUREMENTS LANDED 02 JAN (fixer run 08:16, attempt 133), BOTH NEGATIVE - do not redo them. (1) THE ENGINE'S DECLARED LAYOUT IS ALREADY AT THE SOURCE: declared baseline y vs the source PDF span over 3368 matched runs on the 44 solo-18 docs gives pooled median (declared - source) = -1.72 pt, IQR -3.05..0.00, 24 of 44 within +-2 pt, corr with the stored Google med_dy +0.18 - against Google's stored med_dy median +10.95 pt. The ~+11 pt is acquired IN GOOGLE; a docx-side pitch arm is aimed at the wrong quantity. Only exception: table-with-merged-cells declares +14.28 pt (Google +15.5). (2) GOOGLE DOES NOT HONOUR w:trHeight hRule=exact: synthetic Drive probe, 32 rows, bordered and borderless, laid pt = max(round(trHeight_tw/15)*15/20, content_pt) + 0.75 if the row carries borders, IDENTICAL for exact and atLeast to 0.0001 pt; a Google Doc round-tripped to .docx shows Google rewriting all 16 w:hRule=exact to atLeast. So the hRule=exact arm is closed, and the engine's own laidTw(d) = (round(d/15)+1)*15 IS CORRECT for bordered rows - that is why attempt 130's border-aware correction went the wrong way (365_recipe_card 1.2 -> 6.1). Do NOT retry the row law. WHAT IS LEFT of the class: the empty-exact spacer charge (median 9.8 pt over the 44, 0 of 44 cleared alone) and the +0.75 pt/row border staircase (0 of 44 cleared per-row). The one construct family never built is the table's horizontal rule carried on a zero-height paragraph BETWEEN rows (or a line shape) so the border charge leaves the trHeight box - still untried, and its own 30 Dec reading predicts it clears nothing (303_discharge_summary 37 -> ~33 out against a budget of 3). Findings: FINDINGS/18_ddeclared-vs-source-01-DECLARED-LAYOUT-IS-AT-THE-SOURCE-THE-DRIFT-IS-GOOGLE-ONLY-02JAN-agent.md and FINDINGS/18_dtrheight-exact-01-TRHEIGHT-HRULE-EXACT-IS-LAID-AS-ATLEAST-NO-ARM-02JAN-agent.md; both in HYPOTHESES.md.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
