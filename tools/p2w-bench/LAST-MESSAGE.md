# P2W Fixer - Run Report

**31 Dec 2026 · slot 04:56 → running IST · 40 min**

## Stage

**Stage C.** Both refusal counts read 0 — `gverify.py --report`: **google 0 of 244 refused, libreoffice 0 of 244 refused** — and `snapshot.py` reports the frozen snapshot CLEAR (68 frozen, 0 still open, 109 deferred), so the gate is open and new document work is legal. Class taken: `18_displacement` (94.3% of the leverage, 49 documents one check from clean, all failing it alone).

| | count |
|---|---:|
| Google clean (every check offered) | **42 of 244** |
| LibreOffice clean | **76 of 244** |
| Google refused (page count) | 0 of 244 |
| LibreOffice refused (page count) | 0 of 244 |
| .txt clean | 243 of 244 (1 failing: Prakashan_Print_Fidelity_Handbook, t01_word_accuracy) |

`truthnow.py`: **clean 42 of 244**, engine `f3653aef41a937d4`. `selfcheck.py`: 221 tools parse clean, 0 broken.

## Patches in hand

**None landed.** One attempt was built, converted, measured in Google on every document it moved, and **reverted** — `regress.py --check` refused it.

## The attempt: 18_displacement, attempt 89 (reverted)

The AUTO branch's floor path (`DocxWriter.spacing()`, both the `widgetAuto` arm and the generic arm) writes the whole pitch into `w:line` and leaves `w:lineRule="auto"` when the pitch is shorter than the reader's box. Under `auto` that number is a MULTIPLE, not a length: both readers take it as 1/240ths of their own line height. `300_prescription_rx`'s 26 pt "Rx" heading is written `w:line="477" w:lineRule="auto"` for a 23.85 pt pitch and Google lays 62.79 pt for it (LibreOffice 59.2 pt).

Change: when the floor fires and the pitch is longer than 240 twips, write `w:lineRule="exact"` with the same `w:line`.

Built, corpus converted (244 in 1.9 min), **11 of 244 `word/document.xml` moved**, all 11 rendered through Google (`p2w-att89-floorrule-31dec`, suffix `att89floor`).

| | before | after |
|---|---:|---:|
| clean, every check, Google | 42 | **42** |
| clean, every check, LibreOffice | 76 | **79** (312, 361, 375) |
| Google page-count refused | 0 | 0 |
| Google checks gained | - | 1 (`361_product_catalogue_grid` +59_shape_anchor) |
| Google checks lost | - | **1 (`312_affidavit_stamp_paper` -59_shape_anchor)** |
| med_dy | - | 300 65.5→34.7, 312 28.8→8.5, 361 4.9→2.1, 381 13.5→10.5, 341 20.8→17.3; newspaper-2col -49.4→-135.3 |

**Refuted by the gate.** `regress.py --check`: "312_affidavit_stamp_paper 4 -> 5 failing" in Google. Google is the primary renderer and there is no override, so the engine was reverted (`git checkout`), the corpus reconverted to `f3653aef41a937d4`, the store restored from git, `regress.py --check` PASS, `gverify.py --report` 42 clean / 0 refused.

Finding: `FINDINGS/31DEC-18_DISPLACEMENT-ATT89-FLOORED-AUTO-PITCH-IS-A-MULTIPLE-31DEC-fixer.md`. Recorded in `ATTEMPTS.json` (18_displacement → reverted, 11 of 244 moved).

## Rows closed

**0.** No pending row was worked: the gate snapshot is clear and the work order was a class from the ranking.

## Sub-agents — 2 deployed, both answered

1. **Agent A** — decomposed the +28.4 pt that attempt 88 left on `300_prescription_rx` from the att88 release asset, the source PDF and the stored HEAD record: the biggest term is the 26 pt "Rx" paragraph written `w:line="477" w:lineRule="auto"` (+31.2 pt at the foot of the page, +38.94 pt on the line), and named the floor-path rule as the edit. Report: `FINDINGS/300_RESIDUAL-ATT88-31DEC-agent.md`.
2. **Agent B** — censused the repository's committed .docx for the construct (30 paragraphs, 12 documents), confirmed the `pitch > 240` boundary, and measured in LibreOffice that the auto form lays 59.2 pt where exact lays 23.8 pt on a 26 pt line. Report: `FINDINGS/FLOOR-RULE-RISK-ATT89-31DEC-agent.md`.

## What remains

`18_displacement` is still the wall: **42 of 244 Google clean, 76 of 244 LibreOffice clean, 0 refused on both.** The floor-path construct is real and large (med_dy halved on 300; three LibreOffice documents became clean), and its blocker is one Google check on one document — `59_shape_anchor` on `312_affidavit_stamp_paper`, a text-to-drawn-box relation, not a displacement. The next handle: a guard that excludes the shape-anchored paragraph, or landing the rule only where the pitch is at least the face's own box (`newspaper-2col`'s -135.3 pt says exact is wrong for a pitch longer than the box).

---


  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
# P2W Fixer - Run Report

**31 Dec 2026 · slot 04:56 → running IST · 39 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **42** |
| **Clean - every check offered, derived by truthnow.py** | **42** of 244 |
| Engine the count describes | f3653aef41a937d4 |
| Age of that measurement | 192 min |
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
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (84 h ago) |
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
| 05:34 | **reverted** | 11/244 | attempt 89 (31 Dec, this run): THE FLOORED AUTO PITCH IS WRITTEN AS A MULTIPLE. DocxWriter.spacing(): when the AUTO branch floors w:before (pitch shorter than the reader box) it writes the whole pitch into w:line and leaves lineRule=auto; under auto both readers read w:line as 1/240ths of their own  |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
>

## The txt

| | |
|:--|:--|
| Measured | **2026-12-31 04:33** |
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
| Slot window | 04:56 → running · 39 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 46 |
| Longest silence | **28.8 min** — from 05:02:51, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **31 min of 37 = 83%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `###` |
| fix - diagnose and change the engine | **31 min** | `##################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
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
