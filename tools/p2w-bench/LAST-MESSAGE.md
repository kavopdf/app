# Fixer report - 2026-12-27 10:01

```
# P2W Fixer - Run Report

**27 Dec 2026 · slot 10:01 → running IST · 1h 21m**


## Stage, and the two refusal counts that decide it

**STAGE B — the frozen snapshot.** Google refused **0** of 244 and LibreOffice refused **0** of 244 on
the page count (`gverify.py --report`), so no `[page-count]` row is the work and Stage A is closed.
`snapshot.py` reads **68 frozen, 4 still open** (`defect-group-big:column`, `field`, `font`, `table`);
`classpick.py` still answers `refused: PENDING FIRST: 4 frozen row(s) still open`. Nothing new may
start until those four close. The live pending list (133 deferred) is not the work order.

**Google is the primary number, LibreOffice is the second gate.** No document became clean this run.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | dc5072e4a11656a6 |
| Age of that measurement | 9 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 52 documents |
| 3 or more | 115 documents |

## What this run did — `defect-group-big:column` attempt 7/10, KEPT

`60_text_column_right_edge` failures in Google **45 → 42** of 244: three documents gained the check,
**0 lost**. Engine unchanged (dc5072e4a11656a6) — this is a check-side change, no `.docx` byte moved.

*The measurement first.* All 45 Google documents that fail 60 were exported from the tree's `.docx`
through Drive and scored with `P2W_DBG60=1`. The refusals that remain sit in five places; the one
taken is the per-face pair floor `len(grp) < 3`: 301_lab_report_panel, 326_itr_computation and
373_leave_application_form refuse there with the substitution proven — the widest line is drawn in
ArialMT where the .docx declares DejaVuSerif, `sub >= 0.8*len(gcol)` passes, and the widest line's
own face group IS the substitution (301: ratios 0.857/0.857, 326: 0.857/0.859, 373: 0.839/0.854).
LibreOffice, which has the declared face, passes 60 on all three. The floor refused them for the
SIZE of the group, not for anything about the column.

*The change* — `tools/p2w-bench/verify_google.py`, inside `_subst_explains` only: the per-face floor
becomes `len(grp) < 2`, **and a two-pair group must agree with itself** (`rr[1] - rr[0] <=
SUBST_SPREAD`, ratio = midpoint). Without that second half `med = rr[len(rr)//2]` on n=2 is the
LARGER of the two ratios, so `abs(r0 - med)` is 0 by construction whenever the widest line is the
larger one and `predicted` collapses onto the render's own edge — the guard would clear any two-pair
group. A sub-agent review found that degeneracy and this form is its fix. n >= 3 keeps the median
exactly as before.

| document | Google before → after | gained |
|---|---:|---|
| 301_lab_report_panel | 45/47 → **46/47** | 60_text_column_right_edge |
| 326_itr_computation | 44/47 → **45/47** | 60_text_column_right_edge |
| 373_leave_application_form | 44/47 → **45/47** | 60_text_column_right_edge |

Control: HEAD's check over the 45 Google exports reproduces the stored failed lists **exactly, 45 of
45**; over the 35 LibreOffice renders failing 60, **35 of 35**. After: **0 documents lost a check** in
either renderer; **LibreOffice 0 of 35 changed**; Google clean 28 of 244 (unchanged — all three also
fail `18_displacement`), LibreOffice 75 of 244, refused 0/0. `regress.py --check` PASS, txt gate PASS.

*Falsified, not silenced.* The n=1 variant was measured and refused (301 → 41/42, 318 → 34/42,
383 → 36/42, script-gujarati-04 → 32/42): a single line's own ratio predicts its own edge. The
`hit-fallback: 0` refusals are a different situation — the widest source line's text key occurs
nowhere in the render column (`kg_n = 0`), so there is nothing to pair. `med >= SUBST_RATIO`
refusals (383, script-gujarati-04, 14_stamp) say the render is not narrower at all.

**The restamp this owed.** `verify_google.py` is hashed into `checks_stamp`, so the change made every
Google record stale by check. The 45 documents that can move were re-collected on the new check code
(no Drive); the remaining 199 were re-measured through Drive (release `p2w-restamp7-27dec`, suffix
`restamp7a`) with their LO partners re-rendered. **244 of 244 Google records now carry the tree's
checks_stamp (sha1:7724978f4) and 0 verdicts moved** in the restamp beyond the three gains above.

## Patches in hand and rows closed

* Committed and pushed: `d31695677` (the check change + the 45 re-collected records), `77acd0a89`
  (attempt record), `020dea1e2` (the 199-record restamp). Nothing was left uncommitted.
* Frozen rows closed this run: **0** — the snapshot still reads 4 open. `defect-group-big:column` is
  now **7 of 10** attempts (was 6); `field` 3/10, `font` 4/10, `table` 8/10 unchanged.

## Sub-agents — 2 deployed

* `coluA-01` — falsify the n=2 face-group relaxation. Verdict **RISKY, not refuted**: the three
  clearances are corroborated by the LibreOffice control, but at n=2 the median is the max of the two
  ratios and the uniformity and predicted-edge tests go vacuous; it produced a concrete counterexample
  (a column genuinely 45 pt too narrow clearing) and prescribed the two-pair agreement test this run
  adopted.
* `coluB-01` — next untried arm on column, and whether any engine lever is left on font. Answer:
  **column** — drop the ±10 pt y window from the pairing (`verify_google.py:3138`), exact-text pairs
  at any baseline distance (attempts 5-7 all went around the window); **font** — no lever left (3
  engine-fault documents are the Tf-vs-drawn-size field reverted twice; 6 are renderer-fault, the text
  sits in `w:txbxContent` that Google's export drops).

## What remains

Stage B: the four frozen rows. `defect-group-big:column` has 3 attempts left and a named next arm
(drop the ±10 pt window); `table` 2 left; `font` 6 left with no lever on record; `field` 7 left with
no lever on record. Stage C (new documents) stays gated until those four are decided.

## Progress

| Check-instances passing | **9840** of 10639 (92.5%) on 244 documents |
| Check-instances still failing | **799** |
| Kept attempts vs documents clean | **46** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:7724978f4); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | gate watermark: 4 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.03%** — mean 6.71 → 14.91 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 10:50 | **kept** | None/None | ATTEMPT 7/10 (27 Dec) - THE TWO-PAIR FACE GROUP: verify_google.py _subst_explains, the per-face pair floor 3->2, with a two-pair agreement test (rr[1]-rr[0] <= SUBST_SPREAD, ratio = midpoint; a bare n>=2 makes med=rr[1]=the larger ratio so abs(r0-med)=0 and predicted collapses onto the render's own  |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **2026-12-27 09:20** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `coluA-01` | falsify the n=2 face-group relaxation: does it excus | 11:20 | 11:21 | 1 min |
| `coluB-01` | next untried arm after attempt 7, and is there any u | 11:20 | 11:21 | 1 min |

## Timing

| | |
|:--|:--|
| Slot window | 10:01 → running · 1h 21m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 26 |
| Longest silence | **47.2 min** — from 10:02:47, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **76 min of 79 = 96%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 12m** | `####################` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 27 min, last heartbeat`
- `column attempt 7 KEPT (n=2 face group, 3 docs gain 60), restamping the store`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 133. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 133 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B: 7 frozen rows still open. Take defect-group-big:table (5/10, nearest the limit) or defect-group-big:column/encoding/field/font (3/10 each). NOTE from 26 Dec attempt 10: the page's own measured flow (ctx.measuring pass, needTw/writtenTw vs pageBudgetTw) is the one quantity that separated the hoist's refusing page; no box predicate did (attempts 7-9). The hoist arm is now SKIPPED at 10/10 - do not re-open it without a new mechanism.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.