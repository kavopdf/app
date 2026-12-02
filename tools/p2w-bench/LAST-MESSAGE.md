# P2W Fixer - Run Report

**03 Dec 2026 · slot 04:56 → running IST · 16 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **2455** of 2612 (94.0%) on 62 documents |
| Check-instances still failing | **157** |
| Kept attempts vs documents clean | **1** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1 |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **12** of the **60** re-measured on this engine - **146** of the 206 scored are still on an older engine, and **40** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **3** run(s) for the 146 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `00_page_count` - taken from the pending list (58 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:11 | **lead** | 0/None | mechanism of the phantom extra page found and PROVEN in Google on two documents: anchorShape() writes one w:p per anchored text box and Google bills each one ~0.83 pt of flow its sz=2 w:line=1 exact a |

## What this run decided, and why

**Class: `00_page_count`, chosen by hand against a rotation that said `18_displacement`.**
The reason is leverage, not convenience: `00_page_count` is worth **8.0** clean documents per fix,
the highest of any check in the store, and its 8 documents are not failing — they are **not scored
at all**. `18_displacement` was worth nothing this run: the narrow row-charge guard the last run left
behind was tested first and **refuted** (below). A class whose only outstanding patch is dead is not
the class to spend a slot on.

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 04:40 | **refuted** | — | The `18-row-charge-NARROW-GUARD` patch, tested by an independent source-PDF census (PyMuPDF, all 214 PDFs, no engine). It **does not fire on the document it was written for** — `bus-timetable` draws 32 rules at 0.30 pt and `szOf(0.30)=2 ≠ szRuleInside=0`, so `sepFreeTable=false` — and it **fires on 7 currently-clean documents**. Not compiled. |
| 05:11 | **lead** | 0 | The `00_page_count` mechanism, found and then **measured in Google**: `anchorShape()` writes one `<w:p>` per anchored text box; Google bills each ~0.83 pt of flow its `w:line="1" exact` asks for none of. `60_page_border` 47 carriers → 2 pages; merged to one → **1 page, all 689 chars**. `05_round_company_seal` 63 carriers → **1 page, all 1106 chars**. |

## The measurement, and what it is worth

`60_page_border` declares **804.25 pt** of flow on an **841.90 pt** sheet — 37.6 pt of headroom, so
the engine's budget guard is right not to shave. It also carries **47** carrier paragraphs. Google
bills each one ~0.83 pt (the engine says so itself at `DocxWriter.java:905`): 804.25 + 39.0 = 843.3 pt,
**over the sheet by 1.4 pt**, and the renderer answers with one blank page. The arithmetic closes to
within a point, which is why I believe the mechanism rather than merely observing it.

The fix is a pure `.docx` edit, so the renderer is the only variable: merge each run of consecutive
`anchorShape()` carriers on a page into the first. **LibreOffice renders 1 page before and after** —
it honours the hairline — which is precisely why no LibreOffice measurement has ever seen this.

**Which documents become clean if this works:** `60_page_border` and `05_round_company_seal_curved_text`
are both already `signature: clean, problem: none, median_pt 0.96, text_recall 100.0, chars_missing 0`
in the LibreOffice ranking (ranks 152 and 144). Their content is right and only the page count is
wrong. That is the honest prediction the next run must test — **scorable is not clean**, and 29 Nov
measured a fit-reserve patch that made two documents scorable at 40/42 and 43/47 without making either
clean. I am not claiming clean; I am claiming the page, and naming the test.

`401_trifold_brochure` (6 carriers, 119 pt headroom) and `350_question_paper` (1 carrier, 4.9 pt) are
**not** this mechanism. Do not expect the same patch to move them.

## Why the engine change is not in `app/`

The corpus pass — convert ~8 min at six workers, score four slices ~16 min, rank, stamp,
`regress.py --check` — is ~28 minutes. The mechanism was proven at 05:11, 75 minutes into the slot,
with the corpus cold (the pod had no JDK, no libs and no converted corpus at claim; `pod-prep.sh` and
`corpus-fetch.sh` between them cost the first 25 minutes). There was not a pass left, and the gate
refuses an unmeasured engine. `app/` is at HEAD. The recipe is in the finding, step by step,
including the two traps: count `<w:p>` depth because the box's `w:txbxContent` nests its own
paragraphs, and call it at the end of `pageBody`, not in `documentXml`, so the budget guard sees the
cheaper page and does not shave gaps it no longer needs.

## What this run inherits from the ledger, and says so

This construct is **not new**. The 0.83 pt per shape paragraph cost has been known since 23 Nov, and a
merge **landed** on 24 Nov for the `columnPage` path and the table pass (`361` 124→40 paragraphs,
`401` 52→27). What is new here is narrower and specific: the path still emitting one paragraph per box
is `anchorShape()` (:5643), the text-box emitter, and this run is the first to render the merge of
*that* path in Google and report the character counts. If the next run finds the merge already
reachable from a flag, the finding is wrong and should be corrected rather than re-implemented.

## Two honesty notes

`report.py`'s self-check reports **1 disagreement: `RUN.json` counter 2 vs `ATTEMPTS.json` history 1**.
The counter carried a value in from before this run's claim; `attempt.py` added this run's one attempt
to the history and incremented the counter from it. I did not touch the counter — editing a bookkeeping
number to make a check pass is the thing the check exists to catch — so the disagreement stands and is
named here.

The `18-row-charge` census that refuted the guard was produced by a sub-agent in 232 s and is committed
verbatim as `FINDINGS/18-row-charge-GUARD-SELECTIVITY-CENSUS-03DEC-subagent.md`. I did not re-derive
its numbers; I checked the one that decides the patch (that `bus-timetable` draws 32 interior rules at
0.30 pt) against the source PDF myself before relying on it.

Three probe Google Docs were created in the verify folder and **deleted by exact file id** after export:
`1uVHpV3Ve0S…`, `1t6VDvj5lvUx…`, `1657cgTpd7kT…`. Nothing else in the Drive was touched, and nothing
in the corpus was deleted.

## Next run

1. Implement `mergeAnchorCarriers`, convert the two documents, and require **1 page and the same
   character count in Google** — that is the target this run measured.
2. Corpus pass, `regress.py --check`, commit, then `attempt.py --class 00_page_count --outcome kept`
   with whatever it moved.
3. Do **not** compile the `18-row-charge` guard. The only version of it that measures clean is
   "a rule at every interior row edge, all one weight, no vertical rule, ≥20 rows" — worth 2 documents
   (`bus-timetable`, `price-list-right-aligned-amounts`) and it touches zero clean ones.
4. `18_displacement` is **not one construct**: of the 20 solo documents only 4 have the ruleless
   even-pitch tall-table shape at all. A single patch for that class does not exist.

## The txt

| | |
|:--|:--|
| Measured | **1.2 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **211** (98.6%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t06_encoding` - 2 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 04:56 → running · 15 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 34 |
| Longest silence | **4.5 min** — from 04:57:06, after `fetching corpus` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `####` |
| build - compiling the engine | **6 min** | `#########` |
| fix - diagnose and change the engine | **2 min** | `###` |
| other - not attributed to a tool | **4 min** | `######` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `fetching corpus`
- `google round-trip on 60_page_border`
- `00_page_count -> lead`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## The txt

| | |
|:--|:--|
| Measured | **1.3 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **211** (98.6%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t06_encoding` - 2 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 04:56 → running · 16 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 34 |
| Longest silence | **4.5 min** — from 04:57:06, after `fetching corpus` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `###` |
| build - compiling the engine | **6 min** | `########` |
| fix - diagnose and change the engine | **2 min** | `###` |
| report - the report and the chain | **0 min** | `#` |
| other - not attributed to a tool | **4 min** | `######` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `fetching corpus`
- `google round-trip on 60_page_border`
- `00_page_count -> lead`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |
