# P2W Fixer - Run Report

**02 Jan 2027 · slot 07:00 → running IST · 33 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **48** |
| **Clean - every check offered, derived by truthnow.py** | **48** of 244 |
| Engine the count describes | 67b6838169db6e7a |
| Age of that measurement | 122 min |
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
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (134 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-112.40%** — mean 6.71 → 14.26 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **48** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## Stage and patches in hand

| | |
|---|---|
| **Stage** | **C** - new document fixing |
| Google refused (page count) | **0** of 244 |
| LibreOffice refused (page count) | **0** of 244 |
| Snapshot (the Stage B gate) | **CLEAR** - 68 frozen, 0 still open, 104 deferred |
| classpick.py | exit 0, gate open, `suggest: 18_displacement` |
| **Patches in hand** | **0** |
| **Patches that landed** | **0** - engine unchanged at 67b6838169db6e7a |
| **Rows closed** | **0** |
| Attempts recorded this run | **1** - attempt 132 on `18_displacement`, `reverted`, moved 0 of 44 |
| Sub-agents deployed | **2** of a cap of 2, both recorded in HANDOFF with their findings |

Stage A is clear (0 / 0 refusals) and Stage B is clear (snapshot 0 open), so the gate is open and
Stage C is the work. `18_displacement` is the only class with a document its check alone can finish:
44 documents fail it and nothing else.

## What remains

The two terms still open and unattributed on `18_displacement` are the **+10..+20 pt whole-page
offset acquired below line 1** (the 11 block-group documents carry a uniform displacement of
4.1-23.7 pt, IQR <= 0.02 on the tightest) and **Google's table-row pitch law** (the laid row height
is not the declared `w:trHeight`). Every other lever measured on this class is refuted: the
exact-line family ceiling is 1 of 44 (attempt 127), the row-staircase ceiling 0 of 44 per row
(attempt 128), the w:trHeight law correction refuted in Google (attempt 130), the auto table spacer
clears nothing (attempt 131), and this run's two new constructs are refuted in FINDINGS. The stored
`out_runs` list is capped at 40 runs, which is why 30 of the 44 cannot be decided from the store at
all; a diagnostic that lifts that cap for those documents is the cheapest unblock for the next run.


## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:28 | **reverted** | 0/None | attempt 132 (2 Jan, this run): TWO NEW CONSTRUCTS PROPOSED AND BOTH REFUTED BY MEASUREMENT, no engine change built. (A) THE PAGE-TOP ASCENT RESERVE: I read report-2col-table-spanning-both-columns' Google render (stored dy -5.09 on a 20 pt title) as Google placing the first baseline 0.773 em below th |

## Why nothing moved, in this run's own words

> Stage C, class `18_displacement`. Google refused 0 of 244 and LibreOffice refused 0 of 244, the
> snapshot is CLEAR, and 44 documents fail `18_displacement` and nothing else. Google clean 48 of 244,
> LibreOffice clean 81 of 244.
>
> **Nothing landed, and that is the honest headline.** One attempt was recorded (attempt 132) and it
> landed no patch, because the two constructs I proposed were refuted by measurement before any engine
> change was built. Reading code is not an attempt, and building a patch the measurement already
> refutes is not work.
>
> **Construct A — the page-top ascent reserve, refuted.** I read `report-2col-table-spanning-both-columns`'s
> stored Google displacement (a 20 pt title at dy −5.09, first-paragraph sz 12 pt, pgMar top 38.15 pt)
> as Google placing the first baseline 0.773 em below the pgMar top while the engine reserves a full
> 1.15 em auto line box. That model cleared 2 of 44. The sub-agent measured the reserve over 84
> documents (44 solo + 40 clean): the source's first baseline sits 1.138–1.143 em below pgMar top on
> both sides, the engine's own 1.15 em reproduces the source baseline to within 0.4 pt on 33 of 44
> solo and 29 of 40 clean documents, and 0.773 was that one document's own 5.09 pt displacement
> restated as a font metric. Shifting down by delta clears 0 of 44 and puts 15 of 40 measurable clean
> documents at risk. Not built.
>
> **Construct B — the rPr-less run in an auto-line paragraph, a wash.** `365_recipe_card`'s
> numbered-list METHOD paragraphs carry a run with no `w:rPr`, so it inherits `docDefaults w:sz 22`
> (11 pt) while the paragraph is sz 17 (8.5 pt); Google lays the line at 11 × 1.1499 = 12.65 pt
> against the engine's 9.77 (measured 12.66 pt/line against a source 11.47 on the real render). The
> sub-agent censused it at 30 of 244 documents / 55 paragraphs, of which only 15 paragraphs in 9
> documents carry text (the rest are floating anchors that lay no line box). Recomputing the stored
> verdicts: 0 of 244 verdicts change, `365_recipe_card` goes 17 → 6 out against a budget of 3 and
> still fails, the one touched clean document stays clean, and the repair over-corrects the other way
> (the engine's `w:before` was solved against the 9.77 box it thought it had). A wash. Not built.
>
> **What is left on the class.** The exact-line family ceiling is 1 of 44 (attempt 127), the row
> staircase ceiling is 0 of 44 per row (attempt 128), the w:trHeight law correction was refuted in
> Google (attempt 130), the auto table spacer clears nothing (attempt 131), and this run's two new
> constructs are refuted above. The two terms still open and unattributed are the +10..+20 pt
> whole-page offset acquired below line 1 and Google's table-row pitch law. The stored `out_runs`
> list is capped at 40 runs, which is why 30 of the 44 cannot be decided from the store at all —
> lifting that cap for the 44 is the cheapest unblock available to the next run.

### The run before this one said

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
| `18_dtopgap-reserve-01` | is the page-top ascent reserve (pgMar top vs source  | 07:29 | - | - |
| `18_dnorpr-inherit-01` | does a run with no w:rPr in an auto-line paragraph ( | 07:30 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 07:00 → running · 33 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 46 |
| Longest silence | **21.8 min** — from 07:05:43, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **21 min of 29 = 73%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `#####` |
| fix - diagnose and change the engine | **21 min** | `###############` |
| record - attempt, handoff, class rows | **2 min** | `#` |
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
