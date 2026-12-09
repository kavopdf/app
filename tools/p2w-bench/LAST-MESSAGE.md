# P2W Fixer - Run Report

**09 Dec 2026 · slot 08:00 → running IST · 23 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **0** documents - one class fix finishes each outright |
| 2 checks from clean | 0 documents |
| 3 or more | 1 documents |

## Progress

| Check-instances passing | **42** of 47 (89.4%) on 1 documents |
| Check-instances still failing | **5** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       0 clean of 0 scored in Google;  233 of 244 passing in txt vs the stores say: ['today       0 clean of 1 scored in Google;  233 of 244 passing in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **69** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+35.10%** — mean 6.71 → 4.36 |
| Regressions | **34** (a rise over 0.05 on share5) — salary-slip-factory-wages, 41_coloured_headings_white_bg, 365_recipe_card |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **1** re-measured on this engine - **53** of the 54 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 53 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 27 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **190** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **42** — improved, not fixed |
| Classes solved | 0 of 28 clear — 28 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **1.7 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 08:00 → running · 23 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 274 |
| Longest silence | **10.0 min** — from 08:13:45, after `p2w.py: scoring 041122-Account_Opening_Form (4 in this pass)` |
| Silences over 2 min | 1 |
| Time with no tool call | **10 min of 23 = 43%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **23 min** | `######################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 38/42, failing 18_displacement, 23_line_pitch |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 39/44, failing 05_chars_extra, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 18_displacement, 23_line_pitch |
| `itr-computation-with-slab-table` | 68.82 | 17.08 | -51.74 | page count did not match |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 269 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## The one thing that mattered: the gate was shut for every run

`--claim-fixer` could not push. `install-gate.sh` installs a pre-push hook, and the hook refused
every push because the corpus table was stamped on engine `ab31fe10cec0a1c0` while the tree's
engine was `8b03cf425af2d7f3` — the floor fix `1b676f5e0` landed at 01:43, the table was last
measured at 01:09. No run could claim a slot, commit a finding, or land a patch. That is the state
I inherited, and it is why the previous two runs ended in findings.

Fixed it the only honest way, then pushed it:

| | |
|---|---|
| `gate.py --budget 240` × 3 slices | 243 of 243 scored, complete |
| `regress.py --check` | PASS — nothing worse, table matches the engine |
| stamp | docx `ab31fe10cec0a1c0` → `8b03cf425af2d7f3` |
| commit | `9b103c857`, pushed |

## Patches

| patch | in hand | landed |
|---|---|---|
| scan-passthrough: a page carrying one full-page picture does not lay the OCR text over it | yes, built and measured corpus-wide | **no — refused** |
| measurement commit that re-opened the gate | yes | **yes** (`9b103c857`) |

The scan-passthrough patch is saved at `tools/p2w-bench/PATCHES/SCAN-PASSTHROUGH-09DEC.patch`;
the engine change is reverted.

## Rows

| | |
|---|---:|
| rows closed | **0** |
| attempts made | **1** — `defect-group-big:ocr`, attempt 1 of 10 |
| rows skipped | **0** |
| rows remaining in pending.py | **269** |
| documents moved, kept | **0** |
| documents measured this run | **243 of 243**, plus 8 scans measured twice by hand |

## The attempt, and why it failed

Row 1 is `scan-receipt-07` at share5 20.00. The number is **15 pixels**: the source is a photographed
receipt whose darkest pixel is 63 out of the 0-to-255 grey range, so exactly 15 pixels sit under the instrument's ink
threshold of 68, and 3 of them have no counterpart within 5 px. The scan itself is placed exactly —
picture box `[0, -0.05, 595.45, 841.65]` on a `595.30 × 841.89` page, at the source's own 2481×3507
pixels with no resampling. The 3 pixels are LibreOffice's JPEG re-encode moving a few values from
63..67 to 63..70.

The defect that is actually on the page is `invent5` — 12 652 px of OCR text printed over the scan.
It is 51 to 99 percent on every scanned document:

| document | share5 (15 Nov baseline → now) | invent5 before → after the patch |
|---|---|---|
| scan-receipt-07 | 20.00 → 20.00 (+0.00) | 99.91 → 14.29 |
| hand-note-plain-02 | 7.14 → 7.14 (+0.00) | 99.87 → 31.43 |
| hand-note-ruled-01 | 14.23 → 14.23 (+0.00) | 93.39 → 19.28 |
| scan-form-clean-05 | 1.39 → 1.39 (+0.00) | 60.98 → 1.48 |
| scan-form-shadow-06 | 0.90 → 0.90 (+0.00) | 51.47 → 2.61 |
| scan-tilted-08 | 0.23 → 0.23 (+0.00) | 78.17 → 3.02 |
| hand-note-stamp-04 | 1.91 → 1.91 (+0.00) | 78.47 → 1.23 |

`regress.py --check` refused the patch: four documents rise against **the last commit** —
`scan-form-shadow-06` 0.84 → 0.90, `scan-tilted-08` 0.17 → 0.23, `hand-note-ruled-01` 13.88 → 14.23,
`scan-form-clean-05` 1.06 → 1.39. Every one of those four numbers is **exactly its 15 Nov baseline
value**: the intermediate table was better than the baseline only because the junk OCR text happened
to cover a handful of source pixels. The patch undoes that, and the gate compares to the last commit,
not to the baseline, so it reads a return to baseline as a regression.

## Corpus, as it stands

| | |
|---|---:|
| structure failures (`STRUCTURE-LAST.json`) | **29** of 244 measured — t15 22, t16 7, t18 2 |
| .docx at share5 at or under 1.0 | 148 of 244 |
| .docx passing every Google check | **0** of 1 scored on this engine |
| .txt | unchanged this run - the table above is the record (11 failing, `t01_word_accuracy` on 6) |
| .docx documents that became fully passing this run | **0** |
| .txt documents that became fully passing this run | **0** |

## What the next run needs

Either `invent5` becomes a ratcheted axis, or the eight scan documents are allowed a named rise back
to their own 15 Nov baseline. Today `DEBT-JUSTIFIED.json` is checked against the debt ratchet, not
against the per-commit regression list that actually refused this patch — and the four documents it
refused are all sitting at their baseline.
