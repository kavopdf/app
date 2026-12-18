# Are the converted .docx columns wide enough for the source text?

**Verdict: refuted — the columns are not too narrow.** The FORM NO.60 table is one text column **531.8 pt** wide (docx `tblGrid` 363/10636/456 twips), wider than the source's entire 465.2 pt table, so identical text takes **fewer** lines; the surplus pages come from row heights, in-cell paragraph space and a duplicated right-margin column.

## Method and two premise corrections
- Variant = the built docx with only `<w:sz|w:szCs w:val="2">` → `12` (1445 + 1223 runs; all other zip parts byte-identical), rendered via `soffice --headless --convert-to pdf`: **12 pp, measured**. Unmodified docx: **9 pp, measured**; source PDF: 9 pp.
- **The source page-7 table is 10 pt, not 6 pt.** Dominant measured size per source page: 6.0, 6.0, 6.0, 6.0, 6.5, 6.5, **10.0**, **10.0**, 6.0. The 6 pt variant is thus 40 % *smaller* than this table's true size — conservative.
- 24 text runs here (row numbers; rows 8, 10–20) have no `w:sz` and inherit `TableText` 10 pt, so they stay 10 pt in the variant; rows 1–7, 9 are 6 pt.

## Per-page lines / words (PyMuPDF text lines)
| Page | src L/W | 6 pt L/W |
|---|---|---|
| 1 | 285/602 | 253/602 |
| 2 | 123/545 | 123/545 |
| 3 | 150/818 | 163/821 |
| 4 | 129/570 | 126/569 |
| 5 | 101/1809 | 104/1686 |
| 6 | 76/1635 | 17/122 |
| 7 | 78/540 | 102/1562 |
| 8 | 151/579 | 7/73 |
| 9 | 162/350 | 256/538 |
| 10 | – | 269/573 |
| 11 | – | 172/579 |
| 12 | – | 161/350 |
| **Total** | **1255/7448** | **1753/8020** |

Pagination diverges from p5; pages are not content-aligned.

## Table @400 — FORM NO.60
| | src p7 | 6 pt variant p9 |
|---|---|---|
| text lines in table | 43 | 34 |
| content y-extent | 124.6–542.7 (418.1 pt) | 146.8–664.4 (517.6 pt) |
| rule box y | 108.5–524.8 (416.3 pt) | 141.0–710.6 (569.6 pt) |
| line ratio | — | **34/43 = 0.79** |
| height ratio | — | 1.24 (box 1.37) |

Docx cell 531.8 pt vs source table 465.2 pt (x 40.9→506.1), widest source column 96.5 pt: no docx column is narrower than its source counterpart.

## Same cell, both at 10 pt — row 14, "In case of transaction in joint names, number of persons involved in the transaction"
- Source: **3 lines**, x-extents 172.2 / 129.3 / 66.2 (x 42.4→200.5). Variant: **1 line**, x-extent 406.1 (41.3→447.4).
- **Line ratio 1/3 = 0.33; width ratio 406.1/172.2 = 2.36.**
- Font substitution isolated: same string, same 10 pt = 172.5 vs 156.2 pt = **1.10×**, too small to create wrapping (row 5 label: 107.7 pt at 6 pt vs 163.0 pt at 10 pt = 0.66 = 0.60 × 1.10).

## Where the surplus comes from
1. **Duplicated right-margin column** — the table's text re-emitted at x = 573.1 in a 22.6 pt strip outside the table edge: 219 lines on p9, 253 on p10, **480 total** (the source has no such column).
2. **Row heights** — `trHeight … hRule="atLeast"` 819/820/820/816 twips keeps rows 14/18/19/20 at 40.9/85.3/65.0/65.0 pt for only 1/3/2/2 lines.
3. **In-cell paragraph space** — each source line became its own paragraph with `w:spacing w:before="216"` (10.8 pt): row 14 pays 3 paragraphs for 1 visible line.

Page growth 9 → 12 follows the table box growing 416.3 → 569.6 pt, not horizontal wrap.
