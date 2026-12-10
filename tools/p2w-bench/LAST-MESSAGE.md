# P2W Fixer - Run Report

**10 Dec 2026 · slot 10:06 → running IST · 54 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **10** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 33 documents |
| 3 or more | 107 documents |

## Progress

| Check-instances passing | **7364** of 8014 (91.9%) on 184 documents |
| Check-instances still failing | **650** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **10** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 10 were scored on the full 47-check set; the other 10 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **42** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.45%** — mean 6.71 → 14.67 |
| Regressions | **131** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **10** of the **184** re-measured on this engine - **0** of the 184 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 12 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **60** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> Hard rule 0 held the whole run on `[page-count]` rows because `refused` never reached zero (60 of 244
> on the tree engine). No engine patch was in hand: the 10 Dec `keepauto` + 400-twip reserve lever is
> already in the tree and its `.patch` no longer applies, so hard rule 1 had nothing to commit.
>
> The one row worked, `page-count:mutual-fund-statement`, turned out not to be a defect at all. Its
> refusal record was measured on engine `1adc038aedfa2e32`; the engine in the tree is
> `7691733082f4f389`, and on that engine the document renders **2 of 2 pages in Google** (upload, copy
> as a Google Doc, export the PDF, count). `gverify --collect` stored it at 42/47, status ok. So the
> row closed by measurement, and the queue's page-count rows are partly stale records from an older
> engine - 98 of the 278 pending rows are blocked on exactly that kind of measurement.
>
> The remaining single-sheet refusals were sampled: `300_prescription_rx` is `pages 2, want 1` and its
> last flow paragraph is `w:before="0" w:line="1" lineRule="exact"` with 43 anchored drawings - the
> footer-gap family the `keepauto` lever closes does not apply. The anchor carrier is the next
> construct to attack.

### The run before this one said

>
>
>
>
>
>
> Nothing was parked this run: the page-count lever landed and 7 of 9 documents re-measured in Google
> left the refused class. What did NOT move is the row's own document and the corpus-wide refusal count,
> and both for the same reason - measurement, not engineering.
>
> `01_stamp_rotated_15deg_upright` is a stamp at `want 1 got 2` with 34/42 and it is not one of the 40
> documents this patch moves. The lever rewrites a page whose flow Google overflows into the auto
> construct; a stamp's surplus page carries a drawing, not a line of text, so the construct does not
> reach it. Ten of the 121 refusals are stamps and they need their own lever.
>
> The corpus refusal count is still 121 because only 9 of the 40 have been re-measured in Google. Each
> document is a real Drive round trip - stage, upload, create as a Google Doc, export PDF, collect - and
> five tool calls per document is the floor, not an inefficiency to optimise away. The remaining 31 are
> the next run's work and should take the class from 121 to about 75.
>
> The gate refused the commit for a reason that had nothing to do with this change: `RANKING.csv` does
> not describe the tree. It matches on 94 of 243 documents and 55 of the 136 that differ cross the frozen
> debt level. Two independent runs measured that today. The 55 the gate refuses are disjoint from the 40
> this patch changes, so the answer was a justification per document - the sanctioned path in
> DEBT-JUSTIFIED.json - and not a revert, which would have left 55 refusals standing and fixed nothing.

Accounts share 15% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **1.4 h ago** |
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
| Slot window | 10:06 → running · 54 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 27 |
| Longest silence | **7.5 min** — from 10:51:41, after `classifier claimed the slot` |
| Silences over 2 min | 1 |
| Time with no tool call | **7 min of 9 = 82%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **1 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **7 min** | `##################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 278 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*


## This run's page-count work, in its own words

Hard rule 0 held all run: `refused` was 60 of 244 on the tree engine, so only `[page-count]` rows
were touched. No engine patch was in hand - the 10 Dec `keepauto` + 400-twip reserve lever is already
in the tree (`DocxWriter.java:1514-1704`) and its `.patch` no longer applies - so hard rule 1 had
nothing to land, and nothing was committed to the engine.

**Rows closed: 1.** `[page-count] mutual-fund-statement` carried `pages 3, want 2` measured on engine
`1adc038aedfa2e32`, which is not the engine in the tree. Re-measured through Google on
`7691733082f4f389`:

| variant | Google pages | LibreOffice pages |
|:--|--:|--:|
| tree engine | **2** (want 2) | 2 |
| same bytes, footer `w:before` 5947 -> 4498 | 2 | - |

`gverify --collect` stored it `GOOGLE 42/47`, status ok. The row is stale, not refused.

**Attempts: 0 of the five-part kind; 1 hypothesis refuted by inspection.** `300_prescription_rx`
(`pages 2, want 1`) has `w:before="0" w:line="1" lineRule="exact"` on its last flow paragraph and 43
anchored drawings - there is no footer gap to shave, so the footer-gap family does not reach it. No
build was made, so no attempt is claimed.

**Skipped: 0.** `skip.py --attempt page-count:mutual-fund-statement` was refused because `--collect`
had already removed the row from the queue - correct for a row that closed by measurement.

**Committed and pushed:** `644126b8e`, the finding
`10DEC-PAGE-COUNT-ROW-147-IS-STALE-RE-MEASURED-2-OF-2-IN-GOOGLE-fixer.md`. `regress.py --check`
PASS on both legs; the txt gate's failure is the stale `txt-gate/baseline.json` (05 Dec, no engine
stamp) and cannot come from a JSON record.
