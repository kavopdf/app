# The constant vertical offset in the six single-constant `18_displacement` documents

**1 Jan 2027.** Read-only analysis of `kavopdf/app` (clone, `corpus-fetch.sh` → 244 PDFs,
`jdk-fetch.sh` + `build-engine.sh`, `corpus-convert.py --ensure` → 244 `.docx`, engine
`0bb317f05f7da4c8`). Nothing in the tree was modified except this file. No commit, no push.

Sign convention throughout: `dy = render_y − source_y`. **Positive = the render sits LOW.**
All `dy` values are the ones in `benchmarks/gverify/<name>.json` → `displacement` (store written
2026-12-27, engine `dc5072e4a11656a6`).

---

## 0. Answer in four lines

1. **The pitches are not the cause.** On the body rows, the vertical advance the `.docx` declares
   (`w:before + w:line` in twips / 20, or `w:trHeight` where that is larger) equals the source PDF's
   own top-to-top gap to **0.00 pt** in 5 of the 6 documents (§3). A per-line error would show up as
   a ramp; the measured `dy` inside each document is flat to a few tenths of a point.
2. **The constant is set above the first body line.** Every text line below the title block carries
   the same displacement, so the whole constant is a single page-top quantity (§2, column *R*).
3. **No single docx-visible quantity equals the constant in 3 or more of the six.** 29 candidate
   quantities were tested against the constant of each document (§4). The best is the sum of
   `w:before + w:line` over the **empty spacer paragraphs**: it lands within 0.25 pt of the constant
   in **2 of 6** (`balance-sheet-…` 13.30 vs +13.44; `bus-timetable-…` 6.35 vs +6.14) and is 3–12 pt
   away in the other four. That is a coincidence, not a mechanism.
4. **It is spread, not single.** For every document the constant decomposes into (i) a docx-visible
   excess of the declared top block over the source's own distance to the first body line, and
   (ii) a per-document **line-box term** — the position of the baseline inside the line box, which
   the `.docx` never declares (`w:line` gives a box height, not a baseline). Neither part alone is
   the constant; the split is in §2 column *const − R*.

---

## 1. Method and verification

**The bytes measured are the bytes rendered.** `word/document.xml` sha256 of the `.docx` built here
equals the `docxml` field of the store record for all six (so every `w:before`, `w:line`,
`w:lineRule`, `w:trHeight`, `w:pgMar` quoted below is a property of the document Google rendered):

| document | sha256(word/document.xml) | store `docxml` | match |
|---|---|---|---|
| balance-sheet-two-columns-of-figures | `60e5f188656268cd…` | `60e5f188656268cd…` | yes |
| annual-review-2col-uneven-columns | `46f56b70f7ab2c42…` | `46f56b70f7ab2c42…` | yes |
| 362_price_list_dense | `c8fbbbd82eed05eb…` | `c8fbbbd82eed05eb…` | yes |
| bus-timetable-station-left-times-right | `1e054c1948813b7f…` | `1e054c1948813b7f…` | yes |
| gst-invoice-3line-items | `8d845cf37a3a2c46…` | `8d845cf37a3a2c46…` | yes |
| 73_marksheet_subject_marks_grade | `eb8fd8d61ee318b3…` | `eb8fd8d61ee318b3…` | yes |

**Source side.** `pymupdf` (`fitz`), `page.get_text("dict")`, one record per text line:
`origin_y = spans[0]["origin"][1]` (the baseline), text, size. `y` in every table below is that
baseline. All six are 1-page A4 (595.28 × 841.89 pt).

**`.docx` side.** `word/document.xml` walked in document order. Body paragraphs and the paragraphs of
each table cell are collected with their `w:spacing` (`w:before`, `w:after`, `w:line`, `w:lineRule`),
their first run's `w:sz`, and their `w:trHeight`/`w:hRule`. `w:after` is **0 in every paragraph of
all six** (`w:after="0"` is written explicitly, overriding the `w:pPrDefault w:after="120"` in
`word/styles.xml`), so nothing is hidden there.

**Line levels.** Paragraphs that share a vertical position (the cells of one table row) form one
*level* = one visual line of the page. Levels are ordered by their declared position. The declared
position of a level is

```
top(level) = Σ over everything above it of  advance(p)
advance(p) = (w:before + w:line)/20              [twips → pt]        ← the literal reading
row height = max( Σ advance over the paragraphs of a cell , w:trHeight/20 )   (hRule="atLeast")
row height = w:trHeight/20                                                    (hRule="exact")
top(level) = (sum of the row heights above) + w:before of this level's paragraph
```

**Cumulative comparison.** With L0 the first matched line: `cum_pred(k) = top(Lk) − top(L0)`,
`cum_src(k) = y(Lk) − y(L0)`, and **`R(k) = cum_pred(k) − cum_src(k)`**. `R` is the residual of the
declared arithmetic against the source. `R` constant ⇒ the declarations reproduce the source's
pitch; `R ≠ 0` ⇒ the declarations place everything from the top of the page onward by that amount.

**A second reading of the same declarations.** `w:lineRule="exact"` means `w:line/20` pt of box;
`w:lineRule="auto"` with `w:line="240"` means *single spacing* = 1.15 × font size, **not** 12 pt.
The literal `w:line/20` reading therefore over-charges an `auto` paragraph of 9 pt by
12.00 − 10.35 = 1.65 pt. Both readings are given in §2; the second one ("meaning") is the one that
matches the source in the documents that use `auto` in the body.

---

## 2. Per document

Each section gives: **(a)** the constant, **(b)** the first paragraph's `w:before` and the page top
margin, **(c)** the cumulative predicted pitch against the source's cumulative top-to-top at the
first / middle / last line, **(d)** whether the constant equals any single docx quantity or is
spread.

---

### 2.1 `balance-sheet-two-columns-of-figures` — constant **+13.44 pt** (render LOW)

**(a)** Median of the 40 recorded `out_runs` = **+13.44**. `n_out = 90` of `94` matched runs.
Recorded band 13.04 … 13.64 (a 0.6 pt ladder: 13.44 ×21, 13.24 ×10, 13.04 ×8, 13.64 ×1). Every
recorded run is a table-body run at size 7.8; the recorded 40 are the 40 largest |dy|, so the 4
unmatched-in-tolerance runs are the four title lines (tolerance 2.38–4.5 pt against the body's 2.73).

**(b)** First paragraph `KAVERI MILLS LIMITED`: `w:before = 0` tw (0.00 pt), `w:line = 240` tw
`lineRule="auto"`, `w:sz = 24` (12 pt). Page top margin `w:pgMar w:top = 794` tw = **39.70 pt**
(footer 792 tw = 39.60 pt). Source first baseline y = 53.35.

**(c)** 24 levels, 21 matched. Cumulative predicted vs source, at the first, middle and last
matched line (L0 = `KAVERI MILLS LIMITED`, y 53.35):

| line | cum_pred (literal) | cum_src | R | cum_pred (auto = 1.15·size) | R |
|---|---:|---:|---:|---:|---:|
| first — L0 `KAVERI MILLS LIMITED` | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| middle — L11 `Other non-current liabilities` (y 201.75) | 157.75 | 148.40 | **+9.35** | 154.02 | +5.62 |
| last — L21 `As per our report of even date` (y 346.15) | 305.65 | 292.80 | **+12.85** | 297.40 | +4.60 |

The body (levels 6–19, the two ruled tables) sits at a **flat** `R = +9.35` (literal) / `+5.62`
(meaning); the only non-zero steps are +0.40 at the two table boundaries and −3.00 at the
header-row → first-data-row step. Worked pairs, source gap vs declaration:

| pair | source top-to-top | declared advance | R step |
|---|---:|---:|---:|
| `EQUITY AND LIABILITIES` (115.35) → `Shareholders' funds` (131.35) | 16.00 | row 0 `w:trHeight` 320 tw = 16.00, + before 56 tw − before 116 tw = **13.00** | −3.00 |
| `Shareholders' funds` (131.35) → `Equity share capital` (143.35) | 12.00 | row `w:trHeight` 240 tw = 12.00, + 48 tw − 56 tw = **11.60** | −0.40 |
| `Equity share capital` (143.35) → `Reserves and surplus` (154.95) | 11.60 | `w:before` 48 tw (2.40) + `w:line` 184 tw (9.20) = 232 tw = **11.60** | **0.00** |

Body pitch agreement: 15 body pairs, 14 within 0.5 pt, 9 exactly 0.00, modal difference 0.00,
largest 3.00 (the header-row step above).

**(d)** Candidates, against |13.44|: `w:before` of paragraph 1 = 0.00; top margin = 39.70;
Σ `w:before` over the 15 empty spacer paragraphs = **8.80**; Σ (`w:before`+`w:line`)/20 over the same
15 = **13.30** (0.14 pt away — the only near hit); Σ `w:before` over all 106 paragraphs = 288.25;
first `w:line` = 12.00; modal `w:before + w:line` of the body = 11.60; modal `w:line` − 1.18·size
= 9.20 − 1.18·7.5 = 0.35; `w:docGrid w:linePitch` = 360 tw = 18.00.
**Spread**: constant 13.44 = declared top-block excess **+9.37** (meaning-model top of the first body
line, 71.37, minus the source's 62.00 from y 53.35 to 115.35) + line-box term **+4.07**.
The 13.30 of spacer gap is a coincidence — the same sum is 15.45 in `362_price_list_dense` whose
constant is +4.44.

---

### 2.2 `annual-review-2col-uneven-columns` — constant **−4.23 pt** (render HIGH)

**(a)** Median of the 40 recorded `out_runs` = **−4.23**; `n_out = 42` of 44. Band −6.91 … −3.07
(the −6.91 is the 22 pt headline `A year of consolidation`).

**(b)** First paragraph `KAVERI MILLS LIMITED CIN …`: `w:before = 0` tw, `w:line = 240` tw `auto`,
`w:sz = 24` (12 pt). `w:pgMar w:top = 874` tw = **43.70 pt** (no footer part). Source first
baseline y = 57.35 (`KAVERI MILLS LIMITED`, top left; `CIN …` is on the same baseline at x 453).

**(c)** 34 levels, 33 matched. First matched level L1 = `K` (y 63.19). First / middle / last:

| line | cum_pred (literal) | cum_src | R | cum_pred (auto = 1.15·size) | R |
|---|---:|---:|---:|---:|---:|
| first — L1 `K` (y 63.19) | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| middle — L17 `improved margin by 70 basis points…` (y 302.65) | 242.40 | 239.46 | +2.94 | 232.59 | **−6.87** |
| last — L33 `Annual Review 2025-26 · …` (y 813.54) | 736.30 | 750.35 | −14.05 | 746.29 | −4.06 |

**This document is the clean test of the `auto` reading.** Every body line is
`w:before = 53` tw (2.65) + `w:line = 240` tw `lineRule="auto"`, `w:sz = 18` (9.0 pt).
Literal: 2.65 + 12.00 = **14.65** pt/line, against a source pitch of **13.00** pt
(145.65 − 132.65) → the literal reading drifts +1.65 pt per line, 24 pairs out of 28 "wrong".
Meaning: 2.65 + (240/240) × 1.15 × 9.0 = 2.65 + 10.35 = **13.00** — the source pitch exactly, and
`R` is flat at **−6.87** over 25 consecutive pairs with `dR = 0.00`.

**(d)** Candidates against |4.23|: paragraph-1 `w:before` = 0.00; top margin = 43.70;
Σ `w:before` over the 3 spacer paragraphs = 0.00; Σ (`before+line`)/20 over them = 0.15;
Σ over all 46 paragraphs = 403.50; `w:line` of the small 7.5 pt line = 4.10 (that is the `K` block's
line box, not a spacer); modal `w:before` = 2.65; modal `w:line` − 1.15·size = 12.00 − 10.35 = 1.65;
the `w:trHeight` values are 8304 / 4358 / 1431 tw (415.20 / 217.90 / 71.55 pt, `hRule="exact"`).
**Spread**: −4.23 = declared top-block excess **+1.09** (76.39 declared to the first body line
vs 75.30 source from y 57.35 to y 132.65) + line-box term **−5.32**. Nothing single.

---

### 2.3 `362_price_list_dense` — constant **+4.44 pt** (render LOW)

**(a)** Median of the 40 recorded `out_runs` = **+4.44**; `n_out = 255` of 258. Band 4.44 … 7.89:
the three 7.89 runs are the three header cells `PACKAGING`, `HANDLING`, `SAFETY` (source y 74.00,
the top of the table); all 252 body rows are at 4.44.

**(b)** First paragraph `PRICE LIST - APRIL 2024`: `w:before = 0` tw, `w:line = 240` tw `auto`,
`w:sz = 22` (11 pt). `w:pgMar w:top = 550` tw = **27.50 pt** (footer 919 tw = 45.95 pt). Source
first baseline y = 40.00.

**(c)** 31 levels, all 31 matched. First / middle / last:

| line | cum_pred (literal) | cum_src | R | cum_pred (meaning) | R |
|---|---:|---:|---:|---:|---:|
| first — L0 `PRICE LIST - APRIL 2024` (y 40.00) | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| middle — L15 `PA-1012 · Glove 13 · 189.16` (y 186.80) | 158.05 | 146.80 | **+11.25** | 154.18 | +7.38 |
| last — L30 `PA-1027 · Pallet 28 · 601.54` (y 312.80) | 284.05 | 272.80 | **+11.25** | 280.18 | +7.38 |

Worked pair: every data row is `w:before = 31` tw (1.55) + `w:line = 137` tw (6.85) =
168 tw = **8.40**, and `w:trHeight = 168` tw `atLeast` = 8.40. Source gap between rows
94.40 − 86.00 = **8.40**. 28 body pairs: 27 exactly 0.00, modal 0.00.

**(d)** Candidates against |4.44|: paragraph-1 `w:before` = 0.00; top margin = 27.50;
Σ `w:before` over the 6 spacers = 15.15; Σ (`before+line`)/20 over them = 15.45;
`w:before` of paragraph 2 (`Effective 01-04-2024 | All rates…`) = 90 tw = **4.50** (0.06 pt away —
the only near hit, and it is a title paragraph's leading, not a body one);
Σ over all 263 paragraphs = 421.50; modal `w:before + w:line` = 8.40; modal `w:line` − 1.18·size
= 6.85 − 6.49 = 0.36.
**Spread**: +4.44 = declared top-block excess **+9.58** (meaning-model top of the first body line,
43.58, vs the source's 34.00 from y 40.00 to 74.00) + line-box term **−5.14**.

---

### 2.4 `bus-timetable-station-left-times-right` — constant **+6.14 pt** (render LOW)

**(a)** Median of the 40 recorded `out_runs` = **+6.14**; `n_out = 169` of 177. The recorded list is
dominated by two runs at **−119.39** (the footnote `Times are indicative. Services are subject…` and
its `1`), which are a second, unrelated fault; the 38 timetable runs run 6.54 down to 6.31 — a
drift of 0.23 pt over the whole table, i.e. flat.

**(b)** First paragraph `MAHARASHTRA STATE ROAD TRANSPORT CORPORATION TIMETABLE · W.E.F. …`:
`w:before = 0` tw, `w:line = 240` tw `auto`, `w:sz = 22` (11 pt). `w:pgMar w:top = 760` tw =
**38.00 pt** (no footer part). Source first baseline y = 50.52.

**(c)** 40 levels, 36 matched. First matched level L1 = `Pune (Swargate) to Kolhapur…` (y 64.52).
First / middle / last:

| line | cum_pred (literal) | cum_src | R | cum_pred (meaning) | R |
|---|---:|---:|---:|---:|---:|
| first — L1 `Pune (Swargate) to Kolhapur…` (y 64.52) | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| middle — L21 `Shivshahi · AC sleeper · 23:45 · 04:15` (y 385.32) | 329.15 | 320.80 | **+8.35** | 326.26 | +5.46 |
| last — L38 `Reservations open 30 days…` (y 675.72) | 622.55 | 611.20 | +11.35 | 615.71 | +4.51 |

**This document shows `w:trHeight` doing the work.** Every timetable row is
`w:before = 100` tw (5.00) + `w:line = 203` tw (10.15) = 303 tw = **15.15**, against a source gap of
**16.40** (122.92 − 106.52). The literal declaration is 1.25 pt short per row — 27.50 pt short by
row 26 — but every one of the 33 rows carries `w:trHeight w:val="328" w:hRule="atLeast"` =
**16.40 pt**, and `max(15.15, 16.40) = 16.40`. With the row height included, **32 of 32 body pairs
match the source to 0.00 pt** (modal 0.00, max 0.00).

**(d)** Candidates against |6.14|: paragraph-1 `w:before` = 0.00; top margin = 38.00;
Σ `w:before` over the 1 spacer paragraph = 4.40; Σ (`before+line`)/20 over it =
88 + 39 = 127 tw = **6.35** (0.21 pt away — the only near hit);
Σ over all 173 paragraphs = 949.00; modal `w:before + w:line` = 15.15; `w:trHeight` = 16.40;
modal `w:line` − 1.18·size = 10.15 − 9.44 = 0.71.
**Spread**: +6.14 = declared top-block excess **+4.31** (meaning-model top of the first body line,
60.31, vs the source's 56.00 from y 50.52 to 106.52) + line-box term **+1.83**.

---

### 2.5 `gst-invoice-3line-items` — constant **+24.18 pt** (render LOW)

**(a)** Median of the 40 recorded `out_runs` = **+24.18**; `n_out = 103` of 106. The recorded list is
not one band: 98.28 ×1, 60.98 ×2, 43.08 ×1, 24.68 ×13, 24.18 ×15, 23.68 ×6, −56.42 ×2. The modal
body value is **24.68** (item rows 3–5 and `Total`), the header row is **23.68**, rows 3–4 **24.18**:
the render drifts down by about 1 pt over the six item rows (header 23.68 → items 3–4 24.18 →
item 5 and `Total` 24.68), so this is a small ramp, not a clean constant.

**(b)** First paragraph `SUNRISE INDUSTRIAL FASTENERS PVT. LTD. TAX INVOICE`: `w:before = 0` tw,
`w:line = 240` tw `auto`, `w:sz = 24` (12 pt). `w:pgMar w:top = 760` tw = **38.00 pt**. Source
first baseline y = 51.69.

**(c)** 29 levels, 22 matched. First matched level L1 = `SF` (y 57.51). First / middle / last:

| line | cum_pred (literal) | cum_src | R | cum_pred (meaning) | R |
|---|---:|---:|---:|---:|---:|
| first — L1 `SF` (y 57.51) | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| middle — L14 `3 · Hex Nut M10, galvanised` (y 224.69) | 179.45 | 167.18 | +12.27 | 167.96 | +0.78 |
| last — L27 `Authorised signatory` (y 739.13) | 712.40 | 681.62 | +30.78 | 668.50 | −13.12 |

The item rows are `w:before` 183/191/199/187/195 tw (9.15 / 9.55 / 9.95 / 9.35 / 9.75) plus a
`w:line = 9` tw (0.45 pt) hairline, inside rows with `w:trHeight` 350 tw (17.50) `atLeast`. Row
height = 17.50; top-to-top = 17.50 + before(next) − before(this) = **17.90** against a source gap of
**18.40** (206.29 − 187.89). So the declared advance is **0.50 pt short per item row** — the one document of the six whose body
pitch is *not* reproduced by the declarations (12 body pairs: 3 exact, modal difference −0.50). The
store's dy moves the other way (+0.5 pt per row), so in this document neither the declaration nor
the render tracks the source pitch; that is the second reason its 24.18 is a median and not a true
constant.

**(d)** Candidates against |24.18|: paragraph-1 `w:before` = 0.00; top margin = 38.00;
Σ `w:before` over the 8 spacers = 15.50; Σ (`before+line`)/20 over them = **22.55** (1.63 pt away,
the nearest of any candidate in this document); Σ over all 107 paragraphs = 1057.00;
`w:docGrid w:linePitch` = 18.00; `w:trHeight` modal 350 tw = 17.50; modal `w:line` − 1.18·size
= 0.45 − 7.67 = −7.22. **Spread**: +24.18 = declared top-block excess **+6.71** (meaning-model top of the first body line,
50.71, vs the source's 44.00 from y 51.69 to 95.69) + line-box term **+17.47**, and on top of that
the 0.50 pt/row pitch shortfall.

---

### 2.6 `73_marksheet_subject_marks_grade` — constant **+4.59 pt** (render LOW)

**(a)** Median of the 40 recorded `out_runs` = **+4.59**; `n_out = 54` of 64. Band 3.84 … 8.04: the
six 8.04 runs are the header cells `Code`, `Subject`, `Max`, `Secured`, `Grade`, `Result`
(y 158.00); `BCO-401` is 5.09, `BCO-402` 4.84 — a 0.25 pt/row creep.

**(b)** First paragraph `KARNATAKA STATE OPEN UNIVERSITY`: `w:before = 0` tw, `w:line = 240` tw
`auto`, `w:sz = 26` (13 pt). `w:pgMar w:top = 904` tw = **45.20 pt** (footer 718 tw = 35.90 pt).
Source first baseline y = 60.00.

**(c)** 16 levels, 15 matched. First / middle / last:

| line | cum_pred (literal) | cum_src | R | cum_pred (meaning) | R |
|---|---:|---:|---:|---:|---:|
| first — L0 `KARNATAKA STATE OPEN UNIVERSITY` (y 60.00) | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| middle — L7 `BCO-403 · Income Tax Law and Practice` (y 216.00) | 163.20 | 156.00 | **+7.20** | 162.35 | +6.35 |
| last — L14 `The marksheet has no drawn…` (y 364.00) | 312.25 | 304.00 | +8.25 | 309.75 | +5.75 |

Again `w:trHeight` sets the pitch: a data row is `w:before = 134` tw (6.70) + `w:line = 212` tw
(10.60) = 346 tw = **17.30**, against a source gap of **19.00** (197.00 − 178.00); the row carries
`w:trHeight w:val="380" w:hRule="atLeast"` = **19.00**, so the row height wins and 7 of 8 body pairs
match to 0.00 pt. The header row → first data row step is 16.70 declared vs 20.00 source, because the
header's `w:before` (200 tw = 10.00) sits inside its own row height; the store shows exactly that
3.3 pt drop (8.04 → 5.09).

**(d)** Candidates against |4.59|: paragraph-1 `w:before` = 0.00; top margin = 45.20;
Σ `w:before` over the 1 spacer paragraph = 333 tw = 16.65; Σ (`before+line`)/20 over it =
**16.70**; Σ over all 62 paragraphs = 479.45; modal `w:before + w:line` = 17.30;
`w:trHeight` = 19.00; modal `w:line` − 1.18·size = 10.60 − 10.62 = −0.02.
**Spread**: +4.59 = declared top-block excess **+9.65** (meaning-model top of the first body line,
107.65, vs the source's 98.00 from y 60.00 to 158.00) + line-box term **−5.06**.

---

## 3. What the pitch arithmetic says — summary

`R` = declared cumulative advance − source cumulative top-to-top, over the body pairs.

| document | constant | body pairs | pairs with \|declared − source\| ≤ 0.02 pt | ≤ 0.5 pt | modal difference | largest |
|---|---:|---:|---:|---:|---:|---:|
| balance-sheet-two-columns-of-figures | +13.44 | 15 | 9 | 14 | 0.00 | 3.00 (header→row 1) |
| annual-review-2col-uneven-columns | −4.23 | 28 | 25 | 26 | 0.00 | 2.30 |
| 362_price_list_dense | +4.44 | 28 | 27 | 27 | 0.00 | 2.20 (header→row 1) |
| bus-timetable-station-left-times-right | +6.14 | 32 | 32 | 32 | 0.00 | 0.00 |
| gst-invoice-3line-items | +24.18 | 12 | 3 | 7 | **−0.50** | 6.30 |
| 73_marksheet_subject_marks_grade | +4.59 | 8 | 7 | 7 | 0.00 | 3.30 (header→row 1) |

Read that with §2: the declared advance reproduces the source's own top-to-top gaps on the body rows
of five of the six. A pitch error would produce a growing `dy`; the store's `dy` inside each
document is flat (balance-sheet 13.04–13.64 over 19 rows; price list 4.44 over 28; bus 6.54–6.31
over 32; marksheet 5.09–4.84 over 8). **The constant is therefore not made of pitch.** It is one
displacement of the whole page, and it is already there at the first body line.

---

## 4. Candidate sweep — does any single docx quantity equal the constant?

29 quantities were computed from the `.docx` of each document and compared with `|constant|`:
page top and footer margin (`w:pgMar`); first, second and modal `w:before`, `w:line`, `w:before + w:line`;
Σ `w:before` and Σ (`w:before + w:line`)/20 over the empty spacer paragraphs, over the pre-first-table
block and over all paragraphs; `w:docGrid w:linePitch`; modal `w:trHeight` and
`w:trHeight − (w:before + w:line)`; `w:line − {1.15, 1.18, 1.227, 1.277}·size` and `w:line − size`
(line-box differences); and the declared residual `R` at the first body line, middle and last.

| candidate | matches within 0.25 pt | within 0.5 pt | within 1.0 pt |
|---|---:|---:|---:|
| Σ (`w:before`+`w:line`)/20 over the empty spacer paragraphs | **2 of 6** | 2 | 2 |
| `w:before` of paragraph 2 | 1 of 6 | 1 | 1 |
| `R` at the last line | 1 of 6 | 1 | 1 |
| `R` at the first body line / middle | 0 | 0 | 1 |
| every other quantity | 0 | 0 | 0 |

The only quantity that gets close in more than one document is the **sum of the empty spacer
paragraphs' declared gap**:

| document | Σ spacer `w:before` | Σ spacer (`w:before`+`w:line`)/20 | constant | difference |
|---|---:|---:|---:|---:|
| balance-sheet-two-columns-of-figures | 8.80 | **13.30** | +13.44 | −0.14 |
| bus-timetable-station-left-times-right | 4.40 | **6.35** | +6.14 | +0.21 |
| gst-invoice-3line-items | 15.50 | 22.55 | +24.18 | −1.63 |
| annual-review-2col-uneven-columns | 0.00 | 0.15 | −4.23 | +4.38 |
| 362_price_list_dense | 15.15 | 15.45 | +4.44 | +11.01 |
| 73_marksheet_subject_marks_grade | 16.65 | 16.70 | +4.59 | +12.11 |

2 of 6, and the two hits are in documents with 15 and 1 spacers respectively, so the quantity is not
even the same object. It is a coincidence.

Note also that the **top margin is never near the constant** (39.70, 43.70, 27.50, 38.00, 38.00,
45.20 against +13.44, −4.23, +4.44, +6.14, +24.18, +4.59), and the first paragraph's `w:before` is
**0 in all six**, so neither of the two "page-top" declarations can be the offset either.

---

## 5. Verdict

**No docx-visible quantity explains the constant in 3 or more of the six documents.**

* It is not a `w:before` — the first paragraph's is 0 in all six, and no single `w:before` anywhere
  in any of the six lands within 0.25 pt of the constant except paragraph 2's in
  `362_price_list_dense` (4.50 vs +4.44).
* It is not the sum of the spacer paragraphs' `w:before` (8.80 / 0.00 / 15.15 / 4.40 / 15.50 / 16.65
  against +13.44 / −4.23 / +4.44 / +6.14 / +24.18 / +4.59) nor their `w:before + w:line`
  (2 of 6, by coincidence, §4).
* It is not the top margin (27.50 … 45.20 pt; the nearest to its own constant is `gst-invoice-…`
  at 13.82 pt away, the rest 23–48 pt away).
* It is not a line-box difference of the declared type: `w:line − 1.18·size` over the modal body
  paragraph is 0.35, 1.65 (1.15·size, the `auto` case), 0.36, 0.71, −7.22, −0.02 across the six —
  all under 1 pt except the `gst-invoice-…` hairline, an order of magnitude below the constants.
* It is not `w:trHeight`, `w:docGrid w:linePitch`, or the `w:line`/`w:before` of the body: those set
  the *pitch*, and §3 shows the pitch is right.

What the numbers do say is that the constant is **spread**: for every document it is the sum of
(i) the excess of the `.docx`'s declared height above the page top over the source's own distance
from the first baseline to the first body line — a number the `.docx` does determine, once the
`lineRule="auto"` declaration is read as 1.15 × font size rather than as 12 pt — and (ii) a
line-box term, the distance from the top of a line box to the baseline inside it, which the `.docx`
does not state at all (`w:line` fixes a box height; the baseline position is the renderer's):

| document | constant | declared top-block excess | line-box term | residual of the 3-term model |
|---|---:|---:|---:|---:|
| annual-review-2col-uneven-columns | −4.23 | +1.09 | −5.32 | **−0.07** |
| 362_price_list_dense | +4.44 | +9.58 | −5.14 | +0.63 |
| 73_marksheet_subject_marks_grade | +4.59 | +9.65 | −5.06 | +1.68 |
| bus-timetable-station-left-times-right | +6.14 | +4.31 | +1.83 | +6.38 |
| balance-sheet-two-columns-of-figures | +13.44 | +9.37 | +4.07 | +10.48 |
| gst-invoice-3line-items | +24.18 | +6.71 | +17.47 | +24.90 |

The last column is what is left when the line-box term is modelled as
`baseline = box_top + (box − 0.216 · size)` with `box = 1.15 · size` for `auto` and `w:line/20` for
`exact`: `dy = margin + declared_top + (box − 0.216·size) − source_y`. It reproduces the constant of
`annual-review-2col-uneven-columns` to 0.07 pt and `362_price_list_dense` to 0.63 pt, and fails on
the other four. That model is a *calibration* on the one document where the declarations are
unambiguous (every body line `auto`, one table row, no hairline paragraphs) — it is not a docx
declaration, and I am not claiming it as the mechanism. What is measurable is that the remainder
varies per document (from −5.3 to +17.5 pt) while no declared quantity varies with it.

So: **the constant is not produced by any one thing the `.docx` declares.** In the six documents it
is the sum of a page-top block whose declared height the writer got slightly wrong (four `auto`
title lines in `balance-sheet-…`, a `w:trHeight`-dominated header row, a hairline `w:line = 9` tw
item row in `gst-invoice-…`) and a baseline-in-line-box offset that the format does not express.
If a single construct has to be named, it is the line box — but the `.docx` cannot state it, which
is why the previous feature-separation test found nothing.

---

## 6. Reproducing

```
git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS
bash tools/p2w-bench/corpus-fetch.sh          # 244 PDFs  → /scratch/work/p2w/corpus
bash tools/p2w-bench/jdk-fetch.sh
bash tools/p2w-bench/build-engine.sh
python3 tools/p2w-bench/corpus-convert.py --ensure   # 244 .docx → /scratch/work/p2w/out
```

Then, per document `n`:

1. `zipfile.ZipFile(f"/scratch/work/p2w/out/{n}.docx").read("word/document.xml")` — walk `w:body`;
   for each `w:p` read `w:pPr/w:spacing/@w:before|@w:line|@w:lineRule` and the first `w:r/w:rPr/w:sz`;
   for each `w:tbl` walk `w:tr` → `w:trPr/w:trHeight/@w:val|@w:hRule` and `w:tc/w:p`; read
   `w:sectPr/w:pgMar/@w:top` and `w:docGrid/@w:linePitch`.
2. `pymupdf.open(f"/scratch/work/p2w/corpus/{n}.pdf")[0].get_text("dict")` — one record per line:
   `spans[0]["origin"][1]` (baseline), text, `spans[0]["size"]`.
3. Levels = paragraphs sharing a declared vertical position (the cells of a table row); order by
   declared position; `top = Σ advance above + w:before`; row height
   `= max(Σ advance in a cell, w:trHeight/20)` for `hRule="atLeast"`, `= w:trHeight/20` for `exact`.
4. `R(k) = (top_k − top_0) − (y_k − y_0)`; the constant is the median of
   `benchmarks/gverify/<n>.json → displacement.out_runs[].dy`.

Every number in §2 comes from those four steps; the tables in §2 (c) are `R` at the first, middle
and last matched level, and the worked pairs are the individual `top(k+1) − top(k)` against
`y(k+1) − y(k)`.
