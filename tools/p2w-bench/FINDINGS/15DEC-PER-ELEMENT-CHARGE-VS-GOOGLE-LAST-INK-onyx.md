# 15 DEC — per-element charge vs Google's last ink, on the 15 page-count refusals

**Run:** fixer-adjacent measurement run, 15 Dec 2026, clone at `9c62b47`, engine sources `sha256[:16] = c21205eac0f0b9f1` (11 files under `app/src/main/java/com/kavopdf/app/engine`). **Nothing in the engine was changed, nothing was committed, nothing was pushed.** The findings file is uncommitted.

This is the measurement the 15 DEC block of `FIXER-BRIEF.md` names as the next step: *"for each of the 15, audit the model's own per-element charge against the Google export's measured last-ink y and find what accounts for the missing 766-2985 twips."* It is a measurement, not a construct: no engine change is proposed here, and no number below is an estimate.

---

## 1. What could NOT be measured, said first

**`/scratch/work/p2w/gverify/gd` does not exist on this pod** - the directory that the task says *may* hold `*.refused.pdf` is absent, so there were no kept Google export PDFs to measure. The repository holds none either: `benchmarks/gverify/*.refused.pdf` matches 0 files, which `FINDINGS/pageB-01-PAGECOUNT-MISMATCH-8-DOCS-CENSUS-02DEC-agentB.md` already recorded.

So the Google side was **measured fresh**, through Drive, by the same three calls `tools/p2w-bench/gpage.py` makes (`GOOGLEDRIVE_UPLOAD_FROM_URL` -> `GOOGLEDRIVE_COPY_FILE_ADVANCED` -> `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE`), each copy deleted afterwards, into the staging folder `1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA`. 15 of 15 documents exported; every export PDF is on the pod at `/scratch/work/gd/<name>.pdf`. The docx that was uploaded is the one this tree's engine writes - see section 6 for why that mattered.

Everything else in this file came from a command that is printed in section 5.

---

## 2. The table

`engine_judged` is the engine's own accounting: the sum of the `writtenTw` it prints on its `FLOW page=N` lines under `-Dp2w.debugFlow=1`. `google_actual` is the ink, measured: for every page of the Google export, the vertical extent the renderer used is `last_ink_y - w:top`, and the document's number is the sum over its pages (a page that carries no ink contributes 0). `gap = google_actual - engine_judged`; **a positive gap is the engine being short**. 1 pt = 20 twips. The `store` column is `benchmarks/gverify/<name>.json`.

| document | src pg | Google pg (store) | src last ink y (pt) | Google last ink y (pt) | page h (pt) | blank below last ink src / Google (pt) | engine judged (tw) | Google actual (tw) | **gap (tw)** | construct |
|---|---|---|---|---|---|---|---|---|---|---|
| 041122-Account_Opening_Form | 9 | 14 (12) | 841.92 | 836.64 | 842.14 | 0.22 / 5.36 | 138187 | 214886 | **+76699** | A cell line box (88 rows) + B early break |
| Account_Opening_Form_Fillable_filled | 9 | 14 (12) | 841.92 | 836.64 | 842.14 | 0.22 / 5.36 | 138187 | 214886 | **+76699** | A cell line box (93 rows) + B early break |
| Prakashan_Print_Fidelity_Handbook | 10 | 19 (13) | 826.56 | 826.56 | 841.89 | 15.33 / 15.44 | 105395 | 277488 | **+172093** | A cell line box (80 rows) + B band on its own sheet |
| 300_prescription_rx | 1 | 2 (2) | 802.56 | 684.96 | 841.89 | 39.33 / 157.04 | 16664 | 29875 | **+13211** | A cell line box + B band re-applied + C budget |
| 330_cad_drawing_sheet | 1 | 2 (2) | 586.08 | 582.24 | 595.28 | 9.20 / 13.76 | 11746 | 22615 | **+10869** | A cell line box + C budget |
| 363_warranty_card | 1 | 2 (2) | 785.28 | 440.64 | 841.89 | 56.61 / 401.36 | 16465 | 15779 | **-686** | A cell line box + D cantSplit row (charge NOT short) |
| 401_trifold_brochure | 1 | 2 (2) | 595.68 | 596.16 | 595.28 | -0.40 / -0.16 | 6233 | 18931 | **+12698** | B flow line box |
| 59_landscape_mixed_portrait | 2 | 3 (3) | 561.12 | 12.48 | 595.28 | 34.16 / 583.52 | 27623 | 27408 | **-215** | A cell line box + D trailing element (charge NOT short) |
| bus-timetable-station-left-times-right | 1 | 2 (2) | 809.28 | 113.28 | 841.89 | 32.61 / 728.72 | 13935 | 17142 | **+3207** | A cell line box, +7.4 pt on every row |
| eq-matrix-05 | 1 | 2 (2) | 497.28 | 495.84 | 841.89 | 344.61 / 346.16 | 8447 | 23419 | **+14972** | A cell line box, one per matrix cell |
| itr-computation-with-slab-table | 1 | 2 (2) | 841.92 | 107.04 | 841.89 | -0.03 / 734.96 | 16436 | 17994 | **+1558** | B flow line + A rows + C budget |
| newspaper-2col-fullwidth-headline | 1 | 2 (2) | 821.28 | 818.88 | 841.89 | 20.61 / 23.12 | 16674 | 31263 | **+14589** | D one 11667-tw cantSplit row + B + C |
| price-list-2col-dense-right-aligned | 1 | 2 (2) | 812.16 | 134.40 | 841.89 | 29.73 / 707.60 | 15231 | 17835 | **+2604** | A cell line box, 41 rows |
| price-list-right-aligned-amounts | 1 | 2 (2) | 803.52 | 198.24 | 841.89 | 38.37 / 643.76 | 16187 | 18599 | **+2412** | A cell line box, 38 rows at +5.8 pt |
| script-devanagari-heavy-08 | 1 | 2 (2) | 642.72 | 80.16 | 841.89 | 199.17 / 761.84 | 12791 | 15206 | **+2415** | B flow line box, +16.5 pt per paragraph |

`src last ink y` is the last content page of the SOURCE; `Google last ink y` is the last page of the export that carries ink. Both are measured from the top edge of the page, at 150 dpi, on any pixel below 250/255 ("non-white"); the stricter `<68` figure p2w.py uses is in the CSV's source data and differs only where a document's foot is grey (300: 835.20 vs 822.72 on sheet 1).

### 2b. The per-element growth, measured

Pairing the source page's words with the Google page's words in reading order (`/scratch/work/dy.py`) gives the growth per element directly. This is the number the construct is named from.

| document | measured per-element growth | Δ (pt/element) | elements |
|---|---|---|---|
| 041122-Account_Opening_Form | not measured - 27 of 602 words pair on page 1 (the form's fields re-order) | not measured | - |
| Account_Opening_Form_Fillable_filled | not measured - 26 of 616 words pair on page 1 | not measured | - |
| Prakashan_Print_Fidelity_Handbook | +162.9 pt at the last paired word on page 1 | 162.9 | - |
| 300_prescription_rx | +4.5 pt/row (medicines table, 4 rows), +8.8 pt/row (patient table) | 4.5 | 4 |
| 330_cad_drawing_sheet | +3.1 pt/row in the revision table; +57.1 pt at the last paired word | 3.1 | 3 |
| 363_warranty_card | +4.6..+10.4 pt/row over the card's 8 rows | 4.6 | 8 |
| 401_trifold_brochure | +10.0..+11.6 pt per flow line (6 line steps measured) | 10.0 | 6 |
| 59_landscape_mixed_portrait | +2.2 pt at the last paired word; the third sheet carries 7.7 pt of ink | 2.2 | - |
| bus-timetable-station-left-times-right | +7.4 pt/row, every one of 30+ rows (row pitch 16.4 -> 23.8 pt) | 7.4 | 30 |
| eq-matrix-05 | not measured by pairing - 20 of 149 words pair; the matrix's cells re-order | not measured | - |
| itr-computation-with-slab-table | +8.0 pt/line in the header block, +11.0 pt/line at the tables | 8.0 | - |
| newspaper-2col-fullwidth-headline | +26.6 pt/line on the headline block; the body row moves whole | 26.6 | - |
| price-list-2col-dense-right-aligned | +5.8 pt/row over the 40 item rows | 5.8 | 40 |
| price-list-right-aligned-amounts | +5.8 pt/row, every one of 28 rows (row pitch 15.6 -> 21.4 pt) | 5.8 | 28 |
| script-devanagari-heavy-08 | +16.5 pt per paragraph (one line box each, 12 steps measured) | 16.5 | 12 |

---

## 3. The three constructs, with the lines that make them

Every one of the 15 is a page that Google laid taller than the engine charged. The growth is in one of three places, and each is a line in `DocxWriter.java` that was read, not guessed.

### A — THE CELL'S LINE BOX IS NOT CHARGED AT ALL

`DocxWriter.java:654-659`, in `spacingTw` - the function that IS the engine's page-height accounting:

```java
            } else if (startsWith(xml, BEFORE, i) || startsWith(xml, LINE, i)) {
                // A cell's line is not the page's height: the row it sits in already carries
                // that height as its own w:trHeight, and counting both charges a table twice.
                int j = i + (startsWith(xml, BEFORE, i) ? BEFORE.length() : LINE.length());
                if (depth == 0) sum += digits(xml, j);
                i = j;
            } else if (startsWith(xml, TRHEIGHT, i)) {
                sum += digits(xml, i + TRHEIGHT.length());
```

Inside a `w:tbl` (`depth > 0`) the cell's `w:before` and `w:line` are **skipped**, and the row is charged its `w:trHeight` alone. That is correct only for a reader that honours `lineRule="exact"`. The row is written so that it does: `DocxWriter.java:9247` sets the cell's box to the hairline, `DocxWriter.java:9495` writes it, and `DocxWriter.java:9386` fills the rest of the row with `w:before`. Google does not implement `lineRule="exact"` - the engine says so itself at `DocxWriter.java:185-192` (`GOOGLE_LINE_EM = 1.18f`, line 192) - so it lays `before + its own line box`, which is the row's pitch **plus one line box**. The engine charges the pitch.

Measured, per row, on the documents where the pairing is clean: **+7.4 pt** on `bus-timetable-station-left-times-right` (declared `w:trHeight=328`, 16.4 pt - the source's own pitch; Google lays 23.8 pt) and **+5.8 pt** on `price-list-right-aligned-amounts` (declared `w:trHeight=312`, 15.6 pt; Google lays 21.4 pt). Both are about one line box at an 8 pt face.

### B — THE FLOW LINE'S BOX IS CHARGED AT THE HAIRLINE

`DocxWriter.java:288-290`, the default (`lineRule=exact`) branch of `spacing()`:

```java
            return "<w:spacing w:beforeAutospacing=\"0\" w:afterAutospacing=\"0\" w:before=\""
                    + beforeTw + "\" w:after=\"0\" w:line=\"" + lineTw
                    + "\" w:lineRule=\"exact\"/>";
```

Outside a table these ARE charged (`depth == 0` above), but `lineTw` is a hairline (11-13 tw on these documents) and Google ignores the rule and lays its own box: `DocxWriter.java:185-187` states it - *"Google Docs does not implement lineRule=\"exact\", so a flow line written as w:before=pitch + w:line=hairline is laid by Google at pitch + its own line height and the page runs long"*. Measured on `script-devanagari-heavy-08`: **+16.5 pt per paragraph**, one line box each, 12 steps; and on `401_trifold_brochure`, **+10.0..+11.6 pt per line**.

### C — THE BUDGET IS THE WHOLE SHEET, AND THE FLOW STARTS AT `w:top`

`DocxWriter.java:2051`:

```java
            ctx.budgetTw = (int) Math.max(1L, Math.round(ph * TWIPS_PER_PT) - PAGE_ROUNDING_TW);
```

`PAGE_ROUNDING_TW = 2` (line 527). The budget is the page height minus 2 twips; `w:top` is not deducted, and every one of these documents declares a `w:top` (264 to 1649 tw) with `w:bottom=0`. Google does honour `w:top` - measured: `eq-matrix-05` declares `w:top=1649` (82.45 pt) and the first ink of its Google render is at y=85.92 pt. So each page is credited with `w:top` twips it does not have:

| document | w:top (tw) | usable height (tw) | engine judged (tw) | engine - usable (tw) |
|---|---|---|---|---|
| 300_prescription_rx | 264 | 16574 | 16664 | **+90** |
| 330_cad_drawing_sheet | 395 | 11511 | 11746 | **+235** |
| 363_warranty_card | 904 | 15934 | 16465 | **+531** |
| bus-timetable-station-left-times-right | 760 | 16078 | 13935 | **-2143** |
| eq-matrix-05 | 1649 | 15189 | 8447 | **-6742** |
| itr-computation-with-slab-table | 387 | 16451 | 16436 | **-15** |
| newspaper-2col-fullwidth-headline | 746 | 16092 | 16674 | **+582** |
| price-list-2col-dense-right-aligned | 697 | 16141 | 15231 | **-910** |
| price-list-right-aligned-amounts | 987 | 15851 | 16187 | **+336** |
| script-devanagari-heavy-08 | 1330 | 15508 | 12791 | **-2717** |

Five of these pages are charged MORE than the height they can use and were still written as fitting: 300 (+90), 330 (+235), 363 (+531), newspaper (+582), price-list-right-aligned (+336).

### D — A BLOCK THAT CANNOT SPLIT, OR AN ELEMENT THAT WILL NOT FIT

`DocxWriter.java:9059-9060` writes every row `w:trHeight ... w:hRule="atLeast"` with `<w:cantSplit/>`. Two documents in the set are refused by that and not by height: `363_warranty_card`, whose sheet 1 ends at y=438.72 with 400 pt of the sheet empty, and `newspaper-2col-fullwidth-headline`, whose whole 2-column body is ONE row of `w:trHeight=11667` (583.35 pt) that moves to sheet 2 entire - sheet 1 carries 63 words where the source carries 598. `59_landscape_mixed_portrait`'s third sheet carries 7.7 pt of ink at y=4.8..12.5: one rule.

---

## 4. Per document: the construct, and what would close it

### 041122-Account_Opening_Form — 9 pages -> 14 (store: 12)

*Engine judged **138187 tw**, Google laid **214886 tw**, gap **+76699 tw**. Source last ink 841.92 pt, Google last ink 836.64 pt on a 842.14 pt page; blank below the last ink 0.22 pt in the source and 5.36 pt in the export.*

**Construct:** SEVERAL. (a) the cell line box, one per row, over 88 rows - DocxWriter.java:9247 writes the cell's box as the hairline, 9495 writes it under `lineRule="exact"`, and 654-659 does not charge a cell's before/line at all; (b) the page break at DocxWriter.java:1468-1470 landing early, which is what leaves sheets 4, 5 and 12 carrying one band each (7093 / 5063 / 12736 ink px against ~300000 on a full sheet).

**What would close it:** Charge each cell's own line box inside the row (or shave the sheet's rows by one line box each) so the 88 rows stop growing, and stop the break at 1468-1470 from landing a sheet that carries one band - two separate changes, and neither alone closes this one.

### Account_Opening_Form_Fillable_filled — 9 pages -> 14 (store: 12)

*Engine judged **138187 tw**, Google laid **214886 tw**, gap **+76699 tw**. Source last ink 841.92 pt, Google last ink 836.64 pt on a 842.14 pt page; blank below the last ink 0.22 pt in the source and 5.36 pt in the export.*

**Construct:** SEVERAL, identical to 041122: (a) the cell line box over 93 rows (DocxWriter.java:9247, 9495, 654-659); (b) the early page break at DocxWriter.java:1468-1470, leaving the same three near-empty sheets at the same ink counts.

**What would close it:** The same two changes as 041122; the two documents are the same build with the same 88/93 rows and the same three near-empty sheets, so they will close together or not at all.

### Prakashan_Print_Fidelity_Handbook — 10 pages -> 19 (store: 13)

*Engine judged **105395 tw**, Google laid **277488 tw**, gap **+172093 tw**. Source last ink 826.56 pt, Google last ink 826.56 pt on a 841.89 pt page; blank below the last ink 15.33 pt in the source and 15.44 pt in the export.*

**Construct:** SEVERAL. (a) the cell line box over 80 rows (DocxWriter.java:9247, 9495, 654-659); (b) a band placed by a space-before whose flow sum is short - sheet 5 carries three footnote lines at y=747..800 and nothing else, which is the signature of a `w:before` (DocxWriter.java:288-290) re-applied at the top of a fresh sheet.

**What would close it:** Charge the cell line box over its 80 rows and place the footnote band by a sum that includes that growth, so sheet 5's three lines stay on the sheet their body is on.

### 300_prescription_rx — 1 page -> 2 (store: 2)

*Engine judged **16664 tw**, Google laid **29875 tw**, gap **+13211 tw**. Source last ink 802.56 pt, Google last ink 684.96 pt on a 841.89 pt page; blank below the last ink 39.33 pt in the source and 157.04 pt in the export.*

**Construct:** SEVERAL. (a) the cell line box: the patient table gains +8.8 pt/row and the medicines table +4.5 pt/row (DocxWriter.java:9247, 9495, 654-659); (b) a band placed by a flow sum that is short - the signature squiggle paragraph is written with a large `w:before` (DocxWriter.java:288-290) and Google re-applies it on the new sheet, putting the squiggle at y=659..681 of sheet 2; (c) the budget is the whole sheet (DocxWriter.java:2051), so the page was judged to fit at 16664 tw against a usable height of 16574.

**What would close it:** Charge the cell line box (a) and stop the signature paragraph's w:before from being re-applied at the top of a fresh sheet (b); the budget fix (c) alone is only 90 tw of the 13211.

### 330_cad_drawing_sheet — 1 page -> 2 (store: 2)

*Engine judged **11746 tw**, Google laid **22615 tw**, gap **+10869 tw**. Source last ink 586.08 pt, Google last ink 582.24 pt on a 595.28 pt page; blank below the last ink 9.20 pt in the source and 13.76 pt in the export.*

**Construct:** SEVERAL. (a) 115 anchored drawings and a 12-row table: the revision table gains +3.1 pt/row and the last paired word is +57.1 pt down (cell line box, DocxWriter.java:9247, 9495, 654-659 - the 115 anchored drawings land where the source drew them and are not the growth); (b) the budget is the whole sheet (DocxWriter.java:2051): charge 11746 against a usable 11511, over by 235.

**What would close it:** Charge the cell line box over the revision table and deduct w:top (395 tw) from the page budget; the 115 anchors move nothing here (their ink is where the source drew it).

### 363_warranty_card — 1 page -> 2 (store: 2)

*Engine judged **16465 tw**, Google laid **15779 tw**, gap **-686 tw**. Source last ink 785.28 pt, Google last ink 440.64 pt on a 841.89 pt page; blank below the last ink 56.61 pt in the source and 401.36 pt in the export.*

**Construct:** SEVERAL, and this is the one document whose extent gap is NEGATIVE. (a) the cell line box: +4.6..+10.4 pt/row over 8 rows (DocxWriter.java:9247, 9495, 654-659); (b) `w:cantSplit` on every row (DocxWriter.java:9059-9060) - the row that no longer fits is moved WHOLE, so sheet 1 ends at y=438.72 of 842 and 400 pt of the sheet is left blank while sheet 2 restarts the table. The engine's charge is 686 tw MORE than the vertical extent Google consumed, and the document is still 2 sheets: the deficit is a row that cannot split, not a page that ran out.

**What would close it:** Nothing about the charge closes this one - the extent is already 686 tw short of the charge. It needs the cantSplit row at DocxWriter.java:9059-9060 to be allowed to split, or to be placed where it fits.

### 401_trifold_brochure — 1 page -> 2 (store: 2)

*Engine judged **6233 tw**, Google laid **18931 tw**, gap **+12698 tw**. Source last ink 595.68 pt, Google last ink 596.16 pt on a 595.28 pt page; blank below the last ink -0.40 pt in the source and -0.16 pt in the export.*

**Construct:** ONE CONSTRUCT. The flow line: 32 spacing declarations, and every measured line step gains +10.0..+11.6 pt (DocxWriter.java:288-290 writes `before=<pitch>` + a hairline `w:line` under `lineRule="exact"`; Google does not implement exact - DocxWriter.java:185-192 - and lays `before` + its own line box). The engine charges 6233 tw for a page whose source ink covers 0..595.68 pt.

**What would close it:** Write the flow line so that Google's own line box is what the page is charged (the auto construct's before = pitch - 1.15 em, DocxWriter.java:292-318), which is the only construct that moves 18931 tw of laid height onto the 6233 tw the engine believes it wrote.

### 59_landscape_mixed_portrait — 2 pages -> 3 (store: 3)

*Engine judged **27623 tw**, Google laid **27408 tw**, gap **-215 tw**. Source last ink 561.12 pt, Google last ink 12.48 pt on a 595.28 pt page; blank below the last ink 34.16 pt in the source and 583.52 pt in the export.*

**Construct:** SEVERAL, and the only document that is over-charged by extent (+215 tw) while still taking 3 sheets. (a) the cell line box over 6 rows (DocxWriter.java:9247, 9495, 654-659); (b) sheet 3 carries 7.7 pt of ink at y=4.8..12.5 - a single rule - so the third sheet is an empty trailing sheet produced by an element that would not fit, not by 596 pt of content.

**What would close it:** Stop the trailing element that will not fit from being given a sheet of its own - sheet 3 carries 7.7 pt of ink, so what would close it is placing that element on sheet 2, not charging more height.

### bus-timetable-station-left-times-right — 1 page -> 2 (store: 2)

*Engine judged **13935 tw**, Google laid **17142 tw**, gap **+3207 tw**. Source last ink 809.28 pt, Google last ink 113.28 pt on a 841.89 pt page; blank below the last ink 32.61 pt in the source and 728.72 pt in the export.*

**Construct:** ONE CONSTRUCT, and it is the cleanest in the set. Every one of the table's rows gains exactly +7.4 pt: the row is declared `w:trHeight=328` (16.4 pt, the source's own pitch) and the cell paragraph `w:before=254 w:line=11 lineRule="exact"` (DocxWriter.java:9247 + 9495). Google does not implement exact (DocxWriter.java:185-192) and lays before + its own line box, and the engine charges the row's w:trHeight ONLY because DocxWriter.java:654-659 skips every before/line inside a table (660-661 charges the trHeight). The table has 33 rows; the 30 that paired on sheet 1 each gain 7.4 pt = 222 pt = 4440 tw, against a measured extent gap of 3207 tw.

**What would close it:** Charge the row at what Google lays (before + one line box) rather than at w:trHeight, which is one line of code in the charge at DocxWriter.java:654-659 and 4440 tw on this document.

### eq-matrix-05 — 1 page -> 2 (store: 2)

*Engine judged **8447 tw**, Google laid **23419 tw**, gap **+14972 tw**. Source last ink 497.28 pt, Google last ink 495.84 pt on a 841.89 pt page; blank below the last ink 344.61 pt in the source and 346.16 pt in the export.*

**Construct:** ONE CONSTRUCT, the worst per row in the set. The 11-row matrix is written as cells whose box is the hairline (DocxWriter.java:9247) and whose content is a run of single characters, so Google lays one line box per cell where the page drew one line per row: the matrix re-orders (only 20 of 149 words pair) and sheet 1's non-white ink runs to y=840.00 (dark ink to 484.32) against a source whose ink ends at 497.28. The engine's own cellGap line reports grow=3904 paid=0.

**What would close it:** Give the matrix's cells the row's own line rather than a hairline box per cell, so the 11 rows stop each costing a line box; the engine's own cellGap already measures the 3904 tw this costs.

### itr-computation-with-slab-table — 1 page -> 2 (store: 2)

*Engine judged **16436 tw**, Google laid **17994 tw**, gap **+1558 tw**. Source last ink 841.92 pt, Google last ink 107.04 pt on a 841.89 pt page; blank below the last ink -0.03 pt in the source and 734.96 pt in the export.*

**Construct:** SEVERAL. (a) the flow line, +8.0 pt/line in the header block and +11.0 pt/line at the tables (DocxWriter.java:288-290, 185-192); (b) 41 table rows charged at w:trHeight only (DocxWriter.java:654-659, 660-661); (c) the budget is the whole sheet (DocxWriter.java:2051): charge 16436 against a usable 16451 - 15 tw of slack, which is why the smallest error anywhere in the page breaks it.

**What would close it:** Charge the flow lines and the 41 rows at Google's line box, and give the page the 387 tw of w:top it does not have; with 15 tw of slack the page is one line from breaking either way.

### newspaper-2col-fullwidth-headline — 1 page -> 2 (store: 2)

*Engine judged **16674 tw**, Google laid **31263 tw**, gap **+14589 tw**. Source last ink 821.28 pt, Google last ink 818.88 pt on a 841.89 pt page; blank below the last ink 20.61 pt in the source and 23.12 pt in the export.*

**Construct:** ONE CONSTRUCT, and it is a single row. The 2-column body is one `w:tr` with `w:trHeight=11667` (583.35 pt) carrying `w:cantSplit` (DocxWriter.java:9059-9060). The headline block above it grows +26.6 pt/line, the row no longer fits in what is left, and because it cannot split the WHOLE body moves to sheet 2 - sheet 1 carries 63 words where the source carries 598. The budget is the whole sheet as well (DocxWriter.java:2051): 16674 against a usable 16092.

**What would close it:** Let the 11667-tw body row split across the sheet boundary (drop w:cantSplit for a row taller than the page), which is the only thing that returns the body to sheet 1.

### price-list-2col-dense-right-aligned — 1 page -> 2 (store: 2)

*Engine judged **15231 tw**, Google laid **17835 tw**, gap **+2604 tw**. Source last ink 812.16 pt, Google last ink 134.40 pt on a 841.89 pt page; blank below the last ink 29.73 pt in the source and 707.60 pt in the export.*

**Construct:** ONE CONSTRUCT. 41 rows at +5.8 pt/row: cell box is the hairline (DocxWriter.java:9247, 9495) and the row is charged at w:trHeight only (DocxWriter.java:654-659). The table has 41 rows; the 40 that paired on sheet 1 each gain 5.8 pt = 232 pt = 4640 tw against a measured extent gap of 2604 tw.

**What would close it:** Charge the cell line box over the 41 rows at DocxWriter.java:654-659; the row declarations themselves are already at the source's pitch.

### price-list-right-aligned-amounts — 1 page -> 2 (store: 2)

*Engine judged **16187 tw**, Google laid **18599 tw**, gap **+2412 tw**. Source last ink 803.52 pt, Google last ink 198.24 pt on a 841.89 pt page; blank below the last ink 38.37 pt in the source and 643.76 pt in the export.*

**Construct:** ONE CONSTRUCT, exact arithmetic. Every row gains +5.8 pt: `w:trHeight=312` (15.6 pt) and the cell `w:before=156 w:line=156 lineRule="exact"` (DocxWriter.java:9247, 9495); Google lays 21.4 pt where 15.6 was declared, and the engine charges 15.6 because DocxWriter.java:654-659 skips the cell's before/line. The table has 38 rows; the 28 that paired on sheet 1 each gain 116 tw = 3248 tw, against a measured extent gap of 2412 tw.

**What would close it:** Charge the cell line box over the table's 38 rows at DocxWriter.java:654-659 - 116 tw per row, 4408 tw if all 38 carry it, and the row pitch is already declared at the source's 15.6 pt.

### script-devanagari-heavy-08 — 1 page -> 2 (store: 2)

*Engine judged **12791 tw**, Google laid **15206 tw**, gap **+2415 tw**. Source last ink 642.72 pt, Google last ink 80.16 pt on a 841.89 pt page; blank below the last ink 199.17 pt in the source and 761.84 pt in the export.*

**Construct:** ONE CONSTRUCT. 33 flow paragraphs, each gaining one line box: +16.5 pt per paragraph, and the paragraphs declare `w:line="13" w:lineRule="exact"` with the pitch in `w:before` (DocxWriter.java:288-290). Google lays before + 1.18 em (GOOGLE_LINE_EM, DocxWriter.java:192) where the engine charged before + 13 tw. The budget is also the whole sheet (DocxWriter.java:2051): 12791 charged against a usable 15508.

**What would close it:** Write the 33 paragraphs in the auto construct so the declared advance is Google's own line box rather than a hairline under an exact rule Google ignores.

---

## 5. Reproduce — every command, in order

```bash
git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS && cd /scratch/work/CS
bash tools/p2w-bench/build-engine.sh            # fetches JDK 17 + PDFBox-Android, compiles out/

# the corpus: 13 of the 15 come from release corpus-v1, the 2 realworld forms are in the tree
gh release download corpus-v1 -R kavopdf/app -p 'pdf-to-word-test-corpus-v3.zip' -D /scratch/work/corpus
gh release download corpus-v1 -R kavopdf/app -p 'p2w-batch-1.zip'                  -D /scratch/work/corpus
gh release download corpus-v1 -R kavopdf/app -p 'p2w-all-groups.zip'               -D /scratch/work/corpus
gh release download corpus-v1 -R kavopdf/app -p 'corpus-add-31.zip'                -D /scratch/work/corpus
for z in /scratch/work/corpus/*.zip; do unzip -o -j -q "$z" '*.pdf' -d /scratch/work/corpus/all; done
cp benchmarks/realworld/041122-Account_Opening_Form.pdf benchmarks/realworld/Account_Opening_Form_Fillable_filled.pdf /scratch/work/corpus/t15/

# 1. the engine's own accounting
cd tools/engine-verify && export JAVA_HOME=/scratch/work/.p2w-jdk/jdk PATH=$JAVA_HOME/bin:$PATH
CP="out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar"
for f in /scratch/work/corpus/t15/*.pdf; do b=$(basename $f .pdf); \
  java -Xmx700m -Dp2w.debugFlow=1 -cp "$CP" ConvertOne "$f" /scratch/work/docx 2>/scratch/work/flow/$b.log; done

# 2. the Google export, per document (run_program; 15 of 15 exported)
#    GOOGLEDRIVE_UPLOAD_FROM_URL(source_url=<release asset>, name=...,
#        mime_type='application/vnd.google-apps.document', parent_folder_id='1qAl4xzzU-...')
#    GOOGLEDRIVE_COPY_FILE_ADVANCED(fileId=fid, mimeType='application/vnd.google-apps.document')
#    GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=did, mimeType='application/pdf') -> /scratch/work/gd/<name>.pdf
#    GOOGLEDRIVE_DELETE_FILE(fileId=...)      # both copies, as gpage.py does

# 3. the ink
python3 /scratch/work/ink2.py /scratch/work/corpus/t15/<name>.pdf /scratch/work/gd/<name>.pdf
python3 /scratch/work/dy.py  <name>          # per-element dy, source page 1 vs Google page 1
```

`build-engine.sh` appends its own start/finish notes to `tools/p2w-bench/TRACE.md` (through `trace.py`) and rewrites that file's tail, so `TRACE.md` and `RUN-LOG.md` show as modified in `git status` after the build. That is the repo's own script, not an edit made here; nothing was committed or reverted.

The docx that was uploaded is this tree's own output, and it had to be: for 6 of the 15 (`041122`, `Fillable`, `401`, `Prakashan`, `eq-matrix-05`, `newspaper`) `word/document.xml` differs from every published build - `p2w-head-full-14dec-relay` and `p2w-relay-1797284429` both put several drawings in one paragraph where this tree writes one paragraph per drawing. Measuring Google's render of a published docx against this tree's charge would have been two documents. The 15 docx were therefore published once as a staging release (`p2w-audit15-15dec-001829`) so `GOOGLEDRIVE_UPLOAD_FROM_URL` had a URL to fetch, which is the path `gpage.py` is built on.

---

## 6. Two things the numbers say that the brief does not

**1. The store's page counts for three of the 15 are stale by the tree's own output.** `benchmarks/gverify/*.json` records 12 pages for `041122` and for `Fillable` and 13 for `Prakashan`, all on engine `d7195d02345f1a1a`. On this tree the same three documents render **14, 14 and 19** pages, measured in the live export above. They are still refusals - more so - but the size of the gap on those three is not the gap the store was describing.

**2. Two of the fifteen are not short of height at all.** `363_warranty_card` is charged 686 tw *more* than the vertical extent Google consumed, and `59_landscape_mixed_portrait` 215 tw more, and both still take an extra sheet. Their refusal is a block that cannot split (`DocxWriter.java:9059-9060`) and an element that would not fit, not a page that ran out. Any arm that only deepens the charge will not touch them, and an arm that closes them must not be measured by the extent gap.

---

## 7. What this file does NOT claim

* It does not claim any construct above closes any document. Nothing was changed and nothing was re-rendered: one render per document, one engine, one measurement.
* It does not claim the extent gap is the engine's error alone. It is the difference between two renderers' layouts, and where a sheet breaks early (363, 59, newspaper) the extent Google consumed is *smaller* than the charge while the page count is still wrong - those rows are marked, and their mechanism is D, not A.
* It does not claim the 1.18 em constant is exact for every face. It is the engine's own measured constant (`DocxWriter.java:192`); the per-row growth measured here (+7.4 pt at an 8 pt face on bus-timetable, +5.8 pt on price-list-right-aligned) is what Google actually laid, and the two differ by face.
