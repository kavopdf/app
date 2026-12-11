# The line box cannot pay a Google page-count refusal without moving LibreOffice — and the arithmetic says why

**11 Dec 2026 · fixer slot · STAGE A · `[page-count]` · a negative result, measured four ways**

Three arms of the cell line box were built and measured on the full corpus today, and all three were
refused by `regress.py --check`. This file records them together with the probe that explains them,
so that no later run spends a slot re-deriving any of it.

## The probe: what an exact line box actually does in LibreOffice

Fifteen one-paragraph `.docx` files, an 8 pt run (`w:sz=16`), zero margins, `lineRule="exact"`,
`w:before` and `w:line` swept independently, rendered through `soffice` and read with PyMuPDF.
`tools/p2w-bench/probe-exact-line.py` reproduces it.

| `w:before` | `w:line` | baselines (pt) | pitch | first baseline − before |
|--:|--:|:--|--:|--:|
| 200 | 1 | 10.0, 20.1, 30.1 | 10.05 | 0.00 |
| 200 | 11 | 10.4, 21.0, 31.5 | 10.55 | 0.40 |
| 200 | 20 | 10.8, 21.8, 32.8 | 11.00 | 0.80 |
| 200 | 40 | 11.6, 23.6, 35.6 | 12.00 | 1.60 |
| 200 | 80 | 13.2, 27.2, 41.2 | 14.00 | 3.20 |
| 200 | 120 | 14.8, 30.8, 46.8 | 16.00 | 4.80 |
| 200 | 160 | 16.4, 34.4, 52.4 | 18.00 | 6.40 |
| 200 | 208 | 18.3, 38.7, 59.1 | 20.40 | 8.30 |
| 200 | 240 | 19.6, 41.6, 63.6 | 22.00 | 9.60 |
| 200 | 300 | 22.0, 47.0, 72.0 | 25.00 | 12.00 |

Two facts, and they hold at every height including boxes far SHORTER than the em:

    pitch          = before + line
    first baseline = before + 0.8 * line        (LINE_BASE, the constant already in DocxWriter)

There is no clamp. A 0.05 pt box still puts its baseline at `before`, and a 15 pt box puts it at
`before + 12`. `w:before` is honoured 1:1 by both renderers; the whole disagreement is `w:line`.

## The arithmetic that closes the avenue

Google charges `before + natural` per line, where `natural` = 1.30 em — it does not implement
`exact`. LibreOffice charges `before + line`. A single `(w:before, w:line)` pair cannot give two
different pitches, so:

* to keep LibreOffice's **pitch** you need `before' + natural = before + line`;
* to keep LibreOffice's **first baseline** you need `before' + 0.8 * natural = before + 0.8 * line`.

Subtracting the two: `0.2 * natural = 0.2 * line`, i.e. `natural = line`. That is the case where
nothing needed fixing. **There is no `(before', line')` that lowers Google's charge and leaves
LibreOffice where it was.** The saving Google needs IS the pitch LibreOffice is already paying.

## The three arms, with their numbers

Engine, corpus, and `rank.py`'s verdict. All 244 converted, 243 scored.

| arm | `before'` | engine | `rank.py` | worst rows |
|:--|:--|:--|:--|:--|
| 1 — as first written | `before + line − natural` | `932ff8e1c888addc` | **24 worse** | electricity-bill 28.83→46.47, price-list-right-aligned-amounts 2.08→17.47, 370_offer_letter 8.58→21.04 |
| 2 — fixed descent | `before + max(0, line−d) − natural + d`, d = 0.236 | `6acb035943ed34f3` | **38 worse** | script-bengali-02 2.84→83.10, script-telugu-03 3.67→74.67, 76_devanagari_table 12.47→69.99 |
| 3 — `LINE_BASE` neutral | `before + 0.8·(line − natural)` | `a333fc28d0ffa0f5` | **50 worse** | the pitch grows by `0.2·(natural − line)` per line and the page runs off the sheet |

Arm 2 is refuted by its own shape: every worst row is a non-Latin face, and a descent is a property
of the FACE, not a constant. Arm 3 is the one the probe was written for, and the probe refutes it
too: it holds the FIRST baseline exactly and lets the pitch grow by `0.2·(natural − line)` per line,
which is 2 pt a line at 8 pt — 79 pt down a 40-line page.

## What arm 1 proved, which is not nothing

Measured live through Drive on 13 of the 26 refused documents (`932ff8e1c888addc`):

```
370_offer_letter                   1 page in the source, 2 at HEAD -> 1   CLEARED
price-list-right-aligned-amounts   1 page in the source, 2 at HEAD -> 1   CLEARED
script-devanagari-heavy-08         1 page in the source, 2 at HEAD -> 1   CLEARED
52_one_cm_margin_wide_body         1 page in the source, 2 at HEAD -> 1   CLEARED
payslip-label-left-amount-right    1 page in the source, 2 at HEAD -> 1   CLEARED
041122-Account_Opening_Form        9 -> 12 (was 13)                      better, still refused
Prakashan_Print_Fidelity_Handbook 10 -> 12 (was 15)                      better, still refused
320_balance_sheet_statutory, itr-computation-with-slab-table,
360_restaurant_menu, 401_trifold_brochure, newsletter-3col-header-footer   still 2
```

Five refusals from thirteen sampled. The cell line box is where the page goes, and the defect is
real: on `payslip-label-left-amount-right` Google lays the deduction rows 17.8 pt apart against the
source's 11.4 pt, the table's foot lands at y=841.3 on an 842 pt sheet, and the 17 words of the
footer are pushed to page 2.

## So what does pay a refusal

Not the line box. The remaining levers, in the order the evidence supports:

1. **Make the row shorter in a way BOTH renderers see** — `w:trHeight` with `hRule="exact"` is
   honoured by LibreOffice and dropped by Google, so it goes the wrong way. A row whose content
   height is genuinely smaller (fewer lines, smaller `w:before` in the cell, tighter cell margins)
   is the only form both honour.
2. **Change the number of lines.** A refusal cleared by one line fewer is cleared in both renderers.
3. **`w:tcMar` / cell margin** — honoured by both, and it is a per-row height that Google does not
   invent on top of.

## What would prove this wrong

* A `(before', line')` pair that lowers Google's charge and leaves the LibreOffice pitch and first
  baseline both unchanged. The probe says the two equations are inconsistent unless
  `natural = line`; a measurement that contradicts it means the probe's sweep missed a regime (for
  example `w:line` larger than the paragraph's own font ascent, or a paragraph whose `before` is 0).
* A document whose LibreOffice score does not move under arm 1 while its `.docx` content did change.

Both arms' patches are in `PATCHES/` and the engine is unchanged at `318146e030145fdf`.
