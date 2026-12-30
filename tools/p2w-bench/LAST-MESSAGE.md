# P2W Fixer - Run Report

**31 Dec 2026 · slot 01:55 → running IST · 52 min**

> **34_monospace_document** improved — 51.54 → 49.66. Corpus ratchet clean across 244 documents.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **42** |
| **Clean - every check offered, derived by truthnow.py** | **42** of 244 |
| Engine the count describes | f3653aef41a937d4 |
| Age of that measurement | 24 min |
| Clean across **all** engines | **42** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **76** on the engine in the tree, **76** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9918** of 10639 (93.2%) on 244 documents |
| Check-instances still failing | **721** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **42** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **42** of those 42 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries 18_dA-07, 18_dB-10 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (82 h ago) |
| Document-moves this run | **2** — 1 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-119.30%** — mean 6.71 → 14.72 |
| Regressions | **149** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **42** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 02:44 | **kept** | 2/244 | attempt 85 (31 Dec, this run): THE COURIER NEW FACE IN THE AUTO BRANCH. DocxWriter.boxExactFace (boolean, DejaVuSerif only) became boxExactAutoEm: the auto branch's box-exact construct now also answers for Courier New (Google box 1.1328 em, measured 03 Dec) on the arm's widened document scope (boxEx |

## Stage, and what this run did

**Stage C.** Both refusal counts read 0 (`gverify.py --report`: google 0 of 244, libreoffice 0 of 244) and `snapshot.py` reports the frozen snapshot CLEAR, so the gate is open and new document work is legal. The work order was `18_displacement` - the only class that can move the clean count (all 50 one-check-from-clean documents fail it and nothing else).

**The patch in hand LANDED - the first document made clean by 18_displacement in this stretch.**

`DocxWriter.boxExactFace` (boolean, DejaVuSerif only) became `boxExactAutoEm`: the AUTO branch's box-exact construct now also answers for **Courier New** (Google line box 1.1328 em, measured 03 Dec) on the arm's widened document scope (`boxExactWideOnly`, no anchored text).

The mechanism, measured: the auto construct assumes the reader lays `AUTO_LINE_EM` 1.15 em a line and writes `w:before = before + line - 1.15*size`. Google lays its own box for the face. For Courier New that is 1.1328 em, 0.0172 em a line SHORT, so the error accumulates up the page. On `legal-pleading-us-01` the 25 out-runs are its Courier New line numbers at 10 pt, regressing on line number at **-0.17190 pt/line, R2 = 0.999995**, against the predicted -0.0172 x 10 = -0.1720. The construct writes `w:line = (r_g + (LO_BOX - AUTO_LINE))*size` with `lineRule=exact`, so Google advances `before + line` exactly and LibreOffice's advance is unchanged from HEAD.

| | before | after |
|---|---:|---:|
| legal-pleading-us-01, Google | 41/42 (18_displacement, n_out 25, med -2.4, worst 7.7) | **42/42 CLEAN** (n_out 0, med -1.7, worst 3.4) |
| legal-pleading-us-01, LibreOffice | 41/42 (18_displacement, bad pages 2) | 41/42 (same check, bad pages 1) |
| 34_monospace_document, Google | 40/42 | 40/42 unchanged |
| 34_monospace_document, LibreOffice | 41/42 | 41/42 unchanged |
| Google clean of 244 | 41 | **42** |

2 of 244 `word/document.xml` moved, both measured in Google and LibreOffice (release `p2w-att85-cn-auto-31dec`, suffix `att85cnauto31dec`): 0 documents lost a Google check, 0 page-count refused. The table was re-measured 243/243 on engine `f3653aef41a937d4`, `regress.py --stamp/--check` PASS, txt gate PASS. One debt entry: legal-pleading-us-01 LibreOffice share5 44.10 -> 50.48, justified in `DEBT-JUSTIFIED.json` (the cell's w:line goes 240 auto -> 229 exact, so the 28 line-number rows are 0.19 pt shorter each and the flow below the table moves up ~5 pt - a proxy artefact on a document Google now scores 42/42). Debt frozen at 175.

**Before the engine change** one byte-edit probe on the HEAD build (`gcheck --allow-foreign`, releases `p2w-att85-lp-probe-31dec` and `-probe2-31dec`) confirmed the mechanism on legal-pleading-us-01 alone: Google 41/42 -> 42/42 with w:before 250 -> 253, w:line 240 auto -> 229 exact.

## Subagents (2)

* **A** - does the Courier New auto-branch box account for legal-pleading-us-01's negative drift slope? Found it: of the 50 one-check documents exactly one has a negative accumulating drift that matches a 1.1328 em box - legal-pleading-us-01, -0.17190 pt/line, R2 0.999995, 25/25 displaced runs Courier New at 10 pt. The other three negative ramps (27_two_column, 61_two_col, annual-review) step 2.2x faster, in Times New Roman, and match no measured face. That is the finding the landed patch rests on.
* **B** - what is the blast radius of widening the auto-branch box-exact face table? Scope (a), all boxExactDocOk documents: **0 affected**. Scope (b), boxExactWideOnly && boxExactWideFaceOk: 31 documents, 15 of them LibreOffice-clean, and Arial/TNR are 1.1499 em (within 0.0001 em of 1.15) so they gain nothing. That is why the landed patch is **Courier New only** and does not require the no-table predicate: it moves 2 documents, not 31.

## What remains

Google 42 of 244, LibreOffice 76 of 244, .txt 243 of 244 (1 failing). 49 documents are one check from clean and every one of them is still `18_displacement`. The next construct to try on it is the one attempt 84 named and no run has built: Google sizes a styled paragraph's line box from the paragraph STYLE's `w:sz` (3.3 pt on 342_packing_list, measured), a lever the corpus-wide face census could not reach.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-31 01:35** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Timing

| | |
|:--|:--|
| Slot window | 01:55 → running · 52 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 52 |
| Longest silence | **42.8 min** — from 02:01:06, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **42 min of 51 = 83%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `###` |
| fix - diagnose and change the engine | **42 min** | `##################` |
| record - attempt, handoff, class rows | **2 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 109 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 109 item(s) you can close - run pending.py and take them in its order before the class below. Stage C. 47_margins: three of the four lead-tab guards (!ctx.inColumn, p.align==0, i==0 floor) are now MEASURED to exclude 0 of 244 docxml (FINDINGS/30DEC-47_MARGINS-THREE-OF-THE-FOUR-GUARDS-EXCLUDE-NOTHING-MEASURED-30DEC-fixer.md) - do not re-run them; the only unprobed guard is tickStopTw<0 (needs the tick stop and the lead tab merged into one w:tabs). 18_displacement: the insideH three-term arm (26 solo documents, FINDINGS/30DEC-18_DISPLACEMENT-ONE-CHECK-AWAY-CENSUS-51-DOCS-30DEC-agent.md). Do not retry trHeight tuning, footer parts, or the wrap-charge family.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
