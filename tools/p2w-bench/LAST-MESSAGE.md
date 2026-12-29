# P2W Fixer - Run Report

**30 Dec 2026 · slot 00:56 → running IST · 39 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **38** |
| **Clean - every check offered, derived by truthnow.py** | **38** of 244 |
| Engine the count describes | f3f2ab4802b352ad |
| Age of that measurement | 98 min |
| Clean across **all** engines | **38** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **77** on the engine in the tree, **77** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **50** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 105 documents |

## Progress

| Check-instances passing | **9898** of 10639 (93.0%) on 244 documents |
| Check-instances still failing | **741** |
| Kept attempts vs documents clean | **53** classes with a kept attempt, **38** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **38** of those 38 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (56 h ago); gate watermark: 1 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.74%** — mean 6.71 → 14.69 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **38** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 01:14 | **reverted** | None/None | attempt 67 (30 Dec, Stage B): box-exact exact construct extended to TABLE-CELL paragraphs (both cell spacing() call sites passed 0f; boxExactExactEmForFace(face,size) now writes before'=before+box-r_g*size, line'=r_g*size, exact, same eb>=0 guard as the flow arm 64/65). Engine c64c0c9ecdc3db98, 244/ |
| 01:34 | **reverted** | None/None | attempt 68 (30 Dec, Stage B): attempt 67 scoped to HAIRLINE table cells (lineTw <= 0.5*r_g*size) with a pitch cap (where before+line < r_g*size the box IS the pitch, before'=0). Engine f0184efe5deb3cae, 244/244 converted, 17 of 244 word/document.xml moved (was 46). Google (gcheck release p2w-att68-h |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
> See `tools/p2w-bench/REPORT.md` for the previous run's own words.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-30 01:17** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `364A-01` | is any w:spacing form LO-neutral for a table-cell pa | 01:21 | - | - |
| `364B-01` | does a docx-level feature separate the LO-better fro | 01:21 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 00:56 → running · 39 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 22 |
| Longest silence | **16.4 min** — from 00:57:28, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **36 min of 38 = 93%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **25 min** | `##################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the frozen snapshot rows.** Google refused 0, LibreOffice refused 0 of 244, snapshot NOT CLEAR: 0 undecided, 1 open, pending 116 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 116 item(s) you can close - run pending.py and take them in its order before the class below. Stage C open: Google clean 36 of 244, LibreOffice 77, refused 0/0 both, snapshot CLEAR. 29 Dec attempt 60 LANDED the ARIAL AUTO-BOX arm scoped to a ONE-SHEET anchor-free document (docSourcePages==1 in DocxWriter.arialAutoFace): 3 of 244 word/document.xml moved (410, 413, 414), all three 42/42 CLEAN in Google, Google clean 33 -> 36. LO share@5 rose on 413 0.38->0.78 and 414 0.00->0.06, justified in DEBT-JUSTIFIED.json and frozen; LO clean 77 unchanged. Engine 3fd8de454c1d069e. DO NOT re-run the Arial auto-box family unscoped: the multi-page anchor-free docs 412/416/417/602 pay LO pixels for no Google gain (417 and 602 gain no check at all). NEXT STAGE D DEFECT, proven by two sub-agents: regress.py's 'a LibreOffice regression is ALLOWED when Google improved on the same document' branch is DEAD for any document whose word/document.xml moved - HEAD_STALE (regress.py:1018) pops the row out of g_before at :1618 so the allowance test at :1758 never reaches the comparison at :1760; it has never fired since 20 Dec, and OWNERSHIP 4t cites the wrong line numbers. Fixing that is the highest-value pipeline work in this slot. The .txt half is 242 of 244 (2 t01_word_accuracy).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## What I did (this run's own words)

**Stage B.** Refusals: **Google 0 of 244, LibreOffice 0 of 244** - Stage A is clear. The gate is the
frozen snapshot and it is NOT clear: 1 of 68 frozen rows open, `regression:364_event_ticket`;
`classpick.py` exits 3 PENDING FIRST, so Stage C is shut. The live pending list (116 rows) is
deferred and is not this stage's work order.

**Two attempts on `regression:364_event_ticket` (attempts 2 and 3 of its 5), both measured and
REVERTED. Nothing landed; rows closed: 0.**

**Attempt 67 - the box-exact exact construct extended to table-cell paragraphs.** Attempt 66 proved
no size floor separates 364 from the two documents attempt 65 made clean; the untouched mechanism was
that 364's body is a TABLE and both table-cell `spacing()` call sites passed `0f`, so the construct
never reached its cell paragraphs (`w:before="190" w:line="10" w:lineRule="exact"` - pitch in
`w:before`, a 0.5 pt hairline in `w:line`; Google ignores `exact` and advances 18 pt for a 10 pt
pitch). Engine `c64c0c9ecdc3db98`, 244/244 converted, **46 of 244 `word/document.xml` moved**.
Google (10 of the 46 probed): **0 lost, 4 gained `23_line_pitch`** - 364 37/42 -> **38/42** (med_dy
46.9 -> 14.2), 311 42->43, 322 38->39, 360 38->39. LibreOffice (all 46): **7 WORSE**, 3 BETTER, 36
SAME. Reverted: 7 documents worse in LibreOffice, no document clean in Google.

**Attempt 68 - the same arm scoped to HAIRLINE cells (`line <= 0.5*r_g*size`) with a pitch cap.**
Engine `f0184efe5deb3cae`, **17 of 244 moved** (was 46). Google (all 17): **10 documents gain
`23_line_pitch`** (306, 311, 322, 324, 360, 364, 372, 383, 393, 401; 364 med_dy 46.9 -> **13.3**)
**but 2 LOST `59_shape_anchor`** - 402_calendar_month_grid 46/47 -> 45/47, 404_sudoku_grid 45/47 ->
44/47. LibreOffice (all 17): **2 WORSE** (311, 322 - both allowed by the gate because Google
improved on them), 3 BETTER (360, 364, 374), 12 SAME. Reverted: a Google check loss is a regression
whatever LibreOffice says; the only blocker left is `59_shape_anchor` on 402/404.

Findings committed: `FINDINGS/364A-01-364B-01-30DEC-REGRESSION-364-ATTEMPT67-CELL-BOX-EXACT-REFUTED-30DEC-fixer.md`
and `FINDINGS/30DEC-REGRESSION-364-ATTEMPT68-HAIRLINE-CELL-SCOPE-REFUTED-BY-59-SHAPE-ANCHOR-30DEC-fixer.md`.

**Two sub-agents deployed** (364A-01, 364B-01): 364A-01 proved no single `w:spacing` is LO-neutral
for a cell paragraph (the baseline shift `0.2*(r_g*size - line)` is forced); 364B-01 found no
docx-level feature separates the LO-better from the LO-worse moved documents.

**Stage D**: `selfcheck.py` - 221 tools parse clean, 0 do not start.

**What remains**: attempts 4 and 5 on `regression:364_event_ticket`. Attempt 68 is the closest the
row has been - 17 documents, 2 allowed LibreOffice costs, 10 Google gains - and the one thing
between it and a landing is `59_shape_anchor` on 402 and 404.
