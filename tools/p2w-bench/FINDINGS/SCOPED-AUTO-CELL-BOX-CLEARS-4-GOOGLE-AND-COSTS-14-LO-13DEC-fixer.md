# The scoped auto cell box clears 4 Google refusals and costs 14 LibreOffice documents — measured, not landed

**13 Dec 2026, fixer run 09:02 IST · STAGE A · engine in the tree at the start and at the end
`a8562a56bb5e7cb3` · the arm was built on `8df1f424e28324d9` and reverted**

`gverify.py --report` at the start: **244 verified | 13 pass every check offered | 215 fail at least
one | 16 refused (page count)**, on the engine in the tree 244 of 244. LibreOffice refused **7**.
Both above zero, so STAGE A was the only work and the only row kind was `[page-count]`.

## 1. What was measured before anything was changed

`-Dp2w.debugBudget=1 -Dp2w.debugFlow=1` on all 16 refusals. The band arm that landed at 05:00 pays
the gap that PLACES the foot band, and on every 1-page refusal it is handed `cellGrowTw` and returns
0 because the gap is smaller than the debt:

| document | gap that places the band | debt asked | what the chain pays |
|:--|--:|--:|--:|
| bus-timetable-station-left-times-right | 414 | 6303 | 2482 (shaveLastGap) |
| price-list-right-aligned-amounts | 1898 | 7448 | 0 |
| price-list-2col-dense-right-aligned | 1088 | 7262 | 1088 |
| 300_prescription_rx | 168 | 1535 | 0 |
| 330_cad_drawing_sheet | 0 | 1640 | 0 |
| 25_signature_block_underscores_txtpos | 272 | 2034 | 1253 |
| 301_lab_report_panel | 115 | 2492 | 851 |

**So the "partial payment" the 05:00 finding proposed as the next attempt is arithmetically dead**:
paying `min(gap, debt)` on bus-timetable pays 414 where the chain already pays 2482, and on
price-list-right it pays 1898 of the 8566 twips the page needs. It also captures `25` (272) and
`301` (115), the two documents the first form of the band arm was measured into regressing. No
ratio, no absolute value and no clause separates those two pairs. Recorded as a reverted attempt;
no upload was spent on it.

## 2. What Google actually does — read off the export, not reasoned about

`gpage.py` (unique stems, deletes its own copies) on the current bytes, and then the exported PDF
read with PyMuPDF:

```
price-list-right-aligned-amounts   2 pages   page 1 ink ends 831.6 of 842; page 2 holds 2 rows + the note
source, same document              page 1     row pitch 15.6 pt (627.1, 642.7, 658.3 ...)
Google, same document              page 1     row pitch 17.6 pt (723.2, 740.8, 758.3 ...)
```

The row is written `<w:trHeight w:val="312" w:hRule="atLeast"/>` with a cell paragraph of
`w:before="156" w:line="156" w:lineRule="exact"` at `sz=16` (8 pt): a 15.6 pt pitch that LibreOffice
lays at 15.6. Google does not implement `lineRule="exact"` **inside a cell** either: it lays the line
at `1.18 em` = 9.44 pt, so the cell's content is `7.8 + 9.44 = 17.24 pt`, the `atLeast` row grows to
17.24, and 37 rows of 2.05 pt put 76 pt on a page with 5.6 pt left.

## 3. The arm

`autoCellBoxFit(pg)`, a post-pass on a page the rewrite already touched: for each table-cell
paragraph with `lineRule="exact"`, if `1.18 em <= before + line` (the box FITS the pitch the page
drew), write `before' = before + line - 1.18 em` and `w:line="240" w:lineRule="auto"`. Google then
lays `before' + 1.18 em = before + line`, the pitch the page drew; LibreOffice lays `before' + its own
line`, which is under the `atLeast` height, so the row is pinned. Patch kept at
`PATCHES/13DEC-SCOPED-AUTO-CELL-BOX-CLEARS-4-GOOGLE-COSTS-14-LO.patch`.

Scope: the box must fit the drawn pitch, so a hairline row (drawn tighter than a line — the
population that cost `script-devanagari-heavy-08` 1.69 -> 93.31 and `300` its LO page) keeps its
bytes. And it only runs on a page that was already rewritten.

## 4. What it measured

**Google, fresh bytes, `gpage.py`, seven stems (all 2 pages on HEAD):**

```
price-list-right-aligned-amounts        2 -> 1   CLEARED
bus-timetable-station-left-times-right  2 -> 1   CLEARED
363_warranty_card                       2 -> 1   CLEARED
price-list-2col-dense-right-aligned     2 -> 1   CLEARED
eq-matrix-05                            2 -> 2   (rewrite abandoned - the arm never runs)
330_cad_drawing_sheet                   2 -> 2
300_prescription_rx                     2 -> 2
```

Google refused **16 -> 12**. Two controls were measured first and are not the cause: the same seven
converted with `-Dp2w.keepauto=0` are **2, 2, 2, 2, 2, 2, 2** — the per-page rewrite neither causes
nor cures these refusals.

**LibreOffice, full corpus, 243/243 scored on `8df1f424e28324d9`:**

```
moved: 81 documents.   REGRESSION: 14 document(s) worse than baseline.
   +15.30 mutual-fund-statement              19.50 -> 34.80
   +14.62 electricity-bill                   28.83 -> 43.45
   +13.27 mobile-bill                        29.56 -> 42.83
   +12.82 invoice-line-items-qty-rate-amount 11.52 -> 24.34
   +12.02 price-list-right-aligned-amounts    2.08 -> 14.10   <- one of the four Google wins
   +11.42 purchase-order                     18.44 -> 29.86
   +10.89 price-list-2col-dense-right-aligned 2.66 -> 13.55   <- one of the four Google wins
    ... 7 more
   -8.78 75_merged_header_cell_three_columns 12.26 -> 3.48
   -8.25 bus-timetable-station-left-times-right 8.55 -> 0.30  <- a Google win, free
   -1.92 363_warranty_card                    7.63 -> 5.71    <- a Google win, free
```

`regress.py --check` **REFUSED**: *"This commit would land a regression or an unmeasured engine.
There is no override."* Nothing was committed to the engine; the tree is back on `a8562a56bb5e7cb3`
and the gate PASSes.

## 5. Why it costs, measured rather than argued

LibreOffice on `price-list-right-aligned-amounts`, HEAD against the arm, same pod, same soffice:

```
HEAD  row y: 111.5 127.1 ... 671.6 687.2      pitch 15.6
arm   row y: 111.0 126.6 ... 669.6 685.2      pitch 15.6, the table 2 pt higher at row 35
```

The pitch does not change; the rows SHRINK by about 2 twips each, cumulatively. With
`before' = 123` the row lays `123 + natural = 310` where the page drew 312 — so LibreOffice's natural
line for this face at 8 pt is **187 twips, i.e. `r = 1.169`**, and the transform's own arithmetic
(`1.18 em = 189`) is 2 twips over. Every row loses those 2 twips and the ink drifts up the page.

**That is the whole defect of this arm and it names its own fix**: `before'` must be
`before + line - r*size` with the FACE's own `r`, not `GOOGLE_LINE_EM`. With `r` the row lays
`before + line` in LibreOffice exactly (no ink moves at all) and Google still lays
`before + line + (1.18 - r)*size` — for Times 1.6 twips a row instead of 33, i.e. 57 of the 61 pt of
relief kept and the LibreOffice leg untouched.

The corpus does not let that be done yet: the transformed cells carry **Arial 10033, Times New Roman
5870, DejaVuSans 4938, Effra 1424, DejaVuSerif 708, Courier New 388, Noto-Serif 382** paragraphs, and
`calibrate.py` has measured `r` for Arial / Courier New / Times / Helvetica / Liberation Serif only —
Arial's is size-dependent there (0.9583 at 10 pt, 1.3417 at 14 pt), so it is not a constant to paste
in. **The next attempt is a `probe-cellbox.py` in the shape of `probe-trheight.py`: one table, one
row per (face, size), `lineRule="auto"`, rendered in LibreOffice and in Google, reading `r` off the
row pitch. Until that table exists this arm cannot be scoped to zero ink and must not land.**

## 6. What this run did land

Nothing on the engine. Two measured refutations (the partial band-gap payment above, and this arm's
scope), one instrument finding (the cell row pitch in Google is 1.18 em and the LibreOffice natural
line is `r*size`, measured on the same document), and the run-clock fix in `round.py` (§7 of the
report): 14 documents of LibreOffice ink is not a price a page count can be bought at, and the gate
was right to refuse it.

## 7. Where the 12 remaining Google refusals stand

Cleared by this arm and available the moment `r` exists: price-list-right-aligned-amounts,
price-list-2col-dense-right-aligned, bus-timetable-station-left-times-right, 363_warranty_card.

Not reachable by any cell box: `eq-matrix-05` (its rewrite is ABANDONED — `AUTOPAGE ABANDONED - the
rewrite paid nothing`), `330_cad_drawing_sheet` (band gap 0), `300_prescription_rx` (band gap 168
against a 1535 debt; its page 2 holds one footer paragraph and page 1 ends at 836.4 of 842),
`041122-Account_Opening_Form` and `Account_Opening_Form_Fillable_filled` (14 pages against 9),
`Prakashan_Print_Fidelity_Handbook` (19 against 10), `59_landscape_mixed_portrait` (3 against 2),
`401_trifold_brochure`, `itr-computation-with-slab-table`, `newsletter-3col-header-footer`,
`newspaper-2col-fullwidth-headline`, `script-devanagari-heavy-08`.
