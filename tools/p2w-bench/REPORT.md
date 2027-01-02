# Fixer report - 2027-01-02 09:59

```
# P2W Fixer - Run Report

**02 Jan 2027 · slot 09:59 → running IST · 45 min**

> **7 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **48** |
| **Clean - every check offered, derived by truthnow.py** | **48** of 244 |
| Engine the count describes | 8eaed717a7692fbb |
| Age of that measurement | 26 min |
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
| Self-check | **every field agrees with its second source** |
| Restamp proof | 19 restamped row(s): 19 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (138 h ago) |
| Document-moves this run | **7** — 1 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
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
| 10:21 | **kept** | 7/None | attempt 136 (2 Jan, this run): attempt 135's spacer-auto scope widening LANDED. Scope predicate: anchored shape count (wp:anchor) <= 2 AND spacer gap > 200 tw, on documents that carry a w:drawing (the 44 solo-18 documents all do, so attempt 112/114's !w:drawing scope never fired on the class). 7 of  |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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
> 73_marksheet_subject_marks_grade      runs out 54 -> 6  (budget 4), med_dy 4.1 -> 0.3, worst 8.0 -> 4.3
> table-with-no-header-row              196 -> 180, med_dy 11.1 -> 6.5
> 72_bank_statement_no_rules_right_amounts 73 -> 68, 17.1 -> 13.3
> itr-computation-with-slab-table       114 -> 108
> 25_signature_block_underscores_txtpos  26 -> 24, 9.8 -> 6.5
> text-held-twice-shadow-text            43 -> 43, 40.2 -> 36.5
> 40_devanagari_shaping_font             50 -> 50, 17.6 -> 13.9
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
>
>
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
>
> Accounts share 20% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2027-01-02 10:18** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dmarksheetbefore-01` | the exact vertical charge of 73_marksheet's table he | 10:38 | 10:38 | not recorded |
| `18_dheaderbefore-01` | is the table-header cell w:before systematically too | 10:38 | 10:38 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 09:59 → running · 45 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 44 |
| Longest silence | **18.0 min** — from 10:03:15, after `Stage C open: reading 18_displacement evidence` |
| Silences over 2 min | 2 |
| Time with no tool call | **34 min of 43 = 79%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **34 min** | `#################` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `18_displacement -> kept`
- `landing committed; writing the report`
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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. Stage C, class 18_displacement. Google 48 / LibreOffice 81 of 244, refused 0/0, snapshot CLEAR, .txt at goal 243/244. LANDED THIS RUN: attempt 136 = attempt 135's spacer-auto scope widening (anchored shapes <= 2 AND spacer gap > 200 tw), engine 8eaed717a7692fbb, commit bc6e13d05 - 7 of 244 word/document.xml moved, 0 checks lost, no document worse; Google clean 48 (unchanged), LO 81 (unchanged). The docx table was re-measured 243/243 on the new engine (rank.py) and all 7 moved documents were re-scored in Google (gcheck release p2w-att135b-02jan, suffix att135c-land); regress.py --check PASS, txt gate PASS. NEXT CONSTRUCT, measured by two sub-agents this run: 73_marksheet_subject_marks_grade is 41/42 with 18_displacement n_out 6 against a budget of 4, all six out-runs in the table HEADER row at +4.3 pt; its header cells carry w:before=200 twips and w:before is charged 1:1 by BOTH renderers, so 200 -> 120 twips moves the header baseline up exactly 4.000 pt in Google and in LibreOffice and is predicted to take the document to 42/42 (FINDINGS/18_dmarksheetbefore-01). BUT the census says this is a per-document value, not a systematic error: modal header-row cell w:before over the 44 solo-18 is 69 twips (3.45 pt), exactly 200 in ONE document, and the only docx-visible predicate that isolates it (w:before >= 200 on every row-0 cell) admits 1 of 44 and 11 of 244; no other solo-18 document is predicted to clear on this lever (FINDINGS/18_dheaderbefore-01). So a header-before arm needs a scope that admits 73_marksheet and is measured safe on the other 10 documents the predicate admits. Do NOT redo: attempt 133's two negative measurements (declared layout at source; Google lays hRule=exact as atLeast), the row-staircase arm (0 of 44 per row), the exact-line family ceiling (1 of 44).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
