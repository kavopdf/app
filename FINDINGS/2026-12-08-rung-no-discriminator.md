# The rung has no row-level discriminator, and the 38/11 split is partly noise

Measured 08 Dec by a read-only subagent against `origin/fixer/rung-atleast-08dec`, whose
`RANKING.csv` is the rung-off arm.

## The two lists

Worse under rung-off (share5 before -> after): itr-computation-with-slab-table 17.08 -> 39.87,
71_invoice_space_aligned_no_rules 14.32 -> 25.27, table-inside-two-column-page 30.72 -> 35.87,
03_stamp_vertical_90deg 23.28 -> 26.15, 406_passport_mrz_page 2.03 -> 3.45,
text-held-twice-shadow-text 29.15 -> 30.29, 29_dot_leaders_txtpos 0.00 -> 0.89,
64_newspaper_uneven_columns_ad_boxes 3.00 -> 3.46, 40_devanagari_shaping_font 10.09 -> 10.48,
script-gujarati-04 0.05 -> 0.38, 77_arabic_rtl_document 11.57 -> 11.89.

Better: salary-slip-factory-wages 35.15 -> 0.73, marksheet-university-consolidated 27.14 -> 0.64,
mobile-bill 20.22 -> 1.55, 41_coloured_headings_white_bg 14.14 -> 0.00, 365_recipe_card
13.84 -> 0.02, 10_stamp_as_image 5.90 -> 0.00, 311_fir_police_form 5.59 -> 0.00, 332_bom_on_drawing
2.83 -> 0.00, and 30 more.

## Why no predicate works

Every row property overlaps: `hRule` is `atLeast` on both sides; `rowHeightTw` runs
180..13566 on the worseners and 180..880 on the improvers; `keepRows <= 10`, ruled/whitespace,
and the `rungRepairs()` true-fraction (71_invoice, 03_stamp, 406, 29_dot_leaders and 40_devanagari
are 100% repair rows and still worsen; 41_coloured, 365_recipe, 56_table, 10_stamp and 332_bom are
also 100% repair rows and improve). Only page-break crossing separates one document (itr-slab,
`keepRows` 7 of 11).

## The noise floor

Four of the 38 "improvers" contain no table at all - hand-note-ruled-01, scan-form-clean-05,
scan-form-shadow-06, scan-tilted-08 - with `ntbl=0`, zero `w:trHeight` rows and a **byte-identical
document.xml between the two arms**, and they still move 0.35, 0.33, 0.06 and 0.06 share5. The
render-to-render noise of this instrument is therefore about 0.35 share5, which is the same size as
script-gujarati-04 (+0.33) and 77_arabic (+0.32) - two of the three regressions that refused the
patch. The 38/11 count is not yet a signal a predicate can be fitted to; the arm needs a repeat
run with the four table-free documents removed before anyone tries again.
