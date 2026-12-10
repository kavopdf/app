# P2W FIXER — 10 DEC 2026

**slot 06:58 -> 07:22 IST · 24 min.** 5 commits, none of them engine source: this run measured, it did not patch.

> **The clean count in Google is still 0.** On the engine in the tree, 23 documents have now been measured in Google and **none of them passes every check**. Refused: **16 on this engine and 98 still on the previous one — 114 in total, the same 114 as when the slot was claimed.** That is the number the user's rule is about, and this run did not lower it. What it did was prove 14 of those 114 are real on the current engine, and then prove the cause with an arm that turns four of them into one-page documents.

## Progress

| Check-instances passing | **308** of 324 (95.1%) on 7 documents |
| Check-instances still failing | **16** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **10** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 10 were scored on the full 47-check set; the other 10 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **40** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-127.22%** — mean 6.71 → 15.26 |
| Regressions | **132** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **7** re-measured on this engine - **123** of the 130 scored are still on an older engine, and **10** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **3** run(s) for the 123 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 12 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **114** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **28** — improved, not fixed |
| Classes solved | 0 of 33 clear — 33 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `-` by hand instead |
| Committed | **29** files in 4 commit(s) from `688e82b` — ...ABLE-ROW-HEIGHT-16-OF-16-STILL-REFUSED-fixer.md, .cursor, 01_stamp_rotated_15deg_upright.json, 02_stamp_rotated_15deg_upleft.json, 03_stamp_vertical_90deg.json, 04_stamp_180deg_upside_down.json, 06_rect_paid_stamp_red |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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

## Patches

**None in hand at the start, none landed, none reverted.** HARD RULE 0 was in force from the first command to the last: the gate read `refused 2` at claim time, so no regression row, no defect group, no txt work and no new class was touched. `python3 tools/p2w-bench/regress.py --check` ran at every commit and printed **PASS - nothing got worse in both formats, and the table matches this engine.** The commits carry measurement records, two findings and run state — 15 gverify records, one finding file with both arms, and the report.

## Rows

| | |
|---|---|
| pending.py at claim | 283, of which 114 are `[page-count]` |
| pending.py at the end | 283, of which 114 are `[page-count]` |
| rows closed this run | **0** |
| real attempts made | **0** |
| skipped | **0** |
| rows measured | **15 page-count rows** |

A real attempt needs a change in the tree, and no change was made — reading, probing and measuring are not attempts and this run will not count them as any. The 15 rows stay open because their documents still refuse. They moved from "refused on an engine this tree no longer contains" to "refused on this engine": a worse-looking number and a truer one.

## What the run measured: 15 documents, 15 refusals, one shape

Every one went through the real loop on the engine in the tree — upload, convert to a Google Doc, export Google's own PDF, run the 42 checks — and every one came back at the wrong page count, with the footer line and its rule alone on a fresh sheet:

```
07_stamp_over_table                 2 vs 1   page 2: 10 words,  1 drawing, 18 images
08_two_overlapping_stamps           2 vs 1   page 2: 11 words,  1 drawing
14_stamp_chars_positioned_td        2 vs 1   page 2: 11 words,  1 drawing,  2 images
01_stamp_rotated_15deg_upright      2 vs 1   page 2: 16 words,  1 drawing
30_mixed_font_sizes_one_baseline    2 vs 1   page 2: 11 words,  1 drawing
13_stamp_non_english                2 vs 1   page 2: 11 words,  1 drawing
02_stamp_rotated_15deg_upleft       2 vs 1   page 2: 13 words,  1 drawing
04_stamp_180deg_upside_down         2 vs 1   page 2: 13 words,  1 drawing
16_right_aligned_amounts_txtpos     2 vs 1   page 2: 15 words,  1 drawing
17_three_column_widths_txtpos       2 vs 1   page 2: 15 words,  1 drawing
06_rect_paid_stamp_red_transparent  2 vs 1   page 2: 14 words,  1 drawing
325_demat_holdings_statement        2 vs 1   page 2: 19 words,  1 drawing
03_stamp_vertical_90deg             2 vs 1   page 2: 18 words,  1 drawing
21_form_labels_x60_values_x300      2 vs 1   page 2: 17 words,  1 drawing
mutual-fund-statement               3 vs 2   page 3: 18 words,  1 drawing
```

## The arm that proves the cause: 4 of 4 documents

The footer is placed by the source gap and the engine is faithful to 0.4 pt (on `01`, `w:before` 258.7 pt against the source's own 259.1 pt gap). It overflows because the table above it lays taller in Google than the writer charges. So the growth was measured from each document's own Google export and subtracted from that one number, on copies — the 15 unmodified documents are the control:

```
document                        rows   growth    before written -> after   Google pages
01_stamp_rotated_15deg_upright     9   80.5 pt    258.7 -> 178.2 pt          2 -> 1
02_stamp_rotated_15deg_upleft     16  132.5 pt    231.7 ->  98.7 pt          2 -> 1   (a 68.8 pt shave was not enough)
03_stamp_vertical_90deg           19   68.8 pt    364.7 -> 295.9 pt          2 -> 1
04_stamp_180deg_upside_down        9   81.0 pt    326.7 -> 245.7 pt          2 -> 1
```

**The refusal has one cause on these documents — accumulated table height the writer never charges — and it is not the stamp image, the rotated text box or the line pitch**, each of which an earlier note blamed.

## The arm that failed, and why it matters as much

The obvious fix is to place the footer by its position on the sheet instead of by a gap in the flow, using the `framePr` machinery the engine already has. It was probed on `01` before porting it, two legs, two answers:

```
                        pages   footer y (the source drew it at 798.8 - 807.6 pt)
source PDF                1      798.8 - 807.6
LibreOffice               1      797.5 - 808.5     framePr honoured, right to 1.3 pt
Google Docs               1      619.9 - 632.6     framePr IGNORED - dropped at the flow position
```

Google converts the frame to inline text. The document becomes one page, but its footer lands 180 pt too high on every page of every document, including the 10 that render their footer correctly in Google today. That is a document getting worse, and regress would refuse it. **Frames are refuted at the cost of one soffice render and one Drive round trip instead of a full corpus reconversion.** The next construct to probe the same way is an anchored text box, the mechanism the corpus already uses for stamps — which is not known-good either: on `01` the stamp text the source draws at 444.3-518.7 pt does not appear anywhere in Google's own render.

## The numbers against the baseline

- **This run: 0 of 244 documents moved.** No engine source, no reconversion, and `benchmarks/RANKING.csv` is byte-identical to the commit the slot was claimed on.
- **Standing at HEAD against `RANKING-BASELINE.csv`:** 44 improved, 140 worsened, 59 unchanged, 1 blank; median **+0.32 pt** across the 243 comparable rows. Worst: legal-indian-court-03 (0.01 → 94.04), newsletter-3col-header-footer (3.45 → 90.37), newspaper-2col-fullwidth-headline (3.46 → 89.20), script-tamil-01 (4.04 → 75.64).
- **None of that movement is this run's, and the LO leg cannot be attributed to this engine:** the gate prints `lo-leg : BLIND - no LibreOffice result carries the engine in the tree (244 rows on other engines)`. The table describes an engine this tree does not contain. Re-measuring the docx table is a `[measure]` row and HARD RULE 0 did not allow it.
- **Structure:** 28 of the 244 measured documents fail a structure check, unchanged (`STRUCTURE-LAST.json`).

## The txt

| | |
|:--|:--|
| Measured | **18 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 06:58 → 07:22 · 24 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 14 |
| Longest silence | **14.6 min** — from 07:07:58, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **24 min of 24 = 97%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **9 min** | `#####################` |

## What the next run inherits

1. **114 refusals, 16 of them now proven on this engine, and the cause is known.** First attempt: charge the height the table lays — the four arms prove the size and the sufficiency — so the existing page-scoped lever can act. If a charge cannot be computed at write time (it cannot be fitted to these four, because Google's excess per row varies from 3.6 to 8.3 pt), probe an anchored text box before writing it.
2. **98 records still carry the previous engine stamp.** They need re-measurement, but not a blind one: a one-page document with a table and a bottom-band footer refuses on this engine too, so gverify should expect refusals and not read them as stale noise.
3. **The txt gate fails on an unmodified tree**: `601_fillable_admission_form` (t08 18→17), `Account_Opening_Form_Fillable_filled` (t02 532→527, t08 264→261) and `checkbox-acroform-08` (t08 10→8). Every verdict still reads pass or abstain — only the number of judged items shrank — while `regress.py --check` prints `txt : no document worse than baseline` on the same corpus. Any patch landed before that is diagnosed will be refused for a reason that predates it.
4. **041122-Account_Opening_Form** refuses at 13 pages against 9, with 665 images on page 12. It is not the footer shape, it has not been diagnosed, and it is the single exception the user's rule allows.
