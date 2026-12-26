# P2W Fixer - Run Report

**26 Dec 2026 · slot 21:00 → running IST · 36 min**


## Stage

**Stage B - the frozen rows.** The two refusal counts that decide it, from `gverify.py --report`:

| | |
|:--|:--|
| Google refused (page count) | **0 of 244** |
| LibreOffice refused (page count) | **0 of 244** |

So the gate is the frozen snapshot: `snapshot.py` reads **68 frozen, 8 still open** (unchanged this
run), and `classpick.py` still refuses with PENDING FIRST. Stage C is not open.

| | |
|:--|:--|
| Google clean | **28 of 244** (engine 658d89848a3cca19) |
| LibreOffice clean | **75 of 244**, 0 refused |
| .txt clean | **241 of 244**, 3 failing |
| Patches in hand | **0** - the one arm built this run was refused and reverted |
| Rows closed | **0** of the 8 open frozen rows |
| Attempts | **1** - `defect-group-big:chars-missing` 9/10 (reverted) |
| What remains | 8 frozen rows: chars-missing (9/10), column (3/10), encoding (3/10), field (3/10), font (3/10), table (5/10), image (2/6), stamp (4/10) |
| Subagents | **2**, both read-only, both answered the question they were given |

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 658d89848a3cca19 |
| Age of that measurement | 242 min |
| STALE | newest measurement is 242 min old (limit 180) |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 123 documents |

## Progress

| Check-instances passing | **9820** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **819** |
| Kept attempts vs documents clean | **42** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | gate watermark: 8 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-121.97%** — mean 6.71 → 14.90 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 21:31 | **reverted** | None/None | ATTEMPT 9/10 (26 Dec, 15:26 UTC slot) - THE PER-LINE PLACEMENT TEST IN THE HOIST FLUSH: 36 GOOGLE CHECKS GAINED, 5 LOST, AND GOOGLE PAGE-COUNT REFUSALS 0 -> 6. Base FINDINGS/26DEC-HOIST-ARM-ATTEMPT7-RECONSTRUCTED.patch at HEAD + one predicate in flushHoist0: before flowFromBox/flowRow, hTop = min ov |

## Why nothing moved, in this run's own words

> One attempt, reverted, on the last frozen row that still had an untried lever named in a finding.
>
> **`defect-group-big:chars-missing` attempt 9/10 — the per-line placement test in the hoist flush.**
> Base: `FINDINGS/26DEC-HOIST-ARM-ATTEMPT7-RECONSTRUCTED.patch` (the arm attempts 7 and 8 measured).
> The change is one predicate inside `DocxWriter.flushHoist0()`: before a held group is written by
> `flowFromBox`/`flowRow`, compare the flow's own top `flowTopPt(ctx)` with the group's own top
> `b.y - LINE_BASE * hairlinePt(b.size)`; where the flow has already walked past that top by
> `ZERO_GAP_FLOOR_PT` (6 pt) the group is **withheld** and written with `anchorBox` — the wps:txbx
> box HEAD writes — instead of a flowed line. That is the `ZERO_GAP_ANCHOR` condition applied per
> hoisted line: the arm turns that rule off for hoisted lines (`!ctx.inHoist` at both sites) and it is
> the only escape a NEGATIVE gap has, so a hoisted line above the flow lands low by the whole
> overshoot. A read-only sub-agent (`defeA-02`) read the code and confirmed the negative-gap route;
> it also refuted the "line box taller than the pitch" story (a hairline box caps the error at
> 0.65 pt, below both lost checks' thresholds).
>
> Measured: engine `118f257dd2e6ab53`, corpus 244/244 converted (4.0 min), **32 of 244**
> `word/document.xml` moved (the same 32 as attempt 8), all 32 measured in Google
> (`gcheck`, release `p2w-hoist-withhold-26dec`, suffixes `hw26a/b/c/d`): **36 checks gained on 13
> documents, 5 lost on 5, and Google page-count refusals 0 → 6** — `322_mutual_fund_factsheet`,
> `330_cad_drawing_sheet`, `Prakashan_Print_Fidelity_Handbook`, `academic-paper-ieee-2col-abstract`,
> `legal-lineno-table-04`, `magazine-2col-pullquote-spanning`. LibreOffice on the same 26: 8 documents
> lose, 3 gain. `regress.py --check` refused on the five lost checks, so it was reverted: engine back
> to `658d89848a3cca19`, corpus reconverted, `gverify.py --report` google 28 / libreoffice 75 /
> refused 0 of 244 on both gates, `regress.py --check` PASS.
>
> **Why nothing moved.** The withhold makes the page count WORSE, not better: 6 refusals against
> attempt 8's 3 and attempt 6's 1. So the negative-gap lines are not the refusal mechanism, and a
> withheld box at its own y costs the page more than the hoisted flowed line it replaces. The three
> narrowings tried on this arm now cover page budget (attempt 7), single-line boxes (attempt 8) and
> per-line placement (attempt 9); none separates the refusers. The row is at 9 of 10 — one attempt
> left, and no finding names a new mechanism for it.
>
> **What the second sub-agent measured (`defeB-03`), and it is the fact this stage has been missing.**
> Computed over the 244 Google records: **no one of the 8 open frozen rows, fixed alone, makes any
> document clean — 0 for every row.** `18_displacement` alone would take Google clean 28 → 73 (208
> documents fail it; 45 fail it and nothing else), and it has been PARKED since 06 Dec at 43
> attempts, "no progress in the last 12 attempts". So Stage B can burn its remaining 44 attempts to
> their limits and the clean count will still read 28: the gate that stands between Stage B and Stage
> C is a class that is skipped, not a row that is frozen.

### The run before this one said


Accounts share 5% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-26 17:36** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **241** (98.8%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-02` | Explore | 21:35 | - | not recorded |
| `defeB-03` | Explore | 21:35 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 21:00 → running · 36 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 3 |
| Silences over 2 min | 0 |
| Time with no tool call | **0 min of 0 = 0%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `######################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 142. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 142 item(s) you can close - run pending.py and take them in its order before the class below. defect-group-big:chars-missing (3/10): build the scoped wps:txbx text hoist from FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch with the hoistable stamp flag; take the Google verdict on the same documents (gcheck) before regress.py --check so the LO-proxy allowance at regress.py:1734-1743 can fire

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
