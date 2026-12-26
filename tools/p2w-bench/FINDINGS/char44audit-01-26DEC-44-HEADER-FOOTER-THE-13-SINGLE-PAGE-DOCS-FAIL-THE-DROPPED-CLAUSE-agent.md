# 26 DEC — agent read: the 13 single-page `44_header_footer` documents fail the check's COMPLETENESS clause (`dropped`, not `lost`) — `footPart()` already runs on all 13

**Agent:** read-only, 26 Dec 2026, clone at HEAD `108b18688a15b3fc`. Nothing edited, nothing built.

## The answer

The 29 Google records carrying `44_header_footer` in `failed` split 16 multi-page / 13 single-page.
The 13 are: `15_stamp_on_scanned_page`, `20_numbered_list_separate_column_txtpos`,
`322_mutual_fund_factsheet`, `331_pid_diagram`, `353_admit_card`,
`65_two_col_full_width_figure_caption`, `66_two_col_footnotes_bottom`,
`69_two_col_legal_numbered_clauses`, `80_gstin_pan_cin_ifsc_table`,
`gst-invoice-horizontal-rules-only`, `magazine-2col-pullquote-spanning`,
`policy-2col-spanning-section-heading`, `script-gujarati-04`. All 13 have `pages == want == 1`.

**A one-page source has no repeating band line**, so the check's claim population `rep` is empty
(`verify_google.py:4402-4406`) and the verdict falls to the completeness clause `dropped`
(`:4413-4419`): a band line whose **text** never reaches Google's export. `_find(l, False)` matches
on text alone (`:4392-4397`), so the failing line is absent, not displaced — and `out_runs` is built
from *matched* pairs (`:6496-6499`), so no out-of-tolerance run in the store can be the cause.

**`footPart()` already runs on all 13** — its gate is `result.pages.size() != 1`
(`DocxWriter.java:3568`, call `:3571`), which every one of them passes. So the section-footer
construct has nothing left to give on these 13.

**The one construct named for this clause** is the `wps:txbx` text hoist: `DocxWriter.java:684-695`
("Google Docs does not read the text of a floating drawing … the same boxes are what fails
`44_header_footer`"), measured 35/42 → 42/42 on `65_two_col_full_width_figure_caption`
(`FINDINGS/txbx-01-TEXTBOX-HOIST-PROVEN-AND-CENSUS-04DEC-fixer.md:18-25`) and word-loss measured on
`80_gstin_pan_cin_ifsc_table`. It is not in HEAD and is blocked by the LibreOffice proxy
(`FINDINGS/TXBX-HOIST-PORTED-MEASURED-AND-BLOCKED-BY-THE-PROXY-07DEC-fixer.md`).

## Limits

The store keeps no per-check detail for `44` (`verify_google.py:4419` returns the tuple, nothing
persists it), so which band line is dropped per document is not recorded.
