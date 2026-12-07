# The cell fill of `33863086` costs 43 documents and buys 9. It cannot be removed, and it cannot be paid any other way.

Measured 07 Dec 2026, fixer slot, engine built from `51bc7087`. Five builds, each converted
(244 PDFs) and measured (243 scored) in full. `share5` is the LibreOffice render, so a rise is damage.

## The rule under test

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, in `table(...)`, single-line cells:

```java
int deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw;
if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
        && !rungToPitch && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
    cellBeforeTw = rowHeightTw - cellBoxTw;   // <- the raise
}
```

`w:before` is the page's own baseline inside the row. The rule replaces it with the row's foot,
`rowHeightTw - cellBoxTw`, so that in Google — which drops `w:trHeight` and lays the row at the
cell's content height — the row comes out at its declared height. That reasoning is sound and the
SIZE it targets is right. The PLACE is not: in any renderer that honours `w:trHeight` as a floor the
row keeps its height and only the text moves.

## Attribution, before any build

`33863086` (27 Nov) is the culprit for five of the seven worst regression rows, by the committed
ranking tables alone: `6582e6a7` (26 Nov) carries their baseline value, `560986db` (27 Nov) their
final value, and `git log 6582e6a7..560986db -- engine/` is exactly two commits —
`33863086` and `8fb4f503`. `accfd263` (4 Dec) is the second step for `41_coloured_headings_white_bg`
and `365_recipe_card`, and the sole commit in the window for `56_table_indented_from_margin`.

## Five builds, five measurements

Every number below is the whole 244-document corpus, measured, against the committed table at
`51bc7087`.

| # | change | improved | worse | gain (Σ −Δ share5) | worst regression |
|--:|:--|--:|--:|--:|:--|
| 1 | deficit paid as the cell's `w:after` | 34 | 5 | — | marksheet-subject-left-marks-right 10.71 → 17.93 |
| 2 | `w:after` **and** `w:trHeight -= deficit` | **45** | 7 | **190** | newsletter-3col-header-footer 0.33 → **86.30** |
| 3 | fill deleted outright | 43 | 9 | 177.76 | itr-computation-with-slab-table 17.16 → 31.23 |
| 4 | attempt 3, fill only where `!exactRows` | 43 | 9 | 177.76 | identical to 3 |
| 5 | raise bounded by the page's own `cellBaseY` | 43 | 9 | 177.76 | identical to 3 |

### Attempt 2 is the best build and it still fails

45 documents improved for 190 share5 points, and the three worst rows in the whole corpus came back
to their 15 Nov baseline exactly:

| document | 15 Nov baseline | at HEAD | attempt 2 |
|:--|--:|--:|--:|
| price-list-2col-dense-right-aligned | 2.69 | 27.89 | **2.69** |
| price-list-right-aligned-amounts | 1.79 | 12.37 | **1.79** |
| bus-timetable-station-left-times-right | 0.27 | 11.40 | **0.27** |
| itr-computation-with-slab-table | — | 17.16 | **2.24** |
| 360_restaurant_menu | 34.43 | 50.18 | 43.75 |

It is refused because 7 documents rise, and `newsletter-3col-header-footer` rises from 0.33 to 86.30:
that document carries a 9781 tw (489 pt) full-page row, and `w:trHeight -= deficit` on it collapses
the row and the page with it.

### Why no variant passes

- Attempts 3, 4 and 5 all land on the same table, to the hundredth. Attempt 4's guard (`!exactRows`)
  never fires: **every affected table reports `exactRows == true`**, so the row height is the page's
  own edge, not a synthesised pitch, and the page-edge distinction cannot separate the two populations.
- Attempt 5's guard never fires either: `yOf(t, r, c)` returns NaN for single-line cells on this
  corpus, so the page's own baseline is not available to bound the raise. It is available only on the
  `t.parasAt(r, c).size() >= 2` path, which is a different branch of the same cell writer.
- So the population splits cleanly and only into two sets: **43 documents the raise damages** and
  **9 it repairs**. The nine are `itr-computation-with-slab-table`, `marksheet-subject-left-marks-right`,
  `68_journal_wide_table_spanning`, `salary-slip-corporate`, `326_itr_computation`,
  `600_reviewed_invoice_with_annotations`, `370_offer_letter`, `gst-invoice-3line-items`, `eq-matrix-05`.
  Every one of them gets worse in attempts 3, 4 and 5 — the raise is doing real work there.

## What this establishes

1. The raise is **not** the baseline's error. It is a real 43-document regression introduced on
   27 Nov, and four of the top seven rows are its direct cost.
2. It **cannot be deleted**, because 9 documents depend on it.
3. It **cannot be relocated** into `w:after`, because LibreOffice lays a row at
   `trHeight + trailing space` and the damage comes straight back (attempt 1), and pairing it with
   `w:trHeight -= deficit` collapses any row whose height is a full page (attempt 2).
4. Therefore the next attempt must be a **different discriminator**, and it is not in the row's
   geometry. The one place the two populations can still be told apart is the page's own ink: the
   nine are documents whose cell text really does sit at the row's foot and the 43 are documents
   whose text does not. `cellBaseY` is the number that would say so, and it is not populated on this
   path. Populating it — `yOf` for single-line cells — is the prerequisite, and it is a change to the
   model, not to the writer.

## The instrument, re-confirmed

`share5` is a **LibreOffice** render (`benchmarks/p2w.py:1359` → `conv()` → `soffice_pdf()`), and its
threshold is **5 px = 2.4 pt**, not 5 pt. `ROW_RUNG_MAX_ROWS = 10` is derived from the 5 pt reading and
is therefore about twice too generous. Flagged, not changed: it is a separate row.

## Attempts recorded

`regression:price-list-2col-dense-right-aligned`, 5/5, now SKIPPED by the attempt limit. The row is
**not closed by an attempt that landed** and it is **not closed by proof that it cannot** — it is
closed by exhaustion, which is a finding and not a success. The next run inherits items 3 and 4 above.

## Hand-forward: the two halves of the answer are now both measured

This run and the relay run at 01:21 IST 08 Dec measured different halves of the same problem and
neither has the whole of it.

* **The relay found the right SWITCH.** Tightening the guard from a quarter of the row to an eighth
  (`deficitTw * 8 <= rowHeightTw`) improves 8 of its 10 decisive documents — price-list-2col-dense
  27.89 → 6.67, 75_merged_header 26.77 → 7.62, bus-timetable 11.40 → 0.27 — and is refused on
  exactly two: `68_journal_wide_table_spanning` 5.29 → 12.09 and `370_offer_letter` 7.63 → 8.58.
  It also settled that an absolute tw bound cannot work: 60, 78 and 84 are all measured, and none
  separates price-list from 68_journal.
* **This run found the right MECHANISM for the two it fails on.** Attempt 2 above (the deficit paid
  as `w:after` with `w:trHeight -= deficit`) is the only build that moved `370_offer_letter` the right
  way (7.63 → 6.94) and `gst-invoice-3line-items` the right way (1.12 → 0.71), and it took
  `itr-computation-with-slab-table` 17.16 → 2.24. Its one catastrophic failure was
  `newsletter-3col-header-footer` 0.33 → 86.30, on a 9781 tw full-page row.

**So the next attempt is one build, not two: the share/8 guard AND the `w:after` + `w:trHeight -=
deficit` mechanism together.** The share/8 guard is what keeps a 9781 tw row's deficit out of the
mechanism (a full-page row's shortfall is a large share of nothing that a cell should pay), and the
mechanism is what reaches `370_offer_letter` and `68_journal` without moving the glyph. Expected on
the evidence: the eight share/8 already improves, plus 370 and 68 — with newsletter-3col excluded by
the share bound rather than by name.

Do not spend another attempt on: an absolute tw bound (60/78/84 all measured), `!exactRows` (every
affected table is exact), or `cellBaseY` as a bound (`yOf` is NaN on the single-line path — populating
it is a model change, not a writer change, and it is the real fix if the combined build still fails).
