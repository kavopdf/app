# P2W Fixer - Run Report

**21 Dec 2026 · slot 20:12 → running IST · 59 min**

> **415_inline_images** fixed — 89.04 → 0.00. Corpus ratchet clean across 244 documents.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Clean across **all** engines | **21** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **70** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 49 documents |
| 3 or more | 127 documents |

## Stage, and the two numbers that decide it

| | |
|---|---:|
| Google refused (page count) | **0 of 244** |
| LibreOffice refused (page count) | **0 of 244** |
| So the stage | **B - the pending list is the work.** Stage A is met on both renderers. |

## What this run did, and it is not a document

The previous run left one instruction first on its list: **the docx leg of the commit gate cannot see
an engine change, and a gate that cannot see a change is why every attempt this pipeline makes is
unlandable.** That was the work.

`regress.py --check` compares `RANKING.csv` against HEAD's `RANKING.csv`. A build does not rewrite
`RANKING.csv`, so for a document whose bytes the commit moved and nobody re-measured, every clause
compared the store with itself - and "did the store get worse" answers no. The Google leg already
refused to be silent about this; the docx leg had no equivalent.

Measured on one tree, one build, one pod, one minute - rowgap post-pass on, corpus rebuilt, **61 of
244** documents' `word/document.xml` moved:

| gate | verdict on that tree |
|---|---|
| the pre-fix gate (`git show ff22407d1:tools/p2w-bench/regress.py`) | **PASS** - "docx: no document got worse, and no new one joined the debt" |
| this run's gate | **REFUSED**, exit 1, naming **61** documents |
| this run's gate, rowgap reverted, corpus rebuilt | **PASS** in 2.7 s, `moved_vs_head()` 0 of 244 |

The clause: a document this build MOVED, whose stored Google verdict names a different
`word/document.xml`, has no measurement - so the gate has no number for it and may not print "no
document got worse" about it. It fires only when the working tree differs from HEAD in something the
conversion actually reads (the engine sources, `benchmarks/p2w.py`, and the five post-pass modules), so
a plain rebuild on a fresh pod is not refused, and it costs nothing: `--check` was 2.7 s before and is
2.7 s after.

Two populations were tried first and both measured wrong, which is why the third is a scan of
`word/document.xml` against HEAD's own manifest:

* `benchmarks/DOCX-CHANGED.json`'s todo list - refused on a population of **1** while the change had
  moved **61**, because `corpus-changed.py --record` had refused to rewrite the list. A gate whose
  population comes from a file a run can forget to write is the same disease as a number that does not
  describe the thing it is printed against.
* whole-file sha256 of the `.docx` - **244 of 244** "moved" on a plain rebuild, because the manifest
  holds `document.xml` and the zip carries per-entry timestamps. A hash that moves when nothing did
  cannot separate a change from a rebuild.

**Landed:** `0582fb299` and its narrowed form `d3fa5d2e4`, plus the `report.py` fix and the store-writer
fix below, all pushed to main. Four attempts recorded in `ATTEMPTS.json`: three instrument fixes, and
a re-measure of `table-across-page-break-repeated-header`'s LibreOffice leg on the bytes this build
emits (45/47 before and after, failing the same two checks - the row was written by a build that no
longer exists, not mis-scored).
Written up in `FINDINGS/21DEC-THE-DOCX-LEG-NOW-REFUSES-A-CHANGE-IT-CANNOT-SEE-21DEC-relay.md`.

## The disagreement in this run's own report, and the fix

The user, 21 Dec: "khud ke reports me jo disagreement hota hai usko hamesha verify karke fix kare".
This run's report printed **63** documents clean in LibreOffice on the engine in the tree while
`gverify.py --matrix` printed **70 of 244** and said every pair was measured on that engine. Two files,
one number, seven apart.

Checked from the file, not from the other number: all **244** rows in `benchmarks/gverify-lo/` carry
`name: ""`, and `report.py` passed that empty string to the byte test, which then could not find the
built `.docx`, fell back to the engine stamp, and counted seven clean rows stamped
`7cef7b3b4a2da27c` as "on another engine" - though their `word/document.xml` is exactly what this build
emits. Fixed by reading the document's name from the FILENAME, which is how every other reader in this
pipeline finds it. Before: 63 on the tree engine. After: **70**, agreeing with `gverify.py --matrix`.

## Two agents, and both came back with an answer that changes the next run

| angle | answer |
|---|---|
| the source row pitch for the 47 one-check documents, measured from the PDFs | **The declared `w:trHeight` never overshoots the source pitch.** 0 overshoot, 26 undershoot by 0.4-0.9 pt, 9 exact. What overshoots is the WRITER's own `laidTw(d) = (round(d/15)+1)*15`, which lands 24 of the 35 tables at or above the pitch - but that does **not** explain the class: Pearson r = -0.21 against `med_dy`, five documents predict zero drift and still fail, five predict negative drift and are +11 to +31 pt, and 31 of the 47 also fail `18_displacement` in LibreOffice where no staircase exists. `FINDINGS/21DEC-ROW-HEIGHT-NEVER-OVERSHOOTS-THE-SOURCE-PITCH-MEASURED-47-21DEC-explore-6W8WYNMFV09VFV8XHVVGVB6JK6.md` |
| every reader that takes a document's name from a JSON field | **The root cause of this run's own report bug, in one line:** `verify_google.py:7077` stamps `res["document"]` and never `res["name"]`, and `gverify.py`'s `collect_lo` writes that record as the LibreOffice store row - so 244 of 244 LO rows carry `document` and 0 carry `name`, while the Google half escapes because `gverify.py:776` re-wraps it with a `name`. 14 sites read a name from a field; 13 already fall back to the filename, and `report.py:2198` was the one that did not. `FINDINGS/21DEC-THE-LO-STORE-HAS-NO-NAME-FIELD-AND-ONE-READER-DIED-ON-IT-21DEC-explore-5PG5FY0T7Y9BE8AFDQ08K21FD8.md` |

## Pending, and what remains

| | |
|---|---:|
| Pending rows | **178** (188 when the run started; the 10 that left were closed by the Google re-measurement that landed as `ff22407d1`, not by this run) |
| Rows closed by this run | **0** |
| 1 check from clean | **47** documents, and 47 of them fail only `18_displacement` |

1. **`18_displacement`** fails 215 of 244 documents and 47 fail nothing else - 21 clean becomes 68 if it
   is ever fixed. Both live routes are closed by measurement: the rung is a per-renderer trade
   (`21DEC-THE-RUNG-IS-A-PER-RENDERER-TRADE`), and the rowgap arm makes 25 of the 61 it moves worse
   (`21DEC-THE-ROWGAP-ARM-WORSENS-25-DOCUMENTS`). The next route must not move a table's start gap; the
   finding names the row height and a MEASURED page pitch as the search space for 35 of the 47.
2. **`table-across-page-break-repeated-header`** is the one document on a clean tree whose stored verdict
   names bytes no build emits (`20c50434`; HEAD's manifest and this build both say `d677f6a8`). It needs
   a real Google render. The new clause names it and does not refuse it, because it did not move in this
   tree - that distinction is the difference between a gate and a wedge.
3. **178 pending rows**, in `pending.py`'s order, then Stage C to 243 of 244 on both renderers.

## Run window, and the clock that understates it

Claimed 20:12 IST, released 23:57 IST - **about 3 h 45 m**. The `Slot window` row above reads 57 min
because `round.py` restamps the start when it inherits a dead record; that is
`FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`, still open, and it is why the
number on the row and the number in this sentence disagree. The true window is this one.

## Progress

| Check-instances passing | **9785** of 10637 (92.0%) on 244 documents |
| Check-instances still failing | **852** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries the source row p, every reader tha - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 155 restamped row(s): 155 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-18T08:55:19 (79 h ago); gate watermark: 25 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 4 attempt(s), 3 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 20:41 | **kept** | 0/None | INSTRUMENT FIX, not a class attempt - attempt 1. regress.py --check printed PASS on a commit that moved 62 documents' word/document.xml and was not measured on them; every clause compares two stored numbers and for those documents both numbers are the same number. The docx leg now refuses: a built . |
| 21:08 | **kept** | 0/None | INSTRUMENT FIX, not a class attempt. report.py read a document's name from the row's `name` field to run the byte test on the LibreOffice store; all 244 rows in benchmarks/gverify-lo/ carry `name: ""` (the writer stamps `document` instead), so the byte test never ran, the code fell back to the engin |
| 21:09 | **kept** | 0/None | INSTRUMENT FIX, the ROOT CAUSE of the report bug this run fixed at the reader. verify_google.py stamped res['document'] and never res['name'], and gverify.py collect_lo writes that dict as the LibreOffice store row - so 244 of 244 LO rows carried `document` and 0 carried `name`, while the Google hal |
| 21:10 | **measured** | 0/None | The one document on a clean tree whose stored verdict names bytes no build emits (Google row docxml 20c50434; HEAD's manifest and this build both say d677f6a8). Re-measured the LibreOffice leg on the current bytes: 45/47 before and after, failing 18_displacement and 44_header_footer - the verdict is |

## Why nothing moved, in this run's own words

> Nothing moved in the clean count because nothing this run touched a document, and that was the
> decision, not an accident. Both refusal counts read 0 on both renderers, so the stage was B and the
> work was the pending list - and the first item the previous run left was not a pending row at all: the
> docx leg of the commit gate could not see an engine change, so every attempt this pipeline makes was
> unlandable whatever it did.
>
> Measured on one tree, one build, one pod: with the rowgap post-pass on, 61 of 244 documents moved and
> the pre-fix gate printed PASS. With this run's gate on the same tree it refuses and names 61. That is
> the whole delivery. It buys no document today and it is worth a slot because the next attempt on
> 18_displacement will now be refused if it lands unmeasured documents instead of passing on a table
> that compared the store with itself.
>
> The class itself was not attempted, on purpose: 18_displacement's two live routes are both closed by
> measurement, not by opinion - the rung is a per-renderer trade, and the rowgap arm makes 25 of the 61
> it moves worse. Re-running either would have burned the slot and produced the same table.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-21 20:35** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `the source row pitch for the 47 one-check documents` |  | - | - | not recorded |
| `every reader that takes a document name from a JSON field` |  | - | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 20:12 → running · 59 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 5 |
| Longest silence | **18.1 min** — from 20:33:28, after `heartbeat from a run that does not hold fixer: gverify: staging the la` |
| Silences over 2 min | 2 |
| Time with no tool call | **34 min of 34 = 99%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **31 min** | `####################` |
| other - not attributed to a tool | **2 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `heartbeat from a run that does not hold fixer: gverify: staging the last Google documents`
- `relay: gate fix landed and pushed, writing the report`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 177. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 177 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
