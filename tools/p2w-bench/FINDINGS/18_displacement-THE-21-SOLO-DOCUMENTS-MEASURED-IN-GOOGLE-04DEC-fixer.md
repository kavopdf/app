# 18_displacement — what Google actually says about the 21 documents that fail only this check

**Run:** 04 Dec 2026, fixer slot 03:23. **Source:** the committed Google store, `benchmarks/gverify/*.json`
and `benchmarks/gverify-lo/*.json`; no new render was made for this table. Sub-agent self-report,
re-quoted here so the next run does not have to re-derive it.

The leverage table prices `18_displacement` at **51.8 clean documents** — the largest single check in the
corpus. Twenty-one documents fail **nothing else**. If those 21 were cleared, the corpus would go from
60 clean to 81 in one class. So the first question is not "how do we move the ink" but "which of the 21
are actually displaced in the renderer the user opens".

`dy = render − source`; positive means the render's baseline sits lower than the page drew it.

| # | document | Google | Google `med_dy` | Google `worst_dy` | LO fails 18? | LO `med_dy` | bucket |
|--:|:--|:--|--:|--:|:--|--:|:--|
| 1 | table-inside-two-column-page | 46/47 | +8.0 | 69.2 | yes | −7.7 | A |
| 2 | 403_crossword_puzzle | 41/42 | −7.7 | 10.6 | **no** | +1.1 | A |
| 3 | 320_balance_sheet_statutory | 46/47 | +7.2 | 16.2 | **no** | +0.3 | A |
| 4 | price-list-2col-dense-right-aligned | 41/42 | +5.8 | 8.8 | yes | +4.4 | A |
| 5 | bus-timetable-station-left-times-right | 41/42 | +4.2 | 5.9 | yes | +3.2 | A |
| 6 | 70_magazine_drop_cap_photo_caption | 41/42 | +2.9 | 3.1 | **no** | +0.1 | A |
| 7 | 71_invoice_space_aligned_no_rules | 41/42 | +2.9 | 26.3 | yes | +3.3 | A |
| 8 | eway-bill | 46/47 | −2.7 | 4.7 | yes | −4.0 | A |
| 9 | 341_shipping_manifest | 46/47 | +2.4 | 21.4 | **no** | +0.4 | A |
| 10 | 325_demat_holdings_statement | 46/47 | +2.2 | 7.9 | **no** | +0.4 | A |
| 11 | legal-pleading-us-01 | 41/42 | +2.0 | 5.4 | **no** | +0.0 | A |
| 12 | gst-invoice-3line-items | 46/47 | −1.9 | 2.9 | no | −0.1 | band |
| 13 | landscape-page-inside-portrait-document | 46/47 | −1.6 | 3.1 | yes | −1.0 | band |
| 14 | 74_balance_sheet_indented_subitems | 41/42 | +1.5 | 4.6 | yes | +1.7 | band |
| 15 | two-tables-stacked-with-no-gap | 46/47 | −1.2 | 2.9 | yes | −2.5 | band |
| 16 | 72_bank_statement_no_rules_right_amounts | 41/42 | −1.0 | 3.5 | yes | +1.7 | band |
| 17 | 303_discharge_summary | 46/47 | +0.9 | 3.1 | no | +0.3 | B |
| 18 | table-with-no-header-row | 46/47 | +0.7 | 4.0 | yes | **−5.0** (worst 101.5) | B |
| 19 | marksheet-university-consolidated | 46/47 | −0.6 | 2.6 | yes | −3.5 | B |
| 20 | 306_clinical_protocol_synopsis | 46/47 | −0.4 | 6.6 | yes | −4.3 | B |
| 21 | 342_packing_list | 46/47 | +0.4 | 3.0 | no | −0.6 | B |

## What this says

- **11 of 21 carry real Google displacement** (|med_dy| ≥ 2 pt). These are the targets, and they are real
  in the renderer the user opens, not a proxy artefact.
- **5 are near-zero in Google** (|med_dy| < 1 pt) — 303, table-with-no-header-row, marksheet,
  306, 342 — while four of those five fail 18 in LibreOffice with a much larger number
  (`table-with-no-header-row`: −5.0 / worst 101.5 in LO against +0.7 / 4.0 in Google). The proxy is
  worst on exactly the document the last two runs chose as their acceptance test.
- **5 more are blind in the other direction**: 320, 341, 325, 70, legal-pleading show 2.0–7.2 pt in Google
  while **LibreOffice passes 18 outright**. A run that gates on the LO leg cannot see these five at all.
- **Only 4 of the 21 agree on sign with both ≥ 2 pt** (bus-timetable, price-list, 71_invoice, eway-bill).
  Those four are the only documents where a LibreOffice `dy` may be used to predict Google, and the run of
  04 Dec 03:23 measured two of them in Google and found the sign agreement holds (see
  `18_displacement-ROW-FILL-SPENT-BELOW-THE-TEXT-04DEC-fixer.md`).

**Consequence for the method.** Working check 18 from the LibreOffice leg is working the wrong instrument
on 17 of its 21 documents. The Google store already holds a `med_dy` for every one of them, so the class
can be ranked by the number that matters without a single new render.

**One unreconciled file.** `benchmarks/DISP-TABLE.csv`'s `google_fail_18` column disagrees with the stored
records on four of these documents. The 03 Dec CELLBOX finding flags the same file. Nothing in this table
uses that CSV; the next run should reconcile it or delete the claim that it is a source.
