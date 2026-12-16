# 16 DEC (pixel leg) — `p2w.pitchinline=1` COSTS **101 OF 243** DOCUMENTS ON THE LIBREOFFICE PIXEL LEG, AND CREATES TWO NEW LIBREOFFICE PAGE-COUNT REFUSALS. THE LEDGER WAS RIGHT. DO NOT LAND.

**Question handed to this run:** the 16 Dec fixer slot measured `-Dp2w.pitchinline=1` in Google on the six
single-page page-count refusals, cleared two of them (`price-list-right-aligned-amounts` 2 -> 1,
`script-devanagari-heavy-08` 2 -> 1) with the LibreOffice page count unchanged, and did **not** land it
because the ledger says it costs 101 of 243 documents on the LibreOffice pixel leg and that 101 had never
been re-measured against the current engine. Measure it.

**Answer: it was re-measured on the current engine, and it costs 101 of 243. `regress.py --check` REFUSES.
The flag does not land, document-wide or otherwise.**

Repo `kavopdf/app` at HEAD `329553074`. Every number below was produced by a command in this session on
this pod; where a number is quoted from an earlier run it says so and is marked *not re-measured here*.

---

## 1. The baseline, on the clean tree (step 1)

`bash tools/p2w-bench/pod-prep.sh` -> `corpus: 244 PDFs, 244 scored in RANKING.csv, 0 missing`, JDK, libs,
aar, stubs, engine `12 engine sources + ConvertAll + ConvertOne compiled`. The corpus build it starts was
finished with `corpus-convert.py --ensure` (244/244 in 7 s, `cached for engine 7cef7b3b4a2da27c`).

`python3 tools/p2w-bench/regress.py --check --only docx` on the clean tree:

```
  engine fingerprint : 4eb78a7ef9be2417
  scope of the change: docx   (forced by --only)
  docx bytes : no usable changed-list (DOCX-CHANGED.json is committed and unmodified, so it describes
               the change that wrote it, not this build)
  google-leg : all 244 results carry the engine in the tree
  docx: no document got worse, and no new one joined the debt
  PASS - nothing got worse in the .docx only, and the table matches this engine.
```

**PASS.** So the baseline is sound and the arm can be compared against it.

The HEAD build was copied aside before the arm was built (`/scratch/work/head-out`, 244 `.docx`) and the
HEAD table kept as `/scratch/work/head-RANKING.csv`, so every before/after below is a comparison of two
builds of the same corpus on the same pod, not of a number remembered from a report.

---

## 2. The arm (step 2)

```
P2W_PROPS="-Dp2w.pitchinline=1" python3 tools/p2w-bench/corpus-convert.py --force -j 6
  -> 244 converted in 1.5 min (6 workers) - cached for engine e7da12a2bd498a6b
```

Hashing every `.docx` of the arm against the HEAD build:

```
head docs: 244  arm docs: 244  changed: 244  identical: 0
```

**All 244 documents changed.** No document can be excused on bytes, and no changed-list can narrow this
result — the flag reaches every page of every document, which is what "document-wide" means.

`corpus-convert.py` keys its cache on the flag (`e7da12a2bd498a6b`), so the two builds are distinguishable
in the cache. `regress.py`'s own fingerprint does too once `P2W_PROPS` is exported: the docx fingerprint
goes `7cef7b3b4a2da27c` (HEAD) -> `e7da12a2bd498a6b` (arm). That is the fix the 08:00 run landed, seen
working from the other side.

---

## 3. Scoring the pixel leg (step 3)

`python3 tools/p2w-bench/score-slice.py` (with `P2W_PROPS` exported, so the store and the table carry the
arm's fingerprint) reached **DONE - 243/243 scored** in three slices (~10 minutes on this pod, against the
~43 minutes the brief allowed for). The one exempt document is `416_many_tiny_pages` (`EXEMPT.json`), so
243 is the whole measurable corpus.

`python3 tools/p2w-bench/rank.py` published the arm's table and its own verdict, unprompted:

```
rank.py: 243 rows, 243 scored; worst: Account_Opening_Form_Fillable_filled 98.65, 041122-Account_Opening_Form 98.65, ...
rank.py: STATE.json engine 88337c44c, verdict 'REGRESSION: 39 document(s) worse than baseline'
rank.py: do not commit - the table got worse and the gate will refuse it.
```

---

## 4. The gate's verdict (step 4)

`P2W_PROPS="-Dp2w.pitchinline=1" python3 tools/p2w-bench/regress.py --check --only docx` — the exact text,
copied, not summarised:

```
  engine fingerprint : b1d4ed92d9050b51
  scope of the change: docx   (forced by --only)
  ENGINE CHANGED (docx): table measured on 7cef7b3b4a2da27c, the tree is e7da12a2bd498a6b
             An unmeasured change is not a pass. Re-measure, then --stamp.
  txt: out of scope - scope.py proved this change cannot move it
  docx bytes : no usable changed-list (DOCX-CHANGED.json describes engine 7cef7b3b4a2da27c, the tree is
               e7da12a2bd498a6b - a list from another build names a different set of documents)
               a rise is judged as a regression, as before
  google-leg : BLIND - no Google result carries the engine in the tree
  lo-leg     : BLIND - no LibreOffice result carries the engine in the tree
  docx: 101 REGRESSION(S)
    317_rti_response                             0.65 -> 31.86   share@5 up 0.65 -> 31.86 vs the last commit
    gst-invoice-horizontal-rules-only            0.38 -> 29.57   share@5 up 0.38 -> 29.57 vs the last commit
    340_bill_of_lading                           27.66 -> 29.72   share@5 up 27.66 -> 29.72 vs the last commit
    414_transparency_softmask                    0.00 -> 67.61   share@5 up 0.00 -> 67.61 vs the last commit
    script-bengali-02                            2.84 -> 63.71   share@5 up 2.84 -> 63.71 vs the last commit
    ...
  debt ratchet: 80 document(s) move the debt and are NOT justified in this commit
  google-safe : no construct Google ignores has spread
  REFUSED. This commit would land a regression or an unmeasured engine.
  There is no override. Fix the change or revert it.
```

**REFUSED. Exit 1.** Three separate reasons, and the third is the one that matters:

1. `ENGINE CHANGED (docx)` — the committed table's stamp is HEAD's fingerprint, not the arm's. This is the
   provenance clause, and it is honest: the table in the tree was measured on the default build.
2. `docx: 101 REGRESSION(S)` — 101 documents' `share@5` rose against the last commit's table.
3. `debt ratchet: 80 document(s) move the debt and are NOT justified` — the movement is not one rise in one
   place, it is 80 documents in the frozen debt snapshot deepening or joining.

`--stamp` cannot rescue this either, by design: *"A stamp may record a new engine. It may not record a new
debt."* There is no flag that makes 101 regressions committable, and this run did not look for one.

### The txt half is clean

`bash tools/p2w-bench/txt-gate/regress-txt-gate.sh`:

```
wrote /scratch/work/gate-run/run.json: 244 documents, 0 errors
GATE: PASS   (244 documents compared against 244 in the baseline)
no document got worse on rows, t02, t13, t08 or pushed cells.
```

**PASS.** The flag is a `DocxWriter` construct and moves no `.txt`. This is the one leg it is free on, and it
is worth saying plainly so that no later run reads "the flag failed" as "the flag broke both outputs".

---

## 5. Which documents got worse, and by how much

**101 documents got worse** — the ledger's claim of "101 of 243" is **exact**. Re-measured, on the current
engine, independently, it is 101.

| | |
|---|---:|
| documents compared | 243 |
| `share@5` up (the gate's regression count) | **101** |
| `share@5` down (improved) | 39 |
| `share@5` unchanged | 99 |
| rises of 10 points or more | 34 |
| rises of 25 points or more | 22 |
| documents that cross from clean (`< 5`) to dirty (`>= 5`) | 34 |
| median rise among the documents that rose | 4.07 points |

105 rows rise in the raw store; the gate names 101, because four of the five page-count-debt documents
(`330_cad_drawing_sheet`, `eq-matrix-05`, `price-list-right-aligned-amounts`, `script-devanagari-heavy-08`)
are excused by `DEBT-JUSTIFIED.json` and re-examined by the debt ratchet instead. Both numbers describe the
same build and the difference is exactly the justified set.

### The worst three

| document | share@5 before | share@5 after | rise |
|---|---:|---:|---:|
| `411_nested_xobject_transforms` | 0.00 | **98.33** | +98.33 |
| `413_tagged_pdf_actualtext` | 0.38 | **90.58** | +90.20 |
| `414_transparency_softmask` | 0.00 | **67.61** | +67.61 |

`411` and `414` were **perfect** on the pixel leg (0.00) and are now effectively unreadable as renders. This
is not drift at the edge of the instrument; it is the whole page moving.

Next five, for scale: `410_form_xobject_reused` 0.00 -> 62.44, `417_rotate180_and_mirrored` 5.50 -> 66.79,
`script-bengali-02` 2.84 -> 63.71, `checkbox-blank-05` 0.00 -> 54.07,
`20_numbered_list_separate_column_txtpos` 0.02 -> 52.88.

### The mechanism, stated in one line

`DocxWriter.spacing()` writes the whole pitch into `w:line` and leaves `w:before` at zero. The engine's
`w:line` is an **exact** box measured from the source's baseline grid; LibreOffice, given an exact box, lays
the text on that box and the glyphs no longer sit where the source drew them. The comment's "Tighter, so
content fits; never looser" is true about *height* and false about *position*: the content fits because it
has been moved, and `share@5` — the share of ink more than 5 px from where the page drew it — is exactly the
quantity that measures moving.

---

## 6. The nine Google-refused documents under the flag

`soffice --headless --convert-to pdf` on the arm's `.docx`, page count by PyMuPDF. The HEAD build of the same
nine was rendered the same way in the same session, so "before" is measured too.

| document | source pages | HEAD LO | **arm LO** | share@5 before -> after | verdict |
|---|---:|---:|---:|---|---|
| `041122-Account_Opening_Form` | 9 | 9 | **10** | 99.02 -> 98.65 | **NEW LibreOffice refusal** |
| `Account_Opening_Form_Fillable_filled` | 9 | 9 | **10** | 99.02 -> 98.65 | **NEW LibreOffice refusal** |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 10 | 10 | 68.53 -> 68.51 | unchanged |
| `300_prescription_rx` | 1 | 1 | 1 | 4.76 -> 4.59 | unchanged |
| `330_cad_drawing_sheet` | 1 | 1 | 1 | 7.08 -> **8.32** | page count unchanged, pixel worse |
| `eq-matrix-05` | 1 | 1 | 1 | 23.67 -> **49.52** | page count unchanged, pixel much worse |
| `itr-computation-with-slab-table` | 1 | 1 | 1 | 80.12 -> 79.36 | unchanged |
| `price-list-right-aligned-amounts` | 1 | 1 | 1 | 2.08 -> **8.86** | page count unchanged, pixel worse |
| `script-devanagari-heavy-08` | 1 | 1 | 1 | 1.69 -> **50.55** | page count unchanged, pixel much worse |

**Two of the nine become NEW LibreOffice page-count refusals**, which by itself forbids the flag
document-wide — exactly as the 08:00 run measured, now reproduced on a freshly built arm.

Corpus-wide, from the arm's own scoring store, **exactly two of 243 documents render to more pages than
their source under the flag, and they are these two**. So the page-count damage is bounded and known; it is
not a surprise waiting in the other 234.

### The two documents the flag clears in Google pay for it on the pixel leg

This is the finding that decides the trade, and it is worse than the page counts suggest:

* `price-list-right-aligned-amounts` — Google 2 -> 1 page, and `share@5` **2.08 -> 8.86**: it stops being a
  clean document.
* `script-devanagari-heavy-08` — Google 2 -> 1 page, and `share@5` **1.69 -> 50.55**: half the page's ink
  now sits more than 5 px from where the source drew it.

So the two refusals the flag clears are bought by making the same two documents substantially worse to look
at in the renderer the LibreOffice leg is standing in for. A refusal that is cleared but renders at 50 %
displacement is not a cleared document; it is a document that has been moved from one failure column to
another.

*(The Google page counts in this section — 2 -> 1 for those two, unchanged for the other four single-page
ones — are the 16 Dec 08:00 run's, measured with `gpage-local.py` through Drive. **Not re-measured here:**
this pod has no Google Drive round trip in this session, so Google is quoted, not measured. The LibreOffice
column is measured.)*

---

## 7. The verdict, and the recommendation

**`regress.py --check` REFUSES the flag on the full corpus: 101 of 243 documents worse, 80 of them moving the
frozen debt. The ledger's "101 of 243" was correct and is now measured on the current engine.**

| question | answer |
|---|---|
| does regress refuse? | **yes** — `REFUSED. This commit would land a regression or an unmeasured engine.` exit 1 |
| how many documents worse | **101 of 243** (105 raw rises, 4 of them DEBT-JUSTIFIED page-count rows) |
| worst three | `411_nested_xobject_transforms` 0.00 -> 98.33, `413_tagged_pdf_actualtext` 0.38 -> 90.58, `414_transparency_softmask` 0.00 -> 67.61 |
| new LibreOffice page-count refusals | **2** — `041122-Account_Opening_Form` 9 -> 10, `Account_Opening_Form_Fillable_filled` 9 -> 10 |
| the six single-page refusals | LibreOffice page count unchanged 1 -> 1 on all six, as the 08:00 run found |
| txt gate | **PASS**, 244 compared, 0 worse |

### Recommendation: **do not land**, document-wide or scoped as the flag is written.

**Should it become the default? No.** `DocxWriter.spacing()` would have to write `w:before=0` and
`w:line = before + line` for every paragraph in every document, which is exactly the arm measured here. The
code change is one expression in one method and it is not the question — the question is the 101 documents,
and they answer it.

**What is left, and it is not this flag.** The 08:00 run named the scoping that remains untried: *per page* —
apply the fold only on a page whose `written + extra + pinned` crosses `pageBudgetTw`, the predicate the
writer already computes under `-Dp2w.debugBudget=1`. That would reach at most the pages that are over budget
instead of all 244 documents. It is still not obviously safe: `price-list-right-aligned-amounts` and
`script-devanagari-heavy-08` are precisely pages that *are* over budget, and the fold makes them 8.86 and
50.55. **A per-page fold would land those two movements and not the other 99**, which is a much smaller trade
— but it is a different change, it has not been built, and nothing about it is measured here. It is a
hypothesis with a named predicate, not a result.

---

## 8. What this run did not do

* It did not change the engine, the writer, or the flag. `app/src/main/java/com/kavopdf/app/engine/` is
  untouched in this commit; the tree is HEAD plus this finding.
* It did not measure Google. No Drive round trip was available in this session; the Google page counts quoted
  in §6 are the 08:00 run's and are labelled as such.
* It did not commit the arm's `RANKING.csv`, `STATE.json` or `CENSUS.*`. They were generated by the
  measurement and restored to HEAD before committing, because a table measured on a build nobody landed is
  not evidence about the tree — it is the arm's own record, and it lives in this finding instead.
* It did not touch `PROGRESS.md`, `EXEMPT.json`, `DEBT-JUSTIFIED.json`, `DEBT-SNAPSHOT.json`, the corpus, or
  any past row.

---

## Appendix — all 101 documents the gate names, in the gate's own order

| # | document | share@5 before | share@5 after | rise |
|---|---|---:|---:|---:|
| 1 | `411_nested_xobject_transforms` | 0.00 | 98.33 | +98.33 |
| 2 | `413_tagged_pdf_actualtext` | 0.38 | 90.58 | +90.20 |
| 3 | `414_transparency_softmask` | 0.00 | 67.61 | +67.61 |
| 4 | `410_form_xobject_reused` | 0.00 | 62.44 | +62.44 |
| 5 | `417_rotate180_and_mirrored` | 5.50 | 66.79 | +61.29 |
| 6 | `script-bengali-02` | 2.84 | 63.71 | +60.87 |
| 7 | `checkbox-blank-05` | 0.00 | 54.07 | +54.07 |
| 8 | `20_numbered_list_separate_column_txtpos` | 0.02 | 52.88 | +52.86 |
| 9 | `412_page_labels_roman` | 0.00 | 52.76 | +52.76 |
| 10 | `script-malayalam-06` | 5.29 | 57.95 | +52.66 |
| 11 | `script-telugu-03` | 3.67 | 54.68 | +51.01 |
| 12 | `checkbox-acroform-08` | 0.32 | 50.38 | +50.06 |
| 13 | `602_bookmarked_annual_report` | 0.00 | 46.68 | +46.68 |
| 14 | `script-kannada-05` | 8.47 | 47.72 | +39.25 |
| 15 | `71_invoice_space_aligned_no_rules` | 11.19 | 45.99 | +34.80 |
| 16 | `76_devanagari_table` | 12.25 | 46.77 | +34.52 |
| 17 | `601_fillable_admission_form` | 0.00 | 33.27 | +33.27 |
| 18 | `392_statistical_console_output` | 1.61 | 33.53 | +31.92 |
| 19 | `317_rti_response` | 0.65 | 31.86 | +31.21 |
| 20 | `gst-invoice-horizontal-rules-only` | 0.38 | 29.57 | +29.19 |
| 21 | `eq-inline-01` | 6.16 | 33.25 | +27.09 |
| 22 | `script-mixed-indian-07` | 6.39 | 32.46 | +26.07 |
| 23 | `mutual-fund-statement` | 19.50 | 39.26 | +19.76 |
| 24 | `65_two_col_full_width_figure_caption` | 1.75 | 19.19 | +17.44 |
| 25 | `69_two_col_legal_numbered_clauses` | 2.53 | 18.06 | +15.53 |
| 26 | `purchase-order` | 18.44 | 32.73 | +14.29 |
| 27 | `393_spectrum_peak_table` | 0.01 | 14.11 | +14.10 |
| 28 | `600_reviewed_invoice_with_annotations` | 8.22 | 21.42 | +13.20 |
| 29 | `23_timetable_grid_txtpos` | 10.51 | 23.16 | +12.65 |
| 30 | `75_merged_header_cell_three_columns` | 12.26 | 24.48 | +12.22 |
| 31 | `41_coloured_headings_white_bg` | 19.72 | 31.67 | +11.95 |
| 32 | `electricity-bill` | 28.83 | 40.63 | +11.80 |
| 33 | `311_fir_police_form` | 0.00 | 11.05 | +11.05 |
| 34 | `legal-lineno-table-04` | 0.00 | 10.24 | +10.24 |
| 35 | `insurance-policy-schedule` | 3.65 | 13.15 | +9.50 |
| 36 | `404_sudoku_grid` | 0.27 | 9.19 | +8.92 |
| 37 | `form16-part-b` | 3.74 | 12.41 | +8.67 |
| 38 | `415_inline_images` | 0.00 | 6.70 | +6.70 |
| 39 | `gst-invoice-3line-items` | 13.32 | 19.70 | +6.38 |
| 40 | `331_pid_diagram` | 0.00 | 6.25 | +6.25 |
| 41 | `mobile-bill` | 29.56 | 35.73 | +6.17 |
| 42 | `magazine-2col-pullquote-spanning` | 2.58 | 8.64 | +6.06 |
| 43 | `invoice-line-items-qty-rate-amount` | 11.52 | 17.49 | +5.97 |
| 44 | `script-gujarati-04` | 0.01 | 5.95 | +5.94 |
| 45 | `property-tax-receipt` | 32.49 | 38.14 | +5.65 |
| 46 | `03_stamp_vertical_90deg` | 22.64 | 28.04 | +5.40 |
| 47 | `364_event_ticket` | 0.25 | 5.37 | +5.12 |
| 48 | `marksheet-subject-left-marks-right` | 24.33 | 29.41 | +5.08 |
| 49 | `304_package_insert_small_print` | 2.47 | 7.31 | +4.84 |
| 50 | `gst-invoice-multipage-item-table` | 28.55 | 32.62 | +4.07 |
| 51 | `payslip-label-left-amount-right` | 9.27 | 13.33 | +4.06 |
| 52 | `66_two_col_footnotes_bottom` | 2.92 | 6.50 | +3.58 |
| 53 | `56_table_indented_from_margin` | 12.08 | 15.17 | +3.09 |
| 54 | `salary-slip-factory-wages` | 34.21 | 37.19 | +2.98 |
| 55 | `marksheet-university-consolidated` | 31.26 | 34.23 | +2.97 |
| 56 | `68_journal_wide_table_spanning` | 16.37 | 19.20 | +2.83 |
| 57 | `policy-2col-spanning-section-heading` | 2.36 | 5.13 | +2.77 |
| 58 | `balance-sheet-and-profit-loss` | 2.79 | 5.33 | +2.54 |
| 59 | `boq-tender-bill-of-quantities` | 2.01 | 4.26 | +2.25 |
| 60 | `10_stamp_as_image` | 15.76 | 17.83 | +2.07 |
| 61 | `340_bill_of_lading` | 27.66 | 29.72 | +2.06 |
| 62 | `admit-card` | 31.93 | 33.76 | +1.83 |
| 63 | `322_mutual_fund_factsheet` | 0.00 | 1.78 | +1.78 |
| 64 | `07_stamp_over_table` | 4.05 | 5.77 | +1.72 |
| 65 | `table-across-page-break-repeated-header` | 2.01 | 3.59 | +1.58 |
| 66 | `383_api_docs_page` | 0.30 | 1.60 | +1.30 |
| 67 | `bank-statement-5-pages` | 0.73 | 1.96 | +1.23 |
| 68 | `price-list-2col-dense-right-aligned` | 2.66 | 3.73 | +1.07 |
| 69 | `29_dot_leaders_txtpos` | 0.00 | 1.04 | +1.04 |
| 70 | `365_recipe_card` | 14.75 | 15.62 | +0.87 |
| 71 | `326_itr_computation` | 4.37 | 5.22 | +0.85 |
| 72 | `332_bom_on_drawing` | 10.67 | 11.50 | +0.83 |
| 73 | `38_faux_bold_italic_synthesised` | 25.18 | 25.98 | +0.80 |
| 74 | `59_landscape_mixed_portrait` | 14.67 | 15.46 | +0.79 |
| 75 | `salary-slip-corporate` | 8.83 | 9.61 | +0.78 |
| 76 | `403_crossword_puzzle` | 1.40 | 2.17 | +0.77 |
| 77 | `table-with-merged-cells` | 0.72 | 1.48 | +0.76 |
| 78 | `gst-invoice-with-qr-code` | 9.99 | 10.71 | +0.72 |
| 79 | `64_newspaper_uneven_columns_ad_boxes` | 5.67 | 6.39 | +0.72 |
| 80 | `380_runbook_terminal_output` | 0.00 | 0.65 | +0.65 |
| 81 | `script-tamil-01` | 71.03 | 71.67 | +0.64 |
| 82 | `14_stamp_chars_positioned_td` | 6.84 | 7.47 | +0.63 |
| 83 | `delivery-challan` | 43.86 | 44.44 | +0.58 |
| 84 | `eway-bill` | 0.19 | 0.75 | +0.56 |
| 85 | `407_id_card_front_back` | 0.00 | 0.51 | +0.51 |
| 86 | `33_sans_nondefault_body` | 41.24 | 41.73 | +0.49 |
| 87 | `text-held-twice-shadow-text` | 56.12 | 56.49 | +0.37 |
| 88 | `40_devanagari_shaping_font` | 55.64 | 56.00 | +0.36 |
| 89 | `344_customs_declaration` | 2.07 | 2.37 | +0.30 |
| 90 | `314_tender_rfp_boq` | 2.38 | 2.68 | +0.30 |
| 91 | `25_signature_block_underscores_txtpos` | 2.05 | 2.35 | +0.30 |
| 92 | `325_demat_holdings_statement` | 0.55 | 0.85 | +0.30 |
| 93 | `372_timesheet_grid` | 0.00 | 0.28 | +0.28 |
| 94 | `401_trifold_brochure` | 0.03 | 0.25 | +0.22 |
| 95 | `very-long-single-column-table` | 2.36 | 2.51 | +0.15 |
| 96 | `77_arabic_rtl_document` | 73.12 | 73.26 | +0.14 |
| 97 | `table-with-rotated-header` | 0.12 | 0.22 | +0.10 |
| 98 | `79_inr_indian_digit_grouping_table` | 2.12 | 2.21 | +0.09 |
| 99 | `eq-display-02` | 59.82 | 59.90 | +0.08 |
| 100 | `balance-sheet-two-columns-of-figures` | 2.10 | 2.12 | +0.02 |
| 101 | `table-with-no-header-row` | 0.72 | 0.74 | +0.02 |
