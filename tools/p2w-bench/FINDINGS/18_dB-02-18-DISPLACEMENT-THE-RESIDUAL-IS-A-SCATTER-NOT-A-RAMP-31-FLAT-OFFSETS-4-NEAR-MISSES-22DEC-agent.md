# 18_displacement — census of the residual SPREAD

Source: committed Google store `benchmarks/gverify/*.json` (244 records, all `status: ok`, all written 20 Dec 2026 or earlier).
Method: read-only. Every number below is printed by a script run against that store; no engine build, no render, no Drive.
Repository state: `git clone --depth 1`, nothing modified.

Check semantics used (given, not re-derived): a page fails when `n_out > budget = max(2, ceil(5% of runs))`, **or**
`every_run_out`, **or** any run exceeds `2 × tol` where `tol = min(max(0.35*size, 1.5), 4.5)` pt.

Population: **217 of 244** documents fail `18_displacement`; 27 pass.

---

## 1. The out-run population

| quantity | value |
|---|---|
| failing documents | 217 |
| failing documents carrying an `out_runs` list | 217 (all of them) |
| `out_runs` entries captured | **6,823** |
| `n_out` summed over all failing documents (untruncated) | **18,368** |
| capture rate | **37.1 %** |
| documents whose list is truncated at 40 | 118 |
| documents where `n_out > len(out_runs)` | 114 |
| documents with a fully observed list (`n_out ≤ 40`) | 103 |
| `runs_matched` summed | 20,623 |

**Truncation is the single biggest limit on this census.** `out_runs` is sorted by descending `abs_pt` and capped at 40, and
`abs_pt == |dy|` for every entry (verified: exact for all 6,823). So what is captured is the **top-40 tail by |dy|**, and the
uncaptured 11,545 out-runs are the *smaller* displacements. Every distribution below is therefore a distribution of the
**worst** runs, not of all runs. Where a conclusion depends on the untruncated population it is flagged.

### `size` distribution of out-runs (6,823 captured)

Body sizes dominate; the tail is display type.

| size (pt) | count | share |
|---|---|---|
| 5.0 – 6.4 | 456 | 6.7 % |
| 6.5 – 7.6 | 2,562 | 37.6 % |
| 7.8 – 8.9 | 1,795 | 26.3 % |
| 9.0 – 9.7 | 923 | 13.5 % |
| 10.0 – 12.5 | 963 | 14.1 % |
| ≥ 13.0 | 124 | 1.8 % |

min 5.0 / median 8.0 / max 30.0 pt. The single most common size is **9.0 pt (646 runs, 9.5 %)**, then 7.0 (637) and 8.0 (633).
Nothing anomalous: out-runs are ordinary document text, not a special face.

### `dy` sign and magnitude (6,823 captured)

| | count | share |
|---|---|---|
| positive `dy` (writer places text **low**) | 5,530 | **81.0 %** |
| negative `dy` (writer places text **high**) | 1,293 | 19.0 % |
| exactly zero | 0 | — |

At document level (`med_dy`): 180 positive, 37 negative, 0 zero. Median `med_dy` over failers **+12.70 pt**; median
`|med_dy|` 16.70 pt, p90 92.50 pt. The residual is overwhelmingly **one-directional — the writer sits low**.

| \|dy\| (pt) | count | share |
|---|---|---|
| 2 – 4 | 114 | 1.7 % |
| 4 – 6 | 306 | 4.5 % |
| 6 – 10 | 772 | 11.3 % |
| 10 – 20 | 1,474 | 21.6 % |
| 20 – 40 | 1,769 | 25.9 % |
| 40 – 1,000 | 2,388 | 35.0 % |

Quantiles of |dy|: p10 7.57 · p25 12.34 · p50 26.84 · p75 61.00 · p90 134.04 · p99 490.90 · max 721.34 pt.

This is **not** a sub-point residual. Half the captured out-runs are more than 27 pt out — two to three whole lines — and
35 % are more than 40 pt out. A tolerance tweak cannot touch this.

### Is it the pitch law? (`dy = (r − autoEm) · size`)

Under the pitch law, `dy/size` is a single constant within a document. Tested on the 208 failing documents with ≥5 captured runs:

- CV(`dy/size`) across documents: p10 0.14 · p50 0.46 · p90 1.79
- documents with CV < 0.10 (genuinely one line-multiple): **13 / 208**
- documents with CV > 0.50 (incoherent, cannot be one line-multiple): **95 / 208**

The pitch shape is a real minority. It is not the residual — which is what the `-Dp2w.autoEm` sweep already showed.

---

## 2. Shape classification

### The ramp test cannot be run on `out_runs`, and that is worth stating plainly

`out_runs` is sorted by **descending `abs_pt`**, and `abs_pt == |dy|`. A rank correlation of `|dy|` against list index is
therefore **monotonically decreasing by construction** — it measures the sort, not the document. Run anyway to demonstrate:
over the 210 documents with ≥3 captured runs, median ρ(`|dy|`, index) = **−0.996** (min −1.00, max −0.46), and **0 of 210**
exceed +0.9. Applying the literal rule `ρ > 0.9` gives **0 RAMP documents**, which is a statement about the sort order, not
about the pages. **A within-page ramp is not observable in this store at all.**

The honest substitutes are (a) `IQR(dy)` over the list for level-vs-spread, and (b) the per-page `pages[]` array for
cross-page accumulation.

### (a) By `IQR(dy)` over the captured list

| class | rule | docs | n_out carried | share of mass |
|---|---|---|---|---|
| **CONSTANT** | IQR < 1.0 pt | **31** (29 with ≥2 runs, 2 single-run) | 3,054 | 16.6 % |
| **NEAR-CONSTANT** | 1.0 ≤ IQR < 2.0 pt | 24 | 1,356 | 7.4 % |
| **SPREAD 2–5 pt** | 2.0 ≤ IQR < 5.0 pt | 39 | 2,595 | 14.1 % |
| **SPREAD ≥ 5 pt** | IQR ≥ 5.0 pt | **123** | 11,363 | **61.9 %** |

Caveat on the CONSTANT class: 18 of the 31 have `n_out > 40`, so their verdict comes from the top-40 slice only; the other
11 (and the 2 single-run docs) are fully observed. Median IQR over all 217 documents is 6.17 pt; p10 0.65, p90 74.14.
Median `max(dy) − min(dy)` within a document is 56.7 pt (p10 4.2, p90 265.8).

The CONSTANT class is not a curiosity — it holds some of the largest documents, all sitting on one flat offset:
`416_many_tiny_pages` (−75.0 pt on all 900 runs), `68_journal_wide_table_spanning` (+69.2), `itr-computation-with-slab-table`
(−49.6), `text-held-twice-shadow-text` (+41.2), `gst-invoice-with-qr-code` (+38.7), `delivery-challan` (+29.6),
`admit-card` (+29.8), `newspaper-2col-fullwidth-headline` (−28.9), `bus-timetable-station-left-times-right` (+20.0),
`salary-slip-factory-wages` (+17.3). Those are whole-block offsets, not per-line drift.

### (b) Cross-page accumulation, from `pages[]` (the only ramp evidence the store supports)

Only **11 failing documents have ≥ 3 measured pages** (198 failers are single-page; 8 two-page; the rest 3–10, plus one
300-page).

| document | pages | ρ(worst_pt, page) | ρ(out-fraction, page) |
|---|---|---|---|
| 416_many_tiny_pages | 300 | +0.10 | — |
| Prakashan_Print_Fidelity_Handbook | 10 | +0.31 | +0.19 |
| 041122-Account_Opening_Form | 9 | +0.13 | −0.21 |
| Account_Opening_Form_Fillable_filled | 9 | +0.13 | −0.21 |
| 324_loan_amortisation_schedule | 7 | −0.80 | −0.61 |
| 412_page_labels_roman | 5 | +0.71 | — |
| bank-statement-5-pages | 5 | +0.71 | −0.71 |
| gst-invoice-multipage-item-table | 4 | +0.32 | +0.95 |
| 602_bookmarked_annual_report | 3 | +0.87 | −0.50 |
| table-across-page-break-repeated-header | 3 | −0.50 | +0.87 |
| very-long-single-column-table | 3 | +0.50 | −0.87 |

Median ρ(out-fraction, page) = **−0.21**; median ρ(worst_pt, page) = **+0.31**. The decisive datum is the 300-page document:
**every one of its 300 pages misses by exactly one run** (`n_out − budget = 1` on all 300) — the residual does not grow down
a document. **There is no accumulating ramp in this store.** 1 of 11 multi-page documents (`gst-invoice-multipage-item-table`,
ρ = +0.95) shows a rising out-fraction, and its `worst_pt` is flat (90.4 → 91.0).

### (c) A third shape the task did not name, which is most of the mass

`worst_dy / |med_dy|` per document: p10 1.3 · **p50 2.6** · p90 15.6 · max 176. A per-line ramp over N lines gives ≈ N/2, i.e.
5–40 for a typical page; a scatter gives ≈ 1. The median of 2.6 says: **the biggest out-run on a page is typically only
~2.6× the typical out-run.** That is a heavy-tailed scatter — a few constructs are badly placed and the rest are mildly
placed — not a ramp. 68 documents exceed 5×, 34 exceed 10×.

**62 of 217 documents carry out-runs of both signs**; 155 carry a single sign. A ramp keeps its sign.

### Classification summary

- CONSTANT (one flat offset per document): **31**
- RAMP (accumulating): **0 measurable, 0 inferred** — the store's sort order cannot show one, and the per-page cross-check
  shows none across pages
- MIXED / LOCALISED: **186** — of which 123 are wide spreads (IQR ≥ 5 pt) and the dominant internal shape is a
  heavy-tailed scatter (median `worst/med` = 2.6)

---

## 3. Near misses — `n_out − budget`

### Per page (572 pages across the 217 failers)

| excess `n_out − budget` | pages | share |
|---|---|---|
| ≤ 0 (page inside budget) | 8 | 1.4 % |
| exactly 1 | 306 | 53.5 % |
| 2 | 5 | 0.9 % |
| 3 | 3 | 0.5 % |
| 4–10 | 14 | 2.4 % |
| 11–50 | 113 | 19.8 % |
| 51–100 | 79 | 13.8 % |
| > 100 | 44 | 7.7 % |

min −1 · p25 1 · p50 1 · p75 40 · p90 89 · p99 225 · **max 381**.

The "exactly 1" spike is almost entirely **one document**: `416_many_tiny_pages` contributes 300 of those 306 pages. Excluding
the four documents with ≥9 pages (two at 9, one at 10, one at 300), the 244 remaining pages spread continuously from −1 to 381.

### Per document (total excess summed over pages)

| total excess | docs |
|---|---|
| ≤ 0 | 6 |
| **1 – 3** | **5** |
| 4 – 10 | 13 |
| 11 – 25 | 43 |
| 26 – 50 | 57 |
| 51 – 100 | 60 |
| > 100 | 33 |

### The near-miss list — `0 < total excess ≤ 3`

| document | pages | n_out | budget | runs | total excess |
|---|---|---|---|---|---|
| `63_three_column_brochure` | 1 | 4 | 3 | 45 | **1** |
| `31_times_body_arial_headings` | 1 | 4 | 2 | 29 | **2** |
| `352_certificate_ornate_border` | 1 | 4 | 2 | 12 | **2** |
| `365_recipe_card` | 1 | 6 | 3 | 45 | **3** |
| `magazine-2col-pullquote-spanning` | 1 | 5 | 2 | 5 | **3** |

**Five documents.** That is the whole of what "a change of a few runs would clean" buys under the stated definition.

### Six documents sit at or below budget and still fail — by a different clause

| document | n_out | budget | excess | why it fails |
|---|---|---|---|---|
| `331_pid_diagram` | 1 | 2 | −1 | `every_run_out` (1 run matched on the page) |
| `400_comic_page_speech_bubbles` | 1 | 2 | −1 | `every_run_out` (1 run matched) |
| `411_nested_xobject_transforms` | 2 | 2 | 0 | `every_run_out` (2 runs matched) |
| `413_tagged_pdf_actualtext` | 2 | 2 | 0 | `every_run_out` (2 runs matched) |
| `414_transparency_softmask` | 2 | 2 | 0 | `every_run_out` (2 runs matched) |
| `415_inline_images` | 2 | 2 | 0 | `every_run_out` (2 runs matched) |

These are **not displacement misses** — only 1–2 runs on the page matched at all, so the `every_run_out` clause fires. They
are text-matching-coverage failures wearing a displacement label, and they are the cheapest six documents in the store to
clear if the construct is matching rather than placement. Reported separately because the task's definition (total excess
≤ 3) does not capture them.

### How marginal are the runs?

`tol(size)`: 8 pt → 2.80, 10 pt → 3.50, 20 pt → 4.50. Margin over tolerance across all 6,823 captured out-runs:
p10 +4.47 · p50 +24.07 · p90 +130.36.

| out-runs no more than … past their own tolerance | count | share |
|---|---|---|
| 0.25 pt | 41 | 0.6 % |
| 0.50 pt | 74 | 1.1 % |
| 1.00 pt | 138 | 2.0 % |
| 2.00 pt | 268 | 3.9 % |
| 5.00 pt | 744 | 10.9 % |

So the residual is **not** a population of hairline misses. Only 2 % of out-runs are within 1 pt of their tolerance. The
near-miss *documents* exist because their budget is small (2–3 runs), not because their displacements are tiny.

---

## 4. What the near-miss out-runs are made of

### `31_times_body_arial_headings` — 4 of 29 runs, single sign, one flat offset ≈ **+3.8 pt**

| dy | size | tol | margin | text |
|---|---|---|---|---|
| +3.97 | 9.0 | 3.15 | +0.82 | `Note: Members are requested to bring the` |
| +3.81 | 10.0 | 3.50 | +0.31 | `Company Secretary` |
| +3.80 | 10.0 | 3.50 | +0.30 | `Bengaluru, 28 August 2025` |
| +3.70 | 10.5 | 3.67 | +0.03 | `S. Vedavathi` |

**Group: letter signature/closing block** (name, designation, place-and-date, plus one footnote line). Note `|dy|` is
*constant* while `size` runs 9.0 → 10.5: correlation(`|dy|`, size) = **−1.00**. This is a fixed vertical offset on a
terminal block, the exact opposite of a size-proportional pitch term. Two of the four runs clear on **0.03 and 0.30 pt**.

### `365_recipe_card` — 6 of 45 runs, both signs

| dy | size | tol | margin | text |
|---|---|---|---|---|
| +4.03 | 8.5 | 2.97 | +1.06 | `Paneer, grated` |
| +4.03 | 8.5 | 2.97 | +1.06 | `250 g` |
| +3.31 | 8.5 | 2.97 | +0.34 | `Boiled potato, mashed` |
| +3.31 | 8.5 | 2.97 | +0.34 | `2 medium` |
| +3.21 | 8.5 | 2.97 | +0.24 | `minutes. Serve hot with naan.` |
| −3.09 | 8.0 | 2.80 | +0.29 | `METHOD` |

**Group: two-column ingredient rows** (label + quantity, arriving in matched pairs at identical `dy`) **plus one section
heading of opposite sign.** The pairing is the tell: each row's two cells are placed together and both are wrong by the
same amount, so the error is in the row's vertical placement, not in either cell's baseline.

### `63_three_column_brochure` — 4 of 45 runs, two plateaus, both signs

| dy | size | tol | margin | text |
|---|---|---|---|---|
| +4.89 | 8.0 | 2.80 | +2.09 | `Malnad Estates Private Limited  •  Sakle` |
| +4.89 | 8.0 | 2.80 | +2.09 | `Three columns on a landscape page` |
| −4.54 | 20.0 | 4.50 | **+0.04** | `MALNAD ESTATES` |
| −4.54 | 10.0 | 3.50 | +1.04 | `CROP 2024-25` |

**Group: title block (display + subhead) and a footer/caption line.** Same `dy` (−4.54) at size 20 and size 10 — again
size-independent. The 20 pt title clears on **0.04 pt**.

### `352_certificate_ornate_border` — 4 of 12 runs, single sign, three plateaus

| dy | size | tol | margin | text |
|---|---|---|---|---|
| +8.89 | 6.5 | 2.27 | +6.62 | `Certificate no. MIT/APWA/2024/04471` |
| +7.06 | 8.0 | 2.80 | +4.26 | `Dr. S. Iyer, Director` |
| +7.06 | 8.0 | 2.80 | +4.26 | `Prof. A. Bose, Programme Head` |
| +3.57 | 8.5 | 2.97 | +0.60 | `Awarded at Bengaluru on this 18th day of` |

**Group: content inside a bordered/framed certificate** — reference line, two signatory lines, award line. `|dy|` *falls*
as `size` rises (correlation −0.85): the offsets are set by where the frame puts each block, not by the type size. This is
the one near miss where the fix is not marginal (6.6 pt worst).

### `magazine-2col-pullquote-spanning` — 5 of 5 runs, `every_run_out`, dy +18 to +57

| dy | size | margin | text |
|---|---|---|---|
| +57.50 | 7.4 | +54.91 | `THE LONG WAY ROUND` |
| +56.00 | 7.2 | +53.48 | `Words by MEERA NAIR   ·   Photographs by` |
| +47.60 | 11.0 | +43.75 | `Six days, two passes, and a valley that ` |
| +31.50 | 30.0 | +27.00 | `The slow road to Spiti` |
| +18.11 | 20.0 | +13.61 | `WANDER` |

**Group: a pull-quote that spans both columns.** Only **5 runs matched on the whole page** — this is not a near miss in any
useful sense. Its "total excess = 3" is an artefact of a tiny denominator; the document has almost no matched text to
measure, and the five that did match are 18–57 pt out. Should be excluded from any "cheap win" list.

### Grouping summary of the five

| group | docs | runs | dy shape |
|---|---|---|---|
| Terminal/edge block: letter signature block, title block + caption, certificate frame content | 3 (`31_times_body_arial_headings`, `63_three_column_brochure`, `352_certificate_ornate_border`) | 12 | flat offset, size-independent, 3.6–8.9 pt |
| Row-paired content: ingredient rows in a two-column list | 1 (`365_recipe_card`) | 6 | paired plateaus at 3.2–4.0 pt |
| Matching failure masquerading as displacement | 1 (`magazine-2col-pullquote-spanning`) | 5 | 18–57 pt, only 5 runs matched |
| **Total** | **5** | **23** | |

**Not one construct.** Four of the five are small, size-independent vertical offsets on 4–6 runs apiece, sitting in short
non-flowing blocks (signature, title, framed certificate, list rows). The fifth is not a displacement miss at all.

### The five quotes (concrete examples)

1. `31_times_body_arial_headings` — `"S. Vedavathi"`, dy **+3.70**, size 10.5, margin **+0.03 pt** over tolerance
2. `63_three_column_brochure` — `"MALNAD ESTATES"`, dy **−4.54**, size 20.0, margin **+0.04 pt** over tolerance
3. `365_recipe_card` — `"Boiled potato, mashed"` / `"2 medium"`, dy **+3.31** each, size 8.5, margin **+0.34 pt**
4. `352_certificate_ornate_border` — `"Certificate no. MIT/APWA/2024/04471"`, dy **+8.89**, size 6.5, margin **+6.62 pt**
5. `magazine-2col-pullquote-spanning` — `"THE LONG WAY ROUND"`, dy **+57.50**, size 7.4, margin **+54.91 pt** (5 runs matched on the page)

---

## 5. Verdict

**Several constructs, not one — and the spread is bimodal by population, not by cause.**

**Evidence for "several":**

- Only **13 of 208** documents are consistent with a single line-multiple (`CV(dy/size) < 0.10`); **95 of 208** are
  incoherent with it (`CV > 0.50`).
- The document-level shapes split **31 CONSTANT / 0 RAMP / 186 MIXED**, and the CONSTANT ones sit on wildly different flat
  offsets — −75.0, −57.9, −49.6, +69.2, +41.2, +38.7 pt — which no single construct produces.
- **62 of 217** documents carry out-runs of both signs. One construct does not push one block down and another up on the
  same page by equal amounts.
- The internal spread is a **heavy-tailed scatter** (median `worst_dy/|med_dy|` = 2.6), not a drift.

**Evidence that the mass is one family and the near-miss tail is another:**

- The residual is **concentrated**: the top 10 documents carry 37 % of all 18,368 out-runs, the top 47 carry 65 %, the top
  100 carry 84 %. The top 15 documents (`n_out ≥ 200`) alone carry **44 %**, and every one of them is a table, form,
  statement, invoice or multi-column schedule: `324_loan_amortisation_schedule` (1,429), `416_many_tiny_pages` (900),
  `041122-Account_Opening_Form` (860), `Account_Opening_Form_Fillable_filled` (852), `Prakashan_Print_Fidelity_Handbook`
  (573), `very-long-single-column-table` (500), `bank-statement-5-pages` (466), `table-across-page-break-repeated-header`
  (465), `390_wide_data_appendix` (402), `gst-invoice-multipage-item-table` (367).
- The near-miss tail is the opposite kind of document: short, one-page, 12–45 matched runs, a handful of blocks.

So: **the construct that decides the check's verdict on most documents is the table/form block placement**, and it is
several points wide there (the `SPREAD ≥ 5 pt` class holds 61.9 % of all out-runs). **The construct that decides the
near-miss list is a different one** — a flat, size-independent offset of 3.6–8.9 pt on 4–6 runs in a short terminal or
framed block.

### Where to look in the engine

The pitch construct is at `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:323` (`AUTO_LINE_EM`, `p2w.autoEm`) with
its box/page-first arithmetic at `DocxWriter.java:388–413`. **It is already refuted for this residual and should not be
re-proposed** — the data agrees with the sweep: only 13 documents are pitch-shaped, and 0 are ramps.

For the two live candidates, located by grep (not guessed):

1. **Table / cell vertical placement** — the block that carries 44 % of the mass.
   `DocxWriter.java:4774` writes `<w:vAlign w:val="top"/>` on every cell, and `DocxWriter.java:4665–4668` writes
   `<w:tblCellMar><w:top w:w="0" .../>` — a cell anchored to its top edge with zero top margin. Any source row whose text
   the page drew *centred* in the row (or in a bordered frame) is then placed by `(row height − content height)` and lands
   a constant fraction of the row out — which is exactly the signature in the near-miss set (identical `dy` on a label and
   its quantity, `|dy|` falling as `size` rises, `dy` equal at size 20 and size 10). Same construct at
   `DocxWriter.java:10461` and `DocxWriter.java:9316–9319`.
   The counter-evidence to weigh first: `365_recipe_card` and `63_three_column_brochure` are *not* obviously bordered
   tables, and the text-shape census does not separate big from small documents (`numeric/cell-value` is 31 % of the big
   docs' out-runs and 32 % of the small ones'). So this is the leading hypothesis for the mass, **not a proven mechanism**.

2. **The split-row half-line residue** — `DocxWriter.java:6975` (`recordBaseline`). The engine's own comment at
   `DocxWriter.java:6955–6974` names a residue of "one hairline box, 0.46 pt at 6.6 pt type" left when a row the page drew
   as one baseline is emitted as two paragraphs. That is the right *order of magnitude* for the smallest plateaus in the
   near-miss set (0.03–0.34 pt of margin) but far too small for the 3.6–8.9 pt offsets actually observed there. **Does not
   explain the near misses**; may explain part of the marginal fringe (the 41 out-runs within 0.25 pt of tolerance).

3. **The absolute-positioning model itself** — `DocxWriter.java:6682–6700` (D-26) and `LINE_BASE = 0.8f` at
   `DocxWriter.java:463`. D-26 replaced incremental placement with absolute placement precisely to stop accumulation, and
   the data confirms it worked: **0 ramps**, and the 300-page document misses by exactly one run on all 300 pages. This is
   the construct that would have produced the ramp the task asked about, and it is already closed.

**Honest bottom line:** the store cannot name the single line responsible for the mass, because `out_runs` is a top-40
`abs_pt`-sorted slice with no page coordinates, no row geometry and no source y. What it *can* say is that (i) there is no
accumulating ramp to fix, (ii) 62 % of the residual is a wide localised scatter in table/form documents, (iii) the flat
offset family (31 documents, 16.6 % of mass) is the most tractable and the most likely to be one construct — cell/block
vertical anchoring at `DocxWriter.java:4774` / `:4665` — and (iv) only **5 documents** are within 3 runs of passing, and one
of those five is a matching artefact that should be excluded, leaving **four** genuine near misses totalling **18 out-runs**.

---

## Limits of this census

- `out_runs` is capped at 40 and `abs_pt`-sorted: 37.1 % of out-runs are visible and they are the largest ones. No
  conclusion here is about the small-displacement majority.
- No per-run page or y coordinate is stored, so a within-page ramp is **not computable** from this store — only the
  cross-page proxy in §2(b), which needs ≥3 pages and has only 11 documents.
- No row heights, cell rectangles or source baselines are stored, so "vertically centred in a row" cannot be confirmed —
  only inferred from the flat-offset signature.
- "Which construct" in §5 is a ranked hypothesis from the data plus a grep of the engine, not a measurement.
