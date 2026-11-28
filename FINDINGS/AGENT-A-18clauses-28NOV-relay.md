agent: A  class: 18_displacement  run: 28NOV23:18

# `18_displacement`, the 19 solo documents: which clause fails, what shape the displacement is, and the knobs that decide a baseline

**28 Nov 2026 · read-only investigation · repo `kavopdf/app` shallow-cloned at HEAD · nothing under `app/` edited, nothing committed, nothing pushed.**
Everything below is either read out of a named file:line in this repo, computed here from the corpus PDFs, or quoted from a committed measurement in `FINDINGS/` with its provenance stated.

---

## 0. The answer in one paragraph

The check has three clauses (`verify_google.py:6086-6087`) and on this population **the second one — "no page may have every run out" — cannot fire at all**: `n_out == n` implies `n_out > max(2, ceil(0.05n))` for every `n >= 3`, and the smallest page here carries 24 runs. So all 19 fail on the **count clause** (`n_out > max(2, ceil(0.05n))`), and **5 of the 19 also fail the tail clause** (`worst_here > 2.0`) beyond any doubt: `320_balance_sheet_statutory`, `341_shipping_manifest`, `403_crossword_puzzle`, `71_invoice_space_aligned_no_rules`, `table-inside-two-column-page`. The tolerance that counts is `clamp(0.35 x size, 1.5, 4.5)` (`:6056-6057`) at **each run's own size**, so the 1.5 pt floor binds only below **4.286 pt** type and the 4.5 pt cap only at **12.857 pt and up** — and **no run in any of the 19 is small enough to reach the floor** (the smallest is 5.0 pt, tol 1.75), while **13 of the 19 carry at least one capped run**. The failure shapes are not one shape: **7 are cumulative** (per-row pitch excess, 0.09-0.34 pt/row implied, and on three of them the per-row rate is *measured* in Google), **4 are a small tail** (a handful of runs far out over a near-exact page), **2 are a rigid uniform shift** (`403_crossword_puzzle` -7.7 pt, `70_magazine_drop_cap_photo_caption` +2.9 pt on 24 runs), and **6 are mixed** (a level offset plus a ramp — measured on `35_four_typefaces_one_page`: -1.96 pt at the header row and -0.25 pt/row after it). The highest-yield construct left to test is **the cell's `w:before` level** (`DocxWriter.java:6911-6933`), because a Google measurement already in the repo shows that `w:before` moves a cell's baseline **1:1 and does not move the row pitch** (`FINDINGS/TABLE-ROW-PITCH-IS-FLOORED-BY-GOOGLE-8-VARIANTS-28NOV-fixer.md:37,55-60`); removing the *systematic* part of each document's `dy` would leave **5 documents clean outright and 5 more marginal**. The row pitch itself has **no downward lever in Google** (ten variants, three documents, measured) and predicts **0** clears.

---

## 1. What the check actually computes, exactly

`tools/p2w-bench/verify_google.py`, the `18_displacement` block, `:5988-6114`. The documented standard is at `:37-41`.

| element | code | what it is |
|:--|:--|:--|
| population | `:6053-6054` | the source runs with `|sin(angle)| <= 0.02`, keyed `(page, ry, text)` — upright text only; slanted/curved excluded |
| per-run measurement | `:6067-6068` | `ds = (g.roy - r.roy, r.size)` — **baseline to baseline** (`roy` is the origin projected into reading space, `:298-301`), and `size` is `round(span.size, 1)` (`:313`) |
| tolerance | `:6056-6057` | `_tol(size) = min(max(0.35 * size, 1.5), 4.5)` |
| **clause A (count)** | `:6081`, `:6086` | fails when `n_out > max(2, ceil(0.05 * n))` on **that page** |
| **clause B (block move)** | `:6086` | fails when `n_out == n` — every upright run on the page out |
| **clause C (tail)** | `:6085`, `:6087` | fails when `worst_here = max(|dy| / tol(size)) > TAIL_FACTOR = 2.0` (`:6062`) |
| lost page | `:6078-6080` | upright text present, nothing matched |
| what is stored | `:6107-6114` | `med_dy` (median of the **signed** `dy` over all matched pairs), `worst_dy` (`max |dy|`), `med_dx`, `bad_pages`, `runs_matched` |

### 1.1 Which font sizes give 1.5 and which give 4.5

`0.35 * size` is floored at 1.5 and capped at 4.5 (`:6057`), so:

| source run size | tolerance |
|:--|:--|
| `size <= 4.2857 pt` (1.5 / 0.35) | **1.5 pt** (floor binds) |
| `4.2857 < size < 12.857 pt` | `0.35 * size` (6 pt -> 2.10, 7 pt -> 2.45, 8 pt -> 2.80, 10 pt -> 3.50, 12 pt -> 4.20) |
| `size >= 12.857 pt` (4.5 / 0.35) | **4.5 pt** (cap binds) |

Consequences for the tail clause: `2 x tol` runs from **3.0 pt** (for a run at or under 4.286 pt) to **9.0 pt** (for a run at or over 12.857 pt). So `worst_dy > 9.0` proves clause C fires, `worst_dy <= 3.0` proves it cannot, and anything between depends on the size of the worst run — which the store does not keep.

**Measured on the real corpus PDFs (this run, PyMuPDF over `benchmarks/corpus-extra` + the four `corpus-v1` release zips, `corpus-fetch.sh:40-53`):**

* No run in any of the 19 is at or below 4.286 pt. The smallest is **5.0 pt** (`403_crossword_puzzle`, tol 1.75). **The 1.5 pt floor is inert on this population** — it never sets a tolerance here.
* **13 of the 19** carry at least one run at the **4.5 pt cap** (a title or heading at >= 12.857 pt); the largest count is `30_mixed_font_sizes_one_baseline_txtpos` with 5 capped runs.
* Body type across the 19 is 6.0-9.2 pt, i.e. tolerances of **2.10-3.22 pt** — the tight end of the law, and the reason so many of these documents fail on a few points.

### 1.2 The page is the document

All 19 are **single-page**: `PyMuPDF len(fitz.open(pdf)) == 1` for all 19 (this run), `benchmarks/DISP-TABLE.csv` `src_pages = 1` for all 19, and `bad_pages == [0]` in all 19 store records. So the "per-page budget" is the whole-document budget, and `med_dy` — computed over all pages at `:6107-6109` — is the page median.

### 1.3 Two structural facts about the clauses

1. **Clause B is subsumed by clause A for every page with `n >= 3`.** If every run is out then `n_out = n`, and `n > max(2, ceil(0.05n))` holds for all `n >= 3` (`n = 3` gives `max(2,1) = 2`). So clause B can only *decide* a page carrying 1 or 2 matched upright runs — the case the comment at `:6082-6084` was written for. **All 19 carry 24-304 runs, so clause B never decides any of them.** This is a proof from the code, not an inference.
2. **`med_dy` is a signed median** (`:6109`), not a median of absolute values. A page split high/low reads `med_dy` near 0 even when every run is 3 pt out. That matters for §3, and it is the reason §3 uses two independent statistics.

---

## 2. Which clause fails, per document

The store keeps no per-run `dy` (`gverify.py` persists only the check's `detail` dict, `:6111-6114`), so the clause cannot simply be read off. What *can* be proved from the stored block plus the real size distribution is this:

* **C fires — proved** when `worst_dy > 2 * tol_max` for that document (no run is big enough to forgive it).
* **C cannot fire — proved** when `worst_dy <= 2 * tol_min` (even the smallest-tolerance run is inside).
* **C undetermined** otherwise: it fires iff the run that produced `worst_dy` is smaller than `worst_dy / 0.7` pt. That column is in the table.
* **A fires — proved** when a lower bound on `n_out` exceeds the budget. The bound used: at least `ceil(n/2)` runs have `|dy| >= |med_dy|`; of those, every run whose own tolerance is below `|med_dy|` is out, so `n_out >= #{runs with tol < |med_dy|} - floor(n/2)`, and separately `n_out >= ceil(n/2)` whenever `|med_dy| > tol_max`.
* **A fires — by elimination** when C is impossible and B is inert (§1.3): the document fails, so A is the only clause left.
* **B**: inert on all 19 (§1.3).

### Table 1 — the clause, per document

`n` = upright source runs (PyMuPDF, this run); `tol min/med/max` = the check's own `clamp` over those runs; `budget` = `max(2, ceil(0.05 n))`; `C iff worst run <` = `worst_dy / 0.7` pt, the size under which the worst run must fall for the tail clause to fire.

| # | document | n | tol min / med / max (pt) | runs @ 4.5 cap | med_dy | worst_dy | 2·tol range | budget | n_out lower bound | C iff worst run < (pt) | **clause that fails** |
|--:|:--|--:|:--|--:|--:|--:|:--|--:|--:|--:|:--|
| 1 | `10_stamp_as_image` | 52 | 2.80 / 2.97 / 4.50 | 1 | -1.8 | 3.1 | 5.60-9.00 | 3 | 0 | 4.43 | **A only** (C proved impossible; B inert) |
| 2 | `303_discharge_summary` | 45 | 2.45 / 2.80 / 4.50 | 1 | +0.9 | 3.1 | 4.90-9.00 | 3 | 0 | 4.43 | **A only** (C impossible; B inert) |
| 3 | `306_clinical_protocol_synopsis` | 75 | 2.62 / 2.62 / 4.50 | 1 | -0.4 | 6.6 | 5.25-9.00 | 4 | 0 | 9.43 | **undetermined — A or C** (C needs the worst run to be <= 9.4 pt type; the body is 7.5 pt, so C is the probable one) |
| 4 | `30_mixed_font_sizes_one_baseline_txtpos` | 38 | 2.62 / 3.15 / 4.50 | 5 | +2.3 | 4.2 | 5.25-9.00 | 2 | 0 | 6.00 | **A only** (C impossible; B inert) |
| 5 | `320_balance_sheet_statutory` | 73 | 2.45 / 2.62 / 3.85 | 0 | +7.2 | 16.2 | 4.90-7.70 | 4 | 37 | 23.14 | **A + C**, both proved |
| 6 | `341_shipping_manifest` | 304 | 2.10 / 2.17 / 4.50 | 1 | +2.4 | 21.4 | 4.20-9.00 | 16 | 149 | 30.57 | **A + C**, both proved |
| 7 | `35_four_typefaces_one_page` | 52 | 2.80 / 3.15 / 4.50 | 1 | -2.8 | 3.3 | 5.60-9.00 | 3 | 0 | 4.71 | **A only** (C impossible; B inert) |
| 8 | `403_crossword_puzzle` | 28 | 1.75 / 2.45 / 3.15 | 0 | -7.7 | 10.6 | 3.50-6.30 | 2 | 14 | 15.14 | **A + C**, both proved |
| 9 | `70_magazine_drop_cap_photo_caption` | 24 | 2.62 / 3.22 / 4.50 | 3 | +2.9 | 3.1 | 5.25-9.00 | 2 | 0 | 4.43 | **A only** (C impossible; B inert) |
| 10 | `71_invoice_space_aligned_no_rules` | 73 | 2.80 / 3.15 / 4.20 | 0 | +2.9 | 26.3 | 5.60-8.40 | 4 | 0 | 37.57 | **C proved**; A undetermined (the tail alone fails it; the count may or may not) |
| 11 | `72_bank_statement_no_rules_right_amounts` | 80 | 2.80 / 3.01 / 4.20 | 0 | -1.0 | 3.5 | 5.60-8.40 | 4 | 0 | 5.00 | **A only** (C impossible; B inert) |
| 12 | `74_balance_sheet_indented_subitems` | 54 | 2.80 / 3.04 / 4.20 | 0 | +1.5 | 4.6 | 5.60-8.40 | 3 | 0 | 6.57 | **A only** (C impossible; B inert) |
| 13 | `balance-sheet-two-columns-of-figures` | 96 | 2.31 / 2.73 / 4.50 | 1 | -0.5 | 4.0 | 4.62-9.00 | 5 | 0 | 5.71 | **A only** (C impossible; B inert) |
| 14 | `bus-timetable-station-left-times-right` | 177 | 2.24 / 3.01 / 4.20 | 0 | +4.2 | 5.9 | 4.48-8.40 | 9 | 89 | 8.43 | **A proved**; C undetermined (fires if the worst run is <= 8.4 pt; the median run is 8.6 pt) |
| 15 | `eway-bill` | 129 | 2.10 / 2.45 / 4.50 | 1 | -2.7 | 4.7 | 4.20-9.00 | 7 | 63 | 6.71 | **A proved**; C undetermined (fires if the worst run is <= 6.7 pt; half the document is 6.0-7.0 pt) |
| 16 | `price-list-2col-dense-right-aligned` | 254 | 2.24 / 2.73 / 4.50 | 1 | +5.8 | 8.8 | 4.48-9.00 | 13 | 127 | 12.57 | **A proved**; C undetermined but near-certain (fires if the worst run is <= 12.6 pt, and only 1 run in the document is at the cap) |
| 17 | `table-inside-two-column-page` | 64 | 2.24 / 3.11 / 4.50 | 1 | +8.0 | 69.2 | 4.48-9.00 | 4 | 32 | 98.86 | **A + C**, both proved |
| 18 | `table-with-no-header-row` | 215 | 2.24 / 2.59 / 4.50 | 1 | +0.7 | 4.0 | 4.48-9.00 | 11 | 0 | 5.71 | **A only** (C impossible; B inert) |
| 19 | `two-tables-stacked-with-no-gap` | 72 | 2.24 / 2.59 / 4.50 | 1 | -1.2 | 2.9 | 4.48-9.00 | 4 | 0 | 4.14 | **A only** (C impossible; B inert) |

**Counts.** Clause A fails on **17 of the 19, proved or by elimination** (all but `306_clinical_protocol_synopsis` and `71_invoice_space_aligned_no_rules`, where the stored block leaves it live but unproved). Clause C fails **provably on 5** (`320`, `341`, `403`, `71`, `table-inside`), **probably on 2 more** (`price-list`, `eway-bill`), and is live on `306` and `bus-timetable`. Clause B fails on **none** (§1.3). So: **A is the operative clause on 18 of 19, A+C on at least 5, and no document fails on the block-move clause at all.**

**Where the store is not enough, stated plainly.** For `306_clinical_protocol_synopsis` the stored block cannot separate A from C: `worst_dy` 6.6 lies between `2*tol_min` 5.25 and `2*tol_max` 9.00, and the median is -0.4 so no count lower bound exists. A committed census reaches "tail" for it (`FINDINGS/18-displacement-SPLIT-28NOV.md:197`, `worst/tol@median = 2.52`), which is the same argument at the median run's size — plausible, not proved. Likewise for `bus-timetable` and `eway-bill`, C is live but not provable, and for `price-list` it is near-certain because only one run in the document is large enough to escape it.

**One cross-check that the tolerance column is right.** The per-document `tol @ median size` computed independently here from the corpus PDFs (2.97, 2.80, 2.62, 3.15, 2.62, 2.17, 3.15, 2.45, 3.22, 3.15, 3.01, 3.04, 2.73, 3.01, 2.45, 2.73, 3.11, 2.59, 2.59) reproduces to the hundredth the column published in `FINDINGS/18-displacement-SPLIT-28NOV.md:44-64` and `FINDINGS/18D-CENSUS-19-AND-THE-GAP-LAW-AGENT-28NOV.md` §3, which were computed from the built `.docx`. Two different inputs, same number.

---

## 3. The failure shape: uniform, cumulative, or a small tail

### 3.1 The method, and its limits

Two statistics, each computable from the store plus the source PDFs:

1. **`|med_dy| / worst_dy`.** A rigid shift gives ~1.0 (every run off by the same amount, so the median *is* the shift). A ramp that starts at 0 on the page's first line and reaches `W` at its last gives ~0.5 (the median run sits halfway down). A tail gives << 0.5 (most runs near exact, a few far out).
2. **`R = |med_dy| / (worst_dy * q)`**, where `q = (y_med - y_0) / (y_max - y_0)` is the median run's position on the page, measured from the corpus PDFs (this run, PyMuPDF span origins). `W * q` is the median a *pure ramp starting at the page's first line and ending at its last* would produce. `R > 1.6` means the median is bigger than a ramp explains (a level offset on top), `R < 0.6` means the worst is far above the ramp (a localised tail).

**The limits, stated rather than smoothed.** `med_dy` is a **signed** median (`:6109`), so a two-signed page reads near 0 and would look like a tail. Both statistics assume the worst run sits at the page's last line, which is an assumption (it holds for `table-inside-two-column-page`, whose worst run is the footer, `:5.4` of `FINDINGS/18-displacement-SPLIT-28NOV.md`). And `R` fails when the drift is confined to a short table on a tall page — the ramp start is not the page's first line. That failure is not hypothetical: it is why `35_four_typefaces_one_page` reads `R = 3.80` and is nevertheless **measured** to be a ramp (§3.3).

### 3.2 Table 2 — the shape, per document

| # | document | med_dy | worst_dy | \|med\|/worst | y0 / y_med / y_max (pt) | q | ramp-predicted \|med\| | R | **shape** |
|--:|:--|--:|--:|--:|:--|--:|--:|--:|:--|
| 1 | `10_stamp_as_image` | -1.8 | 3.1 | 0.58 | 64 / 260 / 806 | 0.26 | 0.82 | 2.20 | **mixed** (level + small ramp; 7 rows can accumulate at most 3.5 pt) |
| 2 | `303_discharge_summary` | +0.9 | 3.1 | 0.29 | 22 / 284 / 734 | 0.37 | 1.14 | 0.79 | **mixed** (5 rows cap accumulation at 2.5 pt; W 3.1 exceeds it) |
| 3 | `306_clinical_protocol_synopsis` | -0.4 | 6.6 | 0.06 | 16 / 281 / 379 | 0.73 | 4.82 | 0.08 | **tail** (a ramp over 20 rows would put the median at ~3, not 0.4) |
| 4 | `30_mixed_font_sizes_one_baseline_txtpos` | +2.3 | 4.2 | 0.55 | 60 / 356 / 806 | 0.40 | 1.67 | 1.38 | **mixed** (6 rows cap accumulation at 3.0 pt) |
| 5 | `320_balance_sheet_statutory` | +7.2 | 16.2 | 0.44 | 40 / 224 / 782 | 0.25 | 4.01 | 1.79 | **cumulative + tail** (median = 21 rows x 0.34 pt/row; W needs 0.77/row) |
| 6 | `341_shipping_manifest` | +2.4 | 21.4 | 0.11 | 14 / 209 / 575 | 0.35 | 7.42 | 0.32 | **cumulative + tail** (**measured** +0.50 pt/row = 9.24 accumulated; W 21.4 is 2.3x that) |
| 7 | `35_four_typefaces_one_page` | -2.8 | 3.3 | 0.85 | 58 / 225 / 806 | 0.22 | 0.74 | 3.80 | **mixed — measured**: -1.96 pt at the header row, then -0.25 pt/row |
| 8 | `403_crossword_puzzle` | -7.7 | 10.6 | 0.73 | 44 / 406 / 792 | 0.48 | 5.13 | 1.50 | **uniform** (7 rows can accumulate 3.5 pt at most; -7.7 is a rigid shift of the grid) |
| 9 | `70_magazine_drop_cap_photo_caption` | +2.9 | 3.1 | 0.94 | 52 / 240 / 806 | 0.25 | 0.78 | 3.74 | **uniform** (24 runs, no table at all, med ~= W) |
| 10 | `71_invoice_space_aligned_no_rules` | +2.9 | 26.3 | 0.11 | 62 / 266 / 806 | 0.27 | 7.21 | 0.40 | **tail** (one run 26.3 pt out over a page whose median is 2.9) |
| 11 | `72_bank_statement_no_rules_right_amounts` | -1.0 | 3.5 | 0.29 | 62 / 305 / 806 | 0.33 | 1.14 | 0.87 | **mixed** (18 rows, small tail over a near-exact page) |
| 12 | `74_balance_sheet_indented_subitems` | +1.5 | 4.6 | 0.33 | 60 / 312 / 806 | 0.34 | 1.55 | 0.97 | **cumulative** (median = 10 rows x 0.15 pt/row) |
| 13 | `balance-sheet-two-columns-of-figures` | -0.5 | 4.0 | 0.12 | 53 / 213 / 802 | 0.21 | 0.85 | 0.59 | **tail** (median ~0: most runs exact, a handful up to 4.0) |
| 14 | `bus-timetable-station-left-times-right` | +4.2 | 5.9 | 0.71 | 51 / 369 / 808 | 0.42 | 2.48 | 1.69 | **cumulative** (median = 33 rows x 0.127 pt/row, inside the measured 0.10-0.50 band) |
| 15 | `eway-bill` | -2.7 | 4.7 | 0.57 | 55 / 401 / 816 | 0.45 | 2.14 | 1.26 | **cumulative** (median = 24 rows x 0.113 pt/row) |
| 16 | `price-list-2col-dense-right-aligned` | +5.8 | 8.8 | 0.66 | 50 / 417 / 811 | 0.48 | 4.25 | 1.36 | **cumulative — measured** (+0.10 to +0.21 pt/row x 40 rows = +8.28, which *is* W 8.8) |
| 17 | `table-inside-two-column-page` | +8.0 | 69.2 | 0.12 | 55 / 204 / 816 | 0.20 | 13.50 | 0.59 | **tail** (61.2 pt above the median, one block: the 367.65 pt carrier row) |
| 18 | `table-with-no-header-row` | +0.7 | 4.0 | 0.17 | 53 / 336 / 816 | 0.37 | 1.49 | 0.47 | **cumulative — measured** (+0.13 pt/row x 30 rows = +3.92, which *is* W 4.0) |
| 19 | `two-tables-stacked-with-no-gap` | -1.2 | 2.9 | 0.41 | 53 / 208 / 816 | 0.20 | 0.59 | 2.04 | **mixed** (13 rows; a small level offset plus a small ramp) |

### 3.3 The buckets, and the two places the statistics disagree with measurement

**Cumulative (7):** `320`, `341`, `74`, `bus-timetable`, `eway-bill`, `price-list`, `table-with-no-header-row`. On three of them the per-row rate is **measured in Google**, not inferred:

* `price-list-2col-dense-right-aligned` — source pitch 16.29-16.40 pt, Google lays 16.497 (`FINDINGS/TABLE-ROW-PITCH-IS-FLOORED-BY-GOOGLE-8-VARIANTS-28NOV-fixer.md:31-32`), i.e. +0.10 to +0.21 pt/row over 40 rows = **+8.28 pt accumulated**, against a stored `worst_dy` of **8.8**. The accumulation explains the median (5.8, the middle row) *and* the worst (the last row). **No tail is needed.**
* `table-with-no-header-row` — 18.40 -> 18.53, **+0.13 pt/row** over 30 rows = +3.92 (`:57-59`), against a stored `worst_dy` of **4.0**. Same conclusion: the worst *is* the accumulation.
* `341_shipping_manifest` — 13.00 -> 13.50, **+0.50 pt/row** over 24 rows = +9.24 (`:59`), against `worst_dy` **21.4**. Here the accumulation explains the *median* term and does **not** explain the tail; `341` carries both.

**Tail (4):** `306`, `71`, `balance-sheet-two-columns-of-figures`, `table-inside-two-column-page`. On `table-inside` the object is identifiable: the whole two-column block is emitted as **one row with `w:trHeight 7353 hRule="exact"`** (`DocxWriter.java:2299-2301`), and 69.2 - 8.0 = **61.2 pt** of tail sits above a median of 8.0 (`FINDINGS/18-displacement-SPLIT-28NOV.md:213-236`). On `71_invoice` the tail is 26.3 pt against a 2.9 median and a 3.15 pt tolerance — one run, most likely the footer paragraph, which is a flow paragraph with `w:before` 279.35 pt (`SPLIT:§5.4`), not a footer part.

**Uniform (2):** `403_crossword_puzzle` (-7.7 median, 10.6 worst, on a 22.00 pt grid of 5 pt numbers) and `70_magazine_drop_cap_photo_caption` (+2.9 median, 3.1 worst, 24 runs, no table). These are the two documents where **a single global shift of the block would zero the displacement**: subtract the median and the residual is 2.9 and 0.2 pt respectively, both inside their own tolerances.

**Mixed (6):** `10_stamp_as_image`, `303_discharge_summary`, `30_mixed_font_sizes_one_baseline_txtpos`, `35_four_typefaces_one_page`, `72_bank_statement_no_rules_right_amounts`, `two-tables-stacked-with-no-gap`. `35_four` is the measured member of this group and it is the clearest evidence in the whole class that **the shape is usually two things at once**: Google lays its seven rows at 18.75 pt against the 19.00 asked (-0.25 pt/row) *and* starts the first row 1.96 pt high — per-row `dy` -1.96, -2.21, -2.46, -2.71, -2.96, -3.21, -3.71 (`FINDINGS/18d-WLINE-GOOGLE-MEASURED-AGENT-28NOV.md:203-215`). The stored `med_dy -2.8` / `worst_dy 3.3` is exactly that series. **A level knob moves the -1.96; only the pitch moves the -0.25/row; neither alone clears it.**

**Two statistics-vs-measurement disagreements, both resolved in favour of the measurement:**

1. `35_four_typefaces_one_page` reads `R = 3.80` (i.e. "uniform") and is measured to be a level **plus** a ramp. The `R` statistic cannot see a ramp confined to 6 rows of a 806 pt page.
2. `table-with-no-header-row` reads `R = 0.47` (i.e. "tail") and is measured to be accumulation (+0.13/row), because only 10 of its 30 rows are laid at the taller pitch (`TABLE-ROW-PITCH…:57-59`), so the median run sits in the part that is exact.

Both are reported rather than smoothed: **`R` is a first cut, not a measurement.** The only per-run Google series in the repo for any of the 19 is `35_four`'s seven rows; the other 18 have none.

---

## 4. Every knob in `DocxWriter.java` that decides where a baseline lands

All line numbers are `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` at HEAD.

### 4.1 The model constants

| constant | line | value | what it decides |
|:--|:--|:--|:--|
| `LINE_BASE` | `:220` | 0.8 | the baseline's fraction of the line box below its top. **Every baseline placement in the file is an instance of `top + LINE_BASE * box`** |
| `LINE_FACTOR` | `:78-79` | 1.15 | the natural box as a multiple of the em, used by `flowLinePt` (`:4134`) and `lineParagraph` (`:3850`) |
| `HAIRLINE_EM` | `:113` | 0.069 | the exact-line box written for a flow line, `w:line = 0.069 em` (`hairlinePt`, `:4118-4131`) |
| `LINE_MODE` | `:139-145` | `exact` (default), `auto`, `autoflow` via `-Dp2w.lineRule` | which spacing construct is written at all (`spacing`, `:154-175`) |
| `AUTO_LINE_EM` | `:147-148` | 1.15 | the box in auto mode |
| `GAP_CAP_TW` / `GAP_CAP_SPEND_TW` | `:267`, `:289` | 2400 / 20000 tw | the largest gap the flow will carry in `w:before` before it anchors the line instead (`gapCapTw`, `:405-406`) |
| `firstGapCapTw` | `:4036-4038` | `max(2000 tw, page height)` | the cap on the **first** line's top gap = 100 pt, i.e. not binding on any of these pages |
| `POST_TABLE_TW` / `POST_TABLE_TW_STACKED` | `:7398-7399`, `:7408` | 80 tw (4 pt) / 1 tw | the carrier paragraph a table must be followed by |
| `SPACER_SPEND_FRAC` | `:57-58` | 0.70 | the share of an empty spacer's gap moved from `w:line` into `w:before` |
| `ROW_RUNG_UNDER_TW` / `FOOT_ROOM_MIN_TW` | `:53-56` | 10 tw / 100 tw | how far under its own pitch a pitch-bound row declares `w:trHeight` |
| `EMPTY_CELL_LINE_TW` | `:402` | 20 tw | the box an empty cell is written with |

### 4.2 Paragraph spacing before / after

* `spacing(...)` `:154-175` is the only writer of `w:spacing` for a text paragraph. In `exact` mode (`:156-160`) it writes `w:before=<beforeTw>`, **`w:after="0"`**, `w:line=<lineTw>`, `w:lineRule="exact"`. In `auto` mode (`:161-175`) it writes `w:before = beforeTw + lineTw - boxTw` with `w:line="240" w:lineRule="auto"`, and `:171` adds back `(1 - LINE_BASE) * (boxTw - lineTw)` on a page's **first** line.
* **`w:after` is hard-coded to 0 in both modes** (`:158-159`, `:173-174`). There is no after-spacing knob in the engine. (`docDefaults` still declares `w:after="120"` at `:7776`, but every paragraph the engine writes overrides it.)
* Where `beforeTw` comes from — the four branches that decide a flow line's level:
  * after a table: `edgeGap = b.y - LINE_BASE*linePt - ctx.afterTablePt`, `:4498-4520` (anchors the line instead if the gap exceeds `gapCapTw`, `:4512-4519`);
  * first line on a page: `topGap = b.y - LINE_BASE*linePt`, capped by `firstGapCapTw`, `:4521-4534`;
  * a normal line: `extra = pitch - (1-LINE_BASE)*lastLinePt - LINE_BASE*linePt`, `:4535-4555`;
  * and `pitch = b.y - ctx.lastBaseline` is read from the page, `:4482`.

### 4.3 `w:line` / `w:lineRule`

* `:158-159` — `w:lineRule="exact"` on every flow paragraph; `w:line` is the hairline `hairlinePt(size) = min(0.069 * size, 0.6485)` pt (`:4119-4131`), so the **pitch is carried by `w:before`, not by `w:line`**. The comment at `:83-105` records why: Google reads `w:line` as 240ths of the face's line height, not as an exact box.
* `:173-174` — the `auto` alternative, `w:line="240" w:lineRule="auto"`.
* `flowLinePt` `:4133-4146` is the pitch solver, and `:4145` is where a box that cannot hold the pitch is refused (the remainder goes to `w:before`).
* Spacer / carrier / shape paragraphs are written with `w:line="1"` and a `sz=2` run: `:697-699`, `:1132-1136`, `:1152-1154`, `:2273-2276`, `:2662-2664`, `:2969-2973` (`SHAPE_PARA_PPR`), `:5688-5690`, `:6187-6198`, `:7183-7191`, and the cell-side `:7069-7070`, `:7359-7360`.

### 4.4 Table row `w:trHeight` and `w:hRule`

* `:6570-6571` — `pitchBinds = rowLineTw <= rowTwHere`; `rowHeightTw = max(rowTwHere, rowLineTw)`.
* `:6601` — the rung: `if (pitchBinds && footRoom && rowHeightTw > ROW_RUNG_UNDER_TW) rowHeightTw -= ROW_RUNG_UNDER_TW;` (10 tw = 0.5 pt under the pitch, only where the row's lowest baseline leaves a rung of room, `:6583-6600`).
* `:6687-6688` — the write: `<w:trHeight w:val="rowHeightTw" w:hRule="atLeast"/>` plus `w:cantSplit`. **`hRule="atLeast"` on every ordinary row.**
* `:2299-2301` — the **only** `hRule="exact"` in the file: the one-row, two-cell carrier that a whole multi-column page block is emitted as. This is the object behind `table-inside-two-column-page`'s 61.2 pt tail.
* `:6544-6546` — the type floor on a row's line (`sz * 1.25`), and `:6553-6554` where a squeezed page scales the row but not below that floor.
* `:6645` — a re-cut table's row takes `paraContentTw + ruleTwHere` as a floor.

### 4.5 Cell margins (top / bottom)

* `:2218-2221` and `:6289-6292` — `<w:tblCellMar>` with **top, left, bottom, right all `0`** on every table the writer emits. `:6286-6288` records why: Word's default 108 tw per side put every cell's text 6 pt right of the page.
* `:7811-7814` — the `TableNormal` table style declares the same zeros, so a table that names no margins still gets none.
* There is **no per-cell `<w:tcMar>`** anywhere in the file. Vertical space inside a cell is carried by the paragraph's `w:before` + `w:line`, never by a cell margin.

### 4.6 The paragraph mark's own run size

* Flow paragraphs (`:4671-4681`) write `w:pStyle`, `w:snapToGrid`, `w:spacing`, `w:ind` and `w:jc` — **and no `<w:rPr>` inside `w:pPr`**. So the paragraph mark takes `docDefaults`, which is **`<w:sz w:val="22"/>` = 11 pt** (`:7773-7775`), regardless of whether the line's text is 6.4 pt or 34 pt.
* Cell paragraphs (`:7068-7072`, and `cellParaXml` `:7355-7362`) write `w:pStyle w:val="TableText"` and no `w:rPr` either, so their mark is the **`TableText` style's `<w:sz w:val="20"/>` = 10 pt** (`:7788-7791`).
* The exception is every spacer / carrier / shape / empty-cell paragraph, which explicitly writes `<w:rPr><w:sz w:val="2"/></w:rPr>` — `:699`, `:1154`, `:2276`, `:2664`, `:2973`, `:5690`, `:6192`, `:6198`, `:7191`.
* `lineParagraph` (`:3848-3865`) does write the mark's size (`halfPointsDown(b.size)`, `:3860-3864`) — so anchored text boxes already do what the body does not.

### 4.7 Snap-to-grid

* `:2453-2457` — `sectPrXml` writes `w:pgMar` all zero **and `<w:docGrid w:linePitch="360"/>`** (18 pt). This is the only `docGrid` in the package.
* Every paragraph the writer emits carries `<w:snapToGrid w:val="0"/>`: `:697`, `:1132`, `:1152`, `:2273`, `:2662`, `:2970`, `:3824`, `:3855`, `:4675`, `:4698`, `:5445`, `:5688`, `:6187`, `:6195`, `:7069`, `:7359`. So in Word the grid is switched off everywhere, and the only question is what **Google** does with a 360-twip `docGrid` when `w:snapToGrid="0"`.
* **That question is already answered by a measurement in the repo, negatively.** If Google applied the 18 pt grid, laid pitches would be multiples of 18. They are not: 16.497, 18.53, 13.50 pt (`FINDINGS/TABLE-ROW-PITCH-IS-FLOORED-BY-GOOGLE-8-VARIANTS-28NOV-fixer.md:31-32,57-59`). The grid is not being applied.

---

## 5. The constructs worth testing, ranked by how many of the 19 they would clear

"Clears" = the document passes `18_displacement`. The prediction for each construct is stated as the `med_dy` it should produce, and — where the arithmetic allows — as the residual spread that decides whether clearing is possible at all.

**The ceiling used below.** If the *systematic* part of a document's `dy` were removed and only the one-signed spread left, the residual worst would be `max(|med|, W - |med|)`; comparing that with the document's own tolerance range gives the maximum any level-type fix can buy. That computation, over the 19: **5 documents would be clean outright** (`10_stamp_as_image` 1.8 vs 2.80; `303_discharge_summary` 2.2 vs 2.45; `30_mixed_font_sizes_one_baseline_txtpos` 2.3 vs 2.62; `72_bank_statement_no_rules_right_amounts` 2.5 vs 2.80; `two-tables-stacked-with-no-gap` 1.7 vs 2.24), **5 more would be marginal** (`35_four_typefaces_one_page` 2.8 vs 2.80; `70_magazine_drop_cap_photo_caption` 2.9 vs 2.62; `74_balance_sheet_indented_subitems` 3.1 vs 2.80-4.20; `bus-timetable-station-left-right` 4.2 vs 2.24-4.20; `eway-bill` 2.7 vs 2.10-4.50), and **9 could not be cleared by any level change** (`306` 6.2, `320` 9.0, `341` 19.0, `403` 7.7, `71` 23.4, `balance-sheet-two-columns-of-figures` 3.5 vs 2.73, `price-list` 5.8, `table-inside` 61.2, `table-with-no-header-row` 3.3 vs 2.59).

### Rank 1 — the cell's `w:before` level (`cellBeforeTw`): predicted **2-5 clears**, ceiling 5 clean + 5 marginal

| | |
|:--|:--|
| **knob** | `cellBeforeTw` — the accepted placement at `:6911-6921` (`beforeTw = wantPt - LINE_BASE*boxTw`, capped at `:6915-6919`) and the fallback at `:6923-6933` (`before = LINE_BASE * (rowLineTw - cellBoxTw)`, i.e. the foot of the row). Written through `spacing()` at `:7070` and `:7360`. |
| **why it is rank 1** | This is the only vertical knob in the file with a **measured 1:1 response in Google that does not disturb the pitch**: on `price-list`, `before -4 tw` moved the first row 94.19 -> 93.99 pt and left the pitch at 16.497 unchanged, and `before +20 tw` moved the pitch only when it was large enough to change the laid row (`FINDINGS/TABLE-ROW-PITCH-IS-FLOORED-BY-GOOGLE-8-VARIANTS-28NOV-fixer.md:36-38,55-60`). A knob that moves the level and not the pitch is exactly what a **uniform** and a **mixed** shape need. |
| **documents it should move** | every one of the 17 with a table; most sharply `403_crossword_puzzle` (its cell placement is `before + LINE_BASE*box` = 10.9 pt below the slot top against a source baseline ~3.8 pt below it — a 7.1 pt disagreement in the direction Google measures, `FINDINGS/18-displacement-SPLIT-28NOV.md:246-254`), `10_stamp_as_image`, `303_discharge_summary`, `30_mixed…`, `35_four…` (its -1.96 pt level component), `70_magazine…` (frame, not table), `72_bank…`, `two-tables…` |
| **prediction** | `med_dy -> 0.0 +/- 0.5` on those documents; `403`: -7.7 -> ~0, `worst_dy` 10.6 -> ~2.9 (which is *inside* its 3.15 cap but *outside* the 1.75 of its 5 pt runs — so 403 lands marginal, not clean); `70`: +2.9 -> ~0, `worst_dy` 3.1 -> ~0.2, **clean**; `10_stamp`: -1.8 -> ~0, 3.1 -> ~1.3, **clean**. |
| **honest limit** | the engine cannot *measure* `med_dy`; it must derive the level from its own model. The construct is testable only as "does the model's cell baseline match the page's", which is a Google render per document. |

### Rank 2 — the last-block / footer placement: predicted **1 clear** (`71_invoice_space_aligned_no_rules`)

| | |
|:--|:--|
| **knob** | the `w:before` of the paragraph after a table (`edgeGap`, `:4498-4520`), the 4 pt carrier (`POST_TABLE_TW` `:7399`, written `:7183-7191`), the gap caps (`:267`, `:289`, `:4036-4038`) |
| **documents** | `71_invoice` (26.3 pt tail on a 2.9 median), `306_clinical_protocol_synopsis` (6.6), `320` (16.2), `341` (21.4), `balance-sheet-two-columns-of-figures` (4.0) |
| **prediction** | `71`: `worst_dy` 26.3 -> ~3.0, `med_dy` unchanged at 2.9; whether that clears depends on `n_out` after the tail is gone — at 2.9 pt against 3.15 pt tolerance the median runs are inside, so **probably clean**. The other four lose their tail but keep their median: **0 clears**. |

### Rank 3 — the two-column carrier row (`hRule="exact"`): predicted **0 clears**, but **61.2 pt of `worst_dy` on 1 document**

| | |
|:--|:--|
| **knob** | `:2299-2301` — `<w:trHeight w:val="rowTw" w:hRule="exact"/>` on the one-row block carrier. `:2288-2294` records that `atLeast` put the document on 2 pages, so the change to test is **no `w:trHeight` at all**, not `atLeast`. |
| **documents** | `table-inside-two-column-page` only |
| **prediction** | `worst_dy` 69.2 -> <= 8.0 (the 61.2 pt tail), `med_dy` unchanged at +8.0 — which is 2.6x its own 3.11 pt tolerance, so the document stays failed. **0 clears**, and the page-count risk is real (`:2293-2294`). |

### Rank 4 — the row pitch / per-row advance: predicted **0 clears** (refuted by measurement), **7 documents moved**

| | |
|:--|:--|
| **knob** | `rowHeightTw`/`pitchBinds` `:6570-6571`, the rung `:6601`, the write `:6687-6688`, the cell's box `boxHere` `:6876-6878`, `paraBoxTw` `:7053` |
| **documents** | the 7 cumulative ones: `320`, `341`, `74`, `bus-timetable`, `eway-bill`, `price-list`, `table-with-no-header-row` |
| **prediction** | `med_dy -> 0` on all 7 **if** the laid pitch could be shortened to the source's. It cannot: `w:trHeight +/-5 tw` renders identically (v3/v4), `before -4 tw` and `before -10 tw` render identically (v5, `bm10`), and `w:line="0"` makes the pitch **worse** (16.497 -> 22.468, v8). The only lever that moves the pitch is an **increase** (v6, +20 tw -> 17.107) — `FINDINGS/TABLE-ROW-PITCH-IS-FLOORED-BY-GOOGLE-8-VARIANTS-28NOV-fixer.md:33-63`. So the honest prediction is **0 clears** and 7 documents unchanged. Ranked 4 for that reason: it *should* move the most documents and measurably cannot. |

### Rank 5 — the first line / page-top placement: predicted **0-1 clears**

| | |
|:--|:--|
| **knob** | `topGap` at `:4529-4531` capped by `firstGapCapTw` (`:4036-4038` = 100 pt, never binding here); the page's zero top margin `:2454`; the auto-mode page-first correction `:171` |
| **documents** | any document whose first line is off. On this population the stored medians do not point at one: the first-line gap is capped only at 100 pt (`:4036-4038`), so the cap never bites here, and the two documents whose shape is a rigid shift are a grid of cell numbers (`403`) and a frame-plus-drop-cap page with no table (`70`), not a flow first line. **Predicted to move no document**, and the per-document first-line `dy` is not in the store, so this is a prediction and not a measurement. |
| **prediction** | `med_dy` unchanged. Included because it is the knob a reader would reach for first, and the measurement says it is not the one. |

### Rank 6-8 — measured inert, predicted **0 clears**

| construct | knob (line) | documents | measured verdict |
|:--|:--|:--|:--|
| paragraph mark's run size | `:7775` (docDefaults 22), `:7791` (TableText 20), and the absent `w:rPr` at `:4671-4681`, `:7068-7072`, `:7358-7362` | all 19 | **inert in cells** — v7 set the cell paragraph mark to 6 pt and the export was identical to shipped (`TABLE-ROW-PITCH…:39,62-63`). Untested on flow paragraphs; no reason to expect a different answer while the box is exact. |
| `docGrid` 360 tw + `snapToGrid=0` | `:2457`, `:4675` | all 19 | **not applied** — Google's laid pitches are 16.497 / 18.53 / 13.50 pt, none a multiple of the 18 pt grid (`TABLE-ROW-PITCH…:31-32,57-59`) |
| the empty spacer's `w:before` spend | `:58` (0.70), `:6171`, `:6186-6198` | the 16 of 19 that carry a spacer gap > 1 pt | **already spent and still failing**: 20 of the 21 spacer gaps over 1 pt already carry `w:before = 0.70 x (gap - 0.05)` to within 0.03 pt, and the residue is at most 4.11 pt on one document and under 1.5 pt on 16 (`FINDINGS/18D-CENSUS-19-AND-THE-GAP-LAW-AGENT-28NOV.md` §0, §5). Predicted effect of a full spend: **0 of 19 clean.** |

**Totals.** Best case 5 clears (rank 1) + 1 (rank 2) = **6**, realistic **2-3**, and the two constructs that "should" carry the most documents (rank 4's pitch, rank 6's paragraph mark) are already measured to move nothing. This agrees with the two committed censuses that attacked the same class from other angles and both landed on **0 collectable** (`18-displacement-SPLIT-28NOV.md:§6`, `18D-CENSUS-19-AND-THE-GAP-LAW-AGENT-28NOV.md:§0`), and it disagrees with them on one point: **the level knob has a measured 1:1 response and they did not test it as a level** (the 8-variant test used it only in an attempt to move the *pitch*).

---

## 6. What was verified against real bytes in this run

| what | how | result |
|:--|:--|:--|
| the 19 exist and are one page each | `gh release download corpus-v1` for all four zips (`corpus-fetch.sh:40-53`), 211 PDFs unpacked; `PyMuPDF len(fitz.open(pdf))` | 19/19 found, **19/19 one page** |
| the tolerance per document | span sizes of the upright runs, `tol = clamp(0.35*size, 1.5, 4.5)` | reproduces `FINDINGS/18-displacement-SPLIT-28NOV.md:44-64`'s column to 0.01 pt |
| the floor / cap population | same | **0 runs at the 1.5 floor** (min 5.0 pt), **13 of 19 documents** with at least one run at the 4.5 cap |
| the run count `n` the budget divides | upright non-empty spans | matches `runs_matched` in the store within 0-2 on all 19 (52/52, 45/45, 75/75, 38/38, 73/73, 304/304, 52/52, 28 vs 27, 24/24, 73 vs 72, 80/80, 54/54, 96 vs 94, 177/177, 129/129, 254 vs 253, 64/64, 215/215, 72/72) |
| the page's y distribution used by the ramp statistic | span origins from the same PDFs | §3.2's `y0 / y_med / y_max` |
| the store's shape | `benchmarks/gverify/*.json` | 214 files, **206 status `ok`**, 8 `page_count_refused`; **19** with `failed == ["18_displacement"]`, all `status ok`, all `bad_pages == [0]` |

**Not done, deliberately:** no Google render (no Drive access from this sandbox), nothing under `app/` touched, no `.docx` built (the JDK/engine build is not needed for any number above, and every `.docx`-side number is quoted from a committed finding with its own provenance).

---

## 7. What cannot be determined from the repo alone

1. **The per-run `dy` for any of the 19.** `gverify.py` stores only the check's `detail` dict (`:6111-6114`); `verify_google.py` reduces `ds` in-process at `:6067-6081` and never persists it. So: *which* run is the tail on `71` (26.3), `341` (21.4), `320` (16.2), `306` (6.6); *whether* `306`, `bus-timetable`, `eway-bill` and `price-list` fire clause C; and the exact `n_out` on all 19. **Not determinable from the repo.**
2. **Whether the worst run sits at the page's last line**, which §3.1's ramp statistic assumes. **Not determinable** without per-run data; it is an assumption, and §3.3 shows one document (`table-with-no-header-row`) where the assumption's consequence is wrong.
3. **What Google does with `w:snapToGrid="0"` when a `docGrid` is declared.** The repo's own laid pitches say the grid is not applied, but that is a refutation by consequence, not a statement about the flag. **Not determinable from the repo.**
4. **Whether the paragraph mark's size matters on a flow paragraph.** Measured inert in cells only (`TABLE-ROW-PITCH…:39,62-63`). **Not determinable.**
5. **`benchmarks/DISP-TABLE.csv`'s `google_per_row_growth_pt` column.** No script in the repo writes or reads it and its method is unstated (`tools/p2w-bench/FINDINGS/18-displacement-diagnosis-26NOV.md:315`), and its verdicts are 16 documents behind the store. It is **not** used for any number here; the per-row rates in §3.3 come from the findings that measured them on Google and say so.
6. **Which snapshot is canonical for the class count.** The store at HEAD and `classpick.py --leverage` both say 19; `FINDINGS/18prize-01-…-CENSUS-28NOV-agent.md` says 18, missing `341_shipping_manifest`, whose record was rewritten at 2026-11-28 00:00:25. This file uses 19 and names the difference rather than picking one.

---

## 8. Provenance

| artefact | what it is |
|:--|:--|
| `/scratch/work/CS` | `git clone --depth 1 https://github.com/kavopdf/app` |
| `/scratch/work/x/**/*.pdf` | 211 source PDFs from the four `corpus-v1` release zips (plus `benchmarks/corpus-extra`, `benchmarks/realworld`), fetched with `gh release download` |
| `/scratch/work/clause19.json`, `/scratch/work/shape19.json`, `/scratch/work/sizes19.json` | the per-document tolerances, clause bounds and shape statistics behind §2 and §3 |
| files read | `tools/p2w-bench/verify_google.py` (`:37-41`, `:298-301`, `:313`, `:5988-6114`), `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` (all lines cited above), `benchmarks/gverify/*.json` (all 214), `benchmarks/DISP-TABLE.csv`, `FINDINGS/18D-CENSUS-19-AND-THE-GAP-LAW-AGENT-28NOV.md`, `FINDINGS/18-displacement-SPLIT-28NOV.md`, `FINDINGS/18DISPLACEMENT-COUNT-0125-27NOV.md`, `FINDINGS/TABLE-ROW-PITCH-IS-FLOORED-BY-GOOGLE-8-VARIANTS-28NOV-fixer.md`, `FINDINGS/18d-WLINE-GOOGLE-MEASURED-AGENT-28NOV.md`, `tools/p2w-bench/FINDINGS/18-displacement-diagnosis-26NOV.md` |

**Ledger.** No file under `app/`, `tools/` or `benchmarks/` was modified; nothing was committed or pushed. All work was done in `/scratch/work`, and the only file delivered is this one.

---

## Open questions

1. **Which run is the tail on `71_invoice` (26.3), `341` (21.4), `320` (16.2) and `table-inside` (69.2)?** One Google render with the per-run `dy` dumped would settle it, and it would also convert §3's "cumulative / tail / mixed" from inference into measurement for four documents.
2. **Is the cell's `w:before` level the systematic term?** The 1:1 response is measured on one document at one row (`TABLE-ROW-PITCH…:37`). A render of `403_crossword_puzzle` and `70_magazine_drop_cap_photo_caption` with `cellBeforeTw` recomputed from `wantPt` (i.e. forcing the `:6911` branch instead of the `:6923` fallback) would test rank 1's prediction directly, and those are the two documents whose shape says a level fix alone can clear them.
3. **Does clause C fire on `306`, `bus-timetable`, `eway-bill`, `price-list`?** Only the size of the worst run decides it (`worst_dy / 0.7` in Table 1), and the store does not keep it.
