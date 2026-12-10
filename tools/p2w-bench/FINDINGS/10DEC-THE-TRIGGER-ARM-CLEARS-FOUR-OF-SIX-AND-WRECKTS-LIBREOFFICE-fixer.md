# 10 Dec 2026 (relay/fixer, 16:21-16:50 IST) — THE TRIGGER ARM CLEARS 4 OF 6 REFUSALS IN GOOGLE AND WRECKS LIBREOFFICE: 80_gstin 5.41 -> 84.88

Engine in the tree before and after this run: `6e8d25367905235e`. Nothing landed. Two arms were
built, converted over the whole corpus, measured in Google through a real Drive round trip on six
sampled refused documents, and measured on the LibreOffice leg for every document they moved. Both
arms fail the gate on `no document gets worse`, and the numbers below are why.

Gate at the start, which is why the only work this run could take was `[page-count]`:

```
python3 tools/p2w-bench/gverify.py --report | head -3
  244 verified | 10 pass every check offered | 177 fail at least one | 57 refused (page count)
python3 tools/p2w-bench/gverify.py --matrix | head -6
    LibreOffice : 50 of 187 pass every check offered
    Google Docs : 10 of 187 pass every check offered
```

## The two arms

Both build on the 13:58 run's uncommitted patch
(`10DEC-CELL-GROWTH-IN-THE-LADDER-TEXT-FIXED-DRAWING-LEFT.patch`, applied clean to HEAD), which
charges the table's growth Google lays inside a cell (`ctx.cellGrowTw`) into the rewrite's ladder and
the footer shave. That patch is called **A** below. **B** is A plus one line: the same growth added to
the *trigger* that decides a page is over the paper, so a page whose flow clears the paper but whose
table will not is rewritten too. B is exactly the arm the 13:58 run refuted by reasoning ("fires on
81 documents that Google renders on one side"); this run priced it.

## Google, measured — six refused documents, three builds

Upload -> Google Doc -> PDF export -> `gverify.py --collect`, one round trip each, in the same hour.

| document | HEAD | A (cell budget) | B (cell budget + trigger) |
|:--|:--|:--|:--|
| `36_embedded_subset_font` | 2 pages, REFUSED | **1 page, 40/42** | 1 page |
| `question-paper-marks-right-margin` | 2 pages, REFUSED | **1 page, 40/42** | 1 page |
| `370_offer_letter` | 2 pages, REFUSED | 2 pages, REFUSED | **1 page, 45/47** |
| `76_devanagari_table` | 2 pages, REFUSED | 2 pages, REFUSED | **1 page, 43/47** |
| `48_form_coloured_border_coloured_values` | 2 pages, REFUSED | 2 pages, REFUSED | 2 pages, REFUSED |
| `68_journal_wide_table_spanning` | 2 pages, REFUSED | 2 pages, REFUSED | 2 pages, REFUSED |

A clears 2 of 6. B clears 4 of 6. On the renderer the user opens, B is the best arm measured in this
class so far — and it is the arm that cannot land, for the reason below.

## What is on the surplus sheet, measured

For all four documents that still refuse under A, the only thing on page 2 is the **running footer**,
and nothing else:

```
370_offer_letter                       page 2: "Director - Human Resources"
76_devanagari_table                    page 2: "कर्नाटक राज्य अनुवाद विभाग, बेंगलुरु ५६० ००९"
48_form_coloured_border_coloured_values page 2: "Kaveri Grameena Bank • Account opening form • ... | Page 1"
68_journal_wide_table_spanning          page 2: "Karnataka Journal of Co-operation • Volume 33 ... | Page 1"
```

That is a different shape from the 07 Dec population (a drawing and 18 images): the page's *text*
already fits and the footer alone is pushed off.

## Why the flow levers cannot reach it, measured

`-Dp2w.debugFlow=1` on HEAD, with the charge printed (the print is an instrument, reverted):

```
370_offer_letter   FLOW flowTw=12073 budgetTw=16836 overTw=-4763 writtenTw=11929
                   googleExtra=4585 cellGrow=1701
76_devanagari_table FLOW flowTw=12567 budgetTw=16836 overTw=-4269 writtenTw=12447
                   googleExtra=3458 cellGrow=1729
```

The page's own flow ends 4763 and 4269 twips **above** the bottom of the paper, and the model's whole
Google estimate is still under it (11929 + 4585 = 16514 against 16836; 12447 + 3458 = 15905). So the
rewrite never fires on HEAD, the ladder never runs, and the page is emitted as it stands — while
Google lays it 1.37x taller and the footer falls off. Measured on the export: the source puts
`S. Mehta` at y=576-587 pt, the Google render puts it at y=827-839 pt on an 842 pt sheet. The
remaining term is the **table's row growth**, which the model charges as 1701 twips and Google lays
larger — and the ladder cannot pay it because the ladder is given the page's own written height.

## LibreOffice, measured — this is what refuses both arms

`benchmarks/p2w.py measure_doc`, both builds against the same source PDF, share@5px, every document
either arm changed. Pairs, worse / better / unchanged:

```
A (cell budget, 33 documents changed)     5 worse   0 better   28 unchanged
B (cell budget + trigger, 41 changed)    14 worse   3 better   24 unchanged
```

The worst movers, B:

```
80_gstin_pan_cin_ifsc_table          5.41 -> 84.88   (+79.47)
76_devanagari_table                  8.10 -> 63.28   (+55.18)
bus-timetable-station-left-times-... 36.47 -> 72.30  (+35.83)
406_passport_mrz_page                2.03 ->  8.30   (+6.27)
324_loan_amortisation_schedule       0.00 ->  5.53   (+5.53)
363_warranty_card                   44.88 -> 47.25   (+2.37)
07_stamp_over_table                 16.12 -> 18.11   (+1.99)
```

and A alone, which is the smaller arm and still fails:

```
bus-timetable-station-left-times-... 36.47 -> 72.30  (+35.83)
363_warranty_card                   44.88 -> 47.25   (+2.37)
07_stamp_over_table                 16.12 -> 18.11   (+1.99)
330_cad_drawing_sheet               16.22 -> 17.09   (+0.87)
newsletter-3col-header-footer        6.79 ->  7.01   (+0.22)
```

`bus-timetable-station-left-times-right` is damaged by both arms, by the same 35.83 points: the page
that is rewritten is a table page, and the rewrite re-emits its rows differently. That document is
itself refused in Google, so the arm buys nothing there and pays 35.83 on the second gate.

## The decision, and what would overturn it

Neither arm lands. B turns 2 more refusals into clean pages than A and destroys two documents that
Google renders on one sheet today (76 and 80 at +55 and +79 points); A clears 2 of 6 and still moves
five documents the wrong way on the LO leg, one of them by 35.83. `no document gets worse` is not a
number that a Google gain may be bought with, and `regress.py --check` would refuse both.

What would overturn it, stated so the next pass can test it rather than argue it: a **guard on the
rewrite** — the same shape as the 10 Dec table guard on `shaveLastGap` — that leaves a page whose
body ends inside a table unrewritten. If `bus-timetable`, `76_devanagari_table` and
`80_gstin_pan_cin_ifsc_table` come back to their HEAD share5 under that guard while B still clears
the four refusals above, B becomes landable and the class moves by four. The guard must be measured
on all 244, not on those three.

Second, and independent: the surplus sheet is the **footer** for this population, and the model
already knows Google lays `1.18 em` where the writer declares a hairline (`googleLineExcessTw`). A
page whose flow ends 4763 twips above the paper cannot be overflowed by its text; it is overflowed by
the table's rows. Any arm that pays this population must move row heights, not gaps.

## State of the tree

`DocxWriter.java` is HEAD (`git checkout --`), the engine is rebuilt at `6e8d25367905235e`, and the
six `benchmarks/gverify/*.json` records this run overwrote with builds that are not in the tree were
restored from git — a verdict must not credit an engine that did not produce the bytes. Nothing was
deleted. The two arms exist as patches:
`10DEC-THE-TRIGGER-ARM-CLEARS-FOUR-OF-SIX-AND-WRECKTS-LIBREOFFICE-A-cellbudget.patch` and
`...-B-trigger.patch`.

## Arm C, built and refuted in the same run — the guard I proposed does not guard the document that names it

The arm this finding's first draft called "the next thing to try": A + the trigger + a guard that
leaves a page **ending inside a table** unrewritten (the test is the page's own emitted text — an
unclosed `<w:tbl>` at the end of the page). Built, converted over the six-document sample, and
measured on the LibreOffice leg first, because that is the leg that refuses:

```
76_devanagari_table   HEAD 8.10  ->  arm C 63.28   (+55.18)   REFUTED on the first document
```

The guard never fires on `76_devanagari_table`, so the page that gets wrecked does **not** end inside a
table — the damage is in the rewrite re-emitting the rows of a table that sits in the middle of the
page. The guard's test is therefore the wrong test, and the arm was abandoned at that measurement
rather than carried to Google. Patch: `...-C-guard.patch`.

What that leaves, stated so the next pass starts from the measurement and not from the idea: an arm in
this class must be tested on `76_devanagari_table` **first**, because it is the document that fails
both the naive trigger and the naive guard, and it is the one that costs 55 points.

## Arm D — the shave floor is not the guard either

A + `FOOTER_SHAVE_MIN_TW` made a flag (`p2w.shavefloor`) and raised 1500 -> 4000, on the theory that
the five documents arm A damages carry a small growth and would be excluded. Measured, byte-for-byte
against HEAD over the corpus slice:

```
bus-timetable-station-left-times-right   changed    363_warranty_card   changed
07_stamp_over_table                      changed    330_cad_drawing_sheet changed
newsletter-3col-header-footer            changed
```

All five still change: the floor gates the **footer shave**, and what moves them is the **ladder
charge** (the residual handed to `fitPage`), which the same patch adds and the floor never sees. The
two documents that do clear in Google (`36_embedded_subset_font`, `question-paper-marks-right-margin`)
are byte-identical at floor 4000 and at 1500, so the floor is not what clears them either — it is the
charge. Patch: `...-D-shavefloor.patch`. The arm is refuted by the same measurement that refuted C:
this class is moved by the ladder charge, and the ladder charge is what costs the second gate.

Three arms measured in one run (A/B, C, D), all reverted, all recorded in `ATTEMPTS.json`.
