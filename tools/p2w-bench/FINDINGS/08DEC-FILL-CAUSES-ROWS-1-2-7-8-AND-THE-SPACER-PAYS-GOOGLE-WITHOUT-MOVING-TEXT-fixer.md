# The cell fill causes four regression rows outright, and the row height it buys for Google can be paid with a spacer instead of the text

**08 Dec 2026 · fixer · `regression:35_four_typefaces_one_page` (pending.py row 1) · attempt 4 of 5**

## What was measured, and on what

One engine build per row, converted and scored with `measure1.py` (which converts the PDF with the
engine in the tree and scores it against the source). Every number below is a whole-document
measurement, not a sample of pages.

The construct under test is the single-line cell fill of `33863086` (27 Nov), `DocxWriter.java:7631`:

```java
int deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw;
if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
        && !rungToPitch && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
    cellBeforeTw = rowHeightTw - cellBoxTw;   // move the glyph to the row's foot
}
```

## 1. The fill is the sole cause of four of the regression rows, and removing it restores every one to its 15 Nov baseline exactly

Built with the guard forced false (no fill, nothing else changed), each document converted and scored:

| row | document | at HEAD | fill off | 15 Nov baseline |
|--:|:--|--:|--:|--:|
| 1 | `35_four_typefaces_one_page` | **9.10** | **2.19** | 2.19 |
| 2 | `33_sans_nondefault_body` | **10.73** | **4.49** | 4.49 |
| 7 | `02_stamp_rotated_15deg_upleft` | **3.68** | **0.00** | 0.00 |
| 8 | `374_org_chart` | **8.84** | **5.92** | 5.92 |

All four land on their baseline digit for digit. `10_stamp_as_image` (row 3) is unchanged at 5.90 -
it is a different construct and the fill is not its cause.

## 2. The share-of-row bound cannot be tightened past this document (attempt 4)

`deficitTw * 4 <= rowHeightTw` (a quarter of the row) was tightened to `deficitTw * 5 <= rowHeightTw`
(a fifth). Built, and five documents measured against HEAD:

| document | HEAD | fifth-of-row bound |
|:--|--:|--:|
| `35_four_typefaces_one_page` | 9.10 | **9.10** |
| `33_sans_nondefault_body` | 10.73 | 10.73 |
| `360_restaurant_menu` | 50.18 | 50.18 |
| `73_marksheet_subject_marks_grade` | 7.95 | 7.95 |
| `79_inr_indian_digit_grouping_table` | 7.77 | 7.77 |

**Not one document moved.** Read out of the emitted XML with the fill off, this document's cells
carry three different natural `w:before` values in a 380 tw row with a 12 tw line:

| natural `before` | deficit tw | share of row |
|--:|--:|--:|
| 308 | 60 | 15.8 % |
| 294 | 74 | 19.5 % |
| 288 | 80 | 21.1 % |

60, 74 and 80 tw are the exact deficits that are **load-bearing** elsewhere: 60 on
`79_inr_indian_digit_grouping_table`, 74 on `68_journal_wide_table_spanning` and
`73_marksheet_subject_marks_grade`, 80 next to `370_offer_letter`'s 83. This document's own cells
straddle the whole must-fill range, so any bound that excludes them also drops a fill that is
carrying another document. That is the third independent refutation of a threshold on this
construct (48 tw, 07 Dec: 35 better / 5 worse; 60-80 tw, 08 Dec: 35 better / 5 worse; share of row,
this run: no movement at all).

## 3. The row height can be bought for Google without moving the text - measured on this document

The fill exists for one reason, stated in its own comment: Google drops `w:trHeight` and lays the
row at the cell's content height, so a short cell ramps the table. The fill pays that by moving the
glyph to the row's foot, which is a LibreOffice-visible move of the whole deficit.

The same content height can be bought with a **zero-width trailing paragraph** of the deficit's
height instead: the text keeps the page's own `w:before`, and the cell's content is still
`rowHeight` for a renderer that lays rows by content.

Tested by hand-editing the emitted XML of this document (36 spacers, one per short cell) and
scoring it:

| build | share5 | share1 | median | p90 |
|:--|--:|--:|--:|--:|
| HEAD (fill) | 9.10 | 23.33 | 1.92 | 4.32 |
| fill off | **2.19** | 4.42 | 2.40 | 17.76 |
| **spacer, no fill** | **2.22** | 6.41 | 1.44 | 16.32 |

2.22 against a baseline of 2.19, for a construct that leaves the text where the page drew it.

## Why this is a lead and not a patch

**The spacer is equivalent to no-fill on the LibreOffice leg, and that table is already known to be
refused**: `fill deleted outright` measured 43 documents improved and 9 worse, worst
`itr-computation-with-slab-table` 17.16 -> 31.23 (07 Dec, five builds). The spacer inherits that
exactly, because in LibreOffice it changes nothing the fill changed - the text goes back to the
page's own baseline in both.

So the blocker is not the fill's place and not its size. It is the **nine documents whose
LibreOffice score prefers the glyph at the row's foot**, and the only thing that can move them is
the cell's own baseline measurement, which attempt 5 of 07 Dec already proved is `NaN` on the
single-line path (`yOf(t, r, c)`).

## What is true now that was not true this morning

1. Four regression rows (1, 2, 7, 8) are the fill, exactly, and each returns to its baseline to the
   hundredth when the fill is off. There is no separate defect to hunt in them.
2. This document's cells carry deficits 60 / 74 / 80 tw - the entire load-bearing range - so it is
   not a document a threshold can be drawn around. Do not spend another attempt tuning a number.
3. The Google row height the fill buys has a second, non-displacing payment (the spacer paragraph),
   measured at 2.22 vs a 2.19 baseline. If the nine are ever separated, the spacer is the construct
   that lands, not a bound.
4. `10_stamp_as_image` (row 3, 5.90, zero attempts) is **not** the fill - it stays 5.90 with the
   fill off. It is untouched work.

Engine reverted. `regress.py --check` on the reverted tree is the state this finding leaves.
