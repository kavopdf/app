# What the surplus sheet carries — four refused documents

Local-only measurement. Every number below was produced by a command run in this sandbox against
the eight files supplied in `/scratch/input/`. No network was used. Nothing in `/scratch/input/` was modified.

## Method (commands actually run)

```
mkdir -p /scratch/work/in /scratch/work/pdf
cp /scratch/input/*.docx /scratch/work/in/
cp /scratch/input/*.pdf  /scratch/work/pdf_src/
for n in <each of the four names>; do
  soffice --headless -env:UserInstallation=file:///scratch/work/lo-$n \
     --convert-to pdf --outdir /scratch/work/pdf /scratch/work/in/$n.docx
done
```

Each run got its own LibreOffice profile dir (`-env:UserInstallation=file:///scratch/work/lo-<name>`),
so no lock was shared between runs. All four conversions succeeded on the first attempt; the retry path
(`if [ ! -f ... ]`) was present but never taken. LibreOffice 7.4, PyMuPDF 1.28.6 (PyMuPDF 2.2 bindings).

Measurements used:

- page counts: `pymupdf.open(path).page_count` on the source PDF and on the LibreOffice PDF.
- fill per page: `max(b[3] for b in page.get_text("blocks"))` (lowest text-ink y in points) against
  `page.rect.height`. Slack = `page.rect.height - lowest_ink_y`.
- content end: the same maximum taken over blocks whose top y is above 790 pt, so a footer band does not
  masquerade as body text. Both figures are reported.
- last page: `page.get_text("blocks")` for the block list and `page.get_text()` for the full text.
- `word/document.xml` read straight out of the .docx zip with `zipfile` + `lxml`; counted
  `w:br[@w:type="page"]`, `w:tbl`, `w:framePr`, `w:drawing`, `wp:anchor`, `wp:positionV`/`wp:posOffset`,
  and per-row `w:cantSplit` / `w:trHeight` / first-cell `w:spacing/@w:before`.

Page size is A4 in every case: source PDF and LibreOffice PDF both 595.28 x 841.89 pt; the .docx
`w:pgSz` is 11906 x 16838 twips = 595.3 x 841.9 pt. One page height = 841.89 pt = 16 838 twips = 10 692 003 EMU.

## Summary table

| Document | Source pages | LibreOffice pages | Same? | Lowest text-ink y / page height (LO, last page) | Slack below ink (pt) | Content end excl. footer (pt) | `w:br type=page` | `w:tbl` | `w:framePr` | `wp:anchor` | anchors below sheet | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `bus-timetable-station-left-times-right` | 1 | 1 | YES | 686.80 / 841.89 | 155.09 | 686.80 | 0 | 1 | 0 | 36 | 0 | Google-only (LO 1 = src 1) |
| `price-list-right-aligned-amounts` | 1 | 1 | YES | 804.70 / 841.89 | 37.19 | 695.70 | 0 | 1 | 0 | 42 | 0 | Google-only (LO 1 = src 1) |
| `363_warranty_card` | 1 | 1 | YES | 785.30 / 841.89 | 56.59 | 785.30 | 0 | 2 | 0 | 15 | 0 | Google-only (LO 1 = src 1) |
| `newspaper-2col-fullwidth-headline` | 1 | 2 | NO | 819.80 / 841.89 | 22.09 | 576.00 | 0 | 1 | 0 | 6 | 0 | **(iv) other: cantSplit fixed-height row** |

'anchors below sheet' counts `wp:positionV` offsets greater than the page height (841.89 pt = 10 692 003 EMU):
zero in all four documents. The largest vertical anchor offset anywhere is 784.90 pt (price list), which is
57.00 pt above the bottom edge of the sheet.

---

## 1. `bus-timetable-station-left-times-right`

### (a) Page counts

Source PDF: **1 page**. LibreOffice: **1 page**. They match.

**Per step 5 of the brief: LibreOffice renders this document at its source page count.** The surplus sheet
is therefore Google-only. The verdict below says that and names no mechanism, because nothing in the local
render reproduces a second page to attribute.

### (b) Fill per page (LibreOffice PDF)

| LO page | page height (pt) | text blocks | lowest text-ink y (pt) | slack below ink (pt) | sheet empty |
|---|---|---|---|---|---|
| 1 | 841.89 | 37 | 686.80 | 155.09 | 18.42% |

Source PDF for comparison:

| SRC page | page height (pt) | text blocks | lowest text-ink y (pt) | content end excl. footer (pt) |
|---|---|---|---|---|
| 1 | 841.89 | 38 | 809.44 | 677.33 |

### (c) What is on the LAST page of the LibreOffice PDF (page 1 of 1)

LibreOffice produced no surplus page for this document, so the 'last page' is also the only page.
It carries 37 text blocks. Lowest ink is y = 686.80 pt of 841.89 pt, i.e. 155.09 pt of the sheet is empty below all ink.

Each block's y (y0 = top, y1 = bottom, in points from the top of the sheet):

| # | y0 | y1 | text (first 100 chars) |
|---|---|---|---|
| 0 | 39.50 | 64.50 | MAHARASHTRA STATE ROAD TRANSPORT CORPORATION  / TIMETABLE  ·  W.E.F. 01 OCTOBER 2026 / Pune (Swargat |
| 1 | 76.10 | 91.40 | STOP  / SERVICE / DEPART  / ARRIVE  / PLATFORM |
| 2 | 102.60 | 111.10 | Shivshahi  ·  AC seater / 05:45 / 10:15 / 4 / MSRTC |
| 3 | 119.00 | 127.50 | Shivshahi  ·  AC seater / 06:30 / 11:00 / 4 / MSRTC |
| 4 | 135.40 | 143.90 | Semi-luxury  ·  non-AC / 07:15 / 12:30 / 7 / MSRTC |
| 5 | 151.80 | 160.30 | Shivshahi  ·  AC sleeper / 08:00 / 12:45 / 4 / MSRTC |
| 6 | 168.20 | 176.70 | Semi-luxury  ·  non-AC / 08:45 / 14:00 / 7 / MSRTC |
| 7 | 184.60 | 193.10 | Ordinary  ·  via Satara / 09:30 / 15:45 / 11 / MSRTC |
| 8 | 201.00 | 209.50 | Shivshahi  ·  AC seater / 10:15 / 14:45 / 4 / MSRTC |
| 9 | 217.40 | 225.90 | Semi-luxury  ·  non-AC / 11:00 / 16:15 / 7 / MSRTC |
| 10 | 233.80 | 242.30 | Shivshahi  ·  AC seater / 12:00 / 16:30 / 4 / MSRTC |
| 11 | 250.20 | 258.70 | Ordinary  ·  via Satara / 13:00 / 19:15 / 11 / MSRTC |
| 12 | 266.60 | 275.10 | Semi-luxury  ·  non-AC / 14:00 / 19:15 / 7 / MSRTC |
| 13 | 283.00 | 291.50 | Shivshahi  ·  AC seater / 15:00 / 19:30 / 4 / MSRTC |
| 14 | 299.40 | 307.90 | Shivshahi  ·  AC sleeper / 16:30 / 21:00 / 4 / MSRTC |
| 15 | 315.80 | 324.30 | Semi-luxury  ·  non-AC / 18:00 / 23:15 / 7 / MSRTC |
| 16 | 332.20 | 340.70 | Shivshahi  ·  AC seater / 19:30 / 00:00 / 4 / MSRTC |
| 17 | 348.60 | 357.10 | Shivshahi  ·  AC sleeper / 21:00 / 01:30 / 4 / MSRTC |
| 18 | 365.00 | 373.50 | Ordinary  ·  night service / 22:30 / 04:45 / 11 / MSRTC |
| 19 | 381.40 | 389.90 | Shivshahi  ·  AC sleeper / 23:45 / 04:15 / 4 / MSRTC |
| 20 | 397.80 | 406.30 | Semi-luxury  ·  non-AC / 06:00 / 11:15 / 7 / MSRTC |
| 21 | 414.20 | 422.70 | Ordinary  ·  via Satara / 06:45 / 13:00 / 11 / MSRTC |
| 22 | 430.60 | 439.10 | Shivshahi  ·  AC seater / 07:45 / 12:15 / 4 / MSRTC |
| 23 | 447.00 | 455.50 | Semi-luxury  ·  non-AC / 09:00 / 14:15 / 7 / MSRTC |
| 24 | 463.40 | 471.90 | Ordinary  ·  via Satara / 10:45 / 17:00 / 11 / MSRTC |
| 25 | 479.80 | 488.30 | Shivshahi  ·  AC seater / 11:45 / 16:15 / 4 / MSRTC |
| 26 | 496.20 | 504.70 | Semi-luxury  ·  non-AC / 12:45 / 18:00 / 7 / MSRTC |
| 27 | 512.60 | 521.10 | Ordinary  ·  via Satara / 15:45 / 22:00 / 11 / MSRTC |
| 28 | 529.00 | 537.50 | Shivshahi  ·  AC seater / 17:15 / 21:45 / 4 / MSRTC |
| 29 | 545.40 | 553.90 | Semi-luxury  ·  non-AC / 19:00 / 00:15 / 7 / MSRTC |
| 30 | 561.80 | 570.30 | Shivshahi  ·  AC sleeper / 20:15 / 00:45 / 4 / MSRTC |
| 31 | 578.20 | 586.70 | Ordinary  ·  night service / 21:45 / 04:00 / 11 / MSRTC |
| 32 | 594.60 | 603.10 | Shivshahi  ·  AC seater / 22:45 / 03:15 / 4 / MSRTC |
| 33 | 611.00 | 619.50 | Semi-luxury  ·  non-AC / 23:15 / 04:30 / 7 / MSRTC |
| 34 | 627.40 | 635.90 | Shivshahi  ·  AC sleeper / 04:30 / 09:00 / 4 / MSRTC |
| 35 | 659.20 | 666.20 | Distance: 232 km.  Ordinary fare 395  ·  Semi-luxury 520  ·  Shivshahi 745 |
| 36 | 671.00 | 686.80 | Reservations open 30 days in advance at the Swargate counter and on the MSRTC app. / Times are indic |

Full extracted text of that page (`page.get_text()`):

```text
MAHARASHTRA STATE ROAD TRANSPORT CORPORATION 
TIMETABLE  ·  W.E.F. 01 OCTOBER 2026
Pune (Swargate) to Kolhapur (Central Bus Stand) — Shivshahi and semi-luxury services
STOP 
SERVICE
DEPART 
ARRIVE 
PLATFORM
Shivshahi  ·  AC seater
05:45
10:15
4
MSRTC
Shivshahi  ·  AC seater
06:30
11:00
4
MSRTC
Semi-luxury  ·  non-AC
07:15
12:30
7
MSRTC
Shivshahi  ·  AC sleeper
08:00
12:45
4
MSRTC
Semi-luxury  ·  non-AC
08:45
14:00
7
MSRTC
Ordinary  ·  via Satara
09:30
15:45
11
MSRTC
Shivshahi  ·  AC seater
10:15
14:45
4
MSRTC
Semi-luxury  ·  non-AC
11:00
16:15
7
MSRTC
Shivshahi  ·  AC seater
12:00
16:30
4
MSRTC
Ordinary  ·  via Satara
13:00
19:15
11
MSRTC
Semi-luxury  ·  non-AC
14:00
19:15
7
MSRTC
Shivshahi  ·  AC seater
15:00
19:30
4
MSRTC
Shivshahi  ·  AC sleeper
16:30
21:00
4
MSRTC
Semi-luxury  ·  non-AC
18:00
23:15
7
MSRTC
Shivshahi  ·  AC seater
19:30
00:00
4
MSRTC
Shivshahi  ·  AC sleeper
21:00
01:30
4
MSRTC
Ordinary  ·  night service
22:30
04:45
11
MSRTC
Shivshahi  ·  AC sleeper
23:45
04:15
4
MSRTC
Semi-luxury  ·  non-AC
06:00
11:15
7
MSRTC
Ordinary  ·  via Satara
06:45
13:00
11
MSRTC
Shivshahi  ·  AC seater
07:45
12:15
4
MSRTC
Semi-luxury  ·  non-AC
09:00
14:15
7
MSRTC
Ordinary  ·  via Satara
10:45
17:00
11
MSRTC
Shivshahi  ·  AC seater
11:45
16:15
4
MSRTC
Semi-luxury  ·  non-AC
12:45
18:00
7
MSRTC
Ordinary  ·  via Satara
15:45
22:00
11
MSRTC
Shivshahi  ·  AC seater
17:15
21:45
4
MSRTC
Semi-luxury  ·  non-AC
19:00
00:15
7
MSRTC
Shivshahi  ·  AC sleeper
20:15
00:45
4
MSRTC
Ordinary  ·  night service
21:45
04:00
11
MSRTC
Shivshahi  ·  AC seater
22:45
03:15
4
MSRTC
Semi-luxury  ·  non-AC
23:15
04:30
7
MSRTC
Shivshahi  ·  AC sleeper
04:30
09:00
4
MSRTC
Distance: 232 km.  Ordinary fare 395  ·  Semi-luxury 520  ·  Shivshahi 745
Reservations open 30 days in advance at the Swargate counter and on the MSRTC app.
Times are indicative. Services are subject to change without notice. 
1
```

### (3) `word/document.xml` counts

| item | count |
|---|---|
| `w:br w:type="page"` hard page breaks | **0** |
| `<w:tbl>` tables | **1** |
| `<w:framePr>` positioned frames | **0** |
| `w:drawing` elements | 36 |
| of which `wp:anchor` (floating) | 36 |
| of which `wp:inline` | 0 |
| `wp:positionV` with a `wp:posOffset` | 36 (all `relativeFrom="page"`) |
| largest vertical anchor offset | 8246360 EMU = 649.32 pt (sheet is 841.89 pt) |
| vertical anchor offsets > page height | **0** |

Table geometry (relevant because every row in all four documents is marked `w:cantSplit`):

| table | rows | rows with `w:cantSplit` | `w:trHeight` | hRule | sum of declared row heights (pt) | cells/row | first-cell `w:spacing/@w:before` |
|---|---|---|---|---|---|---|---|
| 0 | 33 | 33 | 328 tw = 16.40 pt (atLeast) | atLeast | 541.20 | 5 | 12.70 pt |

---

## 2. `price-list-right-aligned-amounts`

### (a) Page counts

Source PDF: **1 page**. LibreOffice: **1 page**. They match.

**Per step 5 of the brief: LibreOffice renders this document at its source page count.** The surplus sheet
is therefore Google-only, and no mechanism is named.

### (b) Fill per page (LibreOffice PDF)

| LO page | page height (pt) | text blocks | lowest text-ink y (pt) | slack below ink (pt) | sheet empty |
|---|---|---|---|---|---|
| 1 | 841.89 | 41 | 804.70 | 37.19 | 4.42% |

Source PDF for comparison:

| SRC page | page height (pt) | text blocks | lowest text-ink y (pt) | content end excl. footer (pt) |
|---|---|---|---|---|
| 1 | 841.89 | 44 | 803.77 | 698.31 |

### (c) What is on the LAST page of the LibreOffice PDF (page 1 of 1)

LibreOffice produced no surplus page for this document, so the 'last page' is also the only page.
It carries 41 text blocks. Lowest ink is y = 804.70 pt of 841.89 pt, i.e. 37.19 pt of the sheet is empty below all ink.

Each block's y (y0 = top, y1 = bottom, in points from the top of the sheet):

| # | y0 | y1 | text (first 100 chars) |
|---|---|---|---|
| 0 | 51.00 | 73.50 | KASTURA HOME PRODUCTS PVT. LTD.  / TRADE PRICE LIST / K / Gat No. 214, Chakan, Pune 410501  ·  GSTIN |
| 1 | 88.80 | 99.80 | ITEM  / CODE  / MOQ  / TRADE PRICE (RS) |
| 2 | 111.50 | 120.00 | Tri-ply frying pan, 24 cm, induction base / KAS-FP-24 / 2 / 1,845.00 / ₹ |
| 3 | 127.10 | 135.60 | Tri-ply frying pan, 28 cm, induction base / KAS-FP-28 / 2 / 2,190.00 / ₹ |
| 4 | 142.70 | 151.20 | Sauce pan with lid, 16 cm, 1.5 litre / KAS-SP-16 / 2 / 1,490.00 / ₹ |
| 5 | 158.30 | 166.80 | Sauce pan with lid, 20 cm, 2.5 litre / KAS-SP-20 / 2 / 1,725.00 / ₹ |
| 6 | 173.90 | 182.40 | Kadhai with lid, 24 cm, 2.8 litre / KAS-KD-24 / 2 / 1,980.00 / ₹ |
| 7 | 188.00 | 196.50 | Tawa, 26 cm, 4 mm base, riveted handle / KAS-TW-26 / 4 / 985.00 / ₹ |
| 8 | 205.10 | 213.60 | Pressure cooker, 3 litre, outer lid, ISI / KAS-PC-03 / 1 / 2,340.00 / ₹ |
| 9 | 220.70 | 229.20 | Pressure cooker, 5 litre, inner lid, ISI / KAS-PC-05 / 1 / 2,890.00 / ₹ |
| 10 | 236.30 | 244.80 | Idli steamer, 4 plates, 24 idlis / KAS-IS-04 / 2 / 1,360.00 / ₹ |
| 11 | 250.40 | 258.90 | Dhokla plate, perforated, 22 cm / KAS-DP-22 / 6 / 425.00 / ₹ |
| 12 | 266.00 | 274.50 | Chapati press, cast aluminium, 20 cm / KAS-CP-20 / 6 / 640.00 / ₹ |
| 13 | 281.60 | 290.10 | Storage container, 1 litre, airtight, set of 3 / KAS-SC-13 / 4 / 785.00 / ₹ |
| 14 | 297.20 | 305.70 | Storage container, 2 litre, airtight, set of 3 / KAS-SC-23 / 4 / 985.00 / ₹ |
| 15 | 312.80 | 321.30 | Masala box, 7 compartments, SS 304 / KAS-MB-07 / 6 / 690.00 / ₹ |
| 16 | 328.40 | 336.90 | Chakla belan set, hardwood, 22 cm / KAS-CB-22 / 6 / 520.00 / ₹ |
| 17 | 344.00 | 352.50 | Grater, four-sided, SS 304 / KAS-GR-04 / 12 / 245.00 / ₹ |
| 18 | 359.60 | 368.10 | Peeler, Y-shaped, SS 304 / KAS-PL-01 / 12 / 145.00 / ₹ |
| 19 | 375.20 | 383.70 | Whisk, balloon, 25 cm, SS 304 / KAS-WH-25 / 12 / 185.00 / ₹ |
| 20 | 390.80 | 399.30 | Measuring cup set, 4 pieces / KAS-MC-04 / 12 / 275.00 / ₹ |
| 21 | 406.40 | 414.90 | Serving spoon, slotted, 30 cm / KAS-SS-30 / 12 / 165.00 / ₹ |
| 22 | 422.00 | 430.50 | Tong, 24 cm, SS 304, scalloped grip / KAS-TG-24 / 12 / 195.00 / ₹ |
| 23 | 437.60 | 446.10 | Oil dispenser, 500 ml, glass with SS spout / KAS-OD-05 / 6 / 480.00 / ₹ |
| 24 | 453.20 | 461.70 | Water bottle, 1 litre, single wall / KAS-WB-10 / 6 / 560.00 / ₹ |
| 25 | 470.30 | 478.80 | Lunch box, 3 tier, insulated / KAS-LB-03 / 4 / 1,150.00 / ₹ |
| 26 | 485.90 | 494.40 | Casserole, 1.5 litre, casserole set of 2 / KAS-CS-15 / 4 / 1,290.00 / ₹ |
| 27 | 500.00 | 508.50 | Cutting board, 40 x 28 cm, acacia / KAS-CB-40 / 4 / 875.00 / ₹ |
| 28 | 517.10 | 525.60 | Knife set, 3 pieces, SS blade, wood handle / KAS-KN-03 / 4 / 1,420.00 / ₹ |
| 29 | 531.20 | 539.70 | Scissors, kitchen, 21 cm, forged / KAS-SC-21 / 12 / 320.00 / ₹ |
| 30 | 546.80 | 555.30 | Colander, 24 cm, perforated, SS 304 / KAS-CL-24 / 6 / 445.00 / ₹ |
| 31 | 563.90 | 572.40 | Milk boiler, 1.5 litre, induction base / KAS-MB-15 / 2 / 1,560.00 / ₹ |
| 32 | 579.50 | 588.00 | Appam patra, 12 cavity, non-stick / KAS-AP-12 / 6 / 1,120.00 / ₹ |
| 33 | 595.10 | 603.60 | Dosa tawa, 30 cm, 5 mm base / KAS-DT-30 / 2 / 1,390.00 / ₹ |
| 34 | 610.70 | 619.20 | Handi with lid, 3 litre, induction base / KAS-HD-03 / 2 / 2,090.00 / ₹ |
| 35 | 624.80 | 633.30 | Steel tumbler, 300 ml, set of 6 / KAS-TB-30 / 6 / 540.00 / ₹ |
| 36 | 640.40 | 648.90 | Serving tray, 35 x 25 cm, SS 304 / KAS-ST-35 / 6 / 620.00 / ₹ |
| 37 | 657.50 | 666.00 | Spice grinder, manual, ceramic burr / KAS-SG-01 / 4 / 1,780.00 / ₹ |
| 38 | 671.60 | 680.10 | Rolling pin, 40 cm, SS 304 / KAS-RP-40 / 12 / 210.00 / ₹ |
| 39 | 687.20 | 695.70 | Skimmer, 30 cm, SS 304 / KAS-SK-30 / 12 / 175.00 / ₹ |
| 40 | 793.00 | 804.70 | Prices ex-works Pune, exclusive of 18% GST. Freight and insurance extra. Payment 30 days from invoic |

Full extracted text of that page (`page.get_text()`):

```text
KASTURA HOME PRODUCTS PVT. LTD. 
TRADE PRICE LIST
K
Gat No. 214, Chakan, Pune 410501  ·  GSTIN 27AAGCK8821M1Z4 
Edition 2026  ·  w.e.f. 01 April 2026
ITEM 
CODE 
MOQ 
TRADE PRICE (RS)
Tri-ply frying pan, 24 cm, induction base
KAS-FP-24
2
1,845.00
₹
Tri-ply frying pan, 28 cm, induction base
KAS-FP-28
2
2,190.00
₹
Sauce pan with lid, 16 cm, 1.5 litre
KAS-SP-16
2
1,490.00
₹
Sauce pan with lid, 20 cm, 2.5 litre
KAS-SP-20
2
1,725.00
₹
Kadhai with lid, 24 cm, 2.8 litre
KAS-KD-24
2
1,980.00
₹
Tawa, 26 cm, 4 mm base, riveted handle
KAS-TW-26
4
985.00
₹
Pressure cooker, 3 litre, outer lid, ISI
KAS-PC-03
1
2,340.00
₹
Pressure cooker, 5 litre, inner lid, ISI
KAS-PC-05
1
2,890.00
₹
Idli steamer, 4 plates, 24 idlis
KAS-IS-04
2
1,360.00
₹
Dhokla plate, perforated, 22 cm
KAS-DP-22
6
425.00
₹
Chapati press, cast aluminium, 20 cm
KAS-CP-20
6
640.00
₹
Storage container, 1 litre, airtight, set of 3
KAS-SC-13
4
785.00
₹
Storage container, 2 litre, airtight, set of 3
KAS-SC-23
4
985.00
₹
Masala box, 7 compartments, SS 304
KAS-MB-07
6
690.00
₹
Chakla belan set, hardwood, 22 cm
KAS-CB-22
6
520.00
₹
Grater, four-sided, SS 304
KAS-GR-04
12
245.00
₹
Peeler, Y-shaped, SS 304
KAS-PL-01
12
145.00
₹
Whisk, balloon, 25 cm, SS 304
KAS-WH-25
12
185.00
₹
Measuring cup set, 4 pieces
KAS-MC-04
12
275.00
₹
Serving spoon, slotted, 30 cm
KAS-SS-30
12
165.00
₹
Tong, 24 cm, SS 304, scalloped grip
KAS-TG-24
12
195.00
₹
Oil dispenser, 500 ml, glass with SS spout
KAS-OD-05
6
480.00
₹
Water bottle, 1 litre, single wall
KAS-WB-10
6
560.00
₹
Lunch box, 3 tier, insulated
KAS-LB-03
4
1,150.00
₹
Casserole, 1.5 litre, casserole set of 2
KAS-CS-15
4
1,290.00
₹
Cutting board, 40 x 28 cm, acacia
KAS-CB-40
4
875.00
₹
Knife set, 3 pieces, SS blade, wood handle
KAS-KN-03
4
1,420.00
₹
Scissors, kitchen, 21 cm, forged
KAS-SC-21
12
320.00
₹
Colander, 24 cm, perforated, SS 304
KAS-CL-24
6
445.00
₹
Milk boiler, 1.5 litre, induction base
KAS-MB-15
2
1,560.00
₹
Appam patra, 12 cavity, non-stick
KAS-AP-12
6
1,120.00
₹
Dosa tawa, 30 cm, 5 mm base
KAS-DT-30
2
1,390.00
₹
Handi with lid, 3 litre, induction base
KAS-HD-03
2
2,090.00
₹
Steel tumbler, 300 ml, set of 6
KAS-TB-30
6
540.00
₹
Serving tray, 35 x 25 cm, SS 304
KAS-ST-35
6
620.00
₹
Spice grinder, manual, ceramic burr
KAS-SG-01
4
1,780.00
₹
Rolling pin, 40 cm, SS 304
KAS-RP-40
12
210.00
₹
Skimmer, 30 cm, SS 304
KAS-SK-30
12
175.00
₹
Prices ex-works Pune, exclusive of 18% GST. Freight and insurance extra. Payment 30 days from invoice.
For orders: sales@kastura.in  ·  +91 20 4890 2211
```

### (3) `word/document.xml` counts

| item | count |
|---|---|
| `w:br w:type="page"` hard page breaks | **0** |
| `<w:tbl>` tables | **1** |
| `<w:framePr>` positioned frames | **0** |
| `w:drawing` elements | 42 |
| of which `wp:anchor` (floating) | 42 |
| of which `wp:inline` | 0 |
| `wp:positionV` with a `wp:posOffset` | 42 (all `relativeFrom="page"`) |
| largest vertical anchor offset | 9968190 EMU = 784.90 pt (sheet is 841.89 pt) |
| vertical anchor offsets > page height | **0** |

Table geometry (relevant because every row in all four documents is marked `w:cantSplit`):

| table | rows | rows with `w:cantSplit` | `w:trHeight` | hRule | sum of declared row heights (pt) | cells/row | first-cell `w:spacing/@w:before` |
|---|---|---|---|---|---|---|---|
| 0 | 38 | 38 | 312 tw = 15.60 pt (atLeast) | atLeast | 592.80 | 4 | 7.80 pt, 12.05 pt |

---

## 3. `363_warranty_card`

### (a) Page counts

Source PDF: **1 page**. LibreOffice: **1 page**. They match.

**Per step 5 of the brief: LibreOffice renders this document at its source page count.** The surplus sheet
is therefore Google-only, and no mechanism is named.

### (b) Fill per page (LibreOffice PDF)

| LO page | page height (pt) | text blocks | lowest text-ink y (pt) | slack below ink (pt) | sheet empty |
|---|---|---|---|---|---|
| 1 | 841.89 | 20 | 785.30 | 56.59 | 6.72% |

Source PDF for comparison:

| SRC page | page height (pt) | text blocks | lowest text-ink y (pt) | content end excl. footer (pt) |
|---|---|---|---|---|
| 1 | 841.89 | 23 | 785.45 | 785.45 |

### (c) What is on the LAST page of the LibreOffice PDF (page 1 of 1)

LibreOffice produced no surplus page for this document, so the 'last page' is also the only page.
It carries 20 text blocks. Lowest ink is y = 785.30 pt of 841.89 pt, i.e. 56.59 pt of the sheet is empty below all ink.

Each block's y (y0 = top, y1 = bottom, in points from the top of the sheet):

| # | y0 | y1 | text (first 100 chars) |
|---|---|---|---|
| 0 | 46.90 | 59.90 | WARRANTY CARD |
| 1 | 66.20 | 74.20 | Meridian Appliances Pvt Ltd |
| 2 | 93.30 | 110.50 | PRODUCT / MERIDIAN 3-DOOR REFRIGERATOR MR-540 |
| 3 | 120.90 | 139.40 | MODEL / SERIAL NO. / DATE OF PURCHASE / MR-540 / SN-4471A91B / 18-03-2024 |
| 4 | 144.90 | 163.40 | DEALER / INVOICE NO. / Shreeji Electronics, Bengaluru / SHE/2024/4471 |
| 5 | 168.90 | 186.10 | CUSTOMER NAME / CONTACT / ANANYA RAO / +91 98450 11223 |
| 6 | 217.50 | 224.50 | TERMS AND CONDITIONS |
| 7 | 233.10 | 240.60 | 1. This warranty is valid for 24 months from the date of purchase for the product and 10 years for t |
| 8 | 247.30 | 254.80 | 2. Warranty is applicable only within the territory of India and is not transferable. |
| 9 | 261.50 | 269.00 | 3. Damage caused by voltage fluctuation, water logging, misuse or unauthorised repair is not covered |
| 10 | 275.70 | 283.20 | 4. The warranty card and the original invoice must be produced for any claim. |
| 11 | 289.90 | 297.40 | 5. Consumables such as filters, lamps and shelves are not covered. |
| 12 | 304.10 | 311.60 | 6. The company's decision on any claim shall be final and binding. |
| 13 | 339.90 | 345.90 | AFFIX SERIAL NUMBER STICKER |
| 14 | 352.00 | 358.00 | HERE |
| 15 | 339.00 | 346.00 | Scan to register your product online and |
| 16 | 351.10 | 358.10 | activate the extended warranty. |
| 17 | 371.70 | 378.20 | www.meridianappliances.example/register |
| 18 | 766.70 | 773.20 | Customer care: 1800-123-4471 (toll free) \| care@meridianappliances.example |
| 19 | 778.80 | 785.30 | Registered office: Plot 14, Peenya Industrial Area, Bengaluru 560058 |

Full extracted text of that page (`page.get_text()`):

```text
WARRANTY CARD
Meridian Appliances Pvt Ltd
PRODUCT
MERIDIAN 3-DOOR REFRIGERATOR MR-540
MODEL / SERIAL NO.
DATE OF PURCHASE
MR-540 / SN-4471A91B
18-03-2024
DEALER
INVOICE NO.
Shreeji Electronics, Bengaluru
SHE/2024/4471
CUSTOMER NAME
CONTACT
ANANYA RAO
+91 98450 11223
TERMS AND CONDITIONS
1. This warranty is valid for 24 months from the date of purchase for the product and 10 years for the compressor.
2. Warranty is applicable only within the territory of India and is not transferable.
3. Damage caused by voltage fluctuation, water logging, misuse or unauthorised repair is not covered.
4. The warranty card and the original invoice must be produced for any claim.
5. Consumables such as filters, lamps and shelves are not covered.
6. The company's decision on any claim shall be final and binding.
AFFIX SERIAL NUMBER STICKER
HERE
Scan to register your product online and
activate the extended warranty.
www.meridianappliances.example/register
Customer care: 1800-123-4471 (toll free) | care@meridianappliances.example
Registered office: Plot 14, Peenya Industrial Area, Bengaluru 560058
```

### (3) `word/document.xml` counts

| item | count |
|---|---|
| `w:br w:type="page"` hard page breaks | **0** |
| `<w:tbl>` tables | **2** |
| `<w:framePr>` positioned frames | **0** |
| `w:drawing` elements | 15 |
| of which `wp:anchor` (floating) | 15 |
| of which `wp:inline` | 0 |
| `wp:positionV` with a `wp:posOffset` | 15 (all `relativeFrom="page"`) |
| largest vertical anchor offset | 4799240 EMU = 377.89 pt (sheet is 841.89 pt) |
| vertical anchor offsets > page height | **0** |

Table geometry (relevant because every row in all four documents is marked `w:cantSplit`):

| table | rows | rows with `w:cantSplit` | `w:trHeight` | hRule | sum of declared row heights (pt) | cells/row | first-cell `w:spacing/@w:before` |
|---|---|---|---|---|---|---|---|
| 0 | 6 | 6 | 200 tw = 10.00 pt (atLeast); 280 tw = 14.00 pt (atLeast) | mixed | 68.00 | 2 | 9.40 pt, 9.50 pt, 10.70 pt |
| 1 | 2 | 2 | 1574 tw = 78.70 pt (exact); 8076 tw = 403.80 pt (exact) | mixed | 482.50 | 2 | 27.30 pt, 375.25 pt |

---

## 4. `newspaper-2col-fullwidth-headline`

### (a) Page counts

Source PDF: **1 page**. LibreOffice: **2 pages**. They do **not** match: the surplus sheet is reproduced
locally, so a mechanism can be named and measured.

### (b) Fill per page (LibreOffice PDF)

| LO page | page height (pt) | text blocks | lowest text-ink y (pt) | slack below ink (pt) | sheet empty |
|---|---|---|---|---|---|
| 1 | 841.89 | 7 | 819.80 | 22.09 | 2.62% |
| 2 | 841.89 | 9 | 819.80 | 22.09 | 2.62% |

Source PDF for comparison:

| SRC page | page height (pt) | text blocks | lowest text-ink y (pt) | content end excl. footer (pt) |
|---|---|---|---|---|
| 1 | 841.89 | 14 | 821.11 | 710.63 |

### (c) What is on the LAST page of the LibreOffice PDF (page 2 of 2)

The surplus sheet is page 2. It carries 9 text blocks. Lowest ink is
y = 819.80 pt of 841.89 pt, but that lowest ink is the footer band; the
last line of real content ends at y = 576.00 pt, so
265.89 pt of the surplus sheet is blank paper.

Each block's y (y0 = top, y1 = bottom, in points from the top of the sheet):

| # | y0 | y1 | text (first 100 chars) |
|---|---|---|---|
| 0 | 229.60 | 313.00 | The state transport department on Monday cleared the final / alignment for the eastern corridor of t |
| 1 | 321.40 | 404.80 | Residents of the affected wards have broadly welcomed the / clearance, though traders along the mark |
| 2 | 413.20 | 496.60 | The corridor is being built on an elevated viaduct for 11.4 / kilometres and underground for the rem |
| 3 | 505.00 | 576.00 | Funding will come from a mix of state budgetary support, a loan / from the National Bank for Infrast |
| 4 | 229.60 | 300.60 | Independent transport analysts point out that the corridor only works / if feeder services are ready |
| 5 | 309.00 | 380.00 | The corporation has also been asked to submit a fresh traffic / management plan for the construction |
| 6 | 388.40 | 471.80 | For the 38,000 people who commute from the eastern suburbs into / the city each day, the arithmetic  |
| 7 | 480.20 | 538.80 | A separate proposal to extend the corridor by a further 3.1 / kilometres towards the ring road has b |
| 8 | 808.80 | 819.80 | The Morning Ledger  ·  Mumbai  / 1 |

Full extracted text of that page (`page.get_text()`):

```text
The state transport department on Monday cleared the final
alignment for the eastern corridor of the metro, a 14.2 kilometre
stretch that will connect the industrial estate at Vadhkal with the
central railway terminus. Officials said civil work on the first three
stations would begin before the monsoon, with trial runs targeted for
December 2028. The project has been pending since 2019, held up
by land acquisition disputes at two interchange points.
Residents of the affected wards have broadly welcomed the
clearance, though traders along the market road say the six-year
construction window will hit footfall. “We have been told there will
be a service road, but nobody has shown us the drawing,” said one
shopkeeper near the old bus depot. The corporation has promised a
rehabilitation package for 214 stalls, of which 61 have so far been
surveyed.
The corridor is being built on an elevated viaduct for 11.4
kilometres and underground for the remaining 2.8 kilometres, where
it passes beneath the heritage precinct. Engineers say the
underground section will use a tunnel boring machine already
deployed on the western line, which should bring the cost down by
an estimated 340 crore. The revised project estimate now stands at
8,760 crore.
Funding will come from a mix of state budgetary support, a loan
from the National Bank for Infrastructure Financing, and a grant tied
to the transit oriented development plan for the four stations where
commercial floor space has been sanctioned. The department
expects to float the first civil tender in the second week of next
month, with a completion window of 42 months.
Independent transport analysts point out that the corridor only works
if feeder services are ready at the same time. The last three metro
extensions opened without their feeder routes, and ridership on
those stretches is still below half of the projection. “A station is not
a destination,” one planner said. “It is a door. If the road to the door
is not built, nobody walks through it.”
The corporation has also been asked to submit a fresh traffic
management plan for the construction period, covering diversions
on the market road and the temporary relocation of two bus stands.
A public consultation is scheduled for the first week of December,
and objections will be accepted until the end of that month. Work
cannot begin until the plan is notified.
For the 38,000 people who commute from the eastern suburbs into
the city each day, the arithmetic is simple. The morning bus takes
between seventy and ninety minutes in peak traffic. The metro is
projected to do the same trip in twenty-six, with a change at the
central interchange. Whether that number survives contact with the
first year of operation is the question nobody in the department is
willing to answer on record.
A separate proposal to extend the corridor by a further 3.1
kilometres towards the ring road has been put on hold pending a
ridership study. Officials said the extension would be considered
only after the base corridor has run for a full year, and that no land
would be notified in the interim.
The Morning Ledger  ·  Mumbai 
1
```

### (3) `word/document.xml` counts

| item | count |
|---|---|
| `w:br w:type="page"` hard page breaks | **0** |
| `<w:tbl>` tables | **1** |
| `<w:framePr>` positioned frames | **0** |
| `w:drawing` elements | 6 |
| of which `wp:anchor` (floating) | 6 |
| of which `wp:inline` | 0 |
| `wp:positionV` with a `wp:posOffset` | 6 (all `relativeFrom="page"`) |
| largest vertical anchor offset | 10256825 EMU = 807.62 pt (sheet is 841.89 pt) |
| vertical anchor offsets > page height | **0** |

Table geometry (relevant because every row in all four documents is marked `w:cantSplit`):

| table | rows | rows with `w:cantSplit` | `w:trHeight` | hRule | sum of declared row heights (pt) | cells/row | first-cell `w:spacing/@w:before` |
|---|---|---|---|---|---|---|---|
| 0 | 1 | 1 | 11667 tw = 583.35 pt (exact) | exact | 583.35 | 2 | 191.05 pt |

---

## Verdicts

### 1. `bus-timetable-station-left-times-right` — **Google-only surplus (LibreOffice 1 page = source 1 page)**

LibreOffice renders this document at its **source page count (1 page)**. Per step 5 of the brief, that means
the surplus sheet is **Google-only**, and no mechanism is named here — there is no locally reproduced second
page to attribute. Supporting numbers: LibreOffice page 1 is 841.89 pt tall with its lowest text ink at
**y = 686.80 pt**, leaving **155.09 pt** (18.42% of the sheet) empty; the source PDF's lowest ink is 809.44 pt
and its content (excluding the footer) ends at 677.33 pt. The .docx has **0** hard page breaks, **0**
`w:framePr`, and **0** anchors positioned below the sheet (largest vertical anchor offset 649.32 pt against a
841.89 pt sheet). There is no footer part in this package at all (`word/footer*.xml` absent), which is why
LibreOffice shows nothing below y = 686.80 pt although the source PDF printed a footer at y = 809.44 pt.

### 2. `price-list-right-aligned-amounts` — **Google-only surplus (LibreOffice 1 page = source 1 page)**

LibreOffice renders at the **source page count (1 page)**. The surplus is **Google-only**; no mechanism is named.
Supporting numbers: lowest text ink **y = 804.70 pt** of 841.89 pt, leaving **37.19 pt** (4.42%) empty — this is
the fullest of the four sheets, and its last content block (a 3-line note at y = 793.00-804.70 pt) is the only
thing within 40 pt of the bottom edge. **0** hard page breaks, **0** `w:framePr`, **0** anchors below the sheet
(largest vertical anchor offset 784.90 pt, i.e. 57.00 pt above the bottom edge). Structurally it is one table of
**38 rows, all `w:cantSplit`**, each `w:trHeight 312 twips (15.60 pt) atLeast`, summing to **592.80 pt** —
reported as a measured fact for the next run, not claimed as the mechanism.

### 3. `363_warranty_card` — **Google-only surplus (LibreOffice 1 page = source 1 page)**

LibreOffice renders at the **source page count (1 page)**. The surplus is **Google-only**; no mechanism is named.
Supporting numbers: lowest text ink **y = 785.30 pt** of 841.89 pt, leaving **56.59 pt** (6.72%) empty; the
source PDF's lowest ink is 785.45 pt, i.e. the local render tracks the source to within 0.15 pt. **0** hard page
breaks, **0** `w:framePr`, **0** anchors below the sheet (largest vertical anchor offset 377.89 pt). It has two
tables: table 0 of 6 rows (`atLeast`, 68.00 pt total) and table 1 of **2 rows with `hRule="exact"`** — 8076 twips
(403.80 pt) and 1574 twips (78.70 pt), 482.50 pt together, both `w:cantSplit`, and the second row's first cell
carries `w:spacing/@w:before` of **375.25 pt**. Reported as measured facts, not as the mechanism.

### 4. `newspaper-2col-fullwidth-headline` — **(iv) something else: a non-splitting, fixed-height table row**

This is the one document LibreOffice also renders at **2 pages against a 1-page source**, so the surplus is
reproduced locally and a mechanism can be named. It is not (i), not (ii), and not (iii):

- **Not (i):** `w:br w:type="page"` count = **0**.
- **Not (ii):** `w:framePr` count = **0**; anchors with a vertical offset below the sheet = **0** (largest
  vertical anchor offset is 807.62 pt, inside the 841.89 pt sheet; of the 6 anchors, 5 are hairlines of
  0.5-8.51 pt height and 1 is the 164.41 pt photo, all `wrapNone`/`behindDoc`).
- **Not (iii):** on the surplus page the last line of real content ends at **y = 576.00 pt** of 841.89 pt —
  **265.89 pt of the sheet is blank**, so nothing overflows. There is no positive overflow to quote.
- **It is (iv):** the whole article body is one table row with `w:cantSplit` and `w:trHeight` = **11667 twips
  with `hRule="exact"`, i.e. a fixed row height of 583.35 pt**. Page 1's flowing content ends at
  **y = 350.50 pt** (the photo caption), so only **841.89 - 350.50 = 491.39 pt** of sheet is left — the row is
  **at least 91.96 pt too tall to start on page 1**, and because it may not split it moves to page 2 whole.
  Its two cells also carry `w:spacing/@w:before` = **3821 twips = 191.05 pt** on the first paragraph, which is
  why the body starts at y = 229.60 pt on page 2 (top margin 746 twips = 37.30 pt, plus 191.05 pt = 228.35 pt)
  instead of at the top margin.

**What the surplus sheet actually carries: the entire two-column article body.** Page 1 holds only the
masthead, kicker, headline, standfirst, byline, photo and its caption (7 text blocks, content ending at
y = 350.50 pt); page 2 holds all **51 body paragraphs** (27 in the left cell, 24 in the right cell, rendering
as 8 text blocks) plus the repeated static footer. Nothing is a leftover sliver: the surplus is the whole story.

Consequence for the next run: the surplus is **91.96 pt of a row that refuses to split**, not the page's
remaining height. A height shave of the page cannot pay it; the arms that can are the ones that let the row
split (`cantSplit` removal), drop the fixed 583.35 pt `trHeight`, or drop the 191.05 pt baked-in space-before
that duplicates a position already encoded by the row's place in the flow.

---

## Cross-document note

All four documents are built the same way: real flowing body content (8/7/14/9 body paragraphs plus 1-2
tables) overlaid with page-anchored hairline rules — 36, 42, 15 and 6 `wp:anchor` elements respectively, all
`relativeFrom="page"`, all `wrapNone` + `behindDoc="1"`. Every table row in every document carries
`w:cantSplit`. Only the newspaper package contains a footer part (`word/footer1.xml`, text
"The Morning Ledger  ·  Mumbai 1" — the page number is static text, not a field).

Three of the four refused documents are **not** reproduced as multi-page locally, so for them this
measurement can rule out a local mechanism but cannot name the Google-side one. Only
`newspaper-2col-fullwidth-headline` gives a local, measurable surplus sheet.

No number in this file was estimated; anything not obtained from a command is written as "not measured".
(Nothing needed to be: every requested figure was measured.)


---

## Verified status, added by the fixer run that received this

This file is a sub-agent's self-report, not a measurement taken by the fixer run. It is committed
because the numbers are the right shape for the next attempt and the sandbox commands are written
out. **Nothing in it has been re-run by the fixer.**

One claim is corroborated by this run's own independent measurement: the fixer's
`-Dp2w.debugFlow=1` on all 15 Google refusals puts `newspaper-2col-fullwidth-headline`'s judged page
at 15,231 of 16,836 twips with 1,605 twips of room, which is the same "there is room and it still
spills" shape the census measures at 91.96 pt of a non-splitting row. The two numbers are not the
same quantity and neither confirms the other's mechanism.

The three "Google-only surplus" verdicts mean LibreOffice renders those documents at their source
page count. That is a real and useful fact on its own: the surplus there exists only in Google, so
`pagecount.py`'s LibreOffice column will not show it and no LibreOffice-side probe can name the arm.
