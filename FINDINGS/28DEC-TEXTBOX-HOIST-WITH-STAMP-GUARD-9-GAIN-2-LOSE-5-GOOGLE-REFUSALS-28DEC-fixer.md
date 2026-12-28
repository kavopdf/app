# The textbox hoist with the stamp guard, measured in Google: 9 documents gain, 2 lose, 5 refused

**28 Dec 2026 · fixer slot 12:58 IST · engine arm `be18fcd95db3a4c5` · 04_chars_missing attempt 3/3 ·
REVERTED**

## What was built

`git apply FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch` (applies cleanly to HEAD) **plus** the one
change the 07 Dec finding asked for: `ctx.inHoist = true` around `stampBox`'s `anchorShape` call, so
a stamp's words are never hoisted into the flow. `ctx.inHoist` already means "a box written from here
stays a box" (the recursion guard); the stamp path just sets it for its own anchor write.

Built, 244 converted (3.8 min), **32 of 244 `word/document.xml` moved**. The 07 Dec port moved more
(its document set included the stamps); with the stamp guard the moved set is 32.

## Measured in Google, all 32, through gcheck

`gh release create p2w-txbxhoist-28dec`, 32 assets, `gcheck.py --tag p2w-txbxhoist-28dec --suffix
hoist28dec --jobs 4` (28 in one program, the other 4 in a second).

    9 documents GAIN Google checks
      20_numbered_list_separate_column_txtpos  36 -> 42
      323_credit_card_statement                36 -> 40
      69_two_col_legal_numbered_clauses        31 -> 35
      gst-invoice-horizontal-rules-only        32 -> 35
      80_gstin_pan_cin_ifsc_table              35 -> 37
      311_fir_police_form                      42 -> 44
      65_two_col_full_width_figure_caption     34 -> 35
      66_two_col_footnotes_bottom              35 -> 36
      Prakashan_Print_Fidelity_Handbook        30 -> 31

    2 documents LOSE Google checks
      400_comic_page_speech_bubbles            35 -> 33
      legal-lineno-table-04                    39 -> 38

    5 documents become PAGE-COUNT REFUSED in Google (2 pages where the source has 1)
      322_mutual_fund_factsheet
      330_cad_drawing_sheet
      331_pid_diagram
      eq-matrix-05
      magazine-2col-pullquote-spanning

    LibreOffice (the proxy): 23 worse, 1 better, 8 same.

## Why it is reverted

A refusal is not a trade. Stage A is zero refusals on both renderers and `regress.py --check` refuses
a change that makes a document refused that was not refused before. Google refused went 0 -> 5 on
this arm and two documents lost checks, so the arm fails on Google itself - the 07 Dec argument that
"the proxy is the wrong instrument" is not what killed it.

## What the next run knows that 07 Dec did not

* The stamp guard works: none of the five stamp documents the 07 Dec port made worse is in this
  arm's moved set at all (11_stamp_with_signature_image, 04_stamp_180deg_upside_down,
  03_stamp_vertical_90deg, 05_round_company_seal_curved_text, 08_two_overlapping_stamps).
* The hoist buys real Google checks on 9 documents and it overflows the sheet on 5 - a hoisted line
  is a flow line now, so the page it lands on has to hold it. Any future form of this arm has to
  answer the page fit first (a hoist that does not fit the page must leave the box alone), and it
  still has to answer the two losses.
* 04_chars_missing is now at 3 of 3 attempts and SKIPPED. Do not spend another slot on it until the
  row is reset (`skip.py --reset`).

## State after the revert

engine `2adf93eb9e144e04`, corpus reconverted (1.7 min), stores restored from HEAD.
`gverify.py --report`: google **30 clean of 244**, libreoffice **75**, refused **0 of 244** on both
gates, 244 of 244 current. `snapshot.py`: 68 frozen, 0 open, CLEAR.
