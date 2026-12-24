# P2W Fixer - Run Report

**24 Dec 2026 · slot 13:24 → running IST · 32 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 140 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **74** on the engine in the tree, **74** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **44** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 123 documents |

## Progress

| Check-instances passing | **9771** of 10592 (92.2%) on 243 documents |
| Check-instances still failing | **821** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 28 were scored on the full 47-check set; the other 28 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries defeA-05, defeB-06 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       28 clean of 211 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       28 clean of 212 scored in Google;  240 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Queued for re-measure | gverify: 1 row(s) on an older engine, queued for re-measure (243 current: 243 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-23T01:03:17 (31 h ago); gate watermark: 20 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.72%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `defect-group:header-footer` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 13:51 | **reverted** | 0/30 | ATTEMPT 1 (24 Dec, this run) - THE FOOTERGAP SHAVE LIFTS THE FOOT LINE OUT OF THE BAND, AND THE BAND CAP CLEARS PAGE 1 BUT NOT PAGE 2. Before: Google export of the tree's own build of balance-sheet-and-profit-loss (/scratch/work/exp/bsp-measure-24dec.pdf) - page 1 content ends 640.8 pt of 842 (sourc |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
>
>
> Nothing moved because the one arm that DID move something was refused by the second gate.
> The flow-text arm (-Dp2w.flowBox, DocxWriter.anchorBox -> flowFromBox) made
> 20_numbered_list_separate_column_txtpos clean in Google AND LibreOffice (36/42 -> 42/42) and
> lifted admit-card 42/47 -> 43/47, with no Google regression on any of the 5 documents it touched.
> It also cost admit-card one LibreOffice check (46/47 -> 45/47, 59_shape_anchor newly failing), and
> a document that gets worse is not landed. The same measurement refuted the arm as the colour
> row's fix at all: only 1 of the 34 Google-only 13_text_colours failures is written through
> anchorBox; the coloured stamp text goes out through anchorAt()/frameOf().
>
>
>
>
> Accounts share 6% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-24 13:31** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-05` | census of the 30 documents failing 44_header_footer: | 13:56 | 13:56 | not recorded |
| `defeB-06` | does the DocxWriter model carry the continuation-pag | 13:56 | 13:56 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 13:24 → running · 32 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 51 |
| Longest silence | **15.0 min** — from 13:36:43, after `Stage B: header-footer frozen row, measuring the foot gap mechanism` |
| Silences over 2 min | 3 |
| Time with no tool call | **23 min of 31 = 73%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **9 min** | `#######` |
| fix - diagnose and change the engine | **15 min** | `###########` |
| measure or build - a conversion, screen or compile writes no beacon | **5 min** | `####` |
| record - attempt, handoff, class rows | **0 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 154. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 154 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run


## This run's own account - Stage B, `defect-group:header-footer` attempt 1 (reverted)

**STAGE B.** Refusal counts, read from the store this run: **Google 0 of 243 refused (page count),
LibreOffice 0 of 244** - Stage A is clear, so the work is the frozen snapshot, not a new class.
Google clean **28**, LibreOffice clean **74** (both on the engine in the tree, f909929be1cbc03c).

- **Frozen snapshot: 68 frozen, 20 still open, 0 undecided** - was 1 undecided when this run
  claimed (`defect-group:header-footer` carried no attempt record and blocked `classpick.py` with
  PENDING FIRST). It now carries attempt 1 and is decided.
- **Row worked: `defect-group:header-footer`, attempt 1 of 6. Outcome reverted, 0 of 30 documents
  moved. No row closed.**
- **Two sub-agents deployed** (read-only, both recorded): `defeA-05` censused the 30 documents
  failing `44_header_footer` - 13 single-page, 17 multi-page, and the 6 nearest-clean ones are all
  multi-page, so `footPart()`'s single-page guard reaches at most 13 of the 30; `defeB-06` read the
  engine for the continuation-page top gap and found the model carries it only as a local in four
  writers (`DocxWriter.java:7207-7218`, `:7288-7297`, `:6194-6201`, `:6245-6251`, `:6799-6807`), with
  `foldTopGapIntoMargin` single-page only (`:3549-3550`).

### What was measured (Google, one Drive round trip per variant, exports kept in /scratch/work/exp/)

| variant | Google pages | page 1 content ends | 44_header_footer |
|---|---|---|---|
| HEAD build | 2 (matches source) | 640.8 of 842 | FAIL - 4 of 8 repeating band lines lost |
| shave removed (byte arm) | 3, empty page 2 | 840.8 | REFUSED |
| page 1 capped, page 2 unshaved (byte arm) | 2 | 793.8 | PASS |
| engine band cap (31 docx changed) | 2 | 782.0 | FAIL - only the 2 page-2 lines lost |

The mechanism: the FOOTERGAP arm gives the whole `cellGrowTw` (4000 tw) out of the foot band's
placement gap and Google lays the foot line at 635.8 instead of 811.4 (frac 0.75). The engine change
capped the shave at `footBottomPt - 0.90*pageBudgetTw`; it cleared page 1 and not page 2 because
`ctx.footBottomPt` is 816.46625 on both pages while Google lays the continuation page 17 pt higher.
Reverted: it does not close the row and leaves 31 documents on an unmeasured engine. Corpus
reconverted at HEAD (f909929be1cbc03c), `regress.py --check` PASS.

Finding: `FINDINGS/defect-group:header-footer-24DEC-THE-SHAVE-LIFTS-THE-FOOT-OUT-OF-THE-BAND-24DEC-fixer.md`.
Next attempt on this row: the same cap plus the continuation-page top gap (17 pt here).
