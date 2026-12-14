# P2W Fixer - Run Report

**14 Dec 2026 · slot 17:53 → running IST · 21 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 42 documents |
| 3 or more | 142 documents |

## Progress

| Check-instances passing | **9157** of 9974 (91.8%) on 229 documents |
| Check-instances still failing | **817** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - .txt age: measured 7.7 h ago vs nothing re-measures it on a schedule; restamped rows: 240 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (55 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-113.25%** — mean 6.71 → 14.32 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newspaper-2col-fullwidth-headline, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **229** re-measured on this engine - **0** of the 229 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **15** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 18:08 | **reverted** | 0/None | atLeast+lead arm measured across 5 lead constants on 4 family representatives: the per-family lead the 07:55 finding asked for is real but no constant passes the ink gate - gst-invoice (Liberation San |
| 18:11 | **reverted** | 3/0 | floor-arm lineRule units: a floored same-baseline fragment is written w:line=<twips> under lineRule=auto, where the field means 240ths of a line, so a 13 twip pitch asks for 13/240 of a line. LibreOff |

## Why nothing moved, in this run's own words

> Nothing moved because the one arm this run built clears every LibreOffice-only refusal in the corpus
> and is still refused, on evidence, by the leg that decides.
>
> The floored line box at `DocxWriter.java:317` writes a twip count into `w:line` under
> `lineRule="auto"`, where the field means 240ths of a line. LibreOffice clamps a proportional spacing
> that small up to about half the line; Google floors it. That single unit error is the whole
> LibreOffice-only refusal set, and writing the floored pitch under `exact` - scoped to pitches under
> half the box, so Google is unaffected by construction - cleared all three of them: LibreOffice refused
> 6 -> 3, clean 66 -> 68, no new refusal, no page count rising anywhere in the corpus.
>
> It was reverted because the same change moves ink on documents that are already measured, and the
> measurement says 15 of them get worse. That is not a rounding argument: 46_chart_coloured_labels_body_text
> goes 7.30 -> 43.29, form16-part-b 3.74 -> 25.47, purchase-order 18.44 -> 36.76. `regress.py --check`
> refuses it with 17 documents deepening the debt and no justification in the commit, and no document
> gets worse is the rule that outranks a refusal count.
>
> The reason it cannot simply be narrowed is the part worth carrying forward. The instinct is a tighter
> cut on the pitch: keep the 11-13 twip floors that produce the big wins, drop the 40-92 twip ones that
> produce the losses. That cut does not exist. `46_chart` regresses on a 10 twip pitch,
> `350_question_paper` on 9 and 17, `343_air_waybill` on 8 - the same magnitudes that carry the largest
> improvements (legal-indian-court-03 94.04 -> 0.17 on 13, legal-pleading-us-02 64.03 -> 5.34 on 13).
> On those three documents LibreOffice's clamp happens to land nearer the source than the true pitch
> does, and no predicate on the pitch separates them from the ones it is wrong on.
>
> So the next attempt on this class needs an axis other than the pitch: whether the fragment is a
> same-baseline continuation of the paragraph above it, which the engine already knows from the PDF line
> it came from, or a genuinely tightly-leaded line. That distinction is what the construct is really
> about, and it is the one thing this run did not have time to measure.
>
> Two smaller things this run established, both measured rather than reasoned: the pixel measurement is
> deterministic across builds of the same engine - a clean HEAD control built, converted and scored on
> this pod reproduced every `share5` in the committed table, 0 rows differing - so "the table moved" can
> now be attributed to a change on one pod in about 25 minutes; and `p2w.py --budget` does not cut a call
> short before the 300 s wall, so a full-corpus pass has to be driven in ~170 s chunks or it loses the
> last chunk to a kill.
>
> And one correction that costs nothing to record: `FIXER-BRIEF.md` named the body-gap arm at
> `DocxWriter.java:2471` as the next attempt and called it unmeasured. It has been built and measured
> twice, it is inert - `document.xml` byte-identical on the document it was written for - the line
> number is 2496, and the findings file the brief cited does not exist in the repository. That block is
> corrected in this run, so the next run does not spend a slot rediscovering it.

### The run before this one said


Accounts share 3% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **7.7 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `00_pA-02` | does the body-gap arm at DocxWriter 2496 change any  | 18:14 | - | - |
| `00_pB-02` | why does LibreOffice refuse three documents Google m | 18:14 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 17:53 → running · 21 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 72 |
| Longest silence | **3.3 min** — from 18:01:23, after `p2w.py: scoring Prakashan_Print_Fidelity_Han (2 in this pass)` |
| Silences over 2 min | 3 |
| Time with no tool call | **8 min of 20 = 43%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `###` |
| build - compiling the engine | **0 min** | `#` |
| fix - diagnose and change the engine | **5 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **9 min** | `###########` |
| record - attempt, handoff, class rows | **0 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 234 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 15, LibreOffice refused 6 (corrected 14 Dec: the tool that owns both numbers, pagecount.py, says 15 and 6, and a 244-document Google page-count baseline measured the same 15). DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## Stage A, and the one arm this run built

**Stage A. Google refused 15, LibreOffice refused 6 - both above zero, so Stage A is the only work and
the only row kind taken was `[page-count]`.** Neither number moved this run: Google 15 -> 15, LibreOffice
6 -> 6.

The slot was free when this run arrived - `fixer_started` 0 on origin, last beat 58 minutes old, the
:50 run having released at 16:11 - and it claimed at 16:20. During the two long measurement passes the
heartbeat went past the 45-minute stale limit and a later run claimed the slot at 18:08; that run is
alive and beating, so this one released nothing and left the slot to it.

One engine arm, built and measured on all 244, refuted by the gate, **not landed**. `DocxWriter.java:317`
writes the floored line box as `w:line="<twips>" w:lineRule="auto"`, and under `auto` that field means
240ths of a line - so a 13 twip continuation pitch asks for 13/240 of a line. Google floors that and
reads correctly; LibreOffice clamps it up to about half the line, 7.50 pt measured at an 11 pt face.
That is the entire LibreOffice-only refusal set.

Writing the floored pitch under `exact`, scoped to pitches under half the box so Google is unaffected by
construction, cleared **all three** LibreOffice-only refusals - 78_mixed_english_devanagari_line 2 -> 1,
legal-indian-court-03 3 -> 2, script-tamil-01 2 -> 1 - taking LibreOffice refused 6 -> 3 and clean
66 -> 68, with no new refusal and no page count rising anywhere. The pixel leg killed it: 53 documents
changed, 23 better and **15 worse**, and `regress.py --check` REFUSED it with 17 documents deepening the
debt unjustified. Reverted whole; the tree is back on `ee5a5b45773ee07f`, reconverted, gate PASS. Patch
kept at `PATCHES/14DEC-FLOOR-ARM-LINERULE-UNITS-3-LO-REFUSALS-CLEARED-15-PIXEL-REGRESSIONS.patch` and the
attempt is row 53 of `00_page_count`.

A separate run at 16:02 tried the same construct as an unscoped default (77 of 244 documents changed) and
reverted it; this run's contribution is the LibreOffice measurement and the pixel attribution against a
clean-HEAD control on the same pod, which is what says why neither version can land.

The stale instruction in `FIXER-BRIEF.md` that named the body-gap arm as "next and unmeasured" is
corrected in this run: it has been built and measured twice and is inert, its line number was wrong by
25, and the findings file that block cited does not exist in the repository.
