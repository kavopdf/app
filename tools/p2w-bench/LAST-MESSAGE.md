# P2W Fixer - Run Report

**28 Dec 2026 · slot 23:15 → running IST · 4h 23m**

## Stage, and the two refusal counts that decide it

**STAGE B** - the gate is the frozen snapshot. Refusals: **Google refused 0 of 244, LibreOffice refused 0 of 244**
(`gverify.py --report`), so Stage A is clear. `snapshot.py` reads **2 of 68 frozen rows still open**:
`defect-group-big:field` (ledger 6 of 10) and `defect-group-big:font` (ledger 7 of 10). `classpick.py`
answers `PENDING FIRST`. Stage C is not open.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **30** of 244 |
| **Documents clean in LibreOffice** | **75** of 244 |
| Refused (page count), both renderers | **0** google / **0** libreoffice |

## What this run measured

The row was `defect-group-big:field`, attempt **5 of 10** by this run's own ledger entry. The arm:
the form-widget scope for the auto line box **with the floor guard** that attempt 4 did not have -
`DocxWriter.spacing()` takes the exact branch when `autoWidgetScope() && beforeTw + lineTw < boxTw`
(`boxTw` hoisted above the branch), `PdfToWord.Report.widgets` counts `PDAnnotationWidget`, and
`autoFlowLines()` gains `LINE_MODE == 0 && docWidgets > 0 && docSourcePages == 1`.

* The guard had to be scoped: written `if (!auto || ...)` it moved **79 of 244** word/document.xml
  (ctx.autoPage also sets `auto`, `DocxWriter.java:2767`). Scoped to `autoWidgetScope()` it moves
  **exactly 2 of 244** - `601_fillable_admission_form` 3d345e0f -> 62385b2d, `checkbox-acroform-08`
  b73ace93 -> 8fde38c6, the same bytes attempt 4 emitted.
* Built engine `aecc8707c6c80619`; corpus 244/244 converted; `score-slice` 243/243; txt restamp 244
  scored (0 newly clean, 0 newly failing, 244 unchanged); LO leg 244/244 re-measured.
* **Google** (`gcheck --tag p2w-fieldguard-27dec --suffix fieldguard27`, 2 of 2 scored, 0 refused):
  601 **38/42 -> 42/42**, checkbox **39/42 -> 42/42** - both newly clean. Google clean **28 -> 30**.
* **share@5px unchanged**: 601 **0.00 -> 0.00**, checkbox **0.32 -> 0.32** (attempt 4 without the
  guard read 1.86 / 0.84 and the ratchet refused it). LO checks unchanged (601 42/42, checkbox 41/42
  `14_filled_shapes`).
* `regress.py --check` **PASS**; `txt-gate/regress-txt-gate.sh` **PASS**.

## What happened to it

While this run was scoring the corpus (243/243, ~25 min), a **concurrent fixer run** claimed the slot
at 03:03 IST and landed a different attempt 5 for the same row - the **ASCENT box** - which clears
both documents in Google and leaves 601 at share@5 **0.61** (justified in DEBT-JUSTIFIED.json); it
then spent attempt 6 (widget scope widened to every widget-carrying document) and reverted it.
`round.py --claim-fixer` now answers "fixer busy - last activity 11 min ago", so this run did not
claim the slot again and did not touch ATTEMPTS.json.

The measurement is committed as a FINDINGS file and the code as branch `attempt5-floor-guard-28dec`
(commit `5a108802d`): **the floor-guard variant gives the same Google result at share@5 0.00 / 0.32
- no debt to justify.** That is a lead for paying the 0.61 down on the next field attempt.

## Sub-agents

Two deployed, both read-only audits, both answered **no**:
1. `field` narrow-scope audit - is there a narrower variant of the attempt-4 arm that keeps the
   Google gains and does not raise share@5? Answer: no free narrowing on the 1.15-em box (the
   floored paragraph carries 16.6 pt of Google displacement against a 5.6 pt tail clause) - and the
   measurement above shows the floor guard is that narrowing after all.
2. `font` residual audit - is the 69-span `Noto-Nastaliq-Urdu` bold face-name rule a landable arm?
   Answer: **no** - the only weight check (`34c_span_weight_match`) already passes on the one
   affected document, so the ceiling is **0 checks**, against share@5 68.16 and zero tolerance.

## Progress

## Progress

| Check-instances passing | **9861** of 10639 (92.7%) on 244 documents |
| Check-instances still failing | **778** |
| Kept attempts vs documents clean | **47** classes with a kept attempt, **2** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **30** of those 2 were scored on the check code in the tree (sha1:7f52ee3e2); the other -28 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | gate watermark: 2 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.08%** — mean 6.71 → 14.91 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **30** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What remains

Stage B: `defect-group-big:field` 6 of 10, `defect-group-big:font` 7 of 10 - 4 and 3 attempts to the
limit. Stage C is closed until the snapshot clears. Stage D: `selfcheck.py` 221 tools, 0 broken.


## The txt

| | |
|:--|:--|
| Measured | **2026-12-28 02:12** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Timing

| | |
|:--|:--|
| Slot window | 23:15 → running · 4h 23m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 237 |
| Longest silence | **47.2 min** — from 00:09:03, after `fixer released (forced) (dead claim, not this run's)` |
| Silences over 2 min | 10 |
| Time with no tool call | **148 min of 208 = 71%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **21 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **2h 54m** | `###################` |
| other - not attributed to a tool | **10 min** | `#` |

The unattributed row is 16 distinct beat(s) that matched no phase. They said:

- `fixer released (forced) (dead claim, not this run's)`
- `fixer: dead claim cleared by a new claim - ran 103 min, found dead, no beat`
- `score-slice: slice 1 starting, 243 to go`
