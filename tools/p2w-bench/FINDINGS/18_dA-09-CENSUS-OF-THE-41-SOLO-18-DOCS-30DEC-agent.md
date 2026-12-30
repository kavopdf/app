# 18_dA-09 — census of the 41 solo-18 documents with no <9.5 pt DejaVuSerif auto paragraph

Sub-agent A, 30 Dec 2026. Read-only; nothing committed by the agent.

**Question.** For the 50 Google documents whose ONLY failing check is `18_displacement`, 41 have no
auto-rule DejaVuSerif paragraph below 9.5 pt, so the box-exact line-box arm cannot reach them at
all. What are their out-of-tolerance runs made of, and which construct could reach them?

**Method.** Cloned `kavopdf/app` at HEAD, built the engine (`617f6a1e08ffe11c`), fetched the corpus
and reconverted it (244/244). Matched every run in the store's `displacement.out_runs[]` back to a
run in `word/document.xml` (1343 runs, 0 unmatched; all 41 rebuilt `word/document.xml` sha256 match
the record's `docxml`). Caveat: `out_runs` is truncated to the 40 largest |dy| per document
(`verify_google.py:6589-6590`), so the face/size shares are of that sample; `n_out`/`budget` are the
document totals.

**Aggregate over the 1343 sampled out-runs.** Arial 682 (51%), Times New Roman 342 (25%),
DejaVuSans 263 (20%), Courier New 35, DejaVuSansMono 13, DejaVuSerif 8. Placement: 1105 (82%) in a
table cell, 238 (18%) body flow. Branch: 1025 (76%) `lineRule="exact"`, 318 (24%) `auto`. Only 284
runs (21%) are on a face any box-exact arm can name.

**Gates (first gate in DocxWriter.java that returns 0/false for that paragraph):** FACE 27,
NOT_HAIRLINE_CELL 7, CELLBOX_MAX_PT 3, AUTO_FLOOR 3, AUTO_FACE_SERIF_ONLY 1.

**What the runs are made of.** 29 of the 41 have zero DejaVu out-runs (Arial 18 docs, TNR 13,
Courier New 1 dominant). 12 have DejaVu out-runs and the arm already fires on part of them. The
per-line line-box error is ~0 on almost all: the 7 NOT_HAIRLINE_CELL documents would gain 0.00-0.27
pt per line. The large per-line errors are on the Arial/TNR cells: +7.55 pt/line (Arial 7.0 in
hairline cells: eway-bill, purchase-order, insurance-policy-schedule, salary-slip, electricity-bill,
table-with-merged-cells), +7.03 (gst-invoice-3line-items, Arial 6.5), +12.71 (402_calendar_month_grid,
DejaVuSans 11 pt cells), +12.00 (417_rotate180_and_mirrored, Arial body).

**Ranked shortlist (one structural change each).**
1. `purchase-order` — Arial 7.0 in cells, +7.55 pt x 32 runs, med_dy +9.6, n_out 99 / budget 6.
   Attempt 67 already moved it 9.6 -> 3.1 (worst 105.4 -> 14.3) and was reverted only because the
   negative-drift documents got worse.
2. `table-with-merged-cells` — Arial 7.0, 40/40 out-runs in cells, one face/size/site/error.
3. `gst-invoice-3line-items` — Arial 6.5, +7.03 x 36.
4. `eway-bill` — Arial 7.0, +7.55 x 28.
5. `402_calendar_month_grid` — DejaVuSans 11 pt cells, blocked by CELLBOX_MAX_PT 9.5, +12.71/line;
   attempt 68 measured it at 11 pt and 402 lost 59_shape_anchor, so it needs the anchored-shape
   `positionV` compensation as well.

**What no single construct can do.** 27 of 41 are face-blocked (both face-table widenings already
measured and reverted: attempts 67 and 72). 7 are hairline-cell-blocked but the construct would
remove ~0 pt. 3 are auto-floor-blocked (attempt 73 measured that floor drop this run: refuted).
1 is auto-face-blocked. `417_rotate180_and_mirrored` is a /Rotate document (every run out).

Full per-document table: `/scratch/output/18displacement_41_documents.csv` (returned to the parent
run as `/scratch/input/18displacement_41_documents.csv`).
