# P2W Fixer - Run Report

**25 Dec 2026 · slot 04:56 → running IST · 1h 59m**

# Fixer run — 25 Dec 2026, 05:55–06:55 IST — STAGE B

**Stage B.** Google refused **0 of 244**, LibreOffice refused **0 of 244** (gverify.py --report at the
start of the run). Frozen snapshot: **68 frozen, 18 still open, 0 undecided** (snapshot.py).

**Clean counts:** Google **28 of 244** (gverify.py --report, engine f909929be1cbc03c) ·
LibreOffice **74 of 244**. Google is primary; the LO number is quoted second.

## The attempt — defect-group-big:gate, attempt 8 of 10

Row taken: `defect-group-big:gate` (frozen, was 7 of 10). Outcome: **reverted** — not landable.

The morning's attempt 7 measured `-Dp2w.lineRule=autoflow` on the 44 hairline-exact documents:
Google clean 0 -> 8, 12 documents lost a check. Attempt 8 added a tight guard in
`DocxWriter.spacing()` (`-Dp2w.autoTight=skip`): where the floor would write a line box smaller than
the pitch the page drew (`b < 0`), keep the exact construct instead (`exactSpacing()`). Built (7 s),
244 of 244 converted; the guard fired on 11 of the 12 documents that had lost a check.

**Paired Google measurement on the 44** (both halves measured today on this pod, because 17 of the
44 store records carry a `document.xml` this HEAD build does not emit):

| on the 44, Google (primary) | HEAD build, measured today | tight-guard arm |
|---|---:|---:|
| clean (every check offered passed) | **0** | **8** |
| documents that gained a check | — | **20** |
| documents that lost a check | — | **6** |

`23_line_pitch` — 7 of the 12 losses in attempt 7 — is cleared. The 6 remaining losses
(600_reviewed_invoice_with_annotations 59_shape_anchor, 76_devanagari_table 47_margins,
legal-lineno-table-04 59_shape_anchor, magazine-2col-pullquote-spanning 43_within_10pt_x+47_margins,
script-gujarati-04 25_invisible_text, script-telugu-03 34a_span_size_match) are content moved where
the substitute face's line height is wider than the engine's AUTO_LINE_EM 1.15.
Second variant `-Dp2w.autoEm=1.38` + the guard: clean 0, 7 lost — refuted.

**Patches in hand: none landed.** Tree reverted to HEAD; store restored.

## The finding that outranks the arm

A fresh HEAD measurement of the 44 differs from the committed store on **11 documents**, and
**eq-matrix-05 renders 2 pages in Google where the source has 1 — a Google page-count refusal** on
the folded product the tree emits today (raw 2e916a5aab82d94d, `_merge_carriers` ->
ee5b0b0044ac2e1e, measured twice: 00:54 and 00:58 UTC). The store carried a 23 Dec verdict on a
different document.xml (043dbb48, 1 page, 31/42), so `gverify.py --report` printed **0 refused**
while the build it describes is refused.

The refusal record was written and then had to be dropped from the commit: `regress.py --check`
refused the push with "eq-matrix-05 32.78 -> - Google now renders it at 2 pages ... REFUSED. This
commit would land a regression or an unmeasured engine." A true measurement that contradicts the
store is refused as a regression. The finding is in
`FINDINGS/25DEC-GATE-ATTEMPT-8-THE-TIGHT-GUARD-CUTS-THE-AUTOFLOW-LOSSES-12-TO-6-AND-THE-STORE-DISAGREES-WITH-HEAD-ON-11-OF-44-25DEC-fixer.md`.

Also measured: the pod's corpus build in `/scratch/work/p2w/out` is unfolded for at least 4
documents (folding eq-matrix-05 and 305_vaccination_certificate reproduces the store's document.xml),
which is why the report's denominator reads 240/241 of 244 and its refused count reads 0.

## Numbers

- Rows closed: **0**; frozen rows still open: **18** of 68 (unchanged).
- Attempts this run: **1**, on `defect-group-big:gate` (now 8 of 10, state open).
- Patches landed: **0**; patches in hand at the end: **0**.
- Sub-agents deployed: **0** — the run's one open question (does the tight guard remove the
  autoflow losses?) was answerable only by the measurement the run itself had to take, so no
  sub-agent was given a question it could answer.
- Run time: **60 minutes** (05:55 to 06:55 IST). Tree at HEAD, store restored, selfcheck --save: no
  tool broken.


## The txt

| | |
|:--|:--|
| Measured | **2026-12-25 06:54** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Timing

| | |
|:--|:--|
| Slot window | 04:56 → running · 1h 59m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 190 |
| Longest silence | **35.8 min** — from 05:34:03, after `heartbeat from a run that does not hold fixer: gverify: stage fix, not` |
| Silences over 2 min | 7 |
| Time with no tool call | **78 min of 117 = 67%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **38 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 03m** | `#############` |
| record - attempt, handoff, class rows | **4 min** | `#` |
| other - not attributed to a tool | **2 min** | `#` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 61 min, found dead, no beat`
- `fixer: dead claim cleared by a new claim - ran 65 min, found dead, no beat`
- `fixer: dead claim cleared by a new claim - ran 71 min, found dead, no beat`
