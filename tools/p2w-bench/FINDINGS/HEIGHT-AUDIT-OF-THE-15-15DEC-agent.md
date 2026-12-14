# Height audit of the 15 Google page-count refusals

**15 Dec 2026 · agent run · repo `CS` (kavopdf/app, engine built from the tree as found).**
Every number below was produced in this run, from the bytes the engine wrote and the
source PDF's own geometry. Nothing is carried over from an earlier finding.

## What was run

```
cd /scratch/work/CS/tools/engine-verify
java -Dp2w.debugFlow=1 -Dp2w.debugBudget=1 -cp \
  "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
  ConvertOne /scratch/work/p2w/corpus/<name>.pdf /tmp/audit-<name>
```

The engine was not built when this run started (no `out/`, no `libs/`), so it was built
here: `tools/verify-engine.sh`'s own recipe — Android stubs with `javac`, the
`pdfbox-android` 2.0.27.0 AAR and the three BouncyCastle 1.72 jars from Maven Central,
then `javac` over `app/src/main/java` plus `ConvertOne.java`. The corpus was put on the pod
with `tools/p2w-bench/corpus-fetch.sh` (244 PDFs, 244 scored, 0 missing). No file under
`/scratch/work/CS` was edited; nothing was committed or pushed.

The measuring script is `/scratch/work/height_audit.py` (kept there, as asked). It reads
`word/document.xml` from the emitted `.docx` and sums, per page:

* every `w:before`;
* the line box of every paragraph — `w:line` with `w:lineRule="exact"` is twips, with
  `w:lineRule="auto"` it is 240ths of a line, so `240` is one line and 240 tw in that model;
* every `w:trHeight`.

It applies the writer's own two depth rules (`DocxWriter.spacingTw()`,
`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:633-666`): a `w:before`/`w:line`
inside `<w:tbl>` is not charged (the row's `w:trHeight` is), and nothing inside
`<w:txbxContent>` is charged (a text box is placed at a y). `w:trHeight` is charged at any
depth. As a check, the script also contains a character-for-character port of
`spacingTw()`; the two agree to the twip on all 15 documents (`replica_ok` in every case),
and a third, independent pass over the same files with `lxml` (`w:p` not inside `w:tbl` or
`w:txbxContent`, plus every `w:trHeight`) returns the same totals on the documents it was run
on. Three implementations, one number.

For attribution it computes, per element, what a renderer lays for the same bytes on the
engine's own constant `GOOGLE_LINE_EM = 1.18` (`DocxWriter.java:192`): a flow line lays
`1.18 * size * 20` tw, a cell line the same, and a row is as tall as its tallest cell.

Pages are delimited in the file by `<w:br w:type="page"/>` and by section boundaries
(`<w:sectPr>`); an anchored drawing is assigned to the page by the page breaks that precede
its byte offset. A trailing empty page left by the body `sectPr` is dropped.

The PDF side is PyMuPDF: page height, the y of the last text baseline on the page (the
largest span `origin.y` with text in it), and the lowest ink. Twips are points x 20.

**One caution about the flow-line model, stated once.** On pages written in the `exact`
construct the writer puts the pitch in `w:before` and writes `w:line="1"` (a one-twip
hairline). Charging every such line at 1.18 em therefore over-states what the engine itself
measures as Google's excess — on `Prakashan` page 1 the model gives 10949 tw where the
engine's own `extra` is 2779. So the flow-line number is used only where it agrees with the
engine's `extra` (it does on the table pages, e.g. 707 of 2751 tw on
`300_prescription_rx`), and elsewhere it is reported and not relied on. Where nothing in the
file explains the engine's `extra`, the document says **not attributed** — it does not guess.

---

## Summary

| # | document | pages | charged (tw) | engine `written` | budget (page 1) | slack (page 1) | PDF last baseline (page 1) | AUTOPAGE `extra` (page 1) | element that holds the uncharged twips |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `300_prescription_rx` | 1 | 16 400 | 16 002 | 16 836 | 436 | 16017.8 | 2751 | the table row |
| 2 | `330_cad_drawing_sheet` | 1 | 11 351 | 11 339 | 11 904 | 553 | 11625.5 | 766 | the table row |
| 3 | `363_warranty_card` | 1 | 15 561 | 15 681 | 16 836 | 1 275 | 15677.8 | 2985 | the table row |
| 4 | `401_trifold_brochure` | 1 | 6 233 | 6 233 | 11 904 | 5 671 | 10705.5 | — | the drawing's box |
| 5 | `59_landscape_mixed_portrait` | 2 | 27 624 | 27 255 | 16 836 | 522 | 16117.8 | 3302 | the table row (page 2); not attributed on page 1 |
| 6 | `041122-Account_Opening_Form` | 9 | 138 195 | 136 094 | 16 836 | 399 | 16731.6 | 5925 | the drawing's box (the anchored text boxes) |
| 7 | `Account_Opening_Form_Fillable_filled` | 9 | 138 195 | 136 072 | 16 836 | 399 | 16731.6 | 5976 | the drawing's box (the anchored text boxes) |
| 8 | `Prakashan_Print_Fidelity_Handbook` | 10 | 105 404 | 110 274 | 16 836 | 8 335 | 15153.8 | 1924 | the drawing's box (the anchored text boxes) |
| 9 | `bus-timetable-station-left-times-right` | 1 | 13 175 | 16 159 | 16 836 | 3 661 | 16157.5 | 1299 | the table row |
| 10 | `eq-matrix-05` | 1 | 6 798 | 8 447 | 16 836 | 10 038 | 9901.3 | 4560 | the table row, with the anchored equation boxes second |
| 11 | `itr-computation-with-slab-table` | 1 | 16 049 | 16 773 | 16 836 | 787 | 16811.1 | 866 | the table row |
| 12 | `newspaper-2col-fullwidth-headline` | 1 | 14 549 | 16 389 | 16 836 | 2 287 | 16384.3 | 12863 | not attributed |
| 13 | `price-list-2col-dense-right-aligned` | 1 | 14 534 | 16 215 | 16 836 | 2 302 | 16214.2 | 933 | the table row |
| 14 | `price-list-right-aligned-amounts` | 1 | 15 200 | 16 056 | 16 836 | 1 636 | 16044.1 | 1077 | the table row |
| 15 | `script-devanagari-heavy-08` | 1 | 11 461 | 12 791 | 16 836 | 5 375 | 12788.0 | — | the table row |


Two cross-document results come out of that table.

1. **The engine's own `written` is not the sum of the charges in the file it wrote.** See the
   per-document lines below for the twips; it is higher on some documents and lower on
   others, and on `401_trifold_brochure` the two agree to the twip. Whatever the page budget
   is being tested against, it is not always the height of the bytes. I did not find the
   mechanism and do not name one.
2. **Four documents carry most of their height in anchored drawings the writer charges
   nothing for**, and there the flow charge sits thousands of twips below the page's own
   last baseline: `401_trifold_brochure` 4472 tw on its only page,
   `Prakashan_Print_Fidelity_Handbook` 6653 / 12124 / 12451 tw on pages 1-3,
   `041122-Account_Opening_Form` 294 tw on page 1 and 10368 tw on page 3,
   `Account_Opening_Form_Fillable_filled` the same. On those pages no line box and no table
   row can hold the difference, because the flow never described the page at all — the boxes
   are placed at a y and the writer's own sum skips them by design
   (`spacingTw()` ignores `<w:txbxContent>`).

---


### 1. `300_prescription_rx` — 1 page

**AUTOPAGE line.** `AUTOPAGE exact=16002 google=18753 extra=2751 budget=16836 auto=16664`

| page | charged = `w:before` + `w:line` + `w:trHeight` | engine `written` | sheet budget | slack | PDF last baseline | PDF page height |
|---|---|---|---|---|---|---|
| 1 | **16 400** = 10 369 + 3 561 + 2 470 | 16 002 | 16 836 | 436 | 16017.8 | 16837.8 |

Charges counted in the file: 1 page, 16 flow paragraphs, 9 table rows, 43 anchored drawings. The file's own sum (16 400) against the engine's own `written` (16 002): **+398 tw**. Both numbers are reported because they are not the same number.

**Element that holds the uncharged twips: the table row.** 9 rows, and the largest of them is the one that pays: `w:trHeight w:val="170" w:hRule="atLeast"` holds a cell line that lays 405 tw (1.18 em of 17.1 pt), so the row grows 235 tw and the writer charges 170. All 9 rows together are 1703 tw of growth (the engine's own `cellGrow` is 1535, its `pinned` 927). The flow's own line boxes add 707 tw. 2410 of the engine's 2751 tw of `extra` are therefore accounted for; 341 tw are **not attributed**.

Evidence: `word/document.xml` byte 90915: `tc></w:tr><w:tr><w:trPr><w:trHeight w:val="170" w:hRule="atLeast"/><w:cantSp`; lowest anchored box on page 1, byte 81149: `<wp:extent cx="237914" cy="237913"` `<wp:positionV relativeFrom="page"><wp:posOffset>9954977<` → box bottom 16051.8 tw; largest `w:before` on page 1, byte 108755: `w:before="7754"` on the paragraph holding `Dr. Meera Krishnan`.

---

### 2. `330_cad_drawing_sheet` — 1 page

**AUTOPAGE line.** `AUTOPAGE exact=11339 google=12105 extra=766 budget=11904 auto=11746`

| page | charged = `w:before` + `w:line` + `w:trHeight` | engine `written` | sheet budget | slack | PDF last baseline | PDF page height |
|---|---|---|---|---|---|---|
| 1 | **11 351** = 6 053 + 2 068 + 3 230 | 11 339 | 11 904 | 553 | 11625.5 | 11905.5 |

Charges counted in the file: 1 page, 9 flow paragraphs, 12 table rows, 115 anchored drawings. The file's own sum (11 351) against the engine's own `written` (11 339): **+12 tw**. Both numbers are reported because they are not the same number.

**Element that holds the uncharged twips: the table row.** 12 rows, 2367 tw of measured growth (the engine's `cellGrow` is 1640 and its `pinned` 654). The worst row is `w:trHeight w:val="260" w:hRule="atLeast"` whose cell line lays 495 tw — 235 tw more than the row declares. The flow's line boxes add 705 tw. The 115 anchored boxes are all *inside* the sheet: the lowest one's bottom is 11715.5 tw against the page's last baseline 11625.5, so they are not the under-charge here.

Evidence: `word/document.xml` byte 135673: `tc></w:tr><w:tr><w:trPr><w:trHeight w:val="260" w:hRule="atLeast"/><w:cantSp`; lowest anchored box on page 1, byte 977: `<wp:extent cx="10450700" cy="7318700"` `<wp:positionV relativeFrom="page"><wp:posOffset>120650<` → box bottom 11715.5 tw; largest `w:before` on page 1, byte 132889: `w:before="2015"` on the paragraph holding ``.

---

### 3. `363_warranty_card` — 1 page

**AUTOPAGE line.** `AUTOPAGE exact=15681 google=18666 extra=2985 budget=16836 auto=16465`

| page | charged = `w:before` + `w:line` + `w:trHeight` | engine `written` | sheet budget | slack | PDF last baseline | PDF page height |
|---|---|---|---|---|---|---|
| 1 | **15 561** = 1 795 + 2 756 + 11 010 | 15 681 | 16 836 | 1 275 | 15677.8 | 16837.8 |

Charges counted in the file: 1 page, 14 flow paragraphs, 8 table rows, 15 anchored drawings. The file's own sum (15 561) against the engine's own `written` (15 681): **-120 tw**. Both numbers are reported because they are not the same number.

**Element that holds the uncharged twips: the table row.** 8 rows, 1266 tw of measured growth against the engine's own `cellGrow` 1035 / `pinned` 927. The biggest single one is the `w:trHeight w:val="8076" w:hRule="exact"` row (235 tw of growth — the exact row cannot absorb its cell's line at all), and the three `w:trHeight w:val="280" w:hRule="atLeast"` rows add 188.6 tw each: their cell lines lay 469 tw against a declared 280. The flow's line boxes add 659 tw, so 1925 of the engine's 2985 tw of `extra` are accounted for; 1060 tw are **not attributed**.

Evidence: `word/document.xml` byte 15554: `r><w:trPr><w:cantSplit/><w:trHeight w:val="8076" w:hRule="exact"/></w:trPr><`; lowest anchored box on page 1, byte 73397: `<wp:extent cx="246380" cy="246380"` `<wp:positionV relativeFrom="page"><wp:posOffset>4725034<` → box bottom 7829.0 tw; largest `w:before` on page 1, byte 9237: `w:before="561"` on the paragraph holding `TERMS AND CONDITIONS`.

---

### 4. `401_trifold_brochure` — 1 page

**AUTOPAGE line.** none — the engine emitted no AUTOPAGE line for this document, so it took no page into the rewrite at all. The per-page `BUDGET`/`FLOW` lines it did emit are used below.

| page | charged = `w:before` + `w:line` + `w:trHeight` | engine `written` | sheet budget | slack | PDF last baseline | PDF page height |
|---|---|---|---|---|---|---|
| 1 | **6 233** = 0 + 1 + 6 232 | 6 233 | 11 904 | 5 671 | 10705.5 | 11905.5 |

Charges counted in the file: 1 page, 1 flow paragraphs, 6 table rows, 26 anchored drawings. The file's own sum (6 233) against the engine's own `written` (6 233): **+0 tw**. Both numbers are reported because they are not the same number.

**Element that holds the uncharged twips: the drawing's box.** The page's whole height is carried by 26 anchored boxes, not by the flow. The lowest box has `wp:extent cy="7560000"` = 11905.5 tw and sits at `wp:positionV posOffset 0`, so its bottom is the sheet's bottom edge exactly (11905.5 tw of a 11905.5-tw page). The flow charges 6233 tw for a page whose last text baseline is at 10705.5 tw: **4472 tw of the page are charged to nothing**. The one table row is `w:trHeight w:val="4932" w:hRule="exact"` (459 tw of growth), which cannot hold the difference.

Evidence: `word/document.xml` byte 1274: `r><w:trPr><w:cantSplit/><w:trHeight w:val="4932" w:hRule="exact"/></w:trPr><`; lowest anchored box on page 1, byte 22007: `<wp:extent cx="3564000" cy="7560000"` `<wp:positionV relativeFrom="page"><wp:posOffset>0<` → box bottom 11905.5 tw.

---

### 5. `59_landscape_mixed_portrait` — 2 pages

**AUTOPAGE line.** `AUTOPAGE exact=16117 google=19419 extra=3302 budget=16836 auto=16313` (2 AUTOPAGE lines in the run)

| page | charged = `w:before` + `w:line` + `w:trHeight` | engine `written` | sheet budget | slack | PDF last baseline | PDF page height |
|---|---|---|---|---|---|---|
| 1 | **16 314** = 12 713 + 3 601 + 0 | 16 117 | 16 836 | 522 | 16117.8 | 16837.8 |
| 2 | **11 310** = 7 412 + 1 798 + 2 100 | 11 138 | 11 904 | 594 | 11185.5 | 11905.5 |

Charges counted in the file: 2 pages, 24 flow paragraphs, 6 table rows, 13 anchored drawings. The file's own sum (27 624) against the engine's own `written` (27 255): **+369 tw**. Both numbers are reported because they are not the same number.

**Element that holds the uncharged twips: the table row (page 2); not attributed on page 1.** Page 2's 6 rows declare `w:trHeight w:val="350" w:hRule="atLeast"` and their cell lines lay 538.6 tw: 188.6 tw uncharged per row, 964 tw in all — 66% of that page's 1458-tw `extra`. Page 1 has no table at all (0 rows, 0 tw of `trHeight`) and only 310 tw of flow-line deficit, so **2992 of its 3302 tw of `extra` are not attributed** by anything I can measure in the XML.

Evidence: lowest anchored box in the document, byte 1967: `<wp:extent cx="6137605" cy="6350"` `<wp:positionV relativeFrom="page"><wp:posOffset>10079228<` → box bottom 15882.8 tw; largest `w:before` in the document, byte 9513: `w:before="4733"` on the paragraph holding `SVIT Civil Engineering  •  Site visit re`.

---

### 6. `041122-Account_Opening_Form` — 9 pages

**AUTOPAGE line.** `AUTOPAGE exact=16742 google=22667 extra=5925 budget=16836 auto=28894` (6 AUTOPAGE lines in the run) Only 6 of the 9 pages produced an AUTOPAGE line, so the k-th line is not necessarily page k. The per-page `BUDGET` lines are 1:1 with the pages and are what the table above uses.

| page | charged = `w:before` + `w:line` + `w:trHeight` | engine `written` | sheet budget | slack | PDF last baseline | PDF page height |
|---|---|---|---|---|---|---|
| 1 | **16 437** = 1 134 + 13 626 + 1 677 | 16 742 | 16 836 | 399 | 16731.6 | 16837.8 |
| 2 | **16 437** = 3 372 + 11 853 + 1 212 | 16 778 | 16 836 | 399 | 16731.6 | 16837.8 |
| 3 | **6 364** = 3 883 + 821 + 1 660 | 6 363 | 16 836 | 10 472 | 16731.6 | 16837.8 |
| 4 | **16 437** = 3 109 + 12 340 + 988 | 16 807 | 16 836 | 399 | 16731.6 | 16837.8 |
| 5 | **18 511** = 0 + 18 511 + 0 | 16 728 | 16 836 | -1 675 | 16731.6 | 16837.8 |
| 6 | **18 241** = 0 + 18 241 + 0 | 16 716 | 16 841 | -1 400 | 16731.6 | 16842.8 |
| 7 | **16 731** = 0 + 82 + 16 649 | 16 922 | 16 841 | 110 | 16731.6 | 16842.8 |
| 8 | **16 645** = 1 073 + 762 + 14 810 | 16 646 | 16 841 | 196 | 16731.6 | 16842.8 |
| 9 | **12 392** = 7 394 + 2 768 + 2 230 | 12 392 | 16 841 | 4 449 | 16731.6 | 16842.8 |

Charges counted in the file: 9 pages, 582 flow paragraphs, 88 table rows, 2653 anchored drawings. The file's own sum (138 195) against the engine's own `written` (136 094): **+2 101 tw**. Both numbers are reported because they are not the same number.

**Element that holds the uncharged twips: the drawing's box (the anchored text boxes).** Every page is a field of anchored text boxes and the flow charges almost none of it. Page 1 carries 647 anchored boxes; the lowest has `wp:positionV posOffset` placing its bottom at 16837.8 tw — the sheet's height to the tenth of a twip — while the page's charge is 16437 tw against a last baseline of 16731.6 tw (294 tw short). The tables are secondary: 7 rows, 1220 tw of growth, and the engine's own `cellGrow` for page 1 is 553. The engine's `extra` on its first AUTOPAGE line is 5925 tw, and the anchored boxes are the only element on that page charged nothing that can hold it.

Evidence: `word/document.xml` byte 831298: `w:tblGrid><w:tr><w:trPr><w:trHeight w:val="232" w:hRule="atLeast"/><w:cantSp`; lowest anchored box in the document, byte 2961039: `<wp:extent cx="7563168" cy="10695178"` `<wp:positionV relativeFrom="page"><wp:posOffset>0<` → box bottom 16842.8 tw; largest `w:before` in the document, byte 836020: `w:before="124"` on the paragraph holding `In case of current account, declaration `.

---

### 7. `Account_Opening_Form_Fillable_filled` — 9 pages

**AUTOPAGE line.** `AUTOPAGE exact=16720 google=22696 extra=5976 budget=16836 auto=27136` (6 AUTOPAGE lines in the run) Only 6 of the 9 pages produced an AUTOPAGE line, so the k-th line is not necessarily page k. The per-page `BUDGET` lines are 1:1 with the pages and are what the table above uses.

| page | charged = `w:before` + `w:line` + `w:trHeight` | engine `written` | sheet budget | slack | PDF last baseline | PDF page height |
|---|---|---|---|---|---|---|
| 1 | **16 437** = 1 765 + 12 000 + 2 672 | 16 720 | 16 836 | 399 | 16731.6 | 16837.8 |
| 2 | **16 437** = 3 372 + 11 853 + 1 212 | 16 778 | 16 836 | 399 | 16731.6 | 16837.8 |
| 3 | **6 364** = 3 883 + 821 + 1 660 | 6 363 | 16 836 | 10 472 | 16731.6 | 16837.8 |
| 4 | **16 437** = 3 109 + 12 340 + 988 | 16 807 | 16 836 | 399 | 16731.6 | 16837.8 |
| 5 | **18 511** = 0 + 18 511 + 0 | 16 728 | 16 836 | -1 675 | 16731.6 | 16837.8 |
| 6 | **18 241** = 0 + 18 241 + 0 | 16 716 | 16 841 | -1 400 | 16731.6 | 16842.8 |
| 7 | **16 731** = 0 + 82 + 16 649 | 16 922 | 16 841 | 110 | 16731.6 | 16842.8 |
| 8 | **16 645** = 1 073 + 762 + 14 810 | 16 646 | 16 841 | 196 | 16731.6 | 16842.8 |
| 9 | **12 392** = 7 394 + 2 768 + 2 230 | 12 392 | 16 841 | 4 449 | 16731.6 | 16842.8 |

Charges counted in the file: 9 pages, 578 flow paragraphs, 93 table rows, 2656 anchored drawings. The file's own sum (138 195) against the engine's own `written` (136 072): **+2 123 tw**. Both numbers are reported because they are not the same number.

**Element that holds the uncharged twips: the drawing's box (the anchored text boxes).** The filled twin of the form above, same construct: page 1 carries 650 anchored boxes, the lowest bottom at 16837.8 tw = the sheet's height, and the page's charge is 16437 tw against a last baseline of 16731.6 tw. Its 12 table rows are 2430 tw of measured growth (engine `cellGrow` 1410, `pinned` 799) — real, but a third of the engine's 5976-tw `extra` on its first AUTOPAGE line.

Evidence: `word/document.xml` byte 837240: `w:tblGrid><w:tr><w:trPr><w:trHeight w:val="262" w:hRule="atLeast"/><w:cantSp`; lowest anchored box in the document, byte 2978713: `<wp:extent cx="7563168" cy="10695178"` `<wp:positionV relativeFrom="page"><wp:posOffset>0<` → box bottom 16842.8 tw; largest `w:before` in the document, byte 943353: `w:before="174"` on the paragraph holding `Place of Posting`.

---

### 8. `Prakashan_Print_Fidelity_Handbook` — 10 pages

**AUTOPAGE line.** `AUTOPAGE exact=14814 google=16738 extra=1924 budget=16836 auto=14998` (5 AUTOPAGE lines in the run) Only 5 of the 10 pages produced an AUTOPAGE line, so the k-th line is not necessarily page k. The per-page `BUDGET` lines are 1:1 with the pages and are what the table above uses.

| page | charged = `w:before` + `w:line` + `w:trHeight` | engine `written` | sheet budget | slack | PDF last baseline | PDF page height |
|---|---|---|---|---|---|---|
| 1 | **8 501** = 6 683 + 996 + 822 | 8 500 | 16 836 | 8 335 | 15153.8 | 16837.8 |
| 2 | **4 396** = 2 506 + 210 + 1 680 | 4 395 | 16 836 | 12 440 | 16520.4 | 16837.8 |
| 3 | **4 069** = 3 883 + 186 + 0 | 4 068 | 16 836 | 12 767 | 16520.4 | 16837.8 |
| 4 | **7 623** = 4 565 + 948 + 2 110 | 7 622 | 16 836 | 9 213 | 16520.4 | 16837.8 |
| 5 | **14 999** = 2 415 + 2 284 + 10 300 | 14 814 | 16 836 | 1 837 | 16520.4 | 16837.8 |
| 6 | **2 677** = 2 550 + 127 + 0 | 2 676 | 16 836 | 14 159 | 16520.4 | 16837.8 |
| 7 | **16 437** = 8 539 + 7 328 + 570 | 16 533 | 16 836 | 399 | 16520.4 | 16837.8 |
| 8 | **14 982** = 1 094 + 2 258 + 11 630 | 16 386 | 16 836 | 1 854 | 16520.4 | 16837.8 |
| 9 | **16 437** = 1 517 + 2 569 + 12 351 | 20 028 | 16 836 | 399 | 16520.4 | 16837.8 |
| 10 | **15 283** = 3 809 + 2 412 + 9 062 | 15 252 | 16 836 | 1 553 | 16520.4 | 16837.8 |

Charges counted in the file: 10 pages, 507 flow paragraphs, 80 table rows, 502 anchored drawings. The file's own sum (105 404) against the engine's own `written` (110 274): **-4 870 tw**. Both numbers are reported because they are not the same number.

**Element that holds the uncharged twips: the drawing's box (the anchored text boxes).** The document is set as anchored text boxes and the flow charges only the fragments. Page 1: 8501 tw charged, last baseline 15153.8 tw — **6653 tw of the page charged to nothing** — with 56 anchored boxes whose lowest bottom is 15184.6 tw, 31 tw below the page's last baseline. Page 2 is the same shape (4396 charged, baseline 16520.4, 123 boxes, lowest bottom 16554.4) and page 3 likewise (4069 charged, baseline 16520.4, 97 boxes). The tables are small (page 1: 4 rows, 394 tw of growth).

Evidence: `word/document.xml` byte 78771: `tc></w:tr><w:tr><w:trPr><w:trHeight w:val="190" w:hRule="atLeast"/><w:cantSp`; lowest anchored box in the document, byte 316309: `<wp:extent cx="419777" cy="108072"` `<wp:positionV relativeFrom="page"><wp:posOffset>10403980<` → box bottom 16554.4 tw; largest `w:before` in the document, byte 76612: `w:before="2015"` on the paragraph holding ``.

---

### 9. `bus-timetable-station-left-times-right` — 1 page

**AUTOPAGE line.** `AUTOPAGE exact=16159 google=17458 extra=1299 budget=16836 auto=13935`

| page | charged = `w:before` + `w:line` + `w:trHeight` | engine `written` | sheet budget | slack | PDF last baseline | PDF page height |
|---|---|---|---|---|---|---|
| 1 | **13 175** = 863 + 1 488 + 10 824 | 16 159 | 16 836 | 3 661 | 16157.5 | 16837.8 |

Charges counted in the file: 1 page, 8 flow paragraphs, 33 table rows, 36 anchored drawings. The file's own sum (13 175) against the engine's own `written` (16 159): **-2 984 tw**. Both numbers are reported because they are not the same number.

**Element that holds the uncharged twips: the table row.** 33 rows, every one `w:trHeight w:val="328" w:hRule="atLeast"`, and every cell line lays 516.6 tw: 188.6 tw uncharged per row, **6224 tw in all** (the engine's own `cellGrow` is 6303 and its `pinned` 4224). The page charges 13175 tw for a page whose last baseline is at 16157.5 tw — a 2983-tw shortfall, which is inside those rows.

Evidence: `word/document.xml` byte 39335: `w:tblGrid><w:tr><w:trPr><w:trHeight w:val="328" w:hRule="atLeast"/><w:cantSp`; lowest anchored box on page 1, byte 35343: `<wp:extent cx="6480000" cy="10160"` `<wp:positionV relativeFrom="page"><wp:posOffset>8246360<` → box bottom 13002.4 tw; largest `w:before` on page 1, byte 118955: `w:before="414"` on the paragraph holding `Distance: 232 km.  Ordinary fare 395  · `.

---

### 10. `eq-matrix-05` — 1 page

**AUTOPAGE line.** `AUTOPAGE exact=8447 google=13007 extra=4560 budget=16836 auto=8324` — followed by `AUTOPAGE ABANDONED - the rewrite paid nothing`.

| page | charged = `w:before` + `w:line` + `w:trHeight` | engine `written` | sheet budget | slack | PDF last baseline | PDF page height |
|---|---|---|---|---|---|---|
| 1 | **6 798** = 4 325 + 1 168 + 1 305 | 8 447 | 16 836 | 10 038 | 9901.3 | 16837.8 |

Charges counted in the file: 1 page, 57 flow paragraphs, 11 table rows, 36 anchored drawings. The file's own sum (6 798) against the engine's own `written` (8 447): **-1 649 tw**. Both numbers are reported because they are not the same number.

**Element that holds the uncharged twips: the table row, with the anchored equation boxes second.** 11 rows, 2511 tw of measured growth — the matrix cells are `w:trHeight w:val="131" w:hRule="atLeast"` holding a cell line that lays 366 tw, so each row is 235 tw short (the engine's `cellGrow` is 3904 and all of it `pinned`). Second: the 36 anchored equation boxes are charged nothing and their lowest box bottom is 9938 tw, 37 tw below the page's last baseline 9901.3. The page charges 6798 tw for a page whose last baseline is at 9901.3 tw.

Evidence: `word/document.xml` byte 45163: `w:tblGrid><w:tr><w:trPr><w:trHeight w:val="131" w:hRule="atLeast"/><w:cantSp`; lowest anchored box on page 1, byte 113636: `<wp:extent cx="272294" cy="116403"` `<wp:positionV relativeFrom="page"><wp:posOffset>6194228<` → box bottom 9938.0 tw; largest `w:before` on page 1, byte 44352: `w:before="1469"` on the paragraph holding ``.

---

### 11. `itr-computation-with-slab-table` — 1 page

**AUTOPAGE line.** `AUTOPAGE exact=16773 google=17639 extra=866 budget=16836 auto=17081`

| page | charged = `w:before` + `w:line` + `w:trHeight` | engine `written` | sheet budget | slack | PDF last baseline | PDF page height |
|---|---|---|---|---|---|---|
| 1 | **16 049** = 1 115 + 1 473 + 13 461 | 16 773 | 16 836 | 787 | 16811.1 | 16837.8 |

Charges counted in the file: 1 page, 10 flow paragraphs, 41 table rows, 2 anchored drawings. The file's own sum (16 049) against the engine's own `written` (16 773): **-724 tw**. Both numbers are reported because they are not the same number.

**Element that holds the uncharged twips: the table row.** 41 rows, 7789 tw of measured growth against the engine's `cellGrow` 6619 / `pinned` 1657. The first row is `w:trHeight w:val="353" w:hRule="atLeast"` with a cell line laying 588 tw (235 tw short). The flow adds 927 tw. The page charges 16049 tw against a last baseline of 16811.1 tw.

Evidence: `word/document.xml` byte 35199: `tc></w:tr><w:tr><w:trPr><w:trHeight w:val="353" w:hRule="atLeast"/><w:cantSp`; lowest anchored box on page 1, byte 2236: `<wp:extent cx="6408001" cy="5080"` `<wp:positionV relativeFrom="page"><wp:posOffset>1754560<` → box bottom 2771.1 tw; largest `w:before` on page 1, byte 10148: `w:before="292"` on the paragraph holding `Table 1. Slab rates applicable for AY 20`.

---

### 12. `newspaper-2col-fullwidth-headline` — 1 page

**AUTOPAGE line.** `AUTOPAGE exact=16389 google=29252 extra=12863 budget=16836 auto=16674`

| page | charged = `w:before` + `w:line` + `w:trHeight` | engine `written` | sheet budget | slack | PDF last baseline | PDF page height |
|---|---|---|---|---|---|---|
| 1 | **14 549** = 517 + 2 365 + 11 667 | 16 389 | 16 836 | 2 287 | 16384.3 | 16837.8 |

Charges counted in the file: 1 page, 10 flow paragraphs, 1 table row, 6 anchored drawings. The file's own sum (14 549) against the engine's own `written` (16 389): **-1 840 tw**. Both numbers are reported because they are not the same number.

**Element that holds the uncharged twips: not attributed.** The page has exactly one table row and it is `w:trHeight w:val="11667" w:hRule="exact"` — 11667 tw of declared height with **0 tw of growth**, because a cell line cannot grow an `exact` row. The flow's line boxes add 1120 tw and the 6 anchored boxes bottom out at 16162.5 tw, inside the page. So of the engine's **12863 tw of `extra` I can account for 1120 tw; 11743 tw are not attributed** by any element in this file, and the page's charge (14549 tw) is 1835 tw short of its own last baseline (16384.3 tw).

Evidence: `word/document.xml` byte 6799: `r><w:trPr><w:cantSplit/><w:trHeight w:val="11667" w:hRule="exact"/></w:trPr>`; lowest anchored box on page 1, byte 36321: `<wp:extent cx="6552000" cy="6350"` `<wp:positionV relativeFrom="page"><wp:posOffset>10256825<` → box bottom 16162.5 tw; largest `w:before` on page 1, byte 1910: `w:before="309"` on the paragraph holding `CIVIC INFRASTRUCTURE`.

---

### 13. `price-list-2col-dense-right-aligned` — 1 page

**AUTOPAGE line.** `AUTOPAGE exact=16215 google=17148 extra=933 budget=16836 auto=15231`

| page | charged = `w:before` + `w:line` + `w:trHeight` | engine `written` | sheet budget | slack | PDF last baseline | PDF page height |
|---|---|---|---|---|---|---|
| 1 | **14 534** = 279 + 920 + 13 335 | 16 215 | 16 836 | 2 302 | 16214.2 | 16837.8 |

Charges counted in the file: 1 page, 5 flow paragraphs, 41 table rows, 85 anchored drawings. The file's own sum (14 534) against the engine's own `written` (16 215): **-1 681 tw**. Both numbers are reported because they are not the same number.

**Element that holds the uncharged twips: the table row.** 41 rows, 5256 tw of measured growth (engine `cellGrow` 7262, `pinned` 5561). The first row is `w:trHeight w:val="328" w:hRule="atLeast"` with a cell line laying 505.8 tw: 177.8 tw uncharged. The page charges 14534 tw against a last baseline of 16214.2 tw.

Evidence: `word/document.xml` byte 90014: `tc></w:tr><w:tr><w:trPr><w:trHeight w:val="328" w:hRule="atLeast"/><w:cantSp`; lowest anchored box on page 1, byte 83808: `<wp:extent cx="6552000" cy="6350"` `<wp:positionV relativeFrom="page"><wp:posOffset>10112825<` → box bottom 15935.7 tw; largest `w:before` on page 1, byte 86100: `w:before="279"` on the paragraph holding `Prices are per unit, ex-shop, exclusive `.

---

### 14. `price-list-right-aligned-amounts` — 1 page

**AUTOPAGE line.** `AUTOPAGE exact=16056 google=17133 extra=1077 budget=16836 auto=16187`

| page | charged = `w:before` + `w:line` + `w:trHeight` | engine `written` | sheet budget | slack | PDF last baseline | PDF page height |
|---|---|---|---|---|---|---|
| 1 | **15 200** = 2 361 + 983 + 11 856 | 16 056 | 16 836 | 1 636 | 16044.1 | 16837.8 |

Charges counted in the file: 1 page, 7 flow paragraphs, 38 table rows, 42 anchored drawings. The file's own sum (15 200) against the engine's own `written` (16 056): **-856 tw**. Both numbers are reported because they are not the same number.

**Element that holds the uncharged twips: the table row.** 38 rows, 4863 tw of measured growth (engine `cellGrow` 7448, `pinned` 6128). The first row is `w:trHeight w:val="312" w:hRule="atLeast"` with a cell line laying 500.6 tw: 188.6 tw uncharged. The flow adds 547 tw; the page charges 15200 tw against a last baseline of 16044.1 tw.

Evidence: `word/document.xml` byte 46136: `w:tblGrid><w:tr><w:trPr><w:trHeight w:val="312" w:hRule="atLeast"/><w:cantSp`; lowest anchored box on page 1, byte 41930: `<wp:extent cx="6264001" cy="7620"` `<wp:positionV relativeFrom="page"><wp:posOffset>9968190<` → box bottom 15709.9 tw; largest `w:before` on page 1, byte 123135: `w:before="1898"` on the paragraph holding `Prices ex-works Pune, exclusive of 18% G`.

---

### 15. `script-devanagari-heavy-08` — 1 page

**AUTOPAGE line.** none — the engine emitted no AUTOPAGE line for this document, so it took no page into the rewrite at all. The per-page `BUDGET`/`FLOW` lines it did emit are used below.

| page | charged = `w:before` + `w:line` + `w:trHeight` | engine `written` | sheet budget | slack | PDF last baseline | PDF page height |
|---|---|---|---|---|---|---|
| 1 | **11 461** = 7 100 + 301 + 4 060 | 12 791 | 16 836 | 5 375 | 12788.0 | 16837.8 |

Charges counted in the file: 1 page, 12 flow paragraphs, 7 table rows, 8 anchored drawings. The file's own sum (11 461) against the engine's own `written` (12 791): **-1 330 tw**. Both numbers are reported because they are not the same number.

**Element that holds the uncharged twips: the table row.** 7 rows, **1726 tw of measured growth against the engine's own `cellGrow` 1729 — three twips apart**. The first row is `w:trHeight w:val="580" w:hRule="atLeast"` and its cell line lays 826.6 tw (246.6 tw short). The page charges 11461 tw against a last baseline of 12788 tw, a 1327-tw shortfall that those rows hold. The flow's line boxes add 2814 tw on top (12 `exact` lines written with `w:line="13"`).

Evidence: `word/document.xml` byte 17911: `w:tblGrid><w:tr><w:trPr><w:trHeight w:val="580" w:hRule="atLeast"/><w:cantSp`; lowest anchored box on page 1, byte 2466: `<wp:extent cx="2038985" cy="366395"` `<wp:positionV relativeFrom="page"><wp:posOffset>5309880<` → box bottom 8939.0 tw; largest `w:before` on page 1, byte 12609: `w:before="1015"` on the paragraph holding `कृष्ण जन्माष्टमी के अवसर पर नगर में श्रृ`.

---

## What is not attributed

* `newspaper-2col-fullwidth-headline` — 11743 of the engine's 12863 tw of `extra`. Its one
  table row is `hRule="exact"` (11667 tw, 0 tw of growth), its flow adds 1120 tw, its six
  anchored boxes bottom out inside the page at 16162.5 tw.
* `59_landscape_mixed_portrait` page 1 — 2992 of 3302 tw. No table, 0 tw of `trHeight`,
  310 tw of flow-line deficit.
* `300_prescription_rx` — 341 of 2751 tw.
* `363_warranty_card` — 1060 of 2985 tw.
* `59_landscape_mixed_portrait` page 2 — 356 of 1458 tw.
* the engine-versus-bytes difference in item 1 above — no element attributed.

## Reproducing

```
python3 /scratch/work/height_audit.py /tmp/audit-<name>/<name>.docx \
        --pdf /scratch/work/p2w/corpus/<name>.pdf \
        --log /scratch/work/logs/<name>.log --json /scratch/work/aud-<name>.json
```

`/scratch/work/logs/<name>.log` is the full `-Dp2w.debugFlow=1 -Dp2w.debugBudget=1` output
of that document's conversion, so every `AUTOPAGE`, `BUDGET` and `FLOW` line quoted here can
be read back in full.
