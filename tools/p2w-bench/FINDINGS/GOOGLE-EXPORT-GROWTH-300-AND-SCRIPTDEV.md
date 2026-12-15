# Google Docs export growth — `300_prescription_rx` and `script-devanagari-heavy-08`

Measured from Google Docs' own PDF export against the source PDF, line by line, then
closed against the `w:spacing` / `w:sz` / `w:trHeight` declarations in the `.docx`.
Every number below was read out of a file in this analysis; nothing is estimated.
Where a value could not be measured directly, it says so.

---

## 0. Bottom line

| | `300_prescription_rx` | `script-devanagari-heavy-08` |
|---|---|---|
| Source PDF pages | 1 | 1 |
| Google Docs export pages | **2** | **2** |
| LibreOffice render of the same .docx | 1 | 1 |
| **Extra height Google inserted** | **83.69 pt** | **202.29 pt** |
| Largest single component | **+45.11 pt** at the `Rx` paragraph | **+149.65 pt** across the nine 11 pt body paragraphs |
| Construct responsible | `w:line="477" w:lineRule="auto"` on the 26 pt `Rx` run | `w:line="13" w:lineRule="exact"` on every body paragraph |
| Construct that fixes it without moving LibreOffice | **none exists** | **none exists** |

The two documents do **not** share a root cause, which matters for the next engine change:

* **`script-devanagari-heavy-08`** is a pure `lineRule="exact"` failure. The engine declared a
  **0.65 pt line box** (13 twips) for 11 pt Devanagari text. LibreOffice honours that to the twip
  and reproduces the source to **0.00 pt on all 32 lines**. Google ignores `exact`, lays its own
  natural line for the face (**17.10–17.57 pt**) and charges `w:before` on top — so every body
  paragraph gains **16.45–16.92 pt**.
* **`300_prescription_rx`** is mostly *not* an `exact` failure. Its biggest single jump (+45.11 pt)
  comes from an `auto` line **multiple of 1.9875** (477/240) on the 26 pt `Rx` paragraph — a
  construct LibreOffice also honours, and it already moves LibreOffice **+36.20 pt** there. Google
  adds a further ~8.9 pt because its natural line for 26 pt text is taller than the source's.

---

## 1. What was measured, and how

**Files opened** (all under `/scratch/input/`, read-only, unmodified):

| role | file |
|---|---|
| source | `SRC_300_prescription_rx.pdf`, `SRC_script-devanagari-heavy-08.pdf` |
| Google's own export | `gpage-local-head16b_300_prescription_rx.pdf`, `gpage-local-head16b_script-devanagari-heavy-08.pdf` |
| WordprocessingML | `300_prescription_rx.docx`, `script-devanagari-heavy-08.docx` (`word/document.xml`) |
| LibreOffice control | re-render of both `.docx` with `soffice --headless --convert-to pdf` |

**Method.** PyMuPDF `page.get_text("dict")` for every text line; the reported *y* is the **baseline**
(`span["origin"][1]`), not the ink bbox top, because Devanagari matras and mixed fonts make the ink
box unstable. Font size and font name are taken from the span carrying the most non-space characters
— a first pass that took the modal span picked up a trailing space set in a different face and
reported 16 pt for a 13 pt line; that artefact is corrected here and every size below matches the
`.docx` `w:sz` declaration.

**Matching.** Source lines are matched to Google's by normalised text, in document order, greedy,
`difflib` ratio ≥ 0.55. All 50 (doc 1) and 32 (doc 2) lines matched; ratios 0.91–1.00. The source
PDF's text layer doubles some matras (`गाययन` for `गायन`, `कियया` for `किया`) — a ToUnicode artefact
in the source, not a difference in content; the `.docx` carries the correct spelling.

**Page geometry actually in the files.**

| | `300_prescription_rx` | `script-devanagari-heavy-08` |
|---|---|---|
| `w:pgSz` | 11906 × 16838 twips | 11906 × 16838 twips |
| source PDF page | 595.28 × 841.89 pt | 595.30 × 841.89 pt |
| Google export page | 596.0 × 842.0 pt (both pages) | 596.0 × 842.0 pt (both pages) |
| `w:pgMar` top / bottom / left / right | 264 / 0 / 0 / 0 twips (13.2 pt top) | 1330 / 0 / 0 / 0 twips (66.5 pt top) |

---

## 2. `300_prescription_rx`

### 2.1 Page heights

| document | page | width × height (pt) | text lines |
|---|---|---:|---:|
| source | 1 | 595.28 × 841.89 | 50 |
| Google export | 1 | 596.0 × 842.0 | 49 |
| Google export | 2 | 596.0 × 842.0 | 2 |

The two lines on Google's page 2 are the two-line footer
(`Not valid for medico-legal purposes…` / `pharmacy along with a photo ID…`). Nothing else moved
off page 1.

### 2.2 Per-line positions (trimmed to the lines that carry the growth)

Baseline *y* from the top of the page, in points. Offset = Google − source.

| # | src base | Google page | Google base | offset added (pt) | size | first 30 chars |
|---:|---:|---:|---:|---:|---:|---|
| 0 | 28.00 | 1 | 28.73 | **+0.73** | 13.0 | `SHRIRAM MULTISPECIALITY HOSPIT` |
| 1 | 39.00 | 1 | 42.57 | **+3.57** | 7.5 | `14 Residency Road, Bengaluru 5` |
| 2 | 62.00 | 1 | 65.84 | **+3.84** | 9.0 | `Dr. Meera Krishnan, MBBS, MD (` |
| 3 | 73.00 | 1 | 77.72 | **+4.72** | 7.0 | `Reg. No. KMC/44821/2009  \|  C` |
| 4 | 96.00 | 1 | 109.80 | **+13.80** | 7.0 | `NAME` |
| 8 | 106.00 | 1 | 121.27 | **+15.27** | 8.5 | `ANANYA RAO` |
| 12 | 118.00 | 1 | 140.81 | **+22.81** | 6.0 | `ADDRESS` |
| 14 | 127.00 | 1 | 156.73 | **+29.73** | 7.5 | `Flat 402, Palm Meadows, Whitef` |
| 16 | 152.00 | 1 | 183.26 | **+31.26** | 26.0 | `Rx` |
| 17 | 181.50 | 1 | 257.87 | **+76.37** | 8.0 | `#` |
| 22 | 198.50 | 1 | 275.87 | **+77.37** | 8.0 | `1` |
| 27 | 215.50 | 1 | 293.87 | **+78.37** | 8.0 | `2` |
| 37 | 249.50 | 1 | 329.87 | **+80.37** | 8.0 | `4` |
| 42 | 273.00 | 1 | 352.82 | **+79.82** | 8.5 | `Advice:` |
| 43 | 287.00 | 1 | 367.45 | **+80.45** | 8.0 | `• Warm saline gargle thrice a ` |
| 45 | 309.00 | 1 | 390.49 | **+81.49** | 8.0 | `• Review after 5 days or earli` |
| 46 | 705.89 | 1 | 787.91 | **+82.02** | 8.0 | `Dr. Meera Krishnan` |
| 47 | 715.89 | 1 | 798.68 | **+82.79** | 6.5 | `MBBS, MD - Reg. KMC/44821/2009` |
| 48 | 791.89 | 2 | 19.73 | **-772.16** | 6.5 | `Not valid for medico-legal pur` |
| 49 | 800.89 | 2 | 29.18 | **-771.71** | 6.5 | `pharmacy along with a photo ID` |

Lines 48–49 are the only ones that changed page. On page 1 the offset is already **+82.79 pt** by
the last signature line, against **41.00 pt** of slack in the source (source last baseline 800.89,
page height 841.89). The footer needs **76.45 + 9.45 = 85.90 pt** and only **43.32 pt** remain
(842.0 − 798.68), so both footer lines go to page 2.

### 2.3 Baseline-to-baseline pitch, source vs Google

| into line # | src pitch | Google pitch | Δ per line (pt) | line (first 30 ch) |
|---:|---:|---:|---:|---|
| 1 | 11.00 | 13.84 | **+2.84** | `14 Residency Road, Bengaluru 5` |
| 2 | 23.00 | 23.27 | **+0.27** | `Dr. Meera Krishnan, MBBS, MD (` |
| 3 | 11.00 | 11.88 | **+0.88** | `Reg. No. KMC/44821/2009  \|  C` |
| 4 | 23.00 | 32.08 | **+9.08** | `NAME` |
| 8 | 10.00 | 11.47 | **+1.47** | `ANANYA RAO` |
| 12 | 12.00 | 19.54 | **+7.54** | `ADDRESS` |
| 14 | 9.00 | 15.92 | **+6.92** | `Flat 402, Palm Meadows, Whitef` |
| 16 | 25.00 | 26.53 | **+1.53** | `Rx` |
| 17 | 29.50 | 74.61 | **+45.11** | `#` |
| 22 | 17.00 | 18.00 | **+1.00** | `1` |
| 27 | 17.00 | 18.00 | **+1.00** | `2` |
| 32 | 17.00 | 18.00 | **+1.00** | `3` |
| 37 | 17.00 | 18.00 | **+1.00** | `4` |
| 42 | 23.50 | 22.95 | **-0.55** | `Advice:` |
| 43 | 14.00 | 14.63 | **+0.63** | `• Warm saline gargle thrice a ` |
| 44 | 11.00 | 11.52 | **+0.52** | `• Plenty of oral fluids; avoid` |
| 45 | 11.00 | 11.52 | **+0.52** | `• Review after 5 days or earli` |
| 46 | 396.89 | 397.42 | **+0.53** | `Dr. Meera Krishnan` |
| 47 | 10.00 | 10.77 | **+0.77** | `MBBS, MD - Reg. KMC/44821/2009` |
| 49 | 9.00 | 9.45 | **+0.45** | `pharmacy along with a photo ID` |

The gap into line 48 (`Not valid for…`) could not be measured in Google's export — that line crossed
the page break, so its pitch is not on one page. It is reconstructed below from the declared
`w:before="1371"` (68.55 pt) plus Google's natural line for 6.5 pt text (7.90 pt) = **76.45 pt**
against the source's **76.00 pt**, i.e. **+0.45 pt**.

### 2.4 Where the 83.69 pt accumulates

| region | paragraphs | lines | Δ |
|---|---|---:|---:|
| Masthead + patient block (to the `Rx` baseline) | P00–P03, spacer P04, table 1 (4 rows) | 0–16 | **+31.26** |
| `Rx` → Rx table header | P05 (`Rx`), spacer P06, table 2 row 0 | 17 | **+45.11** |
| Rx table body (5 rows × 17 pt) + into `Advice:` | table 2 rows 0–4 | 22, 27, 32, 37, 42 | **+3.45** |
| Advice bullets → signature | P07–P12 | 43–47 | **+2.97** |
| Footer | P13, P14 | 48, 49 | **+0.90** |
| **total** | | | **+83.69** |

31.26 + 45.11 + 3.45 + 2.97 + 0.90 = **83.69** ✓

Largest single component: **+45.11 pt (53.9 % of the total)**, at the one gap between the `Rx`
baseline and the `#` header cell.

### 2.5 Declared `w:spacing` and `w:sz`, against what Google advanced

| # | text | `w:before` (twips) | `w:line` | `w:lineRule` | `w:sz` (pt) | declared `(before+line)/20` pt | auto-corrected `before+(line/240)*sz` pt |
|---:|---|---:|---:|---|---:|---:|---:|
| 0 | `SHRIRAM MULTISPECIALITY HOSPIT` | 0 | 240 | `auto` | 13.0 | 12.00 | 13.00 |
| 1 | `14 Residency Road, Bengaluru 5` | 46 | 240 | `auto` | 7.5 | 14.30 | 9.80 |
| 2 | `Dr. Meera Krishnan, MBBS, MD (` | 253 | 240 | `auto` | 9.0 | 24.65 | 21.65 |
| 3 | `Reg. No. KMC/44821/2009  \|  C` | 59 | 240 | `auto` | 7.0 | 14.95 | 9.95 |
| 4 | `` | 219 | 95 | `exact` | 1.0 | 15.70 | 15.70 |
| T5 | *table* 4 rows, first cell `NAME` | 35 | 165 | `exact` | 7.0 | cell: 10.00 | cell: 6.56 |
| 6 | `Rx` | 0 | 477 | `auto` | 26.0 | 23.85 | 51.68 |
| 7 | `` | 249 | 108 | `exact` | 1.0 | 17.85 | 17.85 |
| T8 | *table* 5 rows, first cell `#` | 79 | 189 | `exact` | 8.0 | cell: 13.40 | cell: 10.25 |
| 9 | `Advice:` | 168 | 240 | `auto` | 8.5 | 20.40 | 16.90 |
| 10 | `• Warm saline gargle thrice a ` | 96 | 240 | `auto` | 8.0 | 16.80 | 12.80 |
| 11 | `• Plenty of oral fluids; avoid` | 36 | 240 | `auto` | 8.0 | 13.80 | 9.80 |
| 12 | `• Review after 5 days or earli` | 36 | 240 | `auto` | 8.0 | 13.80 | 9.80 |
| 13 | `Dr. Meera Krishnan` | 7754 | 240 | `auto` | 8.0 | 399.70 | 395.70 |
| 14 | `MBBS, MD - Reg. KMC/44821/2009` | 51 | 240 | `auto` | 6.5 | 14.55 | 9.05 |
| 15 | `Not valid for medico-legal pur` | 1371 | 240 | `auto` | 6.5 | 80.55 | 75.05 |
| 16 | `pharmacy along with a photo ID` | 31 | 240 | `auto` | 6.5 | 13.55 | 8.05 |
| 17 | `` | 0 | 1 | `exact` | 1.0 | 0.05 | 0.05 |

Note the trap the brief flags: for `lineRule="auto"`, `w:line` is in 240ths of a line, not twips. The
`(before+line)/20` column is the formula as literally specified; the last column is the correct
reading. They disagree by a factor of 20/240 × size on every `auto` paragraph — for P6 (`Rx`) that is
23.85 pt vs **51.68 pt**.

**The `Rx` paragraph in detail** (`w:before="0" w:line="477" w:lineRule="auto"`, `w:sz="52"` = 26 pt):

| quantity | value |
|---|---:|
| declared, literal `(before+line)/20` | 23.85 pt |
| declared, correct `before + (line/240)×sz` | **51.68 pt** |
| plus spacer P06 `w:before="249" w:line="108" exact` | +12.45 + 5.40 = 17.85 pt |
| plus table 2 row 0 cell `w:before="79"` | +3.95 pt |
| **declared advance, summed** | **73.48 pt** |
| **source PDF actually advanced** | **29.50 pt** |
| **LibreOffice actually advanced** | **65.70 pt** |
| **Google actually advanced** | **74.61 pt** |

So the declaration over-states the source by **43.98 pt**, LibreOffice absorbs most of that
(+36.20 pt), and Google absorbs slightly more than the declaration itself (+1.13 pt over 73.48).
The `exact`-ignoring behaviour is *not* what drives this paragraph.

### 2.6 The arithmetic that closes the page

```
cumulative offset at the last page-1 line (line 47)        +82.79 pt
+ footer line 48 (reconstructed: 76.45 − 76.00)             +0.45 pt
+ footer line 49 (measured: 9.45 − 9.00)                    +0.45 pt
                                                          -----------
extra height inserted by Google                            +83.69 pt

source last baseline            800.89 pt
+ inserted height               +83.69 pt
                              -----------
Google, unbroken flow           884.58 pt     > 842.0 pt page height  → overflow 42.58 pt
```

Check against the page break: after the signature at 798.68 only **43.32 pt** remain on page 1, and
the footer block needs **85.90 pt**. Two lines spill. Google's page-2 baselines (19.73, 29.18) sit
exactly at the declared 13.2 pt top margin plus the 6.5 pt ascent (13.20 + 6.53 = 19.73), which
confirms the page break is where the model says it is.

**Does it close?** Yes — to **0.00 pt**. Every one of the 83.69 pt is attributed to a named
paragraph or table row, and 82.79 pt of it is measured directly (the remaining 0.90 pt is the two
footer advances, one of which had to be reconstructed because it crossed the page break).

---

## 3. `script-devanagari-heavy-08`

### 3.1 Page heights

| document | page | width × height (pt) | text lines |
|---|---|---:|---:|
| source | 1 | 595.30 × 841.89 | 32 |
| Google export | 1 | 596.0 × 842.0 | 31 |
| Google export | 2 | 596.0 × 842.0 | 1 |

The single line on page 2 is the closing paragraph `अभ्यास: उपर्युक्त शब्दों को तीन बार…`.

### 3.2 Per-line positions

| # | src base | Google page | Google base | offset added (pt) | size | first 30 chars |
|---:|---:|---:|---:|---:|---:|---|
| 0 | 67.00 | 1 | 77.18 | **+10.18** | 11.0 | `हिंदी पाठ्यपुस्तक  · कक्षा 9  ` |
| 1 | 102.90 | 1 | 130.00 | **+27.10** | 11.0 | `श्रृंखला, संस्कृति और शुद्ध उच` |
| 2 | 154.30 | 1 | 198.17 | **+43.87** | 11.0 | `कृष्ण जन्माष्टमी के अवसर पर नग` |
| 3 | 186.10 | 1 | 246.89 | **+60.79** | 11.0 | `सस्वर गाययन कियया। उद्घाटन समा` |
| 4 | 217.20 | 1 | 294.75 | **+77.55** | 11.0 | `भाषा सीखते समयय मात्राओंं का क` |
| 5 | 256.40 | 1 | 350.41 | **+94.01** | 11.0 | `कार्यक्रम के अंत में सभी प्रति` |
| 6 | 288.60 | 1 | 399.06 | **+110.46** | 11.0 | `जिसमें द्वितीयय वर्ष के विद्या` |
| 7 | 330.40 | 1 | 457.32 | **+126.92** | 11.0 | `संययुक्ताक्षर और आधे अक्षर वाल` |
| 8 | 360.90 | 1 | 504.27 | **+143.37** | 11.0 | `नीचे दी गई सारणी में ऐसे शब्द ` |
| 9 | 391.60 | 1 | 551.43 | **+159.83** | 11.0 | `लिखिए।` |
| 10 | 432.10 | 1 | 619.31 | **+187.21** | 11.0 | `शब्द` |
| 13 | 461.00 | 1 | 650.67 | **+189.67** | 11.0 | `कृष्ण` |
| 19 | 518.80 | 1 | 713.08 | **+194.28** | 11.0 | `द्वितीयय` |
| 28 | 605.50 | 1 | 805.94 | **+200.44** | 11.0 | `उद्घाटन` |
| 31 | 639.40 | 2 | 76.73 | **-562.67** | 11.0 | `अभ्ययास: उपर्युक्त शब्दोंं को ` |

The offset climbs monotonically: **+10.18 pt** at the very first line, **+159.83 pt** by the end of
the body text, **+200.44 pt** by the last table row. (Line 31's −562.67 is page-relative — that line
is on page 2 — and is not comparable to the others.)

### 3.3 Baseline-to-baseline pitch

| into line # | src pitch | Google pitch | Δ per line (pt) | line (first 30 ch) |
|---:|---:|---:|---:|---|
| 1 | 35.90 | 52.82 | **+16.92** | `श्रृंखला, संस्कृति और शुद्ध उच` |
| 2 | 51.40 | 68.17 | **+16.77** | `कृष्ण जन्माष्टमी के अवसर पर नग` |
| 3 | 31.80 | 48.72 | **+16.92** | `सस्वर गाययन कियया। उद्घाटन समा` |
| 4 | 31.10 | 47.86 | **+16.76** | `भाषा सीखते समयय मात्राओंं का क` |
| 5 | 39.20 | 55.66 | **+16.46** | `कार्यक्रम के अंत में सभी प्रति` |
| 6 | 32.20 | 48.65 | **+16.45** | `जिसमें द्वितीयय वर्ष के विद्या` |
| 7 | 41.80 | 58.26 | **+16.46** | `संययुक्ताक्षर और आधे अक्षर वाल` |
| 8 | 30.50 | 46.95 | **+16.45** | `नीचे दी गई सारणी में ऐसे शब्द ` |
| 9 | 30.70 | 47.16 | **+16.46** | `लिखिए।` |
| 10 | 40.50 | 67.88 | **+27.38** | `शब्द` |
| 13 | 28.90 | 31.36 | **+2.46** | `कृष्ण` |
| 16 | 28.90 | 31.25 | **+2.35** | `श्रृंखला` |
| 19 | 28.90 | 31.16 | **+2.26** | `द्वितीयय` |
| 22 | 28.90 | 31.05 | **+2.15** | `विद्यार्थी` |
| 25 | 28.90 | 30.96 | **+2.06** | `प्रश्न` |
| 28 | 28.90 | 30.85 | **+1.95** | `उद्घाटन` |

This is the cleanest evidence in the whole analysis: **every body paragraph gains 16.45–16.92 pt per
line**, with no exception. The six inter-row pitches gain 1.95–2.46 pt each.

The gap into line 31 could not be measured — it crossed the page break. Reconstructed from the
declared `w:before="358"` (17.90 pt) plus Google's natural line (17.10 pt) = 35.00 pt against the
source's 33.90 pt: **+1.85 pt**.

### 3.4 Where the 202.29 pt accumulates

| region | paragraphs | lines | Δ |
|---|---|---:|---:|
| First baseline (top margin + ascent) | P00 | 0 | **+10.18** |
| Nine 11 pt body paragraphs, 1 line each | P01–P09 | 1–9 | **+149.65** |
| Spacer P10 + table row 0 | P10, table row 0 | 10 | **+27.38** |
| Six inter-row pitches (29 pt rows → 30.85–31.36 pt) | table rows 1–6 | 13,16,19,22,25,28 | **+13.23** |
| Closing paragraph | para #12 | 31 | **+1.85** |
| **total** | | | **+202.29** |

10.18 + 149.65 + 27.38 + 13.23 + 1.85 = **202.29** ✓

Largest single component: **+149.65 pt (74.0 % of the total)** from nine paragraphs of one line each.
The single largest paragraph is P01 at **+16.92 pt**.

### 3.5 Declared `w:spacing` and `w:sz`, against what Google advanced

| # | text | `w:before` (twips) | `w:line` | `w:lineRule` | `w:sz` (pt) | declared `(before+line)/20` pt | auto-corrected `before+(line/240)*sz` pt |
|---:|---|---:|---:|---|---:|---:|---:|
| 0 | `हिंदी पाठ्यपुस्तक  · कक्षा 9  ` | 0 | 13 | `exact` | 11.0 | 0.65 | 0.65 |
| 1 | `श्रृंखला, संस्कृति और शुद्ध उच` | 705 | 13 | `exact` | 11.5 | 35.90 | 35.90 |
| 2 | `कृष्ण जन्माष्टमी के अवसर पर नग` | 1015 | 13 | `exact` | 11.0 | 51.40 | 51.40 |
| 3 | `सस्वर गायन किया। उद्घाटन समारो` | 623 | 13 | `exact` | 11.5 | 31.80 | 31.80 |
| 4 | `भाषा सीखते समय मात्राओं का क्र` | 609 | 13 | `exact` | 11.0 | 31.10 | 31.10 |
| 5 | `कार्यक्रम के अंत में सभी प्रति` | 771 | 13 | `exact` | 11.0 | 39.20 | 39.20 |
| 6 | `जिसमें द्वितीय वर्ष के विद्यार` | 631 | 13 | `exact` | 11.0 | 32.20 | 32.20 |
| 7 | `संयुक्ताक्षर और आधे अक्षर वाले` | 823 | 13 | `exact` | 11.0 | 41.80 | 41.80 |
| 8 | `नीचे दी गई सारणी में ऐसे शब्द ` | 597 | 13 | `exact` | 11.0 | 30.50 | 30.50 |
| 9 | `लिखिए।` | 601 | 13 | `exact` | 11.0 | 30.70 | 30.70 |
| 10 | `` | 367 | 158 | `exact` | 1.0 | 26.25 | 26.25 |
| T11 | *table* 7 rows, first cell `शब्द` | 272 | 13 | `exact` | 11.0 | cell: 14.25 | cell: 14.20 |
| 12 | `अभ्यास: उपर्युक्त शब्दों को ती` | 358 | 13 | `exact` | 11.0 | 18.55 | 18.55 |

Every body paragraph declares the same thing: `w:line="13" w:lineRule="exact"` — a **0.65 pt** line
box — with `w:before` in the range 597–1015 twips carrying the real spacing, and `w:sz="22"` (11 pt)
or `w:sz="23"` (11.5 pt).

| paragraph | declared `(before+line)/20` | source advanced | **Google advanced** | Google's natural line (= Google − before) |
|---|---:|---:|---:|---:|
| P01 | 35.90 | 35.90 | 52.82 | 17.57 |
| P02 | 51.40 | 51.40 | 68.17 | 17.42 |
| P03 | 31.80 | 31.80 | 48.72 | 17.57 |
| P04 | 31.10 | 31.10 | 47.86 | 17.41 |
| P05 | 39.20 | 39.20 | 55.66 | 17.11 |
| P06 | 32.20 | 32.20 | 48.65 | 17.10 |
| P07 | 41.80 | 41.80 | 58.26 | 17.11 |
| P08 | 30.50 | 30.50 | 46.95 | 17.10 |
| P09 | 30.70 | 30.70 | 47.16 | 17.11 |

Two things to note, both exact:

1. **The declaration reproduces the source perfectly.** `declared` = `source advanced` on all nine
   paragraphs, to 0.00 pt. The engine's model is internally consistent — `before + 13/20`.
2. **Google replaces the 0.65 pt line box with 17.10–17.57 pt.** The residual is exactly
   `natural − 0.65`, i.e. 16.45–16.92 pt, and that is the entire growth.

The natural line comes straight out of Google's own PDF font descriptor: Noto Serif Devanagari with
`ascender 0.93`, `descender −0.625`, i.e. a **1.555 em** line. At 11 pt that is **17.105 pt**. The
source PDF's descriptor for the *same font name* claims `ascender 0.80`, `descender −0.20` — a
**1.0 em** box. The engine's 1.0 em assumption is the whole story.

### 3.6 The arithmetic that closes the page

```
first baseline: Google 77.18 − source 67.00                      +10.18 pt
nine body paragraphs: 149.65 pt
  (each = natural line − 0.65; e.g. P01 17.57 − 0.65 = 16.92)
spacer + table row 0: 67.88 − 40.50                              +27.38 pt
six inter-row pitches: 186.63 − 173.40                           +13.23 pt
closing paragraph (reconstructed)                                  +1.85 pt
                                                               ----------
extra height inserted by Google                                  +202.29 pt

source last baseline        639.40 pt   ink bottom 641.60 pt
+ inserted height          +202.29 pt
                         -----------
Google, unbroken flow       841.69 pt  (baseline)   ink bottom 848.57 pt
page height                 842.00 pt                → overflow 6.57 pt
```

The overflow splits into two measurable parts:
**1.89 pt** from the inserted line height (641.60 + 202.29 = 843.89, i.e. 1.89 pt past 842.00), and
**4.68 pt** because Google's descender for this face is 6.875 pt against the source's 2.20 pt. Total
**6.57 pt** over — enough to push exactly one line onto page 2.

**Does it close?** Yes — to **0.00 pt** on 200.44 pt of directly measured offset, plus 1.85 pt on the
closing paragraph, whose advance had to be reconstructed because Google pushed it across the page
break. Its page-2 baseline (76.73) is exactly 66.5 + 10.23, confirming the 1.555 em ascent.

---

## 4. The question that decides the next engine change

> Which construct, changed in one general way that does not move any line's position in LibreOffice,
> removes that height in Google?

**For both documents the answer is: no such change exists.** The height comes from text that
genuinely occupies lines. Here is the argument, the numbers, and the experiment that tests it.

### 4.1 The structural argument

Google's vertical advance for a paragraph is a monotone non-decreasing function of exactly four
things: `w:before`, `w:line` under `lineRule="auto"` (as a multiple of its own natural line), the
natural line of the largest run (font metrics × `w:sz`), and a table row's `w:trHeight`. LibreOffice
reads **every one of those**, and additionally honours `lineRule="exact"`, which Google ignores.

So the set of levers Google responds to is a *subset* of the set LibreOffice responds to, and on each
of them LibreOffice moves in the same direction:

* **`w:before`** — both engines are linear with slope exactly 1. Reducing `before` by Δ pt reduces
  both engines' advance by Δ pt. LibreOffice cannot stay still.
* **`w:line` under `auto`** — both scale with it. Reducing it moves LibreOffice.
* **`w:sz` / font** — both respond. Changing either moves LibreOffice.
* **`w:trHeight`** — LibreOffice lays the row at `max(content, trHeight)`; Google lays it at
  `max(content, (round(trHeight/0.75)+1)×0.75)`. Because `(round(x/0.75)+1)×0.75 > x` for every
  possible `x`, Google's row is *always* above the declared value, and no declared value exists for
  which Google's row equals it (proved by the impossibility of `round(n+1) = n`). Any `trHeight`
  that lowers Google's row also lowers LibreOffice's.

The only construct LibreOffice honours and Google does not is `w:line` under `lineRule="exact"` — and
that is a construct Google **ignores**, so it cannot be the lever either. The lever set is empty.

### 4.2 The numbers

**`script-devanagari-heavy-08`.** Every body paragraph declares a 0.65 pt line box for 11 pt text.
To make Google advance 31.80 pt instead of 48.72 pt you must cut `w:before` by **16.92 pt** — there
is no font, no `w:line` value and no table trick that makes an 11 pt line occupy 0.65 pt in an engine
that lays its own line height. Cutting `w:before` moves that same line up by 16.92 pt in LibreOffice,
which currently reproduces the source to 0.00 pt on all 32 lines. LibreOffice's lines would move up
by **16.45–16.92 pt per paragraph** — 149.65 pt by the last body line, 202.29 pt over the document.

The same arithmetic for the concrete "fix" — rewrite `w:before` against Google's real line box
(`before' = before − (natural − 0.65)`):

| paragraph | `w:before` now | natural line (Google) | `w:before'` | Google pitch after | source pitch | LibreOffice pitch after (`before' + 0.65`) |
|---|---:|---:|---:|---:|---:|---:|
| P01 | 705 | 17.57 | 367 | 35.92 | 35.90 | 19.00 |
| P02 | 1015 | 17.42 | 680 | 51.42 | 51.40 | 34.65 |
| P03 | 623 | 17.57 | 285 | 31.82 | 31.80 | 14.90 |
| P04 | 609 | 17.41 | 274 | 31.11 | 31.10 | 14.35 |
| P05 | 771 | 17.11 | 442 | 39.21 | 39.20 | 22.75 |
| P06 | 631 | 17.10 | 302 | 32.20 | 32.20 | 15.75 |
| P07 | 823 | 17.11 | 494 | 41.81 | 41.80 | 25.35 |
| P08 | 597 | 16.95 | 268 | 30.35 | 30.50 | 14.05 |
| P09 | 601 | 17.11 | 272 | 30.71 | 30.70 | 14.25 |

Google lands on the source within 0.15 pt on every paragraph — and **LibreOffice moves up by 16.45 to
16.92 pt on every paragraph**. That is the trade, stated exactly. (P00's +10.18 pt is not fixable by
`w:before` at all: its `before` is already 0, so the ascent below the 66.5 pt top margin is the floor.)

**`300_prescription_rx`.** The largest component, +45.11 pt, is `w:line="477" w:lineRule="auto"` on a
26 pt run. It is already honoured by LibreOffice, which moves **+36.20 pt** there (source 29.50 →
LibreOffice 65.70). Setting it to the source's own value moves LibreOffice. The Google-only residue
on that paragraph is ~8.9 pt (Google 74.61 vs LibreOffice 65.70) and comes from Google's taller
natural line for 26 pt text — again reachable only through the font or the spacing, both of which
LibreOffice reads. The +1.00 pt on each of the four inter-row pitches of the Rx table (+4.00 pt total) is the
`trHeight` bucket (17 pt → 18.0 pt, confirmed exactly), which is provably not removable without
moving LibreOffice.

### 4.3 The experiment

The obvious candidate — "replace every `lineRule="auto"` multiple with the equivalent
`lineRule="exact"` twips, which LibreOffice treats identically and Google cannot inflate" — was
built and rendered. `w:line="477" auto` became `w:line="1034" exact`, `240 auto` became the exact
equivalent at each size (260, 180, 170, 160, 150, 140, 130 twips), giving zero `auto` constructs
remaining.

**It is not LibreOffice-neutral.** LibreOffice moved lines by up to **24.30 pt**:

| line | before | after | Δ |
|---|---:|---:|---:|
| `SHRIRAM MULTISPECIALITY HOSPITAL` | 25.30 | 23.60 | −1.70 |
| `NAME` / `AGE / SEX` / `DATE` / `UHID` | 97.70 | 91.70 | −6.00 |
| `Rx` | 152.30 | 163.20 | +10.90 |
| `#` (Rx table header) | 218.00 | 203.20 | −14.80 |
| `Dr. Meera Krishnan` | 741.30 | 720.10 | −21.20 |
| `pharmacy along with a photo ID…` | 836.90 | 812.60 | −24.30 |

The reason is a second, independent metric error: LibreOffice's own single-spaced `auto` line box
is **≈1.11 em**, not the 1.0 em the engine assumes, so `auto 240` ≠ `exact (1.0 × size)`. The
13 pt `P00` line shrank 1.40 pt when its `auto 240` was replaced by an exact 13 pt box, i.e. its box
was 14.40 pt = 1.108 em. The engine's 1.0 em assumption is wrong for the source PDF generator, wrong
for LibreOffice's `auto`, and wrong for Google (1.117 em for Arial, 1.215 em for Verdana, 1.555 em for
Noto Serif Devanagari, as recorded in Google's own PDF font descriptors).

### 4.4 Verdict

The extra height is **not** a spacing artefact that can be re-expressed. It is the genuine ink height
of real text lines: 11 pt Devanagari occupies 17.10–17.57 pt in Google's face, and 26 pt `Rx`
occupies 29.04 pt before the 1.9875× multiple is applied. The source PDF's 0.65 pt line boxes are a
degenerate declaration that only an engine implementing `exact` can honour. Since Google is the
renderer that matters, the change to make is **not** a construct swap but a change of model:

> Re-derive `w:before` against a real line box for the face Google will actually use, instead of
> assuming a 1.0 em box and hiding the pitch inside a degenerate `exact` line. Concretely:
> `before = target_pitch − natural_line(face, size)`, with `natural_line` taken from the substituted
> face's metrics (1.555 em for Noto Serif Devanagari, 1.215 for Verdana, 1.117 for Arial). Also stop
> writing fractional `trHeight` values — the `(round(pt/0.75)+1)×0.75` bucket makes Google's row
> always 0.75×k taller than declared, never equal.

Accept that this moves LibreOffice's lines (up by 16.45–16.92 pt per Devanagari body paragraph). It
does not move LibreOffice's *page count* — LibreOffice gets shorter and stays on one page. If
byte-identical LibreOffice output is a hard requirement, then the two engines cannot both be
satisfied by paragraph spacing, and the document needs a per-engine variant.

---

## 5. What would falsify this

Each claim below is stated with the observation that would break it.

1. **"The growth in doc 2 is `lineRule="exact"` being ignored."**
   Falsified if Google's per-paragraph pitch were not `w:before + natural_line`, or if the residual
   were not `natural − 0.65`. Measured residuals are 16.45, 16.45, 16.45, 16.46, 16.46, 16.46, 16.76,
   16.77, 16.92 — a spread of 0.47 pt around 16.68, consistent with 11 pt vs 11.5 pt runs. A
   *different* mechanism would produce a residual that tracks something other than font size.

2. **"Google lays 17.105 pt for 11 pt Noto Serif Devanagari."**
   Falsified if the font descriptor in Google's PDF did not read `ascender 0.93 / descender −0.625`
   (1.555 em). It does, on every span in the file. Also falsified if Google's page-2 baseline were
   not 66.5 + 10.23 — it is 76.73.

3. **"The declaration reproduces the source exactly in doc 2."**
   Falsified if any declared `(before+line)/20` differed from the measured source pitch. All nine
   agree to 0.00 pt, and LibreOffice's independent render agrees with the source to 0.00 pt on all
   32 lines.

4. **"Doc 1's largest component is the `auto` multiple, not `exact`."**
   Falsified if LibreOffice had *not* also over-advanced at that paragraph. It advanced 65.70 pt
   against the source's 29.50 pt — +36.20 pt, of the +45.11 pt Google shows. If the component were an
   `exact` failure, LibreOffice would have reproduced the source there.

5. **"No LO-neutral construct change exists."**
   Falsified by exhibiting one construct change that lowers Google's advance and leaves LibreOffice's
   baseline array bit-identical. The obvious candidate (auto → equivalent exact) was built and moved
   LibreOffice by up to 24.30 pt. Any counter-example must show LibreOffice's response to the changed
   construct is exactly zero while Google's is not — and for `w:before`, `auto` `w:line`, `w:sz` and
   `w:trHeight` that is arithmetically impossible, since LibreOffice's response is linear with slope
   1 in `before`, monotone in the other three, and `(round(x/0.75)+1)×0.75 > x` always.

6. **"The extra height is genuine text ink, not padding."**
   Falsified if removing it left the glyphs at their source positions. In doc 2 the 16.45–16.92 pt
   per line is smaller than the 17.10 pt the glyphs need; there is no surplus to remove.

7. **Numbers that could not be measured, and how they were handled.** Three values were not directly
   measurable and are marked as reconstructed: doc 1's footer advance (+0.45 pt, crossed the page
   break), doc 2's closing-paragraph advance (+1.85 pt, crossed the page break), and doc 1's table-1
   row heights, whose content-driven geometry I could not close with the bucket rule alone (the
   bucket rule *is* confirmed exactly on doc 1's table 2: 17 pt → 18.0 pt on all four measured
   pitches, and doc 2's rows are content-driven at 30.85–31.36 pt against a 30.0 pt bucket). If
   those reconstructions are wrong, the totals are wrong by at most 2.30 pt out of 83.69 and 202.29.

---

## 6. Appendix — LibreOffice control

Rendered from the same `.docx` with `soffice --headless --convert-to pdf`, baselines compared to the
source PDF line by line.

| | source pages | Google pages | LibreOffice pages | LibreOffice − source, worst line |
|---|---:|---:|---:|---:|
| `300_prescription_rx` | 1 | 2 | **1** | +36.50 pt (at `#`) |
| `script-devanagari-heavy-08` | 1 | 2 | **1** | **0.00 pt** (all 32 lines) |

Doc 2 is the pure case: LibreOffice is pixel-faithful to the source because every body paragraph is
`exact` and LibreOffice honours it to the twip. Doc 1 is *not* pure — LibreOffice already drifts
+36.50 pt at the `Rx` table, entirely from the `auto` multiple, which is why its growth is attributed
to a different construct.

Font substitution is the second half of the mechanism and is visible directly in the PDFs:

| | source font (em box) | Google font (em box) |
|---|---|---|
| doc 1 body | DejaVuSans / DejaVuSans-Bold (1.000) | Verdana / Verdana-Bold (1.215) |
| doc 1 `Rx` | DejaVuSerif-Bold (1.000) | Arial-BoldMT (1.117) |
| doc 2 body | NotoSerifDevanagari-Regular (1.000, synthetic descriptor) | NotoSerifDevanagari-Regular (**1.555**) |

Font sizes are **identical** between the two renders at every line — the growth is not font-size
inflation, it is line-box inflation at the same size.
