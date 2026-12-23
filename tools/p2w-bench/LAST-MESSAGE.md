# Fixer report - 2026-12-23 15:00

```
# P2W Fixer - Run Report

**23 Dec 2026 · slot 15:00 → running IST · 18 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **27** |
| **Clean - every check offered, derived by truthnow.py** | **27** of 244 |
| Engine the count describes | 64b0ff96fafdab9b |
| Age of that measurement | 45 min |
| Clean across **all** engines | **27** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **70** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 124 documents |

## Progress

| Check-instances passing | **9803** of 10639 (92.1%) on 244 documents |
| Check-instances still failing | **836** |
| Kept attempts vs documents clean | **23** classes with a kept attempt, **27** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 27 were scored on the full 47-check set; the other 27 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       27 clean of 244 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       27 clean of 244 scored in Google;  235 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Queued for re-measure | gate watermark: 20 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **27** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 15:11 | **reverted** | 100/None | ARM: mix the two laying rungs on a content-bound table row. DocxWriter.table(): when the row's declaration IS the page pitch and its cell content+rule already fills that pitch, declare declLo=15*(qLo-1) (lays 15*qLo) instead of the pitch, so Google lays the row at its CONTENT (14.0 pt on 320_balance |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said


> **The slot window above is report.py's read of the shared claim, and two runs of this slot are
> live.** This run claimed at **14:16 IST** and worked until **15:34 IST - 78 minutes**; the 15:00
> claim in the header belongs to the second fixer run that took the slot while this one was
> measuring, which is also what put the tree into a rebase this run had to resolve. Both numbers are
> true statements about different claims; the header is the tool's, this line is mine.

## Where this run stands - the stage, and the two numbers that decide it

**Stage B.** Both refusal counts read **0**: `gverify.py --report` -> *"refused (page count), both
gates: google 0 of 244, libreoffice 0 of 244"*. Stage A is closed and was not touched.

Stage B is the **frozen snapshot**, not the live queue: `snapshot.py` -> *68 frozen, 23 still open*,
of which **12 carry no attempt record at all** (14 at the start of this run). `classpick.py` answers
*"PENDING FIRST: 14 frozen row(s) carry no attempt record"* at the start, **12** now.

    Google clean       27 of 244      (every check offered, engine 64b0ff96fafdab9b)
    LibreOffice clean  70 of 244      (the second gate, measured on the same engine)
    txt clean         235 of 244

## What was tried, and what it cost

One attempt, on `defect-group-big:text-position` - one of the 14 frozen rows that carried no attempt
record. It is the largest prize on the board: **44 documents fail exactly one check and all 44 fail
`18_displacement`**.

    the law    Google lays a row declaration on a 0.75 pt staircase one bucket above it
               (laid_pt = (round(d/75 tw)+1)*0.75), so a page pitch that is not a member
               (14.0 pt, 13.0 pt, 14.5 pt) is laid too tall on every row of the table
    the arm    where the row's content already fills the pitch, declare the SHORT rung so the
               content lands the row exactly on the pitch (320: declared 255, laid 14.0 not 15.0)
    built      engine e5bfc6a4e8eff9a6, 100 of 244 word/document.xml moved
    LO         clean 70 -> 54   (16 documents lost every-check, 0 gained, 22 scored worse, 5 better)
    Google     25 of the 100 moved documents measured: 0 gained a check, 1 lost one
    verdict    REFUTED, reverted, corpus reconverted, `regress.py --check` PASS

The reason is structural and it is the finding: **Google lays max(staircase(declaration), content)
and LibreOffice lays max(declaration, content)**. For a pitch that is not a staircase member there is
no declaration that both renderers lay at the pitch, so this arm trades the LO leg for nothing in
Google. Written up in
`FINDINGS/23DEC-THE-CONTENT-FLOOR-RUNG-IS-REFUTED-BY-THE-LO-LEG-23DEC-fixer.md`; recorded as attempt
1 of 10 in `ATTEMPTS.json`.

## Why nothing landed

The one patch in hand was measured and refuted before it could land - 16 LO-clean documents is a
regression, and no document may get worse. The tree is at HEAD, the store is at HEAD's rows, and the
two counts above are the numbers the run started with. No document became clean this run; one frozen
row moved from *no attempt record* to *attempted and refuted*, which is the only way that row can
close short of landing.

## Subagents

**None deployed.** The slot went into one full attempt (build, 244-document conversion, 244
LibreOffice measurements, 25 Google exports) and then into a rebase conflict caused by a second
fixer run writing to the same branch. With no second question worth a subagent and no unresolved
blocker, `BLOCKERS.md` carries the row that says so.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-23 15:18** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **235** (96.3%) |
| Failing at least one check | **9** |
| Moved since the last commit | **0** improved, 5 worse |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 15:00 → running · 18 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 44 |
| Longest silence | **8.8 min** — from 15:04:22, after `claimed, gathering work` |
| Silences over 2 min | 1 |
| Time with no tool call | **8 min of 16 = 52%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `###########` |
| measure or build - a conversion, screen or compile writes no beacon | **6 min** | `#########` |
| record - attempt, handoff, class rows | **1 min** | `##` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 158. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 158 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
