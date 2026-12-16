# Google's baseline advance, measured from the three Google PDF exports

**Question.** The same Word source (`041122-Account_Opening_Form`, 9-page source PDF) was rendered by Google Docs three times, differing only in one `<w:spacing>` attribute, and came out at 12 / 14 / 21 pages. How far apart did Google actually lay consecutive text baselines in each render?

**Measured with** PyMuPDF 2.2 (MuPDF 1.28.6), `page.get_text("dict")`. Method: collect every span carrying a real glyph (width ≥ 0.3 pt, which drops the zero-width-space form anchors), take `origin[1]` as its baseline, cluster baselines within 0.7 pt into one text row, then take gaps between consecutive rows (> 0.15 pt). Sheet is 596 × 842 pt (A4). Nothing was rebuilt and no network was used.

---

## 1. Headline table — one row per build

| Build | `<w:spacing>` | Pages | Modal baseline gap, matched body text | Gap ÷ em (em = 2.25 pt) | Median gap, all rows, whole document | Distinct font sizes (span counts) | Last page text-ink bottom |
|---|---|---|---|---|---|---|---|
| **HEAD** | `line=240 lineRule=auto` | **12** | **2.70 pt** (117 of 152 gaps = 77 %) | **1.20 ×** | 3.21 pt | 2.25 (1411), 10.0 (355), 11.0 (173) | **none — last page carries no text at all** |
| **arm-auto** | `line=180 lineRule=auto` | **14** | **2.08 pt** (72) and **2.02 pt** (34) = 69 % | **0.92 / 0.90 ×** | 2.70 pt | 2.25 (1411), 10.0 (355), 11.0 (173) | **517.5 pt** (small table fragment) |
| **arm-exact** | `line=180 lineRule=exact` | **21** | **20.81 pt** (72) and **20.25 pt** (53) = 77 % | **9.25 / 9.00 ×** | 13.52 pt | 2.25 (1411), 10.0 (355), 11.0 (173) | **517.5 pt** (small table fragment) |

Font sizes are identical in all three files, down to the span counts (2.25 / 10.0 / 11.0 pt; 1411 / 355 / 173 spans). The text layer is the same in all three PDFs — only the y positions differ, so every difference below is positional, not a change of text or type size. Body text on the sheet is 2.25 pt (Google scaled the whole document down onto the A4 sheet), which is why the advances are small numbers; the em-relative column is the scale-free one.

## 2. The apples-to-apples measurement — the same content in all three renders

Pages were matched across the three files by hashing their extracted text, so these are the *same* characters, laid out three ways.

| Content block | HEAD | arm-auto | arm-exact |
|---|---|---|---|
| **A** — form page 1 text (6 156 chars) | 2 sheets (p1–p2), accumulated advance 1 273 pt | 2 sheets (p1–p2), 1 279 pt | **4 sheets** (p1–p4), **2 711 pt** |
| **B** — form page 2 text (4 139 chars) | 1 sheet (p4), 632 pt | 1 sheet (p6), 627 pt | **2 sheets** (p8–p9), **1 366 pt** |
| **C** — Terms & Conditions prose (17 971 chars) | 2 sheets (p5–p6), 154 rows, **2.70 pt = 1.20 em**, 457 pt | 2 sheets (p7–p8), 155 rows, **2.08/2.02 pt = 0.90 em**, 473 pt | **5 sheets** (p10–p14), 167 rows, **20.81/20.25 pt = 9.0 em**, **3 218 pt** |
| **D** — tail pages (letters grid, tax table) | 4 sheets (p7–p10), modal 2.70 pt | 4 sheets (p9–p12), modal 2.70 pt | 4 sheets (p16–p19), modal 2.70 pt — **identical geometry in all three builds** |
| **Whole document, summed baseline advance** | 5 421 pt | 6 170 pt | 11 117 pt |
| **Near-blank sheets** | 1 (p12) | 2 (p4, p5) | 3 (p6, p7, p15) |

Block D is byte-for-byte identical in geometry across the three renders (modal 2.70 pt, 110 of 274 gaps, same ink extents) — those paragraphs carry no `<w:spacing>` and were untouched. Blocks A, B and C are where the attribute bites.

## 3. Per-page sample (pages 1, 3, 5, 7, last — as requested)

**HEAD — 12 pages**

| Page | Text rows | Median gap | Modal gap (count) | Text ink top→bottom | Sizes |
|---|---|---|---|---|---|
| 1 | 81 | 5.96 | 3.40 (9) | 10.7 → 643.8 | 2.25, 10, 11 |
| 3 | 14 | 16.86 | 16.86 (1) — n=13 gaps only | 10.7 → 380.6 | 2.25, 11 |
| 5 | 78 | 2.70 | 2.70 (43) | 10.7 → 263.3 | 2.25, 11 |
| 7 | 114 | 2.70 | 2.70 (49) | 26.9 → 684.1 | 2.25, 10 |
| 12 (last) | 0 | — | — | no text (images only) | — |

**arm-auto — 14 pages**

| Page | Text rows | Median gap | Modal gap (count) | Text ink top→bottom | Sizes |
|---|---|---|---|---|---|
| 1 | 79 | 8.12 | 10.84 (5) | 10.7 → 679.8 | 2.25, 11 |
| 3 | 14 | 16.86 | 16.86 (1) — n=13 gaps only | 10.7 → 756.6 | 2.25, 11 |
| 5 | 0 | — | — | blank sheet | — |
| 7 | 79 | 2.02 | 2.02 (42) | 10.7 → 298.3 | 2.25, 11 |
| 14 (last) | 2 | 382.4 | 382.4 (1) | 135.0 → 517.5 | 2.25 |

**arm-exact — 21 pages**

| Page | Text rows | Median gap | Modal gap (count) | Text ink top→bottom | Sizes |
|---|---|---|---|---|---|
| 1 | 49 | 13.43 | 13.43 (6) | 10.7 → 816.1 | 2.25, 11 |
| 3 | 32 | 21.71 | 4.91 (2) | 10.7 → 820.2 | 2.25, 11 |
| 5 | 14 | 16.86 | 16.86 (1) — n=13 gaps only | 10.7 → 756.6 | 2.25, 11 |
| 7 | 0 | — | — | blank sheet | — |
| 21 (last) | 2 | 382.4 | 382.4 (1) | 135.0 → 517.5 | 2.25 |

Note that "page 3" and "page 5" hold *different content* in each build — content is shifted by the page-break changes, which is why the sample-page figures scatter while the matched-block figures in §2 do not. Pages with n = 13 gaps (3 and 5) are too thin to carry a modal value.

On the last pages: HEAD's final sheet has **no text at all** (15 images, one drawing, zero text rows) — not a near-empty sheet carrying a footer line. arm-exact p21 and arm-auto p14 are the *same* 148-character table fragment in both (identical text hash), with text ink from 135.0 to 517.5 pt. No build produced a "one footer line near 11 pt" trailing sheet, so that hypothesis is not supported by these files.

---

## 4. Verdict

Google did not advance the lines by 180 twips (9.0 pt) or by 240 twips (12.0 pt) in any of the three renders: the two `auto` builds advance by a fixed multiple of the 2.25 pt em — **1.20 em = 2.70 pt at 240 twips and 0.90 em = 2.02–2.08 pt at 180 twips, exactly 0.75 × (the 180/240 ratio), so the twips change was honoured proportionally** — while `lineRule="exact"` with the same 180 twips produced **9.00 em = 20.25 pt (and 9.25 em = 20.81 pt)**, i.e. the 9.0 was applied as a multiple of the font size rather than as an absolute height, 7.5 × the HEAD pitch.

That explains the 21-page arm directly: the prose block that took 2 sheets at 2.70 pt takes 5 sheets at 20.25 pt (accumulated advance 457 → 3 218 pt), the form blocks go 2 → 4 and 1 → 2 sheets, and total baseline advance doubles (5 421 → 11 117 pt).

It does **not** explain the 14-page arm: the advance there did fall to 0.90 em as the 180 twips implies, and every matched block is within ±3 % of HEAD's height, yet the render *gained* two sheets. Those extra sheets come from page-break placement, not pitch — 2 blank sheets (p4, p5) against HEAD's 1, a 29.9 pt gap between the section heading and the first body line on p7 where HEAD p5 has 5.5 pt, and HEAD's 259-character tail (p11) splitting across p13 + p14.

## 5. What the measurement does and does not show

**Shows:** the exact consecutive-baseline pitch in each render (2.70 / 2.02–2.08 / 20.25–20.81 pt), that pitch is a multiple of the em rather than of the declared twip value, that the `auto` rule scaled linearly with the twips (0.75 ×), that `exact` did not (it multiplied by ~9 em instead), and that the same content occupies 2, 2 and 5 sheets in the three renders.

**Does not show:** (a) why 20.81 rather than 20.25 on some pages — both are ~9 em and differ by 0.56 pt; the data cannot tell a second em size from a rounding/accumulation effect; (b) whether the 9-em result is the 9.0 applied as an em multiplier or the auto value multiplied by ten (20.25 = 9.0 × 2.25 em and also = 10 × 2.025 pt — these are the same number in different unit frames, so this measurement cannot separate the two readings); (c) why the auto arm gained sheets — the pitch data rules pitch out as the cause but does not identify the page-break cause beyond the three symptoms listed; (d) what a fourth value would do — nothing here was rebuilt or re-rendered.

**Implication for what the engine should write:** the `exact` rule is the page-count bomb (12 → 21 sheets) and any value written with `lineRule="exact"` will be multiplied against the em, so a value chosen to look small in twips still blows the page count up. To bring Google's page count down, the write must stay on `lineRule="auto"`, where the pitch tracks the declared twips linearly — but note that in these three files the tighter auto arm (180) still ended at 14 sheets, more than HEAD's 12, so the line-spacing number alone is not the only lever on page count.
