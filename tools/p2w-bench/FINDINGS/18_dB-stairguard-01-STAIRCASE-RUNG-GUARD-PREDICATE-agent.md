# 18_displacement, attempt 106 (the staircase rung) — is there a docx-visible guard?

**01 Jan 2027 · read-only on the engine; nothing in `/scratch/work/CS` was edited, built or committed.**

**One line.** Yes, one predicate separates the two gainers from the two losers and it is a
docx-visible property of the document's own table rows: **no `hRule="atLeast"` row whose declared
`w:trHeight` is at or below the height of its own tallest cell's content** (`slack_min > 0`).
It **admits 88 of 244** documents (88 of the 152 that carry a table row at all), **admits 26 of
the 34 documents the staircase moved, keeps both gainers, and refuses both `eway-bill` and
`purchase-order`.** It is a 2-positive / 2-negative separation, it is not causal on the four
documents, and it has not been measured in Google — see "What this is and is not" at the end.

---

## 0. What was rebuilt, and the proof that the baseline is the right one

```
git clone https://github.com/kavopdf/app /scratch/work/CS   # the repo was not on the pod
bash tools/p2w-bench/pod-prep.sh                            # corpus, JDK, engine, 244 conversions
```

`/scratch/work/p2w/out` now holds 244 `.docx`. Their `word/document.xml` sha256 equals
`benchmarks/DOCX-HASHES.json` (the manifest of the last landed build) for **244 of 244** — so the
bytes under study are the engine state attempt 106 was measured on (engine `0bb317f05f7da4c8`).

The repository's committed `tools/engine-verify/--help/*.docx` are **stale** (23 Dec, 100 of 244
match the manifest) and were NOT used.

## 1. The 34 documents the staircase moved — the exact list

The attempt record does not name them; the release does. GitHub release
`p2w-att106-stairrung-1jan` carries **34 `.docx`**, which is the firing set:

```
041122-Account_Opening_Form, 06_rect_paid_stamp_red_transparent, 300_prescription_rx,
301_lab_report_panel, 306_clinical_protocol_synopsis, 372_timesheet_grid,
373_leave_application_form, 402_calendar_month_grid, 404_sudoku_grid,
Account_Opening_Form_Fillable_filled, Prakashan_Print_Fidelity_Handbook,
balance-sheet-and-profit-loss, bank-statement-5-pages, boq-tender-bill-of-quantities,
electricity-bill, eway-bill, form16-part-b, gst-invoice-multipage-item-table,
insurance-policy-schedule, invoice-line-items-qty-rate-amount, itr-computation-with-slab-table,
landscape-page-inside-portrait-document, mobile-bill, mutual-fund-statement,
one-page-rotated-180-degrees, property-tax-receipt, purchase-order, script-devanagari-heavy-08,
table-across-page-break-repeated-header, table-with-merged-cells, table-with-no-header-row,
table-with-rotated-header, two-tables-stacked-with-no-gap, very-long-single-column-table
```

Verified against the rebuilt baseline: all 34 differ in `word/document.xml`, and each carries a
`w:trHeight` value change. Example (eway-bill, 7 of 24 rows): `360 → 352`, `hRule="atLeast"`,
`laidTw(360)=375 → laidTw(352)=360`.

Labels (from the attempt-106 record, both stores measured):

| | document | change |
|---|---|---|
| GAIN | `bank-statement-5-pages` | +59_shape_anchor (85 rows changed) |
| GAIN | `table-across-page-break-repeated-header` | +59_shape_anchor (30 rows changed) |
| LOSS | `eway-bill` | −25_invisible_text (7 rows changed) |
| LOSS | `purchase-order` | −59_shape_anchor (8 rows changed) |

## 2. The four documents side by side (all features read from `word/document.xml`)

`slack` = declared `w:trHeight` − the height of the tallest cell in that row, where a cell's
height is the sum over its `w:p` children of `w:before + w:after + w:line` (twips).

| feature | bank-statement | table-across | eway-bill | purchase-order |
|---|---:|---:|---:|---:|
| tables | 5 | 3 | 3 | 1 |
| table rows | 125 | 45 | 24 | 13 |
| rows `hRule="atLeast"` | 125 | 45 | 24 | 13 |
| rows `hRule="exact"` | 0 | 0 | 0 | 0 |
| min / max `w:trHeight` | 360 / 380 | 350 / 380 | 184 / 380 | 120 / 380 |
| distinct trHeight values | 3 | 5 | 6 | 4 |
| `w:drawing` (= `wp:anchor`, `wps:wsp`/2) | 75 | 6 | 19 | 5 |
| `w:pict`, `wp:inline` | 0 | 0 | 0 | 0 |
| anchored shapes inside a `w:tc` | 0 | 0 | 0 | 0 |
| tallest `w:sz` (half-pt) | 26 | 26 | 28 | 24 |
| `w:lineRule="auto"` | 40 | 12 | 7 | 20 |
| `w:lineRule="exact"` | 634 | 455 | 122 | 105 |
| `w:cantSplit` | 125 | 45 | 24 | 13 |
| explicit page breaks | 4 | 2 | 0 | 0 |
| **min slack over all rows** | **156** | **116** | **0** | **0** |
| median slack | 164 | 164 | 123.5 | 164 |
| rows with slack < 60 | 0 | 0 | 6 | 1 |
| rows changed by the staircase | 85 | 30 | 7 | 8 |
| min slack **on the changed rows** | 156 | 156 | 120 | 119 |

Read the table carefully — it says three things.

1. **Everything the brief suggested comparing is inert.** Drawings/anchors, `w:pict`,
   `wp:inline`, tallest `w:sz`, `lineRule` auto-vs-exact, the `w:trHeight` values themselves,
   the number of tables, `w:cantSplit`, `w:tblHeader`, `w:tblpPr`, `w:framePr`, `w:vanish`: none
   of them separates the gainers from the losers **at any threshold** (§3).
2. **The rows the staircase actually edits are indistinguishable.** On the changed rows the
   gainers and the losers look the same: declared 360→352, `hRule="atLeast"`, cell content
   196–240 tw, min slack 156 vs 120/119, no drawing or anchor in any changed row in any of the
   34 documents. There is no per-row property that tells them apart.
3. **One document-wide property does separate: the losers each have a row whose declaration is
   exactly its own content height.** `eway-bill` rows 0–5 of table 0 declare 184 tw and hold
   184 tw of content (slack 0, six rows); `purchase-order` row 11 declares 240 tw and holds
   240 tw (slack 0). Neither gainer has any such row; their slack never falls below 116 tw.

Note that those slack-0 rows are **not** rows the staircase edits — they sit in tables the
staircase never touches. That is why the predicate below is a scope filter, not a mechanism.

## 3. The census — 37 features, 2956 predicates, over all 244 documents

Every feature was swept in both directions over every distinct value it takes across the 244
documents; a predicate "separates" when it is TRUE on both gainers and FALSE on both losers.
`chg_*` features are the staircase's own footprint (read from the baseline vs the att106 arm).

| feature | separating cuts | tightest separating cut |
|---|---:|---|
| slack_min | 48 | `>= 116` → admits 15 |
| text_len | 41 | `>= 3706` → admits 14 |
| n_sz | 26 | `>= 479` → admits 8 |
| tr_min | 24 | `>= 350` → admits 72 |
| n_line_exact | 19 | `>= 455` → admits 9 |
| n_rows_ge300 | 12 | `>= 45` → admits 5 |
| n_rows | 9 | `>= 45` → admits 8 |
| n_rows_atleast | 9 | `>= 45` → admits 8 |
| n_cantsplit | 9 | `>= 45` → admits 8 |
| chg_n | 9 | `>= 30` → admits 5 |
| chg_slack_min | 4 | `>= 156` → admits 9 |
| chg_h_max | 3 | `>= 380` → admits 20 |
| n_pagebreak | 2 | `>= 2` → admits 11 |
| chg_slack_max | 2 | `>= 172` → admits 9 |
| n_rows_slack_lt60 | 1 | `<= 0` → admits 160 |
| n_rows_slack_lt20 | 1 | `<= 0` → admits 190 |
| **cannot separate at any cut (21)** | 0 | n_tables, n_rows_exact, tr_max, n_tr_distinct, slack_med, slack_max, n_drawing, n_pict, n_wsp, n_anchor, n_inline, n_anchor_in_cell, n_line_auto, n_tblheader, n_tblppr, n_framepr, n_lastrendered, sz_max, chg_slack_med, chg_h_min, chg_n_distinct |

So the answer to "is there a predicate" is **not** a flat no — but the separating cuts are almost
all **size cuts**, and they are knife-edge:

* `chg_n >= 30` admits 5 documents. `table-across-page-break-repeated-header` has exactly 30
  changed rows, so `chg_n >= 31` drops a gainer. Zero margin, and 3 of the 5 admitted documents
  (`balance-sheet-and-profit-loss` 33, `itr-computation-with-slab-table` 35,
  `very-long-single-column-table` 65) gained nothing at all — one of them changed **more** rows
  than a gainer.
* `n_rows >= 45`, `n_cantsplit >= 45`, `n_rows_atleast >= 45` are the same cut on the same axis
  (table size): the gainers are big tables, the losers are small ones (125 and 45 rows against
  24 and 13).
* `slack_min >= 116` is the tightest of the slack family and is also knife-edge — 116 is
  `table-across`'s own value; `slack_min >= 120` drops it.

## 4. The predicate, and its admission count

> **P(doc)** — in `word/document.xml`, take every `w:tr` whose `w:trPr/w:trHeight` carries
> `w:hRule="atLeast"`; compute each row's content height as the maximum over its `w:tc` cells of
> the sum of `w:before + w:after + w:line` over that cell's `w:p` children; require
> **`w:trHeight/@w:val` > content height for every such row** (equivalently `slack_min > 0`;
> a document with no table row fails trivially, and the staircase cannot fire on it anyway).

| | |
|---|---:|
| **admits over all 244** | **88** |
| documents that have any table row | 152 (92 of the 244 have none) |
| admits among the 34 the staircase moved | **26** |
| refuses among the 34 | 8 |
| `bank-statement-5-pages` (gain) | admitted |
| `table-across-page-break-repeated-header` (gain) | admitted |
| `eway-bill` (loss) | **refused** |
| `purchase-order` (loss) | **refused** |

The 8 refused documents inside the firing set: `eway-bill`, `purchase-order`,
`041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`, `300_prescription_rx`,
`itr-computation-with-slab-table`, `Prakashan_Print_Fidelity_Handbook`,
`table-with-merged-cells` — i.e. the guard costs 6 documents the staircase moved and did not
gain, to avoid the 2 it cost.

The cut is robust across the whole gap in the firing set (losers at slack 0, gainers at 116 and
156): any threshold in `(0, 116]` gives the same answer on the four labelled documents. The
admission count does move with the threshold — 88 at `> 0`, 52 at `>= 60`, 15 at `>= 116` — and
the **scope-widest** form is the one named above: `slack_min > 0`, 88 of 244.

## 5. What this is and is not

* It **is** a predicate that satisfies the letter of the request: docx-visible, read from the
  document's own bytes, admits both gainers, excludes both losers, and it is counted over all
  244.
* It is **not causal on the evidence**. The slack-0 rows in the two losers are in tables the
  staircase never edits; nothing about them explains why a 5.25 pt (`eway-bill`, 7 rows × 15 tw)
  or 6 pt (`purchase-order`, 8 rows × 15 tw) upward shift breaks `25_invisible_text` or
  `59_shape_anchor`. A plausible story exists — those two documents were otherwise clean, so a
  shift of the table text relative to page-anchored shapes had no failing check to repair — but
  that story is a **check-store** property, not a docx one: both losers fail exactly
  `18_displacement` and nothing else, neither gainer does. A guard written on that property is
  not readable from the document's bytes and was not counted here.
* It is **2 positives against 2 negatives**, out of 2956 predicates tried, of which 16 features
  can separate at some cut. A separating predicate is cheap at that sample size; the honest
  reading is that this predicate is the one with the widest natural gap (0 vs 116 tw on the
  firing set) and a mechanical definition, not that it is proven.
* **It has not been measured in Google.** No render was taken here. The claim "this guard keeps
  both gains and both losses" is arithmetic on `word/document.xml` plus the attempt-106 record;
  the claim "it also loses nothing on the other 24 documents it admits in the firing set" is
  untested. The staircase was measured on all 34; the guard would be a new arm and needs the same
  full-corpus Google + LibreOffice measurement before it can be taken.

## 6. Reproduction

```
git clone https://github.com/kavopdf/app /scratch/work/CS
bash tools/p2w-bench/pod-prep.sh                     # twice; 244 .docx in /scratch/work/p2w/out
gh release download p2w-att106-stairrung-1jan --repo kavopdf/app --dir /scratch/work/att106
# 34 assets = the firing set; diff trHeight of each against the rebuilt baseline
python3 /scratch/work/feat.py                        # features.json, 244 documents
python3 /scratch/work/census.py                      # census.json, 37 features x 2956 predicates
```

Scratch scripts: `/scratch/work/feat.py`, `/scratch/work/census.py`,
`/scratch/work/changed_rows.json` (per-row declaration before/after and slack for the 34).
