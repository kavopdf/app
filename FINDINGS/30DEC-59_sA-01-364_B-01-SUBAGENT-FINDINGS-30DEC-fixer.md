# Two sub-agent findings, attempt 69/70 on regression:364_event_ticket (59_sA-01, 364_B-01)

## Two sub-agents deployed this run (and what each found)

**A — the 59_shape_anchor scope discriminator** (question: is there a computable structural
predicate that separates the two documents the arm breaks from the ten it gains?).
Measured all 12 documents (plus the 5 other documents attempt 68 moved) against the source PDFs
with PyMuPDF. **Verdict: NO structural predicate separates them.** "The page drew a rectangle
around the cell text" is true for 402 (10/10) and 404 (30/30) *and* for the gainers (306 72/72,
311 58/60, 322 65/65, 324 1476/1476, 372 63/63, 383 32/32, 393 20/20, 364 12/12). Row height ÷
pitch: 402 4.38 but 404 1.51 against 372 1.53, 311 1.47, 324 1.44. Per-cell rect vs row band: 404
is 81 per-cell rects and 402 is 6 row-band rects, i.e. the two losers are not the same construct
geometrically. Text position inside the box: 402 0.18, 404 0.55, gainers 0.55-0.57. The only
quantities that separate are the type size and its affine images (pitch, Δ = r_g*size - lineTw),
which is what the cap already uses; Δ is affine in size, so the 3.0 pt tolerance cuts at ~10 pt
for DejaVuSans (r_g 1.215) — the measured cut lies between 9.5 pt (safe) and 11 pt (breaks).
Evidence: /scratch/output/59_shape_anchor_cell_measure.csv.

**B — the residual LibreOffice share@5 on 364_event_ticket** (question: what would bring it back
to the 15 Nov baseline 0.25?). The residual is not a new construct: it is the LibreOffice baseline
cost of the box-exact line box, 0.2*(r_g*size - lineTw), and **96 % of the beyond-5px ink is ONE
paragraph — the 20 pt heading "WAREHOUSE SUMMIT 2024" (dy -4.70 pt)**; the 11 pt ticket number is
-2.50 pt and every 6.5-8.5 pt cell/flow line moves only 1.5-2.0 pt (inside the 5 px radius).
Reproduced with soffice: share@5 1.92 % vs RANKING.csv 1.99. Candidate for attempt 70: the same
9.5 pt ceiling on the FLOW arm `boxExactExactEm()` (the cap is already a constant in the file);
measured on this document share@5 1.92 -> 0.00, max 4.80 -> 1.92 pt. All of attempt 65's Google
gains are at 5.8-9.0 pt, so a 9.5 pt cap loses none of them — but the Google leg is unmeasured
(23_line_pitch on 364 must be re-checked: 38/42 must not fall back to 37/42).
