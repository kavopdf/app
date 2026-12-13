# PAGE COUNT, 14 DEC — the `atLeast` + reader-face-guard arm is REFUTED on the full corpus: it costs **81 documents** and buys **24**. Measured against a clean-HEAD control build, not against the published table.

Fixer slot 01:54 IST, 14 Dec 2026. Stage A (Google refused 16, LibreOffice refused 7). Engine at
HEAD `a8562a56bb5e7cb3`.

## What was measured

`FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch` (261 lines, applies cleanly to
`a8562a56b`) was the 13 Dec lead: `lineRule="atLeast"` with the drawn pitch as `w:line`, guarded by a
per-family table of the line height the READER lays (Indic/Noto 1.555, Liberation Serif 1.277,
Liberation Sans/Arial/DejaVu 1.164, unmeasured 1.20). The 13 Dec run measured it on 19 refused
documents and found **6 Google refusals cleared, 0 Google worse, 0 LibreOffice page-count moves** — and
did not land it because the ink half (`share@5` must not rise) was not run. This run ran it.

The measurement is the full corpus, both legs, on one pod, in this order:

```
1. git apply  atleast-reader-face-guard-13DEC-fixer.patch   ->  APPLIED
2. bash tools/p2w-bench/build-engine.sh                     ->  engine built
3. corpus-convert.py --force -j 4                           ->  244/244 converted
4. p2w.py --budget N  (x8, until 243 scored)                ->  243/243 measured
5. rank.py                                                  ->  arm table
   --- then, on the same pod, same day, same instrument ---
6. git checkout -- app/  (patch removed), rebuild, convert 244/244, measure 243/243
7. rank.py                                                  ->  HEAD control table
```

**The control is a clean tree build, not the published table.** The brief records that
`/scratch/work/p2w/out` is the corpus-v1 release cache and differs from a clean HEAD build on 47 of
244 bodies, so a delta against `benchmarks/RANKING.csv` would have mixed two changes. The control was
built for that reason. **It reproduces the published table exactly**: `rank.py` on the clean-HEAD
build wrote `RANKING.csv` byte-identical to the committed one on all 243 rows (only `STATE.json`'s
`ran_at` moved, verdict `OK: no regressions against baseline`). So the ink half of the published
table IS a clean tree-HEAD measurement, and the release-cache doubt does not reach it.

## The result — arm vs clean-HEAD control, 243 documents, `share@5` in LibreOffice

| | documents |
|---|---:|
| **worse** (share@5 up more than 0.05) | **81** |
| **better** | **24** |
| unchanged | 138 |

Worst 12:

```
script-devanagari-heavy-08                  1.69 ->  47.62   +45.93
script-kannada-05                           8.47 ->  50.81   +42.34
script-telugu-03                            3.67 ->  42.70   +39.03
script-bengali-02                           2.84 ->  40.34   +37.50
script-malayalam-06                         5.29 ->  34.38   +29.09
71_invoice_space_aligned_no_rules          11.19 ->  37.76   +26.57
76_devanagari_table                        12.47 ->  32.12   +19.65
script-mixed-indian-07                      6.39 ->  22.67   +16.28
75_merged_header_cell_three_columns        12.26 ->  25.80   +13.54
mutual-fund-statement                      19.50 ->  32.61   +13.11
electricity-bill                           28.83 ->  41.67   +12.84
mobile-bill                                29.56 ->  41.26   +11.70
```

Best 6:

```
bus-timetable-station-left-times-right      8.55 ->   0.33    -8.22
360_restaurant_menu                        52.24 ->  48.54    -3.70
390_wide_data_appendix                      4.84 ->   1.58    -3.26
341_shipping_manifest                       5.80 ->   2.58    -3.22
316_contract_with_schedules                 2.60 ->   0.28    -2.32
375_attendance_register                     2.03 ->   0.04    -1.99
```

## What this refutes, precisely

The 13 Dec write-up said the reader-face guard "should fix those" Indic documents, and named the test
that would settle it: `script-devanagari-heavy-08`'s `document.xml` md5 differs from HEAD's, so at
least one line of it takes the absolute declaration. It does — and it is not harmless. **The
per-family table does not gate the construct**: all five script families move by 29 to 46 points, the
same order as the previous arm that used the PDF's font descriptor. A guard whose constant is wrong
for a family is not a guard, and moving the constant is not the fix either — the 81 documents include
`electricity-bill`, `mobile-bill`, `purchase-order`, `mutual-fund-statement` and
`invoice-line-items-qty-rate-amount`, which are Latin, single-family, and nowhere near an Indic face.

So the damage is not "the guard's constant is wrong for one family". It is **the construct, applied to
a document whose page did not need it**, which is the same failure mode the brief records for all
twelve document-wide levers: `autoflow` moved 183 of 233, `pitch-in-line` 48 of 49.

## What is left of the arm, and what the next attempt is

The arm's Google half is real and unchanged by this measurement: **6 refusals cleared, 0 Google
document worse** (13 Dec, 19 refused documents, one Drive round trip each). Its LibreOffice half costs
81 documents. That combination is not a patch, it is a trade, and the gate is right to refuse it.

**The next attempt is to scope the construct to the pages the engine's own model says overflow**, and
that is not a new idea in this repo — it is what landed at `6fc88ecea`: the auto line box applied to
ONE page when that page's own written height plus the excess Google will lay exceeds the paper
(`ctx.autoPage`, `googleLineExcessTw`), 121 of 244 documents carrying the construct and
`share5 moved 0 of 243`. The atLeast arm as patched scopes by a document-level condition that is true
of most of the corpus; the fix is to put it behind the same page-level overflow test the landed arm
uses, then re-measure these 243 against this run's control table, which is now on disk and can be
re-used without rebuilding HEAD.

If that scoping shows the construct still firing on a document that fits, the arm is finished and the
page-count class needs a different lever — not a wider guard, not a moved constant.

## Cost, so the next run does not pay it twice

Two full corpus builds (conversion 91 s each at `-j 4`), 243 measurements each at roughly 5 s a
document — about 20 minutes of measurement per leg. **Build the control once and keep the table**: the
clean-HEAD `RANKING.csv` is byte-identical to the committed one, so the committed table IS the control
and only the arm needs measuring.

## Also found, and it cost this run two measurement windows

A truncated `.docx` in the corpus makes `p2w.py` loop forever on it: `soffice gave no render in 1s
for: <name>.docx` -> `retrying 1 file(s) once on a fresh profile` -> repeat, with no attempt cap and no
error record, so the whole measurement budget is spent on one file and the pass reports nothing. Three
`.docx` (`03_stamp_vertical_90deg`, `375_attendance_register`, `400_comic_page_speech_bubbles`) were
left truncated by a conversion killed at the 300 s call limit, and one of them wedged the measure
loop. They were re-converted (`ConvertAll`, `rc=0`, 8386 / 18105 / 8558 bytes, valid zips) and the
measurement then ran. The unbounded retry is a tool defect, not a corpus defect, and it is fixed in
this run's commit.

## The scoping the next run must do, and the structural obstacle this run found in the code

The arm scopes with `atLeastInScope()` = `SOURCE_PAGES <= 2`. That is a **document**-level scope
true of most of the corpus, which is why 81 documents move. The scope that matters is **page**-level:
fire only on a page the engine's own model says overflows the sheet.

That model exists at HEAD and the arm does not use it. `DocxWriter.java:2216-2231` decides it:

```java
if (!autoFlowLines() && !ctx.autoPage && googleExtraTwSeen > 0
        && writtenTw + googleExtraTwSeen + cellUnpaidTw > pageBudgetTw) {
    autoRewrote = true; ... ctx.autoPage = true; ...
```

So the page the model calls over is rewritten with `ctx.autoPage = true` — and **that page can never
reach the atLeast declaration**, because the declaration sits inside `if (!auto)` at
`DocxWriter.java:spacing()` and every caller passes `auto = autoFlowLines() || ctx.autoPage`
(`DocxWriter.java:5468`, `:6394`). On an `autoPage` page the atLeast branch is unreachable by
construction; the page takes the existing `lineRule="auto"` path instead.

**Consequence for the next run: "put the construct behind the overflow test" is not a predicate
change.** It means moving the atLeast declaration **into the auto path** — either emitting the drawn
pitch as `lineRule="atLeast"` where `ctx.autoPage` is true, instead of the 1.18-em auto box, or
letting the `autoPage` rewrite select it. That is an engine change inside the landed construct's own
code path, so it must be measured against the same control table (which is free — see above), and the
prediction to falsify first is cheap and does not need Drive: **count how many of the 244
`document.xml` differ from HEAD**. The arm as patched changes most of them; a page-scoped construct
should change roughly the pages the model rewrites, and that census costs one conversion.
