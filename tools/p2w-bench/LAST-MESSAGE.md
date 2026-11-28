# Fixer report - 2026-11-28 17:41

```
# P2W Fixer - Run Report

**28 Nov 2026 · slot 17:41 → running IST · 2 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8480** of 9011 (94.1%) on 213 documents |
| Check-instances still failing | **531** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - kept change: 6 code commit(s) in this window, first: fixer 28 Nov: agent landings recorded vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; run window: RUN.json says this run began at 17:41 vs TIMELINE.jsonl records the claim at 17:02, so the window was reset and the duration is short |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **48** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (63 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 17:41 | **lead** | 0/None | ROW_RUNG_UNDER_TW=0 tested in Google on 306_clinical_protocol_synopsis and eway-bill: 306 goes 41/42 -> 40/42 (med_dy -0.4 -> +6.3, worst 6.6 -> 56.3), eway median -2.7 -> +1.9 but worst 4.7 -> 6.6. R |

## Why nothing moved, in this run's own words

> The run's one hypothesis was refuted in Google rather than in a proxy, and the refutation is worth more
> than a kept change would have been: it kills a change that a local measurement had already half-approved.
>
> The 18_displacement subagent grouped the class into four shapes and named shape B (five documents, a
> constant per-row ramp) as the one with an arithmetic cause: the engine declares a row 0.50 pt under the
> source pitch, and the ramp equals the shortfall to the twip. The proposed change was to fire the 10-twip
> pitch rung only where the declaration exceeds the source pitch.
>
> Tested in Google on the document the hypothesis was built from - 306_clinical_protocol_synopsis - by
> setting ROW_RUNG_UNDER_TW to 0: it goes 41/42 -> 40/42, med_dy -0.4 -> +6.3, worst_dy 6.6 -> 56.3. The
> rung is load-bearing. Reverted.
>
> The two points that refutation produced are the finding. 10 twips of declaration is worth 4.6 pt of page
> on eway-bill and 6.7 pt on 306, because the rung is applied per ruled row and Google lays ~0.75 pt of row
> per 10 twips. The correction each document needs is +1.9 pt and +6.3 pt - different amounts. So no
> constant rung, and no row-count-scaled rung either, can zero both: the rung is a 9x-13x amplifier being
> used as a fine trim. The residual belongs at the row's declaration, where one twip buys one twip, and
> that is the next run's first test, stated so it can fail.
>
> Nothing was committed to the engine. What was committed is the measurement, the two agent findings, and
> the proof that a fixer run CAN measure an engine change in Google inside its own slot - the blocker that
> said it could not is wrong, and six renders this run are the evidence.

## The txt

| | |
|:--|:--|
| Measured | **3.9 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-03` | is the class one construct or many, and which single | 17:42 | - | not recorded |
| `60_tB-01` | can a locally built .docx be rendered in Google and  | 17:42 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 17:41 → running · 2 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 22 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `############` |
| other - not attributed to a tool | **0 min** | `##########` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `18_displacement -> lead`
- `writing the report`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 35 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

---

## Next run (this run's own, replacing the generic list above)

1. **First test, stated so it can fail:** declare each pitch-bound row at the source row pitch
   (`rowEdge[r+1] - rowEdge[r]`, already computed in that loop for `footRoom`) and set the rung to 0.
   Prediction: `306_clinical_protocol_synopsis` and `eway-bill` both return to within 1 pt of med_dy 0 at
   the same setting. Refutation: either moves further from 0, or a document that is clean today stops
   being clean.
2. **Then shape A, which nothing has tested in Google:** `eway-bill` is a uniform -2.7 pt and
   `bus-timetable-station-left-times-right` a uniform +4.2 pt — opposite signs, same shape. The lever is
   where the table's top edge is placed (`SPACER_SPEND_FRAC`, `DocxWriter.java:58`, spent at `:6171`),
   and a fraction that moves both the same way cannot fix both. Separate "table top edge" from "first
   baseline above the table" before choosing a constant.
3. **Do not quote a `dy.py` median as the check's number.** `dy.py` said -2.27 for
   `306_clinical_protocol_synopsis` where `18_displacement` said -0.4 on the same PDF. The check pairs
   per page; `dy.py` medians over every matched run.
4. **The Google loop is open to a fixer run.** Six renders this slot, ~40 s each:
   `upload(path=…, tool_slug="GOOGLEDRIVE_CREATE_FILE", toolkit="googledrive")` → `GOOGLEDRIVE_CREATE_FILE`
   with `file_to_upload={name, mimetype, s3key}` and `parents=[…]` → `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE`
   → `verify_google.compare`. Fresh renders reproduced the committed store to the digit on all three
   documents tested. `BLOCKERS.md` 28 Nov 12:15 is wrong about this and should be closed.

### The measurement this run is worth

`ROW_RUNG_UNDER_TW` 10 → 0, rendered in Google, on the two documents the shape-B hypothesis was built
from: `306_clinical_protocol_synopsis` 41/42 → **40/42** (med_dy -0.4 → +6.3, worst 6.6 → 56.3,
`59_shape_anchor` 0 → 1) and `eway-bill` med_dy -2.7 → +1.9 but worst 4.7 → 6.6, still 41/42. Refuted,
reverted, nothing committed to the engine — `git diff 1fe170ca HEAD -- app/` is empty.

What the two points say: ten twips of row declaration is worth **4.6 pt** of page on `eway-bill` and
**6.7 pt** on `306`, because the rung is applied per ruled row and Google lays ~0.75 pt of row per ten
twips. A 9x-13x amplifier used as a fine trim — and the corrections the two documents need differ
(+1.9 pt and +6.3 pt), so no constant rung, and no row-count-scaled rung either, can zero both.
Evidence: `FINDINGS/RUNG-AMPLIFICATION-IS-PER-ROW-AND-NO-CONSTANT-FITS-28NOV-fixer.md`.

Both agents landed: `18_dA-03` (18_displacement is four shapes over 19 solo documents, largest 5 — not
one construct) and `60_tB-01` (the Google loop, step by step, and why a delegated subagent cannot take
the `s3key` step).
