# 22 of the 190 refusals re-measured in Google: every one scores, 5 are CLEAN

**08 Dec 2026 · fixer run 13:57 · the evidence for `6fc88ecea`, extended**

The scoped per-page auto line box (`6fc88ecea`) is measured here on **22** of the 190 documents the
store holds as `page_count_refused`. Each one is a real Drive round-trip —
`probe-docx.sh` builds the .docx, publishes it, uploads to Drive, converts to a Google Doc, exports
the PDF, and scores it against the source with `verify_google.py`. Nothing here is a model.

## The table

| # | document | before (store) | after (Google, this engine) | verdict |
|--:|:--|:--|:--|:--|
| 1 | `19_hanging_indent_txtpos` | 2 pages, refused | **42/42** | **CLEAN** |
| 2 | `18_centred_heading_left_body_txtpos` | 2 pages, refused | **42/42** | **CLEAN** |
| 3 | `26_footnote_marker_bottom_note_txtpos` | 2 pages, refused | **42/42** | **CLEAN** |
| 4 | `304_package_insert_small_print` | refused | **42/42** | **CLEAN** |
| 5 | `317_rti_response` | refused | **42/42** | **CLEAN** |
| 6 | `41_coloured_headings_white_bg` | 36/42, 2 pages | 41/42, 1 page | scored |
| 7 | `24_address_block_indents_txtpos` | refused | 41/42 | scored |
| 8 | `16_right_aligned_amounts_txtpos` | refused | 38/42 | scored |
| 9 | `22_invoice_four_columns_txtpos` | refused | 38/42 | scored |
| 10 | `17_three_column_widths_txtpos` | refused | 37/42 | scored |
| 11 | `25_signature_block_underscores_txtpos` | refused | 37/42 | scored |
| 12 | `72_bank_statement_no_rules_right_amounts` | refused | 37/42 | scored |
| 13 | `73_marksheet_subject_marks_grade` | refused | 37/42 | scored |
| 14 | `322_mutual_fund_factsheet` | refused | 37/47 | scored |
| 15 | `79_inr_indian_digit_grouping_table` | refused | 36/42 | scored |
| 16 | `35_four_typefaces_one_page` | refused | 36/42 | scored |
| 17 | `33_sans_nondefault_body` | refused | 36/42 | scored |
| 18 | `323_credit_card_statement` | refused | 36/47 | scored |
| 19 | `20_numbered_list_separate_column_txtpos` | refused | 36/42 | scored |
| 20 | `21_form_labels_x60_values_x300_txtpos` | refused | 34/42 | scored |
| 21 | `15_stamp_on_scanned_page` | refused | 33/42 | scored |
| 22 | `306_clinical_protocol_synopsis` | refused | 44/47 | scored |

**22 of 22 stopped being refused and started being scored. 5 of 22 are CLEAN.**

## What that means for the pipeline's own count

A refused document is excluded from every clean count, so 190 documents were invisible in the one
number the pipeline steers by. Before this run that number was **0 clean of 54 scored**. Measured on
22 of the 190, on this engine, it is **5 clean** — and the store still says 0 because it has not been
refreshed.

## What is still refused, and it is the stamp family

`15_stamp_on_scanned_page` now scores but at 33/42, the worst of the 22, and `365_recipe_card`
(probed separately) is **still two pages**. The stamp documents and `365` overflow on a **table row
and an image**, not on accumulated line drift, so the line box is not their lever. They need their
own attempt and this file does not claim them.

## Limits

* 22 of 190 measured. The remaining 168 need `refresh-all.sh` or the `:20 gverify` cron.
* Each row is one measurement on one engine. A document that scored 36/42 here has 6 checks left and
  is work, not a pass.
