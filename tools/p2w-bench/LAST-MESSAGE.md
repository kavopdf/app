# P2W Fixer - Run Report

**31 Dec 2026 · slot 03:03 → running IST · 30 min**

Wall clock: the slot was claimed at 03:03 IST and this report was written at ~04:06 IST. report.py's own
Slot window row reads what it reads because that is the stamp it measures from; the wall clock above is the
time the run actually held the slot.

## After the report checkpoint: attempt 87, the table spacer (no build, 3 Google renders, nothing landed)

The measured residual after attempt 86 was the table top (+8.01 pt). Three byte edits of the HEAD `303_discharge_summary.docx`, one Google render each, read off the table's top rule against the source's 273.4: no spacer paragraph 270.5; `w:before=0` 278.5; HEAD (`before=158, line=69 exact`) 286.5; the pitch moved into `w:line` (0 / 227 exact) 296.5.

Google charges the spacer's `w:before` 1:1 on top of its own 8.0 pt box, and the pitch-in-line form is refuted (the charge rises 16.0 -> 26.0). LibreOffice honours `before + line` = 11.35 pt and its table is already at the source; Google needs the charge to be 8.0. No pair of the two knobs gives both. Nothing landed, tree and store unchanged. Recorded in the same finding.


## Stage

**Stage C.** Both refusal counts read 0 - `gverify.py --report`: **google 0 of 244 refused, libreoffice 0 of 244 refused** - and `snapshot.py` reports the frozen snapshot CLEAR (68 frozen, 0 still open, 109 deferred), so the gate is open and new document work is legal. The work order was `18_displacement`: the only class with `alone -> clean` above zero (49 documents fail it and nothing else).

## Patches in hand

**None landed this run.** One engine patch was built, measured on all 36 documents it moved through Google, and **reverted** - it adds a Google page-count refusal, which outranks every clean count. Nothing else was in hand.

## The attempt: 18_displacement, attempt 86 (reverted, 0 documents became clean)

The DejaVuSans line box in the AUTO branch. The store's med_dy of +15.0 on `303_discharge_summary` reads like a page-wide constant and is not one: a HEAD Google render paired line-for-line against the source is a **ramp** of -4.40 pt at the top of the page to +5.17 pt at the body's end, in steps of +1.00 pt per heading+body pair, and then a **step** of +7.9 pt at the table top (everything in and below the table at +13.04).

The ramp is the auto-branch box error. Every body paragraph is `w:line="240" w:lineRule="auto"` with `w:before = pitch - 1.15*size`, and Google lays its own box for DejaVuSans: **1.215 em** - the number the exact branch already uses. 0.065 em x (7.0 + 8.5) pt = 1.00 pt, the measured step to the hundredth.

Probe (byte edit of the built docx, no build, release `p2w-att86-dvs-303-31dec`, suffix `att86dvs`): the body goes -4.40 -> **+0.39** pt, the table-top rule 286.5 -> **281.5** (source 273.4), **n_out 37 -> 24**, and all 24 that remain are the table block. LibreOffice: page count 1 -> 1, table rule unchanged, text moves a constant -0.6 pt.

Engine: `boxExactAutoEm` answers DejaVuSans/DejaVuSansMono at 1.215 em in the widened scope, the 9.5 pt floor dropped for that face only. Built, corpus converted (244 in 2.0 min), **36 of 244 `word/document.xml` moved**, all 36 rendered in Google (`p2w-att86-dvs-auto-31dec`, suffix `att86dvsauto`, 35 of 36 measured).

| | before | after |
|---|---:|---:|
| clean, every check, Google | 42 | 42 |
| Google page-count refused | 0 | **1** (`300_prescription_rx`, renders 2, source 1) |
| documents improved | - | 28 of 36 |
| documents worse | - | **2** |

28 of 36 improved (394 -43.8 -> +5.6, 382 -55.8 -> -4.1, 350 -26.0 -> -15.6, 303 15.0 -> 9.9); 315_gazette_notification, the one clean document of the 36, stayed clean. Two break it: `300_prescription_rx` becomes a **page-count refusal** and `334_patent_document` loses `59_shape_anchor` (41/42 -> 40/42). No document became clean either way, and there is no document-visible predicate that separates those two from the other 34.

**Reverted**: engine `git checkout`, corpus reconverted to `f3653aef41a937d4`, the 36 store rows restored to their committed HEAD verdicts, `gverify.py --report` reads 244 verified / 42 clean / 0 refused again, `regress.py --check` PASS. Recorded as attempt 86 on `18_displacement` in `ATTEMPTS.json`, finding `FINDINGS/31DEC-18_DISPLACEMENT-ATT86-DEJAVUSANS-AUTO-BOX-EXACT-REFUTED-31DEC-fixer.md`.

## Rows closed

**0.** No row was closed: attempt 86 was a class attempt on `18_displacement` (84 -> 85 recorded attempts on the class), not a pending-row attempt, and it changed no document's verdict.

## What remains

The measured residual on `303_discharge_summary` is the **table-top step, not the body**: after the probe 24 of 40 runs are out and every one of them is the table block, the first row sitting **+8.01 pt** low with the row pitch correct (15.0 pt in both renders). The spacer paragraph before the table is `w:before="158" w:line="69" w:lineRule="exact"` with a 1 pt paragraph mark - that is the next target, independent of the face question. Do not re-run the blanket DejaVuSans auto construct: its two costs are named and measured.

## Sub-agents

**None deployed** this run - 0 of 2. The work was one measurement chain (render -> compare -> build -> 36 renders -> revert) that I could run myself end to end, and no question arose that needed its own reading. No blocker.

# Fixer report - 2026-12-31 03:03

```
# P2W Fixer - Run Report

**31 Dec 2026 · slot 03:03 → running IST · 25 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **42** |
| **Clean - every check offered, derived by truthnow.py** | **42** of 244 |
| Engine the count describes | f3653aef41a937d4 |
| Age of that measurement | 65 min |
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
| Self-check | **every field agrees with its second source** |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (82 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 03:25 | **reverted** | 34/244 | attempt 86 (31 Dec, this run): THE DEJAVUSANS FACE IN THE AUTO BRANCH, FLOOR DROPPED, WIDENED SCOPE. DocxWriter.boxExactAutoEm now answers DejaVuSans/DejaVuSansMono at 1.215 em (the number the exact branch already uses) and the 9.5 pt floor is dropped for that face only. Measured in Google on all 36 |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **2026-12-31 03:24** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 03:03 → running · 25 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 42 |
| Longest silence | **14.9 min** — from 03:09:59, after `Stage C: reading 18_displacement census, planning the between-rows rul` |
| Silences over 2 min | 1 |
| Time with no tool call | **14 min of 22 = 66%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `######` |
| fix - diagnose and change the engine | **14 min** | `###############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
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

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
