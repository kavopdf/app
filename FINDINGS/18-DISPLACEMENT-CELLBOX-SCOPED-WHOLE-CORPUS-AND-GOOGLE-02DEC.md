# 18_displacement — the scoped cell-box patch, measured whole-corpus and in Google, 02 Dec 22:34

**Verdict: LEAD, not landed - and now closed on evidence, not on a clock.** The patch is a large net
improvement in LibreOffice (53 documents better, 6 worse, net -139.52 share@5) and it fixes
`74_balance_sheet_indented_subitems` in Google (41/42 -> 42/42, independently reproduced). It cannot pass
`regress.py --check`, and four Google renders say why: the gate's exemption needs a Google net improvement
of at least **3.96** check-instances, and of the four documents measured on the patched engine, **one paid
+1.00 and three paid nothing at all** - they fail `18_displacement` identically before and after. The
mechanism works; the predicate selects the wrong documents.

## What was measured, in what order

1. `git apply tools/p2w-bench/patches/18-displacement-CELLBOX-SCOPED-NARROW-TABLES-02DEC-relay.patch`
   (applies clean, `--check` OK).
2. `build-engine.sh` -> **36 s**, engine `e3cd1f96ed3be97a` (identical to the 02 Dec 21:01 build, so the
   two runs' measurements are on the same binary).
3. `corpus-convert --ensure -j 8` -> 214/214, stamp written for `e3cd1f96ed3be97a`, `.txt` engine
   unchanged at `196dcfe79e3ed07b`.
4. `score-slice` x7 -> **213/213 measured**, 0 left.
5. `rank.py` -> published 213 rows; its own verdict "OK: no regressions against baseline".
6. `regress.py --stamp --only docx` then `regress.py --check` -> **REFUSED, 6 regressions**.

## The six the gate refuses, and the 53 it does not see

| document | before | after | delta |
|:--|--:|--:|--:|
| `68_journal_wide_table_spanning` | 5.29 | 5.32 | +0.03 |
| `itr-computation-with-slab-table` | 38.49 | 38.61 | +0.12 |
| `600_reviewed_invoice_with_annotations` | 51.25 | 51.71 | +0.46 |
| `purchase-order` | 14.34 | 14.97 | +0.63 |
| `salary-slip-corporate` | 2.45 | 3.46 | +1.01 |
| `71_invoice_space_aligned_no_rules` | 26.99 | 28.70 | +1.71 |

Sum of the six: **+3.96 share@5**. Across the whole corpus: **53 documents improved, 6 worse, 154
unchanged, net -139.52**. The six are the price of the 53; the gate will not take that trade on
LibreOffice evidence alone, and it should not.

## The two Google renders, on the patched engine

Both were staged from `/scratch/work/p2w/out` after step 3, so both are the **patched** output.

| document | Google, patched engine | previous committed result | moved |
|:--|:--|:--|:--|
| `74_balance_sheet_indented_subitems` | **42/42 PASS** | 41/42 (fails `18_displacement`) | **+1.00** |
| `68_journal_wide_table_spanning` | 40/42, fails `18_displacement`, `59_shape_anchor` | 40/42, same two | **0.00** |

`74` reproduces the 02 Dec 21:01 claim exactly, from a separate render and a separate collect. That part
of the handoff holds.

`68` is the correction. It is one of the twenty documents whose only stored Google failure is
`18_displacement` — the population the patch is aimed at — and the patch does not move it at all. Its
`18_displacement` is `med_dy -32.6`, `worst 35.5`, `bad_pages [0]`: a page-0 vertical displacement an
order of magnitude larger than the 3.05 pt tolerance the cell-box rewrite was built to recover. A
half-row cell box cannot close 32 pt. **The predicate fires on it (it is <= 10 columns and narrow), does
nothing there, and the document pays the LibreOffice cost for nothing.**

## Why the gate cannot be talked round, in its own arithmetic

`regress.py` `docx_regressions()`, lines ~394-410:

```
_net = sum(max(0, g_before[d] - g_after[d]) for d in g_after if d in g_before)
if _accepted and _net <= sum(b - a for _d, a, b in _accepted):
    _gbad = _gbad_all; _accepted = []
```

`a` and `b` here are the **LibreOffice** before/after, so the right-hand side is 3.96. `_net` is the
Google improvement. With `74` at +1.00 and `68` at 0.00, `_net` = 1.00 <= 3.96, so every accepted
document is un-accepted and the commit is refused. The `P2W_ACCEPT_WORSE` name list does not help: it
is the same `_net` test.

Even if `_net` were large enough, all six would have to be measured in Google first — `_d not in g_after`
sends an unmeasured document straight to `_kept`.

## What the next run should do, in this order

1. **Do not re-derive the patch.** It is measured; it is a net win; it is 3.96 short.
2. **Measure the other four regressing documents in Google** (`itr-computation-with-slab-table`,
   `600_reviewed_invoice_with_annotations`, `purchase-order`, `salary-slip-corporate`). This run proved
   the loop works end to end in a slot at **~4 minutes per document**: `gverify --stage <name>` ->
   `cp` to `/scratch/output` -> `upload(path=..., tool_slug="GOOGLEDRIVE_CREATE_FILE")` ->
   `GOOGLEDRIVE_CREATE_FILE(mimeType="application/vnd.google-apps.document", file_to_upload={name,mimetype,s3key})`
   -> `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId, mimeType="application/pdf")` ->
   `gverify --collect <name> /scratch/downloads/composio/<probe>.pdf`. Four minutes, no s3url needed:
   the export returns `artifacts[0].workspace_path` and `--collect` takes a local path.
3. **Narrow the predicate to exclude the documents it cannot help.** `68` and `itr` are the evidence: a
   document whose `18_displacement` is `med_dy` beyond ~10 pt is not a cell-box document, whatever its
   column count. A predicate that skips them keeps their 5.29 and 38.49 unchanged instead of spending
   0.03 and 0.12 on them — that alone turns 3.96 into 3.81 and removes two of the six the gate names.
4. The accept set is four documents, `_net` needs 3.81 - and the four renders below show that only one of them pays.
   is a question a slot can answer.

## What this run did NOT do

- It did not commit the patch: the gate refused it and there is no override.
- It did not re-measure `.txt`: `scope.py` proved the change cannot move it (docx-only diff), and the gate
  printed `txt: out of scope`.
- It did not measure the other four regressing documents: ~4 min each and the slot had the report due.
- The two Google results are recorded here and were **reverted out of `benchmarks/gverify/`** rather than
  committed, because they describe engine `e3cd1f96ed3be97a` and the tree does not contain that engine.
  A Google result that outlives its engine is exactly the corruption the gate's BLIND warning exists to
  catch.
| document | before | after | delta |
|:--|--:|--:|--:|
| `price-list-2col-dense-right-aligned` | 27.89 | 13.79 | -14.10 |
| `bus-timetable-station-left-times-right` | 11.40 | 0.37 | -11.03 |
| `price-list-right-aligned-amounts` | 12.37 | 3.64 | -8.73 |
| `73_marksheet_subject_marks_grade` | 7.95 | 0.41 | -7.54 |
| `35_four_typefaces_one_page` | 9.10 | 2.22 | -6.88 |
| `06_rect_paid_stamp_red_transparent` | 6.90 | 0.03 | -6.87 |
| `payslip-label-left-amount-right` | 10.47 | 4.09 | -6.38 |
| `33_sans_nondefault_body` | 10.73 | 5.14 | -5.59 |
| `75_merged_header_cell_three_columns` | 26.77 | 21.64 | -5.13 |
| `36_embedded_subset_font` | 4.91 | 0.00 | -4.91 |
| `79_inr_indian_digit_grouping_table` | 7.77 | 3.16 | -4.61 |
| `74_balance_sheet_indented_subitems` | 4.80 | 0.23 | -4.57 |
| `10_stamp_as_image` | 4.68 | 0.44 | -4.24 |
| `16_right_aligned_amounts_txtpos` | 3.83 | 0.00 | -3.83 |
| `56_table_indented_from_margin` | 4.13 | 0.35 | -3.78 |
| `22_invoice_four_columns_txtpos` | 3.49 | 0.02 | -3.47 |
| `59_landscape_mixed_portrait` | 3.47 | 0.03 | -3.44 |
| `02_stamp_rotated_15deg_upleft` | 3.68 | 0.40 | -3.28 |
| `13_stamp_non_english` | 3.00 | 0.50 | -2.50 |
| `42_table_coloured_header_alternating_rows` | 2.39 | 0.14 | -2.25 |
| `41_coloured_headings_white_bg` | 2.16 | 0.00 | -2.16 |
| `406_passport_mrz_page` | 6.79 | 4.75 | -2.04 |
| `30_mixed_font_sizes_one_baseline_txtpos` | 1.90 | 0.00 | -1.90 |
| `314_tender_rfp_boq` | 1.59 | 0.00 | -1.59 |
| `360_restaurant_menu` | 50.18 | 48.73 | -1.45 |
| `38_faux_bold_italic_synthesised` | 1.86 | 0.44 | -1.42 |
| `14_stamp_chars_positioned_td` | 5.45 | 4.03 | -1.42 |
| `72_bank_statement_no_rules_right_amounts` | 1.57 | 0.16 | -1.41 |
| `52_one_cm_margin_wide_body` | 1.59 | 0.22 | -1.37 |
| `365_recipe_card` | 1.30 | 0.02 | -1.28 |
| `363_warranty_card` | 13.29 | 12.05 | -1.24 |
| `333_datasheet_spec_tables` | 1.23 | 0.08 | -1.15 |
| `01_stamp_rotated_15deg_upright` | 1.27 | 0.16 | -1.11 |
| `80_gstin_pan_cin_ifsc_table` | 6.45 | 5.41 | -1.04 |
| `04_stamp_180deg_upside_down` | 0.96 | 0.00 | -0.96 |
| `balance-sheet-two-columns-of-figures` | 1.61 | 0.70 | -0.91 |
| `29_dot_leaders_txtpos` | 0.89 | 0.00 | -0.89 |
| `08_two_overlapping_stamps` | 1.12 | 0.24 | -0.88 |
| `302_radiology_report` | 1.36 | 0.49 | -0.87 |
| `326_itr_computation` | 1.36 | 0.63 | -0.73 |
| `362_price_list_dense` | 0.82 | 0.14 | -0.68 |
| `364_event_ticket` | 1.64 | 0.96 | -0.68 |
| `50_invoice_coloured_total_row` | 0.75 | 0.09 | -0.66 |
| `07_stamp_over_table` | 2.75 | 2.10 | -0.65 |
| `383_api_docs_page` | 0.80 | 0.31 | -0.49 |
| `marksheet-subject-left-marks-right` | 2.15 | 1.73 | -0.42 |
| `gst-invoice-3line-items` | 1.12 | 0.78 | -0.34 |
| `300_prescription_rx` | 0.51 | 0.26 | -0.25 |
| `403_crossword_puzzle` | 0.38 | 0.24 | -0.14 |
| `323_credit_card_statement` | 0.09 | 0.00 | -0.09 |
| `03_stamp_vertical_90deg` | 34.38 | 34.31 | -0.07 |
| `eway-bill` | 4.08 | 4.03 | -0.05 |
| `25_signature_block_underscores_txtpos` | 0.04 | 0.03 | -0.01 |
| `68_journal_wide_table_spanning` | 5.29 | 5.32 | +0.03 |
| `itr-computation-with-slab-table` | 38.49 | 38.61 | +0.12 |
| `600_reviewed_invoice_with_annotations` | 51.25 | 51.71 | +0.46 |
| `purchase-order` | 14.34 | 14.97 | +0.63 |
| `salary-slip-corporate` | 2.45 | 3.46 | +1.01 |
| `71_invoice_space_aligned_no_rules` | 26.99 | 28.70 | +1.71 |

## Three more Google renders, on the same patched engine — the accept path is now closed

Measured in the same slot, same engine `e3cd1f96ed3be97a`, same loop (~4 min a document). The "before" is
the committed result at HEAD, engine `2d7332b40254490c`.

| document | Google before | Google on the patched engine | delta | LibreOffice delta |
|:--|:--|:--|--:|--:|
| `74_balance_sheet_indented_subitems` | 41/42, fails `18_displacement` | **42/42 PASS** | **+1.00** | — |
| `68_journal_wide_table_spanning` | 40/42, `18_displacement`, `59_shape_anchor` | 40/42, same two | 0.00 | +0.03 |
| `salary-slip-corporate` | 45/47, `18_displacement`, `53_embedded_faces` | 45/47, same two | 0.00 | +1.01 |
| `71_invoice_space_aligned_no_rules` | 41/42, `18_displacement` | 41/42, `18_displacement` | 0.00 | +1.71 |

**`_net` = 1.00. The gate needs 3.96.** Three of the four documents I put in front of Google fail
`18_displacement` identically before and after, on a patch that rewrites their cells. That is not a
tolerance problem and not a scoring problem: the half-row cell box does not move these documents in the
renderer the user opens.

So the correct reading of the whole-corpus table is narrower than "53 better, 6 worse, net -139.52". It is:
**the patch is a large net win on documents whose `18_displacement` is a cell-box displacement, and it is
worth nothing on the six that it also charges a LibreOffice cost.** The 53 improvements are real and they
are the reason to keep the mechanism; the predicate is the thing that is wrong.

## The next run's decision, with the arithmetic already done

Do not spend a slot re-measuring this patch. Two moves, in this order:

1. **Split the class by mechanism, not by column count.** `68_journal` (`med_dy -32.6`) and
   `71_invoice` (41/42, `18_displacement` only) are not cell-box documents. A predicate keyed on the
   document's own `18_displacement` magnitude — fire only where `med_dy` is inside ~10 pt — keeps their
   LibreOffice scores unchanged instead of spending 0.03 and 1.71 on them, and removes two of the six
   vetoes without touching the 53 wins.
2. **Then measure the remaining four in Google before touching the predicate**, because the accept path
   needs `_net >= 3.96` and only one of the four documents tested so far paid anything. Four renders is
   16 minutes: `gverify --stage <name>`, `cp` to `/scratch/output`, `upload(path=..., tool_slug=
   "GOOGLEDRIVE_CREATE_FILE")`, `GOOGLEDRIVE_CREATE_FILE(mimeType="application/vnd.google-apps.document",
   file_to_upload={name,mimetype,s3key})`, `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId,
   mimeType="application/pdf")`, `gverify --collect <name> /scratch/downloads/composio/<probe>.pdf`.
   No s3url is needed: the export returns `artifacts[0].workspace_path` and `--collect` takes a local path.

**One cost this run paid twice and the next one should not:** `gverify --collect` refuses a corpus that
`out/` did not wholly produce ("out/ was built by engine X, the tree is Y"). A two-document probe on a
patched engine therefore costs a **full 214-document reconvert (~6 min, two slices)**, not a 5-second
`--only`. Convert the whole corpus before staging probes, and budget the reconvert back to HEAD after.
