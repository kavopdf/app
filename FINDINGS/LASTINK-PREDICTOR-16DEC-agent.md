# Is a page's SOURCE last-ink y a usable predictor of the Google page break?

Measured 16 Dec 2026 on engine fingerprint `7cef7b3b4a2da27c` (read with `regress.engine_fingerprint('docx')`).

Tools: PyMuPDF 2.2 for the source geometry; the repo's `ConvertAll` with `-Dp2w.debugFlow=1 -Dp2w.debugBudget=1` for the writer lines (the `BUDGET ...` line is gated on `debugBudget`, so both flags are needed); `corpus-fetch.sh` for the 244-document corpus; `build-engine.sh` for the build.

Google page counts are the ones stated in the brief - Google rendering is not reachable from this sandbox, so they were NOT re-measured in this run.

## Table

| # | document | src pg | sheet tw | ink y p1 (tw) | ink y last pg (tw) | p1 lines/boxes | writtenTw | exact+extra | budget | Google pg | err written | err ex+extra |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 041122-Account_Opening_Form | 9 | 16838 | 16869 | 16869 | 301 / 82 | 16742 | 22667 | 16836 | 12 | -127 | +5798 |
| 2 | Account_Opening_Form_Fillable_filled | 9 | 16838 | 16869 | 16869 | 315 / 91 | 16720 | 22696 | 16836 | 12 | -149 | +5827 |
| 3 | Prakashan_Print_Fidelity_Handbook | 10 | 16838 | 15204 | 16838 | 50 / 28 | 8500 | 11279 | 16836 | 12 | -6704 | -3925 |
| 4 | 300_prescription_rx | 1 | 16838 | 16049 | 16049 | 50 / 17 | 16002 | 18753 | 16836 | 2 | -47 | +2704 |
| 5 | 330_cad_drawing_sheet | 1 | 11906 | 11706 | 11706 | 40 / 19 | 11339 | 12105 | 11904 | 2 | -367 | +399 |
| 6 | eq-matrix-05 | 1 | 16838 | 9936 | 9936 | 93 / 48 | 8447 | 13007 | 16836 | 2 | -1489 | +3071 |
| 7 | itr-computation-with-slab-table | 1 | 16838 | 19383 | 19383 | 114 / 42 | 16773 | 17639 | 16836 | 2 | -2610 | -1744 |
| 8 | price-list-right-aligned-amounts | 1 | 16838 | 16075 | 16075 | 163 / 44 | 16056 | 17133 | 16836 | 2 | -19 | +1058 |
| 9 | script-devanagari-heavy-08 | 1 | 16838 | 12832 | 12832 | 32 / 18 | 12791 | 15508 | 16836 | 2 | -41 | +2676 |
| 10 | 305_vaccination_certificate | 1 | 16838 | 15669 | 15669 | 89 / 63 | 15688 | 17474 | 16836 | 1 | +19 | +1805 |
| 11 | 361_product_catalogue_grid | 1 | 16838 | 16069 | 16069 | 33 / 32 | 16047 | 21650 | 16836 | 1 | -22 | +5581 |
| 12 | 62_two_col_newsletter_pull_quote | 1 | 16838 | 16150 | 16150 | 36 / 15 | 16121 | 23196 | 16836 | 1 | -29 | +7046 |

`ink y p1` = lowest ink on page 1 (max y1 over text spans, image boxes and vector paths), twips = points x 20. `writtenTw` = the `BUDGET written=` value on page 1; `exact+extra` = that written plus `extra=` on the same line (identical to `AUTOPAGE exact=` + `AUTOPAGE extra=`). `budget` = `BUDGET ... budget=`.

Text-only ink (spans only) where it differs from all-ink: itr 16844 tw (its table strokes run 127 pt below the sheet, 969.15 pt on an 841.89 pt page); 041122 and Account_Opening_Form_Fillable_filled 16869 tw is a page-number footer drawn 1.5 pt below the mediabox.

## Per-document error, twips

| set | mean abs err written | median | mean abs err exact+extra | median | written closer |
|---|---|---|---|---|---|
| nine | 1284 | 149 | 3022 | 2704 | 7/9 |
| three | 23 | 22 | 4811 | 5581 | 3/3 |

With text-only ink the nine become mean 994 / median 127 (written) against 2922 / 2704 (exact+extra), written closer 8/9; the three are unchanged.

## Why the closeness of writtenTw to ink is not evidence

`writtenTw` is clamped: it is the writer's height after the page is fitted to the budget, so it cannot exceed ~16836. Eight of the nine errors are negative (written below ink), and the two documents where written sits furthest from ink are the two whose source page is nowhere near full (Prakashan -6704, eq-matrix -1489). On the six near-full single-sheet documents (300, price, 305, 361, 62) the two quantities agree within 47 tw - and that group still splits 2 break / 3 fit.

## Discrimination test

Best achievable single monotone threshold ("predict a break above t") over the 12:

| quantity | best correct | false positives | false negatives |
|---|---|---|---|
| ink y p1 (tw) | 9/12 | 3 | 0 |
| writtenTw | 9/12 | 3 | 0 |
| exact+extra | 9/12 | 3 | 0 |
| ink y / sheet height | 9/12 | 3 | 0 |
| headroom (budget - written) | 9/12 | 3 | 0 |
| headroom (budget - exact+extra) | 9/12 | 3 | 0 |

Every one of them is the degenerate rule "always predict a break" (9 breaks out of 12, the 3 false positives being exactly the calibration set). No threshold on any of these quantities beats it.

Ink as a fraction of its own sheet, in order: eq-matrix 0.590 (breaks), devanagari 0.762 (breaks), Prakashan 0.903 (breaks), **305 0.931 (fits)**, **300 0.953 (breaks)**, **361 0.954 (fits)**, **price 0.955 (breaks)**, **62 0.959 (fits)**, 330 0.983 (breaks, landscape sheet 11906 tw), 041122 1.002 (breaks), Account_Opening_Form_Fillable_filled 1.002 (breaks), itr 1.151 (breaks). Four of the five tightest values in the whole set alternate break / fit.

The writer's identity fails in both directions: `exact+extra` exceeds the budget on 6 of the 9 and on all 3 of the calibration documents, and script-devanagari-heavy-08 is 1328 tw *under* budget (15508 against 16836) with no `AUTOPAGE` line at all, yet Google breaks it.

## Conclusion

1. No. The source's last-ink y is not a better predictor of the Google break than `exact+extra` - the best threshold on either gets 9/12, which is exactly what the constant answer "every one of these breaks" gets, so neither carries any signal.
2. `writtenTw` is numerically the closest of the three to the ink (nine: median error 149 tw against 2704 for exact+extra; three: 22 against 5581), but that is a clamped quantity - it is held at or under the 16836 budget while itr's ink runs 2545 tw past its own sheet - and where written and ink do agree (five near-full single-sheet documents, within 47 tw) Google still splits 2 breaks to 3 fits.
3. The decisive number is the interleaving: 305 at 0.931 of its sheet fits, 300 at 0.953 breaks, 361 at 0.954 fits, price at 0.955 breaks, 62 at 0.959 fits - a source-ink threshold is simultaneously false-positive on 361 and 62 and false-negative on eq-matrix (0.590, 6702 tw shorter) and devanagari (0.762).
4. What the numbers suggest instead is that the outcome is construct-dependent, not height-dependent: the two largest per-line excesses in the set (361 at 169.8 tw/line, 62 at 196.5 tw/line, both grid/box pages) are on documents Google renders on ONE page, so the accumulated `extra` is over-charging exactly the constructs Google does not re-lay; the measurement to make next is per-construct Google growth, not another page-level height.
5. Caveats: Google page counts are the brief's, not measured here; "last ink" is contaminated on three documents by off-sheet ink (itr's table strokes 127 pt below the sheet, the two account forms' footer 1.5 pt below the mediabox); and only page 1 and the last page were measured.
