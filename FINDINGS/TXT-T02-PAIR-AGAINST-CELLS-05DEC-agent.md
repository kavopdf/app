# t02_position: should it pair against drawn CELLS rather than drawn lines?

**Answer: yes — but only with the ink-x correction, and only with the two ambiguity
filters kept. Measured on all 244 corpus documents, on the engine in the tree
(f563bd6b), against the pre-b8447c4 engine built from the same source tree:**

| | old split format | current tree (HEAD) | cell pairing (proposed) |
|---|---|---|---|
| t02 judged | 227 | 228 | **229** |
| t02 pass / fail | 223 / 4 | 228 / 0 | **229 / 0** |
| t02 pairs | 17,776 | 15,996 | **16,259** |
| documents changed, pass -> fail | — | — | **0** |
| order inversions (impossible pairs) | — | 2 | **0** |
| ambiguous pairs / of which wrong | — | 122 / 21 (17.2%) | **85 / 5 (5.9%)** |

No document fails t02 that passed it, on either the old format or the current tree.
One document's share falls below the current tree's (77_arabic_rtl_document, 97% ->
96%, still passing) and one document that t02 could not judge at all becomes judgeable
(eq-inline-01, 1 pair -> 10 pairs, 100%). Across the other eleven checks the patch
changes no verdict on any document.

The honest qualification is in section 6: the pairing model was never the binding
constraint. The .txt format change destroyed 4.9 points of addressable cells, and no
pairing rule can get them back.

---

## 0. How this was measured

Everything below is measured, not argued. The corpus and both engines were built from
the repository's own scripts:

```
bash tools/p2w-bench/corpus-fetch.sh      -> corpus: 244 PDFs, 244 scored, 0 missing
bash tools/p2w-bench/jdk-fetch.sh         -> java 17
bash tools/p2w-bench/build-engine.sh      -> engine built - ConvertAll ready (43s)   [HEAD f563bd6b]
git worktree add /scratch/work/old b8447c4^
bash tools/p2w-bench/build-engine.sh      -> engine built - ConvertAll ready (47s)   [b8447c4^ = cc880606]
```

Both engines converted **the same 244 PDFs** with `ConvertAll` (one JVM, sharded), giving
two .txt sets that differ only in the writer:

* `out_old/` — the one-line-per-cell format that produced the historical ranking.
* `out_cur/` — the one-line-per-row format introduced by b8447c4.

The old-split-format score of a document is the pre-b8447c4 verifier
(`b8447c4^:tools/p2w-bench/verify_txt.py`) scored against `out_old/`. The current score
is the verifier in the tree against `out_cur/`. Every candidate rule was run on the
**same** `out_cur/` .txt, so nothing below is confounded with a writer change.

---

## 1. The current pairing code, and which pairs are lost

`verify_txt.py:1194` `_ruler()` builds the key map, then pairs:

```python
    by_text = {}
    for ln in lines:                        # <-- .txt side, WHOLE LINES
        _k = ln.strip()
        if not _k:
            continue
        by_text.setdefault(_k, []).append(_column(ln))
    ...
    for ln in lines:                        # <-- .txt side, PIECES inside a line
        if "  " not in ln:
            continue
        _pos = 0
        for _seg in re.split(r"(?: {2,})", ln):
            if _seg.strip():
                _at = ln.index(_seg, _pos)
                by_text.setdefault(_seg.strip(), []).append(_at)
                _pos = _at + len(_seg)
    ...
    by_text = {k: v for k, v in by_text.items() if len(set(v)) == 1 and len(k) > 1}
    pairs = []
    for x, _y, t in runs:                   # <-- drawn side, SPANS (t02's input)
        key = t.strip()
        if by_text.get(key):
            pairs.append((x, by_text[key].pop(0)))
```

Two things are worth stating precisely, because the brief's framing is only half right:

1. **The .txt side is already piece-aware.** The 5 Dec addition above splits a row on
   2+ spaces and records each piece's start column. So the code is not purely
   "line <-> line"; it is "line-or-piece <-> span".
2. **The drawn side is not a line either.** t02 is handed `_src_runs()`, which yields
   **spans**, so a table row already arrives as one entry per cell. The mismatch the
   brief describes is real but it is on the .txt side: a *drawn cell* is matched only
   if the .txt still spells it as a piece of its own.

### Which pairs are lost

Census of every drawn cell (22,389 of them across the corpus — one entry per drawn text
line, the object a .txt now writes a piece for):

| a drawn cell's text is... | old split format | row format (now) |
|---|---|---|
| a whole .txt line | 96.2% | 29.8% |
| an exact 2+-space piece of a line | — | 61.5% |
| only *inside* a piece (merged) | 1.1% | **6.0%** |
| not on the .txt side at all | 2.7% | 2.6% |

So 91.3% of drawn cells are still addressable by text after b8447c4, against 96.2%
before. The 4.9-point gap is the loss, and it is not a pairing-model loss — see
section 6 for the writer line that causes it.

The 44 documents whose t02 population or share the patch moves are listed in the table
in section 4; the largest population restorations are
`payslip-label-left-amount-right` 51 -> 71 pairs, `price-list-right-aligned-amounts`
93 -> 131, `product-catalogue-code-left-price-right` 85 -> 105,
`salary-slip-corporate` 76 -> 93, `Prakashan_Print_Fidelity_Handbook` 663 -> 717.

---

## 2. What the drawn side actually offers

**Yes — the source model exposes per-cell x and per-cell text, separately from the
line.** Three places, in increasing order of directness:

**(a) The engine model** (`app/src/main/java/com/kavopdf/app/engine/PdfToWord.java`):

* `Table.cellX` / `Table.cellXPage` — `List<List<Float>>`, "the x, in points, of each
  cell's text, same shape as rows", `Float.NaN` where the pass did not measure it.
  `cellXPage` is the page coordinate (pre-mirror on a reversed RTL table) and is what
  `TxtWriter.cellLeft()` reads.
* `Table.rows` holds a `CellPara` per cell, each carrying `text`, `x`, `right`,
  `baseY`, `size`, `face`, `colour` — a cell's text and a cell's x, together.
* `PdfToWord.Line` — a drawn line with `x`, `right`, `y`, `size`, plus `rowMates`
  ("the fields that stand on this line's own baseline in ANOTHER column") and `mate`.
* `Para.lines` plus the parallel per-line x/y/size arrays — what `writeTxt()` uses to
  rebuild leading spaces.

**(b) The verifier's drawn model** (`_src_pages`): one record per drawn text line with
`text`, `x`, `by` (baseline), `size`, `upright`. This is the cell, and it is already
built for t04/t08/t09/t10/t11.

**(c) `_src_runs`** (what t02 uses today): one record per **span**. A cell set in two
faces is two spans, so this is a *finer* unit than the cell, not a coarser one.

So the drawn side was never the problem. What the cell model adds is not a new
capability, it is **the right granularity**: one entry per drawn text line, joined
across spans, which is exactly what the writer emits a piece for.

### The one thing the cell model was missing

`_src_pages` reported a cell's **bbox left edge**; `_src_runs` reports the **first inked
glyph's x**. They differ wherever a text run encodes its indentation inside itself, and
`_src_runs`'s own docstring has said so since 27 Nov. Measured 5 Dec, on the same .txt:

| 74_balance_sheet_indented_subitems | pairs | share |
|---|---|---|
| runs <-> line+piece (today) | 42 | 100% |
| **cells (bbox x) <-> line+piece** | 42 | **88% (FAIL)** |
| cells (ink x) <-> line+piece | 42 | 100% |

The drawn cell `'        (a)  Share capital'` has bbox x0 = 56.0 and ink x = 73.4; the
.txt pads it to column 14. Pairing on 56.0 charges the document for the reader's own
error. **The patch therefore carries the ink correction into `_src_pages`** (same
condition, same 8-space threshold, same RTL exclusion as `_src_runs`). Without that one
line, "pair against cells" is a regression; with it, it is an improvement. This is the
first measured trap on this path and it is easy to walk into.

---

## 3. The rule, and the two failure modes the brief asked about

The rule shipped in the patch:

1. drawn side = `_src_cells(pages)` — one entry per drawn text line, x = first inked
   glyph, **printing annotations excluded** (an annotation has a rect, not a position
   the writer honoured; including it takes 600_reviewed_invoice_with_annotations from
   48/100% to 50/98%).
2. .txt side = unchanged `_ruler` key map: whole lines and 2+-space pieces, key
   normalised by whitespace.
3. ambiguity filters unchanged: a key survives only if every occurrence of it sits at
   **one** column, and only if it is **longer than one character**.

That is a two-line change to `_ruler`'s input plus one line in `_src_pages`. It does not
add a new matching heuristic, which is why it is safe.

### The failure modes, measured rather than assumed

Corpus-wide, same .txt, ink-cell model. "Ambiguous pairs" are pairs whose key names a
text drawn at two or more different x — the only class in which a rule can invent a
pair. Their column is scored against a ruler fitted **only** on the unambiguous pairs,
so the test is not self-confirming. "Order inversions" count rows where the pairing puts
a left-hand piece on a right-hand cell — a structural impossibility, i.e. a proof of a
wrong pair.

| rule | pairs | order inversions | ambiguous pairs | wrong ambiguous | documents failed |
|---|---|---|---|---|---|
| **cells, both filters (shipped)** | **16,259** | **0** | **85** | **5 (5.9%)** | **0** |
| + allow one-character keys | 16,970 | 0 | 123 | 12 (9.8%) | 0 |
| + allow a label at two columns | 17,975 | 47 | 1,759 | 304 (17.3%) | 3 |
| + both | 19,930 | 146 | 3,028 | 632 (20.9%) | 4 |
| + substring fallback, min 12 chars | 16,679 | 0 | — | — | 3 |
| + substring fallback, min 8 chars | 16,805 | 0 | — | — | 3 |
| + substring fallback, min 4 chars | 16,941 | 0 | — | — | 4 |

Reading the table:

* **A single common character is not a key.** 2,301 drawn cells (10.3%) carry
  one-character text ("1", "2", "G", "E", "5"). Admitting them buys 711 pairs and costs
  7 more provably-wrong ambiguous pairs (12 vs 5). It happens to fail no document today
  — which is exactly why it is dangerous: it is an unearned pass waiting for a document
  to expose it. The filter stays.
* **The same label in two columns is not a key either.** 1,837 drawn cells (8.2%) have
  text that the .txt puts at two or more columns — a running head repeated at column 13
  and column 62 (`01_stamp_rotated_15deg_upright`: `GSTIN 33AAECK9921M1ZP` at [13, 62]),
  `Pack of 25` down a price list, `Date` on a form's two halves. Admitting them adds
  1,716 pairs, **47 provable order inversions** and fails 3 documents
  (`05_round_company_seal_curved_text` 52%, `one-page-rotated-180-degrees` 1%,
  `price-list-2col-dense-right-aligned` 81%). This is the exact failure class that took
  eq-mixed-06 to 32% on the first prior attempt, reproduced here with the numbers.
* **Substring matching buys the merged cells and pays for them.** It is the obvious way
  to reach the 6.0% of cells whose text survives only *inside* a piece. It recovers
  420–682 pairs at every length threshold tried, and it fails 3–4 documents every time.
  Section 6 gives the mechanical reason: the column it recovers is arithmetically wrong.

### No pair invented — three independent checks

1. **New pairs vs the document's own ruler.** The cell rule adds 327 pairs and drops 64
   relative to runs; 15,932 are common to both. Of the 327 new pairs, 9 fail the
   document's ruler and all 9 are `eq-inline-01`, whose reference ruler is fitted on the
   single pair the current rule produces — a ruler from one pair is not evidence, so that
   document is not a falsifier. **Excluding it: 318 new pairs, 0 against the document's
   own ruler.**
2. **New pairs vs the old-format .txt, which is an independent witness.** A cell's indent
   does not change between the two formats; only the joining does. Of 327 new pairs, 311
   land on exactly the column the old-format file gives the same text, 15 have no
   old-format counterpart (the text was not a whole line there), and **1 differs by one
   column** (`eq-matrix-05`, `M =`, x = 187.2 -> column 27 vs 28). That one is a rounding
   boundary on a pair whose x is the right cell's, not a mispairing.
3. **Order inversions: 0 for the cell rule, 2 for the current one.** Not a statistic —
   each is a row where the pairing is provably wrong.

---

## 4. Corpus-wide result, per document

The table gives, for every one of the 244 documents: the old-split-format score
(pre-b8447c4 verifier on the pre-b8447c4 .txt), the current tree's score, and the score
under the patch, on the same .txt. `pairs` is t02's own population for that document;
`abstain` means fewer than three pairs, so t02 declined to judge.

Full machine-readable copy: `t02-per-document.csv`.

| document | old pairs | old % | old | HEAD pairs | HEAD % | HEAD | cell pairs | cell % | cell | note |
|---|---|---|---|---|---|---|---|---|---|---|
| 01_stamp_rotated_15deg_upright | 77 | 100 | pass | 65 | 98 | pass | 65 | 98 | pass | below old |
| 02_stamp_rotated_15deg_upleft | 82 | 100 | pass | 71 | 100 | pass | 71 | 100 | pass |  |
| 03_stamp_vertical_90deg | 99 | 100 | pass | 95 | 100 | pass | 95 | 100 | pass |  |
| 041122-Account_Opening_Form | 572 | 0 | pass | 562 | 0 | pass | 561 | 0 | pass | abstain |
| 04_stamp_180deg_upside_down | 50 | 100 | pass | 40 | 100 | pass | 40 | 100 | pass |  |
| 05_round_company_seal_curved_text | 33 | 100 | pass | 21 | 100 | pass | 21 | 100 | pass |  |
| 06_rect_paid_stamp_red_transparent | 76 | 100 | pass | 65 | 100 | pass | 65 | 100 | pass |  |
| 07_stamp_over_table | 73 | 100 | pass | 64 | 100 | pass | 64 | 100 | pass |  |
| 08_two_overlapping_stamps | 29 | 100 | pass | 28 | 100 | pass | 28 | 100 | pass |  |
| 09_stamp_font_not_embedded | 23 | 100 | pass | 20 | 100 | pass | 20 | 100 | pass |  |
| 10_stamp_as_image | 39 | 100 | pass | 35 | 100 | pass | 35 | 100 | pass |  |
| 11_stamp_with_signature_image | 22 | 100 | pass | 21 | 100 | pass | 21 | 100 | pass |  |
| 12_stamp_across_page_break | 46 | 100 | pass | 44 | 100 | pass | 44 | 100 | pass |  |
| 13_stamp_non_english | 26 | 100 | pass | 25 | 100 | pass | 26 | 100 | pass |  |
| 14_stamp_chars_positioned_td | 51 | 100 | pass | 44 | 100 | pass | 44 | 100 | pass |  |
| 15_stamp_on_scanned_page | 2 | 100 | pass | 2 | 100 | pass | 2 | 100 | pass | abstain |
| 16_right_aligned_amounts_txtpos | 64 | 100 | pass | 63 | 100 | pass | 63 | 100 | pass |  |
| 17_three_column_widths_txtpos | 42 | 100 | pass | 40 | 100 | pass | 40 | 100 | pass |  |
| 18_centred_heading_left_body_txtpos | 23 | 100 | pass | 22 | 100 | pass | 22 | 100 | pass |  |
| 19_hanging_indent_txtpos | 24 | 100 | pass | 23 | 100 | pass | 23 | 100 | pass |  |
| 20_numbered_list_separate_column_txtpos | 33 | 100 | pass | 33 | 100 | pass | 33 | 100 | pass |  |
| 21_form_labels_x60_values_x300_txtpos | 66 | 100 | pass | 48 | 100 | pass | 48 | 100 | pass |  |
| 22_invoice_four_columns_txtpos | 71 | 100 | pass | 68 | 100 | pass | 68 | 100 | pass |  |
| 23_timetable_grid_txtpos | 24 | 100 | pass | 23 | 100 | pass | 23 | 100 | pass |  |
| 24_address_block_indents_txtpos | 25 | 100 | pass | 23 | 100 | pass | 23 | 100 | pass |  |
| 25_signature_block_underscores_txtpos | 35 | 100 | pass | 34 | 100 | pass | 34 | 100 | pass |  |
| 26_footnote_marker_bottom_note_txtpos | 23 | 100 | pass | 21 | 100 | pass | 21 | 100 | pass |  |
| 27_two_column_left_short_txtpos | 33 | 100 | pass | 32 | 100 | pass | 32 | 100 | pass |  |
| 28_value_overflows_cell_txtpos | 37 | 100 | pass | 34 | 100 | pass | 34 | 100 | pass |  |
| 29_dot_leaders_txtpos | 52 | 100 | pass | 47 | 100 | pass | 47 | 100 | pass |  |
| 300_prescription_rx | 50 | 100 | pass | 45 | 100 | pass | 45 | 100 | pass |  |
| 301_lab_report_panel | 86 | 100 | pass | 55 | 100 | pass | 66 | 100 | pass |  |
| 302_radiology_report | 33 | 100 | pass | 33 | 100 | pass | 33 | 100 | pass |  |
| 303_discharge_summary | 45 | 100 | pass | 45 | 100 | pass | 45 | 100 | pass |  |
| 304_package_insert_small_print | 34 | 100 | pass | 34 | 100 | pass | 34 | 100 | pass |  |
| 305_vaccination_certificate | 46 | 100 | pass | 38 | 100 | pass | 38 | 100 | pass |  |
| 306_clinical_protocol_synopsis | 48 | 100 | pass | 44 | 100 | pass | 44 | 100 | pass |  |
| 30_mixed_font_sizes_one_baseline_txtpos | 38 | 100 | pass | 37 | 100 | pass | 35 | 100 | pass |  |
| 310_court_judgment | 27 | 100 | pass | 27 | 100 | pass | 28 | 100 | pass |  |
| 311_fir_police_form | 67 | 100 | pass | 58 | 100 | pass | 58 | 100 | pass |  |
| 312_affidavit_stamp_paper | 35 | 100 | pass | 27 | 100 | pass | 27 | 100 | pass |  |
| 313_power_of_attorney | 30 | 100 | pass | 30 | 100 | pass | 30 | 100 | pass |  |
| 314_tender_rfp_boq | 72 | 100 | pass | 64 | 100 | pass | 64 | 100 | pass |  |
| 315_gazette_notification | 35 | 100 | pass | 34 | 100 | pass | 34 | 100 | pass |  |
| 316_contract_with_schedules | 42 | 100 | pass | 42 | 100 | pass | 42 | 100 | pass |  |
| 317_rti_response | 26 | 100 | pass | 26 | 100 | pass | 26 | 100 | pass |  |
| 318_court_summons_form | 34 | 100 | pass | 28 | 100 | pass | 28 | 100 | pass |  |
| 31_times_body_arial_headings | 29 | 100 | pass | 20 | 100 | pass | 20 | 100 | pass |  |
| 320_balance_sheet_statutory | 69 | 100 | pass | 67 | 100 | pass | 67 | 100 | pass |  |
| 321_auditors_report | 34 | 100 | pass | 34 | 100 | pass | 34 | 100 | pass |  |
| 322_mutual_fund_factsheet | 72 | 100 | pass | 72 | 100 | pass | 72 | 100 | pass |  |
| 323_credit_card_statement | 74 | 100 | pass | 74 | 100 | pass | 74 | 100 | pass |  |
| 324_loan_amortisation_schedule | 1018 | 100 | pass | 1009 | 100 | pass | 1009 | 100 | pass |  |
| 325_demat_holdings_statement | 72 | 100 | pass | 66 | 100 | pass | 66 | 100 | pass |  |
| 326_itr_computation | 72 | 100 | pass | 70 | 100 | pass | 70 | 100 | pass |  |
| 32_serif_nondefault_body | 20 | 100 | pass | 19 | 100 | pass | 19 | 100 | pass |  |
| 330_cad_drawing_sheet | 36 | 100 | pass | 33 | 100 | pass | 33 | 100 | pass |  |
| 331_pid_diagram | 24 | 100 | pass | 23 | 100 | pass | 23 | 100 | pass |  |
| 332_bom_on_drawing | 41 | 100 | pass | 38 | 100 | pass | 38 | 100 | pass |  |
| 333_datasheet_spec_tables | 114 | 100 | pass | 100 | 100 | pass | 100 | 100 | pass |  |
| 334_patent_document | 32 | 100 | pass | 32 | 100 | pass | 32 | 100 | pass |  |
| 335_msds_safety_data_sheet | 47 | 100 | pass | 43 | 100 | pass | 43 | 100 | pass |  |
| 33_sans_nondefault_body | 35 | 100 | pass | 29 | 100 | pass | 29 | 100 | pass |  |
| 340_bill_of_lading | 50 | 100 | pass | 49 | 100 | pass | 49 | 100 | pass |  |
| 341_shipping_manifest | 302 | 100 | pass | 293 | 100 | pass | 293 | 100 | pass |  |
| 342_packing_list | 52 | 100 | pass | 39 | 100 | pass | 39 | 100 | pass |  |
| 343_air_waybill | 37 | 100 | pass | 34 | 100 | pass | 34 | 100 | pass |  |
| 344_customs_declaration | 57 | 100 | pass | 53 | 100 | pass | 53 | 100 | pass |  |
| 34_monospace_document | 42 | 100 | pass | 41 | 100 | pass | 41 | 100 | pass |  |
| 350_question_paper | 104 | 100 | pass | 88 | 100 | pass | 88 | 100 | pass |  |
| 351_omr_answer_sheet | 66 | 100 | pass | 57 | 100 | pass | 57 | 100 | pass |  |
| 352_certificate_ornate_border | 20 | 100 | pass | 14 | 100 | pass | 14 | 100 | pass |  |
| 353_admit_card | 45 | 100 | pass | 45 | 100 | pass | 45 | 100 | pass |  |
| 35_four_typefaces_one_page | 52 | 100 | pass | 51 | 100 | pass | 51 | 100 | pass |  |
| 360_restaurant_menu | 51 | 100 | pass | 9 | 100 | pass | 9 | 100 | pass |  |
| 361_product_catalogue_grid | 27 | 100 | pass | 27 | 100 | pass | 27 | 100 | pass |  |
| 362_price_list_dense | 172 | 100 | pass | 172 | 100 | pass | 172 | 100 | pass |  |
| 363_warranty_card | 30 | 97 | pass | 30 | 97 | pass | 30 | 97 | pass |  |
| 364_event_ticket | 21 | 100 | pass | 21 | 100 | pass | 21 | 100 | pass |  |
| 365_recipe_card | 35 | 100 | pass | 34 | 100 | pass | 39 | 100 | pass |  |
| 36_embedded_subset_font | 29 | 100 | pass | 27 | 100 | pass | 27 | 100 | pass |  |
| 370_offer_letter | 37 | 97 | pass | 37 | 97 | pass | 37 | 97 | pass |  |
| 371_experience_certificate | 28 | 100 | pass | 18 | 100 | pass | 18 | 100 | pass |  |
| 372_timesheet_grid | 31 | 100 | pass | 25 | 100 | pass | 25 | 100 | pass |  |
| 373_leave_application_form | 32 | 100 | pass | 31 | 100 | pass | 31 | 100 | pass |  |
| 374_org_chart | 22 | 100 | pass | 22 | 100 | pass | 22 | 100 | pass |  |
| 375_attendance_register | 36 | 100 | pass | 32 | 100 | pass | 32 | 100 | pass |  |
| 37_font_not_embedded_substitution | 19 | 100 | pass | 18 | 100 | pass | 18 | 100 | pass |  |
| 380_runbook_terminal_output | 20 | 100 | pass | 20 | 100 | pass | 20 | 100 | pass |  |
| 381_incident_report_timeline | 55 | 100 | pass | 51 | 100 | pass | 51 | 100 | pass |  |
| 382_architecture_diagram | 29 | 100 | pass | 29 | 100 | pass | 29 | 100 | pass |  |
| 383_api_docs_page | 49 | 100 | pass | 47 | 100 | pass | 47 | 100 | pass |  |
| 38_faux_bold_italic_synthesised | 38 | 100 | pass | 38 | 100 | pass | 38 | 100 | pass |  |
| 390_wide_data_appendix | 362 | 100 | pass | 361 | 100 | pass | 361 | 100 | pass |  |
| 391_survey_questionnaire_grid | 14 | 100 | pass | 14 | 100 | pass | 14 | 100 | pass |  |
| 392_statistical_console_output | 20 | 95 | pass | 20 | 95 | pass | 20 | 95 | pass |  |
| 393_spectrum_peak_table | 24 | 100 | pass | 15 | 100 | pass | 13 | 100 | pass |  |
| 394_map_with_legend | 15 | 100 | pass | 14 | 100 | pass | 14 | 100 | pass |  |
| 39_small_caps_letter_spacing | 18 | 100 | pass | 17 | 100 | pass | 22 | 100 | pass |  |
| 400_comic_page_speech_bubbles | 24 | 100 | pass | 23 | 100 | pass | 21 | 100 | pass |  |
| 401_trifold_brochure | 24 | 100 | pass | 24 | 100 | pass | 24 | 100 | pass |  |
| 402_calendar_month_grid | 46 | 100 | pass | 37 | 100 | pass | 37 | 100 | pass |  |
| 403_crossword_puzzle | 28 | 100 | pass | 19 | 100 | pass | 19 | 100 | pass |  |
| 404_sudoku_grid | 3 | 100 | pass | 3 | 100 | pass | 3 | 100 | pass |  |
| 405_sheet_music_lyrics | 22 | 100 | pass | 19 | 100 | pass | 19 | 100 | pass |  |
| 406_passport_mrz_page | 31 | 100 | pass | 30 | 100 | pass | 29 | 100 | pass |  |
| 407_id_card_front_back | 15 | 100 | pass | 15 | 100 | pass | 15 | 100 | pass |  |
| 40_devanagari_shaping_font | 19 | 100 | pass | 20 | 95 | pass | 26 | 100 | pass |  |
| 410_form_xobject_reused | 7 | 100 | pass | 7 | 100 | pass | 7 | 100 | pass |  |
| 411_nested_xobject_transforms | 2 | 100 | pass | 2 | 100 | pass | 2 | 100 | pass | abstain |
| 412_page_labels_roman | 15 | 100 | pass | 15 | 100 | pass | 15 | 100 | pass |  |
| 413_tagged_pdf_actualtext | 2 | 100 | pass | 2 | 100 | pass | 2 | 100 | pass | abstain |
| 414_transparency_softmask | 2 | 100 | pass | 2 | 100 | pass | 2 | 100 | pass | abstain |
| 415_inline_images | 2 | 100 | pass | 2 | 100 | pass | 2 | 100 | pass | abstain |
| 416_many_tiny_pages | 900 | 100 | pass | 900 | 100 | pass | 900 | 100 | pass |  |
| 417_rotate180_and_mirrored | 8 | 100 | pass | 8 | 100 | pass | 8 | 100 | pass |  |
| 41_coloured_headings_white_bg | 36 | 100 | pass | 35 | 100 | pass | 35 | 100 | pass |  |
| 42_table_coloured_header_alternating_rows | 61 | 100 | pass | 60 | 100 | pass | 60 | 100 | pass |  |
| 43_red_stamp_over_black_text | 26 | 100 | pass | 24 | 100 | pass | 24 | 100 | pass |  |
| 44_coloured_underlined_hyperlinks | 25 | 100 | pass | 24 | 100 | pass | 24 | 100 | pass |  |
| 45_coloured_callout_box | 19 | 100 | pass | 18 | 100 | pass | 18 | 100 | pass |  |
| 46_chart_coloured_labels_body_text | 43 | 100 | pass | 41 | 100 | pass | 41 | 100 | pass |  |
| 47_grey_body_black_headings | 22 | 100 | pass | 21 | 100 | pass | 21 | 100 | pass |  |
| 48_form_coloured_border_coloured_values | 33 | 100 | pass | 32 | 100 | pass | 32 | 100 | pass |  |
| 49_coloured_background_block_paragraph | 20 | 100 | pass | 19 | 100 | pass | 19 | 100 | pass |  |
| 50_invoice_coloured_total_row | 51 | 100 | pass | 45 | 100 | pass | 45 | 100 | pass |  |
| 51_two_cm_margins | 19 | 100 | pass | 19 | 100 | pass | 19 | 100 | pass |  |
| 52_one_cm_margin_wide_body | 38 | 100 | pass | 38 | 100 | pass | 38 | 100 | pass |  |
| 53_single_space_body_15_headings | 23 | 100 | pass | 23 | 100 | pass | 23 | 100 | pass |  |
| 54_two_column_body_full_width_header_footer | 29 | 100 | pass | 27 | 100 | pass | 27 | 100 | pass |  |
| 55_sidebar_box_beside_body | 41 | 100 | pass | 40 | 100 | pass | 40 | 100 | pass |  |
| 56_table_indented_from_margin | 49 | 100 | pass | 30 | 100 | pass | 30 | 100 | pass |  |
| 57_centred_title_page_left_body_pages | 30 | 100 | pass | 28 | 100 | pass | 28 | 100 | pass |  |
| 58_header_rule_footer_rule | 21 | 100 | pass | 21 | 100 | pass | 21 | 100 | pass |  |
| 59_landscape_mixed_portrait | 52 | 100 | pass | 50 | 100 | pass | 50 | 100 | pass |  |
| 600_reviewed_invoice_with_annotations | 54 | 100 | pass | 48 | 100 | pass | 48 | 100 | pass |  |
| 601_fillable_admission_form | 23 | 96 | pass | 21 | 95 | pass | 21 | 95 | pass | below old |
| 602_bookmarked_annual_report | 25 | 100 | pass | 25 | 100 | pass | 25 | 100 | pass |  |
| 60_page_border | 27 | 100 | pass | 19 | 100 | pass | 19 | 100 | pass |  |
| 61_two_col_abstract_spanning | 39 | 100 | pass | 38 | 100 | pass | 38 | 100 | pass |  |
| 62_two_col_newsletter_pull_quote | 36 | 100 | pass | 34 | 100 | pass | 34 | 100 | pass |  |
| 63_three_column_brochure | 45 | 100 | pass | 43 | 100 | pass | 43 | 100 | pass |  |
| 64_newspaper_uneven_columns_ad_boxes | 77 | 100 | pass | 12 | 100 | pass | 12 | 100 | pass |  |
| 65_two_col_full_width_figure_caption | 47 | 100 | pass | 47 | 100 | pass | 47 | 100 | pass |  |
| 66_two_col_footnotes_bottom | 31 | 100 | pass | 30 | 100 | pass | 30 | 100 | pass |  |
| 67_two_col_with_sidebar | 47 | 100 | pass | 47 | 100 | pass | 47 | 100 | pass |  |
| 68_journal_wide_table_spanning | 74 | 100 | pass | 73 | 100 | pass | 73 | 100 | pass |  |
| 69_two_col_legal_numbered_clauses | 50 | 100 | pass | 49 | 100 | pass | 49 | 100 | pass |  |
| 70_magazine_drop_cap_photo_caption | 24 | 100 | pass | 22 | 100 | pass | 22 | 100 | pass |  |
| 71_invoice_space_aligned_no_rules | 73 | 100 | pass | 48 | 100 | pass | 48 | 100 | pass |  |
| 72_bank_statement_no_rules_right_amounts | 80 | 100 | pass | 75 | 100 | pass | 75 | 100 | pass |  |
| 73_marksheet_subject_marks_grade | 64 | 100 | pass | 57 | 100 | pass | 57 | 100 | pass |  |
| 74_balance_sheet_indented_subitems | 50 | 96 | pass | 42 | 100 | pass | 42 | 100 | pass |  |
| 75_merged_header_cell_three_columns | 51 | 98 | pass | 48 | 98 | pass | 48 | 98 | pass |  |
| 76_devanagari_table | 32 | 97 | pass | 22 | 100 | pass | 27 | 100 | pass |  |
| 77_arabic_rtl_document | 35 | 97 | pass | 31 | 97 | pass | 28 | 96 | pass | below HEAD |
| 78_mixed_english_devanagari_line | 22 | 100 | pass | 21 | 100 | pass | 23 | 100 | pass |  |
| 79_inr_indian_digit_grouping_table | 32 | 100 | pass | 29 | 100 | pass | 30 | 100 | pass |  |
| 80_gstin_pan_cin_ifsc_table | 63 | 100 | pass | 59 | 100 | pass | 59 | 100 | pass |  |
| Account_Opening_Form_Fillable_filled | 581 | 0 | pass | 571 | 0 | pass | 570 | 0 | pass | abstain |
| Prakashan_Print_Fidelity_Handbook | 715 | 98 | pass | 663 | 98 | pass | 717 | 100 | pass |  |
| academic-paper-ieee-2col-abstract | 129 | 100 | pass | 117 | 100 | pass | 118 | 100 | pass |  |
| admission-form-labels-left-boxes-right | 34 | 100 | pass | 33 | 100 | pass | 33 | 100 | pass |  |
| admit-card | 75 | 100 | pass | 70 | 100 | pass | 70 | 100 | pass |  |
| annual-review-2col-uneven-columns | 44 | 100 | pass | 43 | 100 | pass | 43 | 100 | pass |  |
| balance-sheet-and-profit-loss | 169 | 100 | pass | 150 | 100 | pass | 150 | 100 | pass |  |
| balance-sheet-two-columns-of-figures | 82 | 100 | pass | 78 | 99 | pass | 78 | 99 | pass | below old |
| bank-statement-5-pages | 585 | 100 | pass | 570 | 100 | pass | 570 | 100 | pass |  |
| bank-statement-horizontal-rules-only | 139 | 100 | pass | 124 | 100 | pass | 124 | 100 | pass |  |
| boq-horizontal-rules-only | 152 | 100 | pass | 145 | 100 | pass | 145 | 100 | pass |  |
| boq-tender-bill-of-quantities | 150 | 100 | pass | 136 | 100 | pass | 136 | 100 | pass |  |
| brochure-3col-with-sidebar-box | 87 | 100 | pass | 83 | 100 | pass | 83 | 100 | pass |  |
| bus-timetable-station-left-times-right | 149 | 100 | pass | 88 | 100 | pass | 88 | 100 | pass |  |
| checkbox-acroform-08 | 32 | 94 | pass | 32 | 94 | pass | 32 | 94 | pass |  |
| checkbox-blank-05 | 32 | 100 | pass | 32 | 100 | pass | 32 | 100 | pass |  |
| checkbox-mixed-07 | 29 | 100 | pass | 29 | 100 | pass | 28 | 100 | pass |  |
| checkbox-ticked-06 | 34 | 100 | pass | 34 | 100 | pass | 33 | 100 | pass |  |
| delivery-challan | 86 | 100 | pass | 78 | 100 | pass | 78 | 100 | pass |  |
| electricity-bill | 109 | 100 | pass | 95 | 100 | pass | 95 | 100 | pass |  |
| eq-display-02 | 14 | 71 | FAIL | 5 | 100 | pass | 13 | 100 | pass |  |
| eq-fraction-03 | 18 | 100 | pass | 10 | 100 | pass | 18 | 100 | pass |  |
| eq-inline-01 | 3 | 0 | FAIL | 1 | 100 | pass | 9 | 100 | pass |  |
| eq-integral-04 | 15 | 80 | FAIL | 6 | 100 | pass | 20 | 100 | pass |  |
| eq-matrix-05 | 12 | 100 | pass | 6 | 100 | pass | 16 | 100 | pass |  |
| eq-mixed-06 | 32 | 91 | pass | 13 | 100 | pass | 19 | 100 | pass |  |
| eway-bill | 103 | 99 | pass | 91 | 99 | pass | 91 | 99 | pass |  |
| form16-part-b | 91 | 100 | pass | 79 | 100 | pass | 79 | 100 | pass |  |
| gst-invoice-3line-items | 90 | 100 | pass | 75 | 97 | pass | 75 | 97 | pass | below old |
| gst-invoice-horizontal-rules-only | 85 | 100 | pass | 76 | 100 | pass | 76 | 100 | pass |  |
| gst-invoice-multipage-item-table | 303 | 100 | pass | 281 | 100 | pass | 281 | 100 | pass |  |
| gst-invoice-with-qr-code | 96 | 100 | pass | 82 | 100 | pass | 82 | 100 | pass |  |
| hand-note-mixed-03 | 0 | 100 | pass | 0 | 100 | pass | 0 | 100 | pass | abstain |
| hand-note-plain-02 | 0 | 100 | pass | 0 | 100 | pass | 0 | 100 | pass | abstain |
| hand-note-ruled-01 | 0 | 100 | pass | 0 | 100 | pass | 0 | 100 | pass | abstain |
| hand-note-stamp-04 | 0 | 100 | pass | 0 | 100 | pass | 0 | 100 | pass | abstain |
| insurance-policy-schedule | 104 | 100 | pass | 90 | 100 | pass | 90 | 100 | pass |  |
| invoice-line-items-qty-rate-amount | 87 | 100 | pass | 76 | 100 | pass | 76 | 100 | pass |  |
| itr-computation-with-slab-table | 91 | 100 | pass | 83 | 100 | pass | 83 | 100 | pass |  |
| journal-2col-with-footnotes | 62 | 100 | pass | 62 | 100 | pass | 68 | 100 | pass |  |
| landscape-page-inside-portrait-document | 118 | 100 | pass | 67 | 100 | pass | 67 | 100 | pass |  |
| legal-indian-court-03 | 110 | 100 | pass | 92 | 100 | pass | 92 | 100 | pass |  |
| legal-lineno-table-04 | 57 | 100 | pass | 38 | 100 | pass | 38 | 100 | pass |  |
| legal-pleading-us-01 | 112 | 97 | pass | 94 | 97 | pass | 94 | 97 | pass |  |
| legal-pleading-us-02 | 81 | 96 | pass | 63 | 95 | pass | 63 | 95 | pass | below old |
| magazine-2col-pullquote-spanning | 42 | 100 | pass | 40 | 100 | pass | 40 | 100 | pass |  |
| marksheet-subject-left-marks-right | 96 | 100 | pass | 82 | 100 | pass | 84 | 100 | pass |  |
| marksheet-university-consolidated | 147 | 100 | pass | 127 | 100 | pass | 127 | 100 | pass |  |
| mobile-bill | 92 | 100 | pass | 76 | 100 | pass | 76 | 100 | pass |  |
| mutual-fund-statement | 218 | 100 | pass | 181 | 100 | pass | 182 | 100 | pass |  |
| newsletter-3col-header-footer | 120 | 100 | pass | 114 | 100 | pass | 117 | 100 | pass |  |
| newspaper-2col-fullwidth-headline | 62 | 100 | pass | 58 | 100 | pass | 58 | 100 | pass |  |
| one-page-rotated-180-degrees | 79 | 100 | pass | 68 | 100 | pass | 68 | 100 | pass |  |
| payslip-label-left-amount-right | 59 | 100 | pass | 51 | 100 | pass | 71 | 100 | pass |  |
| policy-2col-spanning-section-heading | 61 | 100 | pass | 56 | 100 | pass | 57 | 100 | pass |  |
| price-list-2col-dense-right-aligned | 167 | 100 | pass | 119 | 100 | pass | 119 | 100 | pass |  |
| price-list-right-aligned-amounts | 125 | 100 | pass | 93 | 100 | pass | 131 | 100 | pass |  |
| product-catalogue-code-left-price-right | 86 | 100 | pass | 85 | 100 | pass | 105 | 100 | pass |  |
| property-tax-receipt | 107 | 100 | pass | 87 | 100 | pass | 87 | 100 | pass |  |
| purchase-order | 106 | 100 | pass | 92 | 100 | pass | 92 | 100 | pass |  |
| question-paper-marks-right-margin | 59 | 100 | pass | 43 | 100 | pass | 44 | 100 | pass |  |
| report-2col-table-spanning-both-columns | 88 | 100 | pass | 84 | 100 | pass | 84 | 100 | pass |  |
| salary-slip-corporate | 80 | 99 | pass | 76 | 100 | pass | 93 | 100 | pass |  |
| salary-slip-factory-wages | 89 | 100 | pass | 74 | 100 | pass | 74 | 100 | pass |  |
| scan-form-clean-05 | 0 | 100 | pass | 0 | 100 | pass | 0 | 100 | pass | abstain |
| scan-form-shadow-06 | 0 | 100 | pass | 0 | 100 | pass | 0 | 100 | pass | abstain |
| scan-receipt-07 | 0 | 100 | pass | 0 | 100 | pass | 0 | 100 | pass | abstain |
| scan-tilted-08 | 0 | 100 | pass | 0 | 100 | pass | 0 | 100 | pass | abstain |
| script-bengali-02 | 7 | 100 | pass | 8 | 100 | pass | 10 | 100 | pass |  |
| script-devanagari-heavy-08 | 14 | 100 | pass | 15 | 100 | pass | 21 | 100 | pass |  |
| script-gujarati-04 | 26 | 96 | pass | 22 | 100 | pass | 37 | 100 | pass |  |
| script-kannada-05 | 2 | 100 | pass | 4 | 100 | pass | 4 | 100 | pass |  |
| script-malayalam-06 | 1 | 100 | pass | 3 | 100 | pass | 5 | 100 | pass |  |
| script-mixed-indian-07 | 21 | 100 | pass | 19 | 100 | pass | 17 | 100 | pass |  |
| script-tamil-01 | 27 | 93 | pass | 22 | 91 | pass | 21 | 100 | pass |  |
| script-telugu-03 | 3 | 33 | FAIL | 5 | 100 | pass | 6 | 100 | pass |  |
| table-across-page-break-repeated-header | 464 | 100 | pass | 440 | 100 | pass | 440 | 100 | pass |  |
| table-inside-two-column-page | 64 | 100 | pass | 60 | 100 | pass | 60 | 100 | pass |  |
| table-of-contents-dot-leaders | 33 | 100 | pass | 30 | 100 | pass | 29 | 100 | pass |  |
| table-with-merged-cells | 65 | 100 | pass | 51 | 100 | pass | 51 | 100 | pass |  |
| table-with-no-header-row | 163 | 100 | pass | 161 | 100 | pass | 161 | 100 | pass |  |
| table-with-rotated-header | 137 | 100 | pass | 135 | 100 | pass | 135 | 100 | pass |  |
| text-held-twice-shadow-text | 40 | 100 | pass | 35 | 100 | pass | 35 | 100 | pass |  |
| two-tables-stacked-with-no-gap | 66 | 97 | pass | 54 | 100 | pass | 54 | 100 | pass |  |
| very-long-single-column-table | 344 | 100 | pass | 100 | 100 | pass | 100 | 100 | pass |  |

**Totals.** Old format 227 judged / 223 pass / 4 fail (`eq-display-02`, `eq-inline-01`,
`eq-integral-04`, `script-telugu-03`). Current tree 228 / 228 / 0. Patch 229 / 229 / 0.
Pairs 17,776 -> 15,996 -> 16,259.

**Regressions.** None at the verdict level: no document that passes t02 under the old
format or under the current tree fails under the patch.

Five documents' share sits below their old-format share — `01_stamp_rotated_15deg_
upright` (100 -> 98), `601_fillable_admission_form` (96 -> 95), `balance-sheet-two-
columns-of-figures` (100 -> 99), `gst-invoice-3line-items` (100 -> 97) and
`legal-pleading-us-02` (96 -> 95) — and **every one of the five already reads exactly
that number under the current tree**. The pairing did not take a point off them; the
writer did, and it took it before the patch arrived.

Exactly one document is below the *current tree's* share: `77_arabic_rtl_document`
97% -> 96%, on 3 fewer pairs, still passing, and its one bad pair is the same pair in
both runs (x = 390.7 against column 53).

**The other eleven checks.** Diffing every check on all 244 documents, patch vs current
tree:

| check | documents changed | pass -> fail |
|---|---|---|
| t01_word_accuracy | 0 | 0 |
| t02_position | 44 | 0 |
| t03_symbols | 0 | 0 |
| t04_structure | 0 | 0 |
| t06_encoding | 0 | 0 |
| t07_symbol_counts | 0 | 0 |
| t08_line_order | 6 | 0 |
| t09_page_furniture | 0 | 0 |
| t10_page_completeness | 0 | 0 |
| t11_page_breaks | 0 | 0 |
| t12_word_invention | 0 | 0 |
| t13_amount_columns | 1 | 0 |

t08 and t13 move because they share `mid` and `pairs` with t02 — the coupling is real
and was measured, not assumed. Neither changes a verdict; `eq-inline-01` becomes
judgeable on t08 as well as t02.

---

## 5. The case study in the brief: 33_filter_chain_reversed

That document is **not one of the 244** — it is
`tools/engine-verify/fixtures/torture/33_filter_chain_reversed.pdf`, outside
`benchmarks/RANKING.csv`. It was converted on both engines separately and measured as a
supplementary case.

| verifier | .txt | pairs | share | verdict |
|---|---|---|---|---|
| pre-b8447c4 (`b8447c4^`) | old split format | 40 | 98% | pass |
| **b8447c4 (no 5 Dec `_ruler` work)** | row format | **9** | **89%** | **FAIL** |
| current tree (HEAD) | row format | 33 | 97% | pass |
| **patch (cells)** | row format | 33 | 97% | pass |

The brief's 40 -> 9 / 89% is reproduced exactly, and it is worth being clear about what
fixed it: **not** the pairing model. The 5 Dec additions to `_ruler` — the piece split
and dropping one-character keys — already take it from 9/89% to 33/97%. The cell rule
neither helps nor hurts here. So the motivating failure was real, but it is no longer
live: on the tree as it stands, **no document in the 244 fails t02 at all**, and this
fixture passes at 97%.

---

## 6. What cannot be recovered, and why — the honest limit

The .txt's whitespace is a **lossy** encoding of cell boundaries, and the loss is
deliberate in the writer. `TxtWriter.appendTable()`:

```java
                    // (unchanged) the page's own right edge for the cell before this one
                    if (nc > 0 && prCol[nc - 1] > 0 && col < prCol[nc - 1]) col = prCol[nc - 1];
```

That is the separator guard: when a cell's own column would fall on or before the end of
the cell before it, the writer pushes it to exactly one column past that end. The two
cells are then separated by a **single space**, which the piece splitter cannot see, so
they become one piece and the second cell's column in the file is `end_of_first + 1` —
**not** `round(x / mid)`. 6.0% of drawn cells are in this state.

This is why substring matching fails: the column it recovers is the *collided* column,
which is arithmetically not the drawn one. It is not a tuning problem, it is
information that the file does not contain. Recovering it would mean either

* widening the piece splitter to one space (which would shatter ordinary sentences into
  words — every word boundary in body text is one space), or
* changing `TxtWriter` to keep a column of separation (which would move the .txt, and
  therefore every other check, and is out of scope for a verifier fix).

So the correct answer to "pair against cells" is: yes, pair against cells, and accept
that a cell whose column the writer overwrote is **not pairable at all**. The check
should not invent a column for it and should not charge the document for it. That is
what the shipped rule does.

---

## 7. Files

* `verify_txt-cell-pairing.diff` — the patch, against
  `tools/p2w-bench/verify_txt.py` at f563bd6b. Three edits: the ink-x correction and the
  `ann` flag in `_src_pages`, `_src_cells()`, and t02 pairing against it.
* `t02-per-document.csv` — the 244-row table of section 4.
* this report.

Reproduction scripts (in the work tree, not shipped): `prep.py`, `prep2.py`,
`census.py`, `rules.py`, `t02.py`, `falsify.py`, `fullcompare.py`, `final.py`.
