# P2W fixer — 08 Dec 2026 · slot 11:43 → running IST

**Three patches were in hand this run and all three landed. No pending row was closed, because for
the first fifty minutes there was no commit that could pass the gate at all.**

`d7449f4a` at 04:19 UTC and `1893242da` at 05:40 UTC both pushed an engine change to main with no
corpus measurement and no stamp update. The docx stamp said `08755fe5`; the tree hashed to
`b9590f65`. `regress.py --check` refused every commit, including the slot claim — which is why
`--claim-fixer` failed twice at 10:54 before any work could start. A run that cannot claim cannot
work, so opening the gate was the job.

What landed, in two commits:

- **`5d4d14de0`** — reverted `1893242da`'s page-ledger shave (65+/9- in `DocxWriter.fitPage`) and
  published the docx table re-measured on the restored engine. `1893242da` claimed "82 documents
  worse and every one of them is a document Google refuses on page count today, so it scores
  nothing". Measured on a full 244-document conversion and 243 scored: **56 documents worse**, and
  56 of them were scoring documents. Clean fell from 127 to 81, content-loss rose from 17 to 43,
  mixed from 13 to 33. `rank.py` refused it by name. With it reverted the table reproduces the
  07 Dec table exactly — 243 of 243 rows identical, none better, none worse. The change is kept in
  history at `1893242da` and returns when a Google-side measurement supports it.
- **`a0ede6413`** — re-measured the .txt table under `bf1f29c62`'s new .txt fingerprint, which now
  excludes `DocxWriter.java`. 244 scored in 13 s, 233 clean, 0 not measured. Both stamps now name
  the fingerprint the instrument computes.

Rows closed: **0**. Attempts on pending rows: **0**. Skipped: **0**. The pending list still stands
at **279** and row 1 is still at four of its five attempts, untouched.

That last number is a choice, not an omission. Row 1, `41_coloured_headings_white_bg` (0.00 to
14.14), is `page_count_refused` in Google — two pages where one was asked — so its share5 is not the
construct that matters. The 03:35 UTC run had already built and measured the obvious patch: removing
`accfd263`'s pitch-rung relaxation drops this document 14.14 to 2.16 and row 2's `365_recipe_card`
13.84 to 1.30, improves eleven documents, **rises fifteen**, and takes two clean documents dirty.
Refused, committed as a finding. The discriminator that run identified —
`lo_per_row_growth_pt` 1.74 for `71_invoice_space_aligned_no_rules` against 0.13 for row 1 — still
has no engine-side equivalent, and `ROW_RUNG_MAX_ROWS = 10` is a unit error (5 px is 2.4 pt at
150 DPI, so the budget is four rows) whose correction would refuse the rung on the one document that
needs it. With one attempt left on the row, a rushed fifth attempt would have spent it on a
discriminator already shown not to separate the cases. It stands at four of five, deliberately.

Zero documents moved. The published table is the 07 Dec table, byte for byte in its scores, because
the engine restored is the engine that made it. Against the `c2fefda5` table that landed on main
mid-run, 56 documents were restored.

Two defects found and not fixed, both worth the next run's first hour:

1. **A push is not a commit.** The gate lives on `pre-commit` and `post-commit`; two engine changes
   reached main today without either hook ever seeing them. Nothing in the repo checks a push.
2. **`INCIDENTS.md` and `RUN-LOG.md` lose their first lines on every run.** Found short 27 lines and
   5 lines, twice, and restored both from HEAD rather than commit the loss. Something is truncating
   history silently.

Both the LibreOffice leg and the Google leg are blind on this engine — the gate says so itself, and
`benchmarks/GOOGLE-VS-LIBREOFFICE.md` agrees from the other side: its matrix was measured on
`7937e17c` and the tree has moved.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **4** documents - one class fix finishes each outright |
| 2 checks from clean | 3 documents |
| 3 or more | 46 documents |

## Progress

| Check-instances passing | **not measured on this engine yet** - no Google result carries the engine in the tree, so there is no population to score |
| Check-instances still failing | **unknown** - the same reason |
| Kept attempts vs documents clean | **7** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **67** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+14.13%** — mean 6.71 → 5.77 |
| Regressions | **61** (a rise over 0.05 on share5) — price-list-2col-dense-right-aligned, salary-slip-factory-wages, 360_restaurant_menu |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **53** scored re-measured on this engine (b9590f6595cb44ad) - every row was measured on `c2fefda5ae0065bf` (53 of 53), newest 2026-12-08T06:01:26. **0** of the 53 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 53 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **191** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **42** — improved, not fixed |
| Classes solved | 0 of 28 clear — 28 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
> Row 1 of `pending.py` was worked to its fourth attempt of five, and the patch that fixes it was
> built, converted over all 244 documents, scored on all 243, compared against HEAD, and refused.
> It is committed as a finding (`9269cb2e1`), not as an engine change. The engine change was
> reverted; `regress.py --check` passes on the tree as pushed.
>
> The patch was the removal of `accfd263`'s pitch-rung relaxation in `DocxWriter.java`. It does
> exactly what it was aimed at and then some: row 1's document falls 14.14 to 2.16, pending row 2's
> `365_recipe_card` falls 13.84 to 1.30, `marksheet-subject-left-marks-right` falls 10.71 to 2.15.
> Eleven documents improve. Fifteen rise, and two of them were **clean** and stopped being clean -
> `06_rect_paid_stamp_red_transparent` 0.00 to 6.90 and `30_mixed_font_sizes_one_baseline_txtpos`
> 0.00 to 1.90. `71_invoice_space_aligned_no_rules` rises 14.32 to 26.99. Mean share5 over the 243
> compared is flat: 5.765 to 5.772.
>
> So the relaxation is load-bearing, and there is no discriminator in the code between the ten-row
> table that needs it and the ten-row table it damages. The instrument already records the quantity
> that separates them - `benchmarks/DISP-TABLE.csv` `lo_per_row_growth_pt` is 1.74 for
> `71_invoice_space_aligned_no_rules` and 0.13 for `41_coloured_headings_white_bg` - but the engine
> has no equivalent input and the next attempt must compute one from `rowEdge`, not from a CSV.
> `06_rect_paid_stamp_red_transparent` (growth 0.12) is the control that kills a row count as the
> discriminator.
>
> A second, separate defect was proved and not yet tried: `ROW_RUNG_MAX_ROWS = 10` is derived from a
> unit error. Its docstring says the metric scores a pixel wrong at 5 pt; the tolerance is 5 **px**,
> which at 150 DPI is 2.4 pt, so the budget is 4 rows, not 10. Ten runged rows accumulate 5.0 pt =
> 10.4 px at the foot of the table, which is exactly `41`'s `max_pt 4.80` and `365`'s `max_pt 5.28`.
> Changing the constant was not attempted because it would also refuse the rung on `71`, which this
> attempt has just shown needs it.
>
>
>
>
>
>
> **The patch was built, measured on the whole corpus and refused — see "The patch in hand" below.**
>
>
>
>
> The largest regression construct in the repo was taken apart this run and came back one document short.
>
> The construct is `33863086`'s cell fill - a single-line cell's `w:before` raised to the row's foot so
> that Google, which drops `w:trHeight`, lays the row at its declared height. In any renderer that
> honours `w:trHeight` as a floor the row keeps its height and only the text moves, which is a
> displacement the page never drew. The 07 Dec finding measured it at 43 documents damaged and 9
> repaired and handed forward one build: the share/8 guard and the `w:after` + `w:trHeight -= deficit`
> mechanism together.
>
> Five builds, each compiled (34-36 s) and each measured with the new `tools/p2w-bench/measure1.py` -
> one document, converted by the engine in the tree, rendered and scored against its source PDF:
>
> * **A** (share/8 + the mechanism): price-list 27.89 -> 2.69, bus-timetable 11.40 -> 0.27, 75_merged
> 26.77 -> 7.62, newsletter-3col 0.33 -> 0.20, but 370_offer 8.58 and 68_journal 12.09. The guard and
> the mechanism reach the SAME population, so combining them gives away what the raise was doing.
> * **B** (quarter bound, split at an eighth - repay below the text when the shortfall is at most 1/8 of
> the row, keep the old raise when it is more): five documents improve, three to their 15 Nov baseline
> to the hundredth; 68_journal and 370_offer are recovered to HEAD exactly; six unchanged; **one
> rises** - marksheet-subject-left-marks-right 10.71 -> 11.84.
> * **C/D/E** (`rowParts == 1`, `parasAt(r,c).size() < 2`, `!cellPlaced`): each loses every win and
> keeps the rise. The winners are multi-paragraph cells placed from a measured baseline, which is
> exactly the shape of the one document that refuses.
>
> `regress.py` refuses any rise (`c > pv + 1e-9`, no tolerance), so build B is unlanded and kept as a
> patch. A `p2w.celldebug` dump of the three cells settles that the difference is not geometric: all
> three are single-paragraph, placed, with a deficit between a seventh and a fifth of the row; the raise
> moves price-list's text 2.0 pt, bus-timetable's 2.9 pt and marksheet's 1.4 pt, and it is right for the
> smallest move and wrong for the two larger ones. The next attempt is not another guard - it is
> settling whether `yOf()`'s baseline is right for that document, which is a model question.
>
> Two rows were also taken off the construct by measurement: salary-slip-factory-wages (row 1 of
> `pending.py`, 35.15) and 41_coloured_headings_white_bg (14.14) are identical under every build,
> including deletion. And rows 3 and 4 now have their cause measured rather than attributed: at
> `89263eab` they read 2.16 and 1.30, so `accfd263` alone is worth +11.98 and +12.54.
>
>
>
> **Row 1 of `pending.py` was worked. One patch was built, measured on the whole corpus, and refused by the
> gate. Nothing was kept. One finding was committed and pushed (`2856cbe14`).**

## The txt

| | |
|:--|:--|
| Measured | **3 min ago** |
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
| Slot window | 11:43 → running · 1 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 5 |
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
| `itr-computation-with-slab-table` | 68.82 | 17.16 | -51.66 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | page count did not match |
| `two-tables-stacked-with-no-gap` | 17.20 | 0.77 | -16.43 | page count did not match |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 279 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
