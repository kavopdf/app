# Where the residual vertical displacement sits — three 18_displacement-only documents

Instrument: `python3 /scratch/work/CS/tools/p2w-bench/dy.py <source.pdf> <render.pdf>` (repo
kavopdf/app, cloned at HEAD). It reuses verify_google.py's own matcher, so it cannot disagree
with the check it explains. All numbers below are dy.py's own output plus two decompositions
built on the same captured `pairs` (a per-source-baseline step table, and the drawn row rules
in each PDF).

Reading of the y axis dy.py prints: `ry` is measured in reading space about the page centre,
so for these upright A4 pages **device y = printed y + 420.95**. Negative y is the upper half
of the page; y = +390 is the page bottom (the footer band).

## Three caveats that change how the printed numbers must be read

1. **dy.py measures the bbox top (`ry`); 18_displacement measures the origin (`roy`).** On all
   three documents the two agree to within 0.8 pt (e.g. eway med +24.71 vs +25.62), so the
   shape is the same either way. The med_dy figures in the brief (8.8 / 25.6 / 28.1) are the
   `roy` ones from 18's payload; dy.py's `ry` medians are 8.83 / 24.71 / 27.30.
2. **The pooled FIT line is dominated by the two page-footer runs.** They sit at the extreme y
   with a large negative dy, and they flip the sign of the slope. Removing only the footer band
   and refitting gives, for the same pairs: doc 1 `+0.93 +0.03024*y` (+11.4 pt over the page),
   eway `+9.65 +0.04125*y` (+22.5), gst `+15.07 +0.03602*y` (+24.8). So the printed
   near-zero slope is **not** evidence of "no ramp" — the dy bands below are.
3. **Several of the named "worst runs" are pairing artifacts**, not displacement. Where a
   string repeats inside one table the greedy assignment can cross two rows. Each case below is
   verified against the render's own run list (same text, same column, correct position).

---

# 1. 16_right_aligned_amounts_txtpos

```
### 16_right_aligned_amounts_txtpos.pdf  pages src=1 render=1
matched pairs: 64   upright source runs: 64
  page 0: n=64 n_out=58 min=-5.87 p25=+6.58 med=+8.83 p75=+10.83 max=+32.98  span=38.85
  FIT dy = +8.88 +0.00376*y   rms_resid=5.06 pt
  top-of-page dy -0.11  bottom-of-page dy -2.35
```

**Four numbers:** med +8.83, min −5.87, max +32.98, span 38.85 pt (n_out 58 of 64).
**FIT:** `dy = +8.88 +0.00376*y`, rms 5.06 — a slope of 0.0038 pt/pt explains 2.8 pt of a
38.85 pt span, so the fit is not the shape; rms 5.06 against a median of 8.83 says so.

**Classification: a RAMP, but confined to one BLOCK — the ledger table's 13 rows.**
Per 100-pt band of the page: y 0–99 → med +1.0; 100–199 → +6.0; 200–299 → +9.1; 300–399 →
+12.3; 400–499 → +8.8; 800+ (footer) → −2.3. The rise is carried entirely by the table; the
material above it and the footer band below it do not move.

Row-by-row (source pitch 19.00 pt for every row; render pitch in the last column):

| source dev y | dy | render pitch | row |
|---|---|---|---|
| 60 / 73 / 100 / 113 | −0.06 / +1.74 / +1.06 / +1.62 | 14.80 / 26.32 / 13.56 | header block — clean |
| 136 | +4.39 | 25.77 | table header row (5 cells, 8.5 pt) — **step +2.77 at the table's top edge** |
| 156 | +6.89 | 22.50 | row 1 (9.0 pt) — **step +2.50** |
| 175 | +7.99 | 20.10 | |
| 194 | +6.04 | 17.05 | |
| 213 | +8.59 | 21.55 | |
| 232 | +6.64 | 17.05 | |
| 251 | +9.19 | 21.55 | |
| 270 | +10.04 | 19.85 | |
| 289 | +10.89 | 19.85 | |
| 308 | +8.94 | 17.05 | |
| 327 | +11.49 | 21.55 | |
| 346 | +12.34 | 19.85 | |
| 365 | +13.13 | 19.85 | |
| 384 | +13.98 | 19.85 | last row |
| 417 / 437 | +10.52 / +8.88 | 36.10 / 18.36 | two paragraphs below the table |
| 805.9 | −2.30 | — | footer band — clean |

Two terms, both inside the table: the mean render pitch is **19.60 pt against the source's
19.00 (+0.60 pt/row, +7.2 pt accumulated over 12 rows)**, and consecutive pitches alternate
**17.05 / 21.55** about that mean — i.e. ±2.25 pt of per-row baseline placement. +4.4 (entry)
+ 7.2 (pitch) + 2.25 (alternation) = 13.85, which is the observed +13.98.

**Worst runs.** Genuine: `'30-06-2025'` and `'Closing balance c/f'` at y = −44.96, sz 9.00,
tol 3.15, dy +13.98 → **4.44× tolerance**; then the whole of the row above at +13.13.
What they have in common: all are table-body cells at size 9.00 in the **last** rows of the
table, and **all cells of one row carry the same dy to 0.01 pt** (Date, Particulars, Debit,
Credit, Balance) — a row-level, not a cell-level, property.
The printed max +32.98 on `'1,47,264.95'` is **not displacement**: that value occurs twice
(source dev y 365.0 and 384.0; render 378.19 and 398.04) and the assignment crossed them
(365.0→398.0, 384.0→378.2). Corrected, those two rows are +13.19 and +14.04. So the "10.47×
tolerance" figure in the brief is this artifact; the true worst is 4.44×.

**Construct the evidence supports.** A row-level layout difference in the table: a row pitch
declared ~0.6 pt too tall, plus a per-row baseline placement that alternates by half the free
space in the row (≈(19.6−10.35)/2 = 4.6 pt, observed 4.5).
Evidence line: *the four cells of a row share dy to 0.01 pt while adjacent rows differ by
1.10–2.55 pt, the table accumulates +0.60 pt/row over 12 rows, and the four header runs above
it stay within 1.74 pt and the footer within 2.30 pt.*
Ruled out: a page margin or whole-document shift (the header block and the footer band are both
clean); a single constant `w:before` on every row (that gives a constant, not an accumulation,
and cannot alternate); a global linear ramp (the paragraphs under the table fall back to +8.9
and the footer to −2.3).
**Not separable from the two PDFs:** taller row box (`w:trHeight`) vs per-row `w:before`,
because **this render draws no table rules at all** — 0 horizontal rules and exactly one drawing
(the page background) against 17 line segments in the source. The row boxes cannot be measured,
so the one extra measurement is the built .docx: `<w:trHeight>` for two adjacent body rows plus
the cell paragraphs' `<w:spacing w:before>` (repo probes `probe-rowpitch.py`, `docxtables.py`).

---

# 2. eway-bill

```
### eway-bill.pdf  pages src=1 render=1
matched pairs: 129   upright source runs: 121
  page 0: n=129 n_out=128 min=-159.48 p25=+16.60 med=+24.71 p75=+27.00 max=+123.91  span=283.39
  FIT dy = +18.36 -0.02628*y   rms_resid=27.99 pt
  top-of-page dy -4.70  bottom-of-page dy -159.48
```

**Four numbers:** med +24.71, min −159.48, max +123.91, span 283.39 pt (n_out 128 of 129 — the
page fails on *every* run, so all three of 18's clauses fire).
**FIT:** `dy = +18.36 −0.02628*y`, rms 27.99. The negative slope is the footer run at y = +390;
without the footer band the same pairs give `+9.65 +0.04125*y` (+22.5 pt over the page).

**Classification: NEITHER constant nor ramp — a staircase of block steps with a ±6.5 pt
alternation inside each table, plus one gross block (the footer).**
Bands: y 0–99 med +3.1 → 100–199 +13.0 → 200–299 +23.3 → 300–399 +26.5 → 400–499 +26.6 →
500–599 +32.8 → footer band (y +390) −159.0. Steps, in order: +6.00 after the title,
+4.37 and +2.09 and +3.45 inside the consignor box, +3.87 between the "Table 1." caption and
the table's top rule, +6.83 for the header row's cell alignment, +0.7/row through Table 1,
+4.38 into Table 2.

**The row boxes are measurable here, and they are the key evidence.** The source draws 18 rows
of **exactly 18.40 pt** with every baseline at **exactly +10.40** (Table 1, 11 rows) or
**+10.20** (Table 2, 7 rows) from its row's top — uniformly centred. The render's boxes are
19, 19, 19, 20, 18, 19, 20, 18, 20, 19 (mean 19.05, only +0.65/row) but its baselines sit at
**+10.98…+11.29** in four rows and **+16.48…+17.83** in six. 19.05 − 1.71 (descent) = 17.3, so
the deep rows are **bottom-aligned** while the shallow rows stay centred as the source was.
Table 1's text pitch therefore alternates 12.75 / 25.55 (mean 19.75).

**Worst runs.** Genuine: `'e-Way bill 3410 2288 4471 · generated by G'` and `'Page 1 of 1'` at
y = +390.47, sz 6.40, tol 2.24, dy **−159.48 → 70.99× tolerance** (the brief's figure, correct).
Then `'Solenoid Valve 1/2 inch, 24V DC'`, `'8481'`, `'20'`, `'57,500.00'`, `'5,175.00'` ×2 and
`'6'` at y = +85.14, sz 7.00, dy +31.91 → 13.0×. What they have in common: the footer pair is
the whole **page-footer band**; the second group is one complete **item row of Table 2** (every
cell of the row, same dy to 0.01 pt).
The printed max +123.91 on `'Nos'` / `'18%'` at y = −6.86 and the +62.51 at y = +11.54 are
**artifacts**. The render's six `'Nos'` (and six `'18%'`) are at dev y 451.39 / 464.09 / 488.69 /
501.39 / 519.79 / 544.39, i.e. dy +31.9 / +26.2 / +32.4 / +26.7 / +26.7 / +32.9 — all in the
same band as their rows; the greedy pass crossed them (419.5→544.4, 437.9→501.4,
456.3→451.4, …).

**Construct the evidence supports.** Two constructs, one per component.
(a) *Inside the tables:* row height ~0.65 pt too tall **plus** a per-row cell vertical
alignment — half the rows put the cell text at the bottom of the row box, the others leave it
centred.
Evidence line: *source rows are 18.40 with the baseline at +10.40 in all 18 rows; the render's
boxes are 19.05 mean but its baselines are +11.0 in some rows and +17.5 in others — the box
barely changed while the text inside it moved 6.5 pt.*
Ruled out: a page-margin change (the title is at −2.8 and the staircase starts at the top of the
page); a pure accumulating pitch error (box pitch is +0.65/row, but the text jumps ±6.5 between
*adjacent* rows, which no pitch error can do); an extra empty line per deep row (that would move
the baseline by a full line height, 8.28 pt, not 6.5, and by 10.35 pt in doc 1 where the same
alternation is only 4.5).
(b) *The footer:* the footer text was emitted **into the body flow**, not into a footer band.
Evidence line: *the source has a footer separator rule at dev y 802.20 and the footer baseline at
816.37; the render has no rule there at all and its footer baseline is at 657.42 — 31.55 pt
below the last body line at 625.87, i.e. one ordinary paragraph gap, not a page-bottom
position.* Ruled out: a footer band placed too high, and a bottom-margin change (nothing else
below the table moved by anything like 159 pt).

---

# 3. gst-invoice-3line-items

```
### gst-invoice-3line-items.pdf  pages src=1 render=1
matched pairs: 106   upright source runs: 99
  page 0: n=106 n_out=102 min=-31.21 p25=+11.62 med=+27.30 p75=+27.80 max=+101.90  span=133.11
  FIT dy = +23.89 +0.01102*y   rms_resid=16.21 pt
  top-of-page dy -2.31  bottom-of-page dy -31.21
```

**Four numbers:** med +27.30, min −31.21, max +101.90, span 133.11 pt (n_out 102 of 106).
**FIT:** `dy = +23.89 +0.01102*y`, rms 16.21; footer-excluded `+15.07 +0.03602*y` (+24.8).

**Classification: a BLOCK — the item table and everything below it sit as one displaced block,
with a correct internal pitch.**
Bands: y 0–99 med +3.1 → 100–199 **+28.1** → 200–299 **+28.6** → 300–399 +22.1 → 600–699 +35.8
→ 700–799 +34.6 → footer −30.7. The table is flat: its six rows read +27.3, +27.8, +27.8,
+28.3, +28.3 against 18.40-pt rows, i.e. **+0.17 pt/row of pitch error** — the pitch is right.
The +28 is assembled from three steps:

| step | source | render | delta |
|---|---|---|---|
| party block, first line → last line | 95.68 → 143.48 (pitch 9.20) | 103.02 → 156.66 (pitch 9.95/12.65) | +7.34 → +13.18 |
| last party line → table top rule | 16.21 | 24.84 | **+8.63** |
| table top rule → header baseline | +9.80 in an 18.40 box | +16.11 in an 18.00 box | **+6.32** |
| table body, 5 item rows | 18.40 pitch | 18.4–18.9 pitch | +0.17/row |

The render's table rules are at 181.50 / 199.50 / 217.50 / 237.50 / 255.50 / 274.50 / 292.50 /
310.50 (boxes 18, 18, 20, 18, 19, 18, 18 — the source's 18.40 is essentially reproduced) and
**every** baseline sits at +16.11…+16.91 from its box top, i.e. bottom-aligned (18.0 − 1.55
descent = 16.45), against the source's uniform +9.80 (centred). So this document's in-cell error
is a **constant +6.3, not an alternation**.

**Worst runs.** Genuine: `'Branch: Gurugram · MICR 110240011'` at y = +245.00, sz 7.20,
tol 2.52, dy +37.20 → **14.76×**; `'goods described and that all particulars are'` at
y = +235.91, sz 6.80, +36.52 → 15.3×; `'For Sunrise Industrial Fasteners Pvt. Ltd.'` at
y = +249.75, sz 7.00, +36.45 → 14.9×. What they have in common: all three are in the **bottom
two-column block** (BANK DETAILS / Declaration, device y 637–676), and it is the only place on
the page where the *line pitch* is wrong: the left column's render pitches are 15.22 / 14.33 /
10.22 / 7.08 against the source's 10.38 / 9.20 / 9.20 / 9.20, with **empty 11 pt zero-width-space
paragraphs interleaved between its lines** (`'\u200b'` runs at dev y 237.90, 254.03, 268.36,
354.73).
The printed max +101.90 on `'Nos'`, +64.60 on `'7318'` and `'1,500'`, +46.70 on `'500'` are
**artifacts**. The render's five `'Nos'` are at dev y 216.01 / 234.41 / 253.31 / 271.71 /
290.61 → dy +28.1 / +28.1 / +28.6 / +28.6 / +29.1; the assignment crossed them
(187.9→290.6, 206.3→216.0, 224.7→234.4, 243.1→271.7, 261.5→253.3). The brief's "44.45×
tolerance" is this artifact; the true worst is 14.8–15.3×.

**Construct the evidence supports.** Three, and they are additive:
(a) an ~8.6 pt gap **above the table's top edge** — a paragraph `w:after` on the party block or a
table/first-row `w:before`;
(b) a **bottom-aligned cell** in every table row (`w:vAlign val="bottom"`), worth +6.3 pt;
(c) in the bottom block, **empty spacer paragraphs** (11 pt zero-width-space runs) between the
lines, which is what makes that block's pitch 14–15 pt where the source is 9.
Evidence line: *the item rows' dy is flat (+27.3 → +28.3 over five 18.40-pt rows = +0.17/row)
while the row boxes are 18–20 (source 18.40) and every baseline sits at +16.1 in its box — the
pitch is right and the table is displaced as a block; the +6.3 of it is exactly the distance
between a centred and a bottom-aligned baseline in an 18 pt box.*
Ruled out: a row-pitch error (a ramp would show as a rising dy across the six rows; it is flat to
0.25 pt), and a page-margin shift (the title block is at −2.42 and the party block accumulates
its own +13 before the table).

---

# The one closest to fixable: **16_right_aligned_amounts_txtpos**

It is the only one of the three whose residual is **one block, one mechanism family, and no gross
outlier**:

* Its worst *genuine* run is **+13.98 pt (4.44× tolerance)**; eway's is 70.99× and gst's 14.8×.
* Everything outside the table **already passes**: the four header runs are within 1.74 pt
  (tolerance 2.98–3.15) and the footer band is at −2.30 pt (tolerance 2.80). Only the table's 52
  runs fail.
* The table's error is the same mechanism in both components — row pitch (+0.60 pt/row) and
  per-row baseline placement (±2.25) — so one layout correction addresses all 58 out-counts.
  If the table's 13 rows were laid out at the source's 19.00 pt pitch with the baseline at the
  source's constant offset, all 64 upright runs would land inside 3.15 pt and the page would
  pass on all three of 18's clauses.
* By contrast eway-bill needs the footer band rebuilt (−159 pt, and it alone fails the 2× tail
  clause) **plus** the alternating cell alignment; gst-invoice-3line-items needs four independent
  fixes (party-block accumulation, the gap above the table, the cell alignment, and the spacer
  paragraphs in the bottom block) **plus** its own footer, and its bottom block has a genuine
  local pitch error that no table fix touches.

# Open questions / what is not settled from the two PDFs alone

1. **doc 1: taller row box vs per-row `w:before`.** This render draws no table rules at all
   (0 horizontal rules, one drawing = the page background, against 17 line segments in the
   source), so the row boxes cannot be measured. The one extra measurement that settles it is
   `<w:trHeight>` for two adjacent body rows and the cell paragraphs' `<w:spacing w:before>` in
   the built .docx.
2. **doc 2: `w:vAlign` bottom vs a `w:before` of ~6.5 pt in alternate rows.** Both put the
   baseline at +17.5 inside an unchanged 19 pt box. Settled by `<w:tcPr><w:vAlign>` and the cell
   paragraph spacing for two adjacent rows of Table 1.
3. **doc 3: whether the +8.63 above the table is a `w:after` on the preceding paragraph or a
   `w:before` on the table's first row.** Settled by the docx XML for that boundary.
4. **Whether the footer constructs in eway-bill and gst-invoice-3line-items are a missing
   `w:footerReference` or a footer emitted as body text.** The PDFs show only that the footer
   text sits in normal paragraph flow with no separator rule; the docx section properties would
   confirm it.
