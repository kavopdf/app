# Relay/fixer run, 10 Dec 2026

**10 Dec 2026 · slot 11:22 -> 11:40 IST · 17 min**


## The two numbers the user asked for

**Google page-count refusals: 60 at the start, 60 at the end. I did not lower it.**

`gverify.py --report`, on engine `7691733082f4f389`, unchanged either side of this run:

    244 verified | 10 pass every check offered | 174 fail at least one | 60 refused (page count)

Google clean is **10 of 244**. It was 60 refused when I claimed the slot and 60 when I release it.

## What I did

Row 1 of the queue was a regression row, and HARD RULE 0 says no regression row while anything is
refused, so the work was the first `[page-count]` row:
`page-count:30_mixed_font_sizes_one_baseline_txtpos` - source 1 page, Google 2, LibreOffice 1,
`share5 7.13`, `max_pt 4.8`. Its second sheet carries **11 words and 1 drawing**: the 11 words are
the page footer, written as a body paragraph with `w:before="4414"` (220.7 pt).

**Attempts: 2. Rows closed: 0. Patches in hand: 1, not applied.**

### Attempt 1 - the folded top margin (9 arms, measured through Drive)

The engine moves page one's first `w:before` into `w:pgMar/@w:top` (`foldTopGapIntoMargin`), on the
recorded premise that *"Google Docs does not charge a w:before on the first paragraph"*. I tested
the premise instead of reading it. Same file, one number different:

    pgMar top=0, p0 before=0     -> Google puts the first line at y=2.43
    pgMar top=0, p0 before=995   -> Google puts the same line at y=52.18

**Google charges it.** The fold bought nothing and cost the page 49.75 pt of the only box Google
paginates in - the text area is 792.15 pt of an 842 pt sheet with the gap in the margin, and the
whole 842 with the gap on the paragraph, which is the box the source PDF used. 52 of the 60
refused documents carry a folded top margin.

Built it, converted seven refused documents with it, measured every one through Drive:

    30_mixed, eq-matrix-05, 406_passport_mrz_page, script-devanagari-heavy-08,
    76_devanagari_table, 80_gstin_pan_cin_ifsc_table, 52_one_cm_margin_wide_body
    -> 0 of 7 stopped refusing. All still 2 pages.

So it is necessary and not sufficient, and I did not land it. `regress.py --check` refused it
anyway, for two reasons that are both correct: the LibreOffice leg is BLIND on a new engine, and
`GOOGLE-SAFE-MARK.json` bans `w:before-first-para` on 6 documents - a ban that rests on the premise
the measurement above falsifies.

### Attempt 2 - giving the last gap back (closes 2 of the 7)

Same bytes plus the last body paragraph's `w:before` reduced. On `30_mixed` I measured the exact
threshold as an arm ladder: **a 10 pt shave still refuses, a 15 pt shave is 1 page** (footer lands
at 828.63 of 842). On the others:

    script-devanagari-heavy-08   358 twips given up (17.9 pt)   2 pages -> 1 PAGE
    76_devanagari_table          400 twips of a 517 gap          still 2 pages
    eq-matrix-05, 80_gstin_pan_cin_ifsc_table   last gap already 0, nothing to give

So two of the seven - `script-devanagari-heavy-08` and `30_mixed` - are closable today with
fold-removal plus a last-gap shave, both proven in Google. The other five are not closable this
way: their overrun is accumulated line height, not one gap.

## Why nothing landed

The shave moves the last line up in LibreOffice as well (`30_mixed`: footer y 797.7 -> 787.7,
`max_pt` 4.8 -> ~20). That is the sanctioned trade for a page-count document, but only while the
document is *still recorded as refused* in `benchmarks/gverify/`. Landing it honestly means
re-measuring Google for every document the change touches - 60 documents, 180 Drive calls - and
this run could not make them. Landing it on the stale verdicts is exactly what `6fc88ecea` did and
what `7fe79a039` had to revert.

## What is in the repository, and what is on a branch

    FINDINGS/10DEC-TOPGAP-IS-49PT-OF-GOOGLES-BOX-BUT-NOT-ENOUGH-7-ARMS-relay.md
    FINDINGS/10DEC-TOPGAP-NOT-A-MARGIN.patch     <- the engine change, not applied
    commit 343f3b54d, pushed to main

A branch `fixer/10dec-topgap-not-a-margin` was pushed and then removed: the post-commit gate undoes
an engine commit without a re-measured table and it is right to, so the branch would have carried a
commit that reads as landed. The `.patch` file is the honest artefact - `git apply` reproduces
every arm above.

## What remains, in the order I would take it

1. **The residual, and it has a name.** `DocxWriter.spacingTw()` sums `w:line` as twips. For
   `w:lineRule="auto"` it is a multiple, not a height: `w:line="240"` on a 26 pt heading is ~30 pt
   of box and the sum charges 12 pt. Recomputed at 1.17 em per auto line the same page measures
   17604 twips against the 16071 the engine charges itself and the ~17000 Google lays - which is
   why `overTw` prints -705 on a page Google refuses. That is the next measurement, and it is the
   lever for the five documents a gap-shave cannot reach.
2. **Re-measure Google for the 60 refused documents with fold-removal + last-gap shave applied.**
   Two are already proven; the population is unknown and it is the only way to land either change
   without repeating the 08 Dec mistake.
3. **`GOOGLE-SAFE-MARK.json` still bans `w:before-first-para`** on the falsified premise. That ban
   should be re-argued with arm C against arm B, not inherited.

## Honest limits of this run

* 60 refusals in, 60 out. No document became clean.
* 9 Google measurements, all on documents that stay refused except one; the sample is 7 of 60.
* The second attempt could not be keyed in `ATTEMPTS.json` or `skip.py`: both refuse a class name
  that is not among the rows the gate is currently waiting on (58 rows), and
  `script-devanagari-heavy-08` is not one of them. Its measurement lives in the finding.
* The corpus was not re-converted after the engine change, so no LibreOffice number moved and
  none is claimed.

Run time: 23 minutes, 11:19 to 11:42 IST. Slot released.


---

# P2W Fixer - Run Report

**10 Dec 2026 · slot 11:22 → 11:40 IST · 17 min**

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
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 11:35 | **lead** | 0/None | ROW page-count:30_mixed_font_sizes_one_baseline_txtpos. Fold the top gap into the first paragraph's w:before instead of into w:pgMar/@w:top: Google DOES charge a first-paragraph before (before=0 -> y= |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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
>
>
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
>
> Accounts share 15% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **1.2 h ago** |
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
| Slot window | 11:22 → 11:40 · 17 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 73 |
| Longest silence | **9.7 min** — from 11:23:00, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **9 min of 17 = 54%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **6 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **9 min** | `#############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 276 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
