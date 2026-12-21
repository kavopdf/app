# FINDING — `60_text_column_right_edge` (source PDF vs Google Docs render)
**Files/method.** Source `/scratch/input/balance-sheet-two-columns-of-figures.pdf` (producer *Microsoft Word for Microsoft 365*, page 595.28x841.89); render `/scratch/input/balance-sheet-two-columns-of-figures_base21dec.pdf` (producer *Skia/PDF m161 **Google Docs Renderer***, page 596x842); `/scratch/input/balance-sheet-two-columns-of-figures.docx`. PyMuPDF 2.2 `get_text("rawdict")`, 1 page each. **x-extent = ink extent** (min char bbox x0, max char bbox x1, space/ZWSP glyphs excluded — the render appends a trailing space or ZWSP on 92/95 lines, inflating a span bbox by up to 2.3 pt, so span bboxes were not used). Lines matched by text: 94 of 95 (the `(₹ in crore…)` line is unmatched — its source text carries a NUL glyph).
**Page level:** 93 of the 94 matched lines are narrower in the render, **0 wider**; fit `render_width = 0.9665 x source_width - 0.20`; width change ranges -13.45 … 0.00 pt. This is consistent with `med_dx = -0.2 pt`: every line starts at the same x and loses advance width progressively.
## 1. Column right edges (text columns clustered by x0, amount columns by right-aligned x1)
| column | n | source x1 | render x1 | Δ pt | line setting the right edge |
|---|---|---|---|---|---|
| Left text column (x0 45.35/54.03) | 20 | 343.19 | 329.39 | **-13.80** | Significant accounting policies and notes  |
| Left amount col A (rt-aligned 243.63) | 12 | 243.63 | 242.68 | **-0.95** | 31.03.2026 |
| Left amount col B (rt-aligned 287.63) | 12 | 287.64 | 286.94 | **-0.70** | 9.88 |
| Right text column (x0 307.64/316.31) | 16 | 428.17 | 424.07 | **-4.10** | Loans and other financial assets |
| Right amount col C (rt-aligned 505.92) | 14 | 505.92 | 505.52 | **-0.40** | 31.03.2026 |
| Right amount col D (rt-aligned 549.92) | 14 | 549.92 | 549.76 | **-0.16** | 31.03.2025 |
| Right footer text (x0 389.29/442.21) | 2 | 549.93 | 544.33 | **-5.60** | For and on behalf of the Board |
**The failing column is the left text column: source right edge 343.19, render 329.39, difference -13.80 pt (render narrower).** Largest of the seven column underruns (next: -5.60; the largest single-line underrun after it is -7.53). The four right-aligned amount columns move only **-0.16 to -0.95 pt**, so the failure is not in the figures.
## 2. Per-line x-extents, left text column (all 20 lines)
| line | src x0 | src x1 | ren x0 | ren x1 | Δ x1 |
|---|---|---|---|---|---|
| EQUITY AND LIABILITIES | 45.35 | 135.40 | 45.00 | 130.12 | -5.28 |
| Shareholders’ funds | 45.35 | 120.77 | 45.00 | 117.52 | -3.25 |
| Equity share capital | 54.03 | 122.09 | 54.00 | 119.45 | -2.64 |
| Reserves and surplus | 54.03 | 129.45 | 54.00 | 126.53 | -2.92 |
| Non-current liabilities | 45.35 | 125.54 | 45.00 | 122.10 | -3.44 |
| Long-term borrowings | 54.03 | 129.88 | 54.00 | 126.94 | -2.94 |
| Deferred tax liabilities | 54.03 | 128.58 | 54.00 | 125.69 | -2.89 |
| Other non-current liabilities | 54.03 | 147.22 | 54.00 | 143.61 | -3.61 |
| Current liabilities | 45.35 | 109.07 | 45.00 | 106.27 | -2.80 |
| Short-term borrowings | 54.03 | 131.18 | 54.00 | 128.18 | -3.00 |
| Trade payables | 54.03 | 107.79 | 54.00 | 105.41 | -2.38 |
| Other current liabilities | 54.03 | 131.61 | 54.00 | 128.60 | -3.01 |
| Provisions | 54.03 | 90.00 | 54.00 | 88.59 | -1.41 |
| Current tax liabilities | 54.03 | 124.24 | 54.00 | 121.52 | -2.72 |
| Total equity and liabilities | 45.35 | 140.72 | 45.00 | 136.13 | -4.59 |
| Significant accounting policies and notes 1 to 38 form an integral p **←** | 45.35 | 343.19 | 45.00 | 329.39 | -13.80 |
| As per our report of even date attached. | 45.35 | 169.09 | 45.00 | 168.68 | -0.41 |
| For R. Subramanian & Co. | 45.35 | 137.05 | 45.00 | 131.68 | -5.37 |
| Chartered Accountants  ·  ICAI Reg. no. 004412S | 45.35 | 194.28 | 45.00 | 187.55 | -6.73 |
| Kaveri Mills Limited  ·  Annual Report 2025-26 | 45.35 | 179.60 | 45.00 | 177.43 | -2.17 |
## 3. The line responsible, and its numbers
- `Significant accounting policies and notes 1 to 38 form an integral part of these financial statements.` (102 glyphs, italic) is the widest line in the column by **148.91 pt** (next widest `Chartered Accountants · ICAI Reg. no. 004412S` at 194.28), so it alone sets the column right edge and the whole -13.80 pt is attributable to it: **source 343.19 → render 329.39 = -13.80 pt**.
- Of that, -13.45 pt is lost ink width (297.84 → 284.39) and -0.35 pt is the x0 shift (45.35 → 45.00, the declared 907-twip left indent). Width ratio 284.39/297.84 = **0.9548**.
- Source draws this run at **6.8 pt** (`/F6+0 6.8 Tf` under `1 0 0 1` matrix — no horizontal scaling); render at **6.5 pt** (`Arial-ItalicMT`). 6.5/6.8 = **0.9559**. Per-character divergence is monotonic, not constant: char 0 -0.35, char 21 -3.17, char 42 -5.97, char 63 -8.79, char 84 -11.33, char 101 -13.72 → **≈0.135 pt lost per glyph**.
## 4. Controls that isolate the cause
Where the two sizes agree, the widths agree: `As per our report of even date attached.` — same column, same x0 45.35, same font family, 7.0 pt on both sides — moves by only **-0.41 pt** (123.74→123.68, ratio 0.9995); `66` at 7.0→7.0 gives ratio 1.0000; the 13.0→13.0 title line gives 0.9984. So LiberationSans→Arial substitution contributes <0.1%.
Per-size-class median width ratios equal the size ratios to 4 dp: 7.8→7.5 (n=77) **0.9616** vs 7.5/7.8=0.9615; 6.8→6.5 (n=8) **0.9550** vs 0.9559; 7.4→7.0 (n=4) **0.9453** vs 0.9459. Only the point size moves the widths.
## 5. The single .docx construct
**`<w:sz w:val="13"/>` on the run — the run's font size in half-points, 6.5 pt — against the source's 6.8 pt for that same run.** The run is `<w:rPr><w:rFonts w:ascii="Arial"/><w:i/><w:color w:val="5C5C5C"/><w:sz w:val="13"/></w:rPr>`, while the source content stream draws the identical string with `/F6+0 6.8 Tf`; that 0.3 pt gap produces the measured 0.9548 width ratio and the -13.80 pt right-edge loss. 6.8 pt is not representable on the half-point grid, so this docx cannot reproduce the source's width for that line.
Ruled out by measurement for this line: **right indent** — `w:ind w:left="907" w:right="0"`, and free space from the source edge to the right text boundary is 549.93-343.19 = 206.74 pt, so an undeclared ~207 pt right indent would be needed; **tab stop** — no `<w:tab/>` in the paragraph, and the document has only 2 `<w:tabs>` blocks, both in footer paragraphs; **cell width** — the paragraph sits outside both `<w:tbl>` (2 of 2 closed before it); **trailing space** — the docx run ends at the full stop and a 6.5 pt space advance is ≈1.81 pt, not a progressive 0.135 pt/glyph; **missing glyph** — 102 vs 103 chars, the one extra being the renderer's trailing space.
Secondary, not the failing column: the amount columns sit up to 0.95 pt left (per line up to -1.44) because the Google export appends a space glyph to the right-aligned run (`1,755.13` ink ends 242.19, then a space occupies 242.19→244.45, vs source ink ending 243.63), while the docx run is `46.20` with `xml:space="preserve"` and no trailing space.
## NOT ESTABLISHED
- The checker's own column partition and thresholds: `verify_google.py` was not supplied, so `RIGHT_UNDERRUN` and the slack term are **not stated** and I cannot say which underrun the rule rejects — only the measured values (-13.80, -7.53, -5.60, -4.10, -1.42).
- Whether the checker's left column includes this full-width notes paragraph, which overlaps amount columns A and B. If it does not, that column's right edge becomes 194.28 → 187.55 = **-6.73 pt** — still narrower, same cause.
- Why the source PDF draws 6.8/7.4/7.8 pt when the docx declares 13/14/15 half-points. The sizes are measured from `Tf`; the source generator's rounding rule is not stated in anything supplied.
- That source and render right-align the amount columns to the same x. I measured the trailing space and its 2.26 pt advance, but did not prove the alignment points coincide, and per-line ink x1 within one right-aligned column varies by up to 0.5 pt from glyph side bearings alone.
- 1 of 95 lines was not compared (the `(₹ in crore unless otherwise stated)` line, NUL glyph in source).
- `18_displacement` (vertical) is out of scope and was not analysed.
