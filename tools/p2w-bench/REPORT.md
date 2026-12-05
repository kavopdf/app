# Fixer report - 2026-12-05 23:54

```
# P2W Fixer - Run Report

**06 Dec 2026 · slot 23:54 → running IST · 9 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **71** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **9671** of 10283 (94.0%) on 236 documents |
| Check-instances still failing | **612** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  219 clean of 236 in txt vs the stores say: ['today       71 clean of 236 scored in Google;  221 clean of 236 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **47** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.01%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **34** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (59 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> The queue's #3 (drawn marks) was built, compiled and converted over all 244 documents, and it works:
> 2 .txt files change, both of them improvements (391_survey_questionnaire_grid goes from 0 of 8
> answers to 8 of 8 at their own columns; 318_court_summons_form gains one genuine tick), 0 documents
> regress, 0 .docx bytes move, and row integrity, t02, t13, t08 and pushed cells are identical on 244
> of 244. The first build was wrong on three documents - QR modules on gst-invoice-with-qr-code and
> mobile-bill, a signature seal on insurance-policy-schedule - and the second build kills all three
> with two discriminators (a mark must be a stroke, not a square; a box must stand alone), measured.
>
> Nothing was kept because `regress.py --check` refuses it on exactly one check: t12_word_invention
> fires on the two documents, because t12's source side is the page's TEXT LAYER and a tick has no
> text. A carve-out was written and measured - forgive a surplus X up to the number of small
> non-square paths the source drew - and it forgave nothing: `fitz page.get_drawings()` returns 0 such
> paths on 391_survey, because the ticks live in a form XObject the drawing walk does not enter, while
> the engine's own Rules.smallPaths sees 81 drawings on that page. That zero is the whole reason this
> attempt is a finding and not a commit, and it is the first number the next attempt needs.
>
> The column fix was deliberately not re-opened: the run before this one had already converted the
> shipped patch over the full 244 and measured its 10 regressions, and its finding names the sixth
> defect it needs (a line spanning the gutter belongs to neither column). Re-deriving that would have
> spent the slot on a question that already has a number.
>
>
>
>
> The queue's first item was to land a patch that was already written and measured on a 30-document
> slice. Applied to HEAD and converted over all 244, that patch regresses 10 documents. The slice hid
> them because the ten are exactly the pages whose header or footer is a full-width line: the reorder
> classifies a line by its start x, so "Page 1" on 61_two_col_abstract_spanning and
> "VOL. 41, NO. 2, PP. 118-131, 2026" on journal-2col-with-footnotes get pulled out of the header and
> into the right column, and the row they belonged to comes apart.
>
> The guarded version fixes that - the page's two extreme baselines stay on the left - and takes the
> count from 10 to 8. It does not take it to 0. What is left is three named shapes with a number each:
> a three-column page (63 is right=24 left=21, 17 is right=20 left=22, and journal-2col is 14/60, so
> the count ratio does not separate them), a pleading whose left margin is line numbers (page 2,
> gutter=73, gutter-minX=25 pt against 224 pt on journal), and the t08 population drops that follow
> from a reorder separating a label from the value it was drawn against.
>
> Nothing was kept because the gate is the gate. What the run produced instead is the measurement the
> patch was missing, and the exact guard each remaining regression needs.
>
>
> The queue's first item is the 18_displacement family, worth 52.9 clean documents by `classpick.py --leverage` and
> carrying 25 documents that fail **nothing else**. The 04 Dec finding left exactly one construct open: a per-row
> ramp that tracks the running laid height against the page's own cumulative row edges. I built it.
>
> It fires on one document in five. Four of the five pitch-bound documents I converted - marksheet-university-
> consolidated (21 rows), 72_bank_statement_no_rules_right_amounts (18), 342_packing_list (5), bus-timetable-
> station-left-times-right (33) - came out **byte-identical** in their w:trHeight sequence, because the lower
> rung is refused by the row's own line box (`decl >= rowLineTw`) and a shorten-only construct cannot fire on a
> row whose text is already as tall as its pitch. On those tables the excess lives in the cell's `w:line`, not
> in `w:trHeight`.
>
> On the one document it moved, Google refused it outright: two-tables-stacked-with-no-gap went from **5 runs out
> of tolerance to 25**, budget 4, with the same engine and the same source PDF, both arms uploaded and exported
> through Drive in this slot. The control read 5/4, med_dy -1.2; the ramp read 25/4, med_dy -2.2.
>
> That last number is the finding. **The control's med_dy is already negative: the engine's rows on that document
> sit 1.2 pt too HIGH.** Every construct in this lineage - the 10-twip rung, the 5-twip excess charge, the ±100
> twip box arms, this ramp - is a shortening construct, and shortening a table that is already high can only move
> it further from the page. The 04 Dec finding's premise ("the ten tall rows are 0.58 pt each too tall") is true
> of `table-with-no-header-row` and is not a property of the class. The sign is per document and it is readable
> before anything is written: `writtenRowsTw` against the page's own table extent. That subtraction is the input
> every arm so far has been missing, and it is written down with its acceptance test in
> `FINDINGS/18-RAMP-IS-REFUTED-AND-THE-DRIFT-HAS-A-SIGN-05DEC-relay.md`.
>
> The engine is reverted and rebuilt to the tree's own code; the corpus and the published tables are untouched;
> `regress.py --check` PASS.
>
> Accounts share 11% of their significant words - a different account (the cut is 50%).
>
> Accounts share 13% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **27 min ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **221** (93.6%) |
| Failing at least one check | **15** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t07_symbol_counts` - 12 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 23:54 → running · 9 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 26 |
| Longest silence | **2.9 min** — from 23:54:41, after `claimed, reading master handoff` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `#######` |
| build - compiling the engine | **7 min** | `###############` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 112 item(s) you can close - run pending.py and take them in its order before the class below. gate: give GOOGLE-SAFE-MARK.json per-document carrier counts, then attribute the +51 w:drawing / +44 w:before-any / +9 w:spacing-letter that three PdfToWord commits (5f025c38, f4fc9555, 2f2def0e) added after the 04 Dec mark - no commit can pass until it is attributed or fixed

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
