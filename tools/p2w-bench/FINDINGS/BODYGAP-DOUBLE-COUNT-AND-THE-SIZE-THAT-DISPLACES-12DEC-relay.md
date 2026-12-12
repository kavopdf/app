# 12 Dec 2026 (relay, 23:10-00:35 IST) — the body-gap arm could never fire, and the size that clears a page is the size already measured to displace

**Stage A.** Google refused 20, LibreOffice refused 7, both read on `30b5fab92ee3657c` (the engine in
the tree), 244 of 244 measured on both legs. Only `[page-count]` rows may be taken.

**Result: nothing landed. Two documents were measured CLEAN through Drive and the change was still
reverted, because the same change moves 72 of 244 documents.** The numbers are below.

---

## 1. The defect: the arm's own arithmetic made it unreachable

`DocxWriter.java` carries an arm written for exactly this class — *"THE JUDGED HEIGHT UNDER-COUNTS
GOOGLE, AND THE LAST BODY GAP PAYS THE DIFFERENCE"* — sized by `GOOGLE_UNDERCOUNT_TW` (1531). It
read:

```java
int judgedSlackTw = pageBudgetTw - (writtenTw + googleExtraTwSeen);
```

`writtenTw` is assigned `autoTw` by the rewrite immediately above it, and `autoTw` is the page's
height **with Google's line boxes already in it**; the same block then zeroes `ctx.googleExtraTw`.
So on every rewritten page the arm added the excess a second time.

Measured, `-Dp2w.debugFlow=1`, tree engine `30b5fab92ee3657c`:

```
300_prescription_rx  AUTOPAGE exact=16002 google=18753 extra=2751 budget=16836 auto=16664
                     -> true slack 16836-16664 = +172, the arm read 16836-19415 = -2579 and returned
```

Nine of the seventeen +1-page refusals are in that state: the model calls the page full, Google
answers with a second sheet, and the one arm that pays the measured Google undercount was blocked by
arithmetic, not by a measurement.

Second defect in the same arm: the subject. `shaveLastBodyGap()` reads the **second-to-last**
`w:before` and refuses unless that one gap alone can pay. On these pages the second-to-last gap is
ordinary line spacing — 31 twips on `300_prescription_rx`, 91 on `363_warranty_card` — while the gap
with the room is the footer-scale pin above the last block (1371 and 7505 twips). `shaveGapThatCanPay()`
already exists, already walks from the last gap backwards, already takes only a
`FOOTER_SHAVE_MIN_TW`-scale gap outside a table, and already refuses a partial payment.

## 2. Fixed, it fires — and at the documented size it buys nothing

`judgedTw = autoRewrote ? writtenTw : writtenTw + googleExtraTwSeen`, subject
`shaveGapThatCanPay()`, target `GOOGLE_UNDERCOUNT_TW` (1531). Built, converted, and paid:

| document | slack | want | gave | page 1 ink after (Google) | pages |
|:--|--:|--:|--:|--:|--:|
| `300_prescription_rx` | 172 | 1359 | 1359 | 768.5 of 841.9 | **2** |
| `341_shipping_manifest` | 210 | 1321 | 1321 | 469.2 of 595.2 | **2** |
| `330_cad_drawing_sheet` | 158 | 1373 | 1373 | 593.9 of 595.2 | **2** |
| `price-list-right-aligned-amounts` | 649 | 882 | 882 | 831.6 of 841.9 | **2** |

Four real Drive round trips (`upload` → `GOOGLEDRIVE_CREATE_FILE` as a Google Doc → export to PDF →
page count). Every one still refused. The reason is visible in the last column and it is not the
reserve: on `341` the trailing pin is 122 pt tall and 126 pt of sheet was left, and on `330` page 1
is already at 593.9 of 595.2. **The reserve was short by 200-400 twips on the tight ones and by
~1200 on the block-bearing ones.**

## 3. At 2400 it clears two — and changes 72 documents

`BODY_GAP_TARGET_TW = 2400` (the value the 12 Dec reserve sweep measured on `300_prescription_rx`:
2000 → 2 pages, 2400 → 1). Three more Drive round trips:

| document | pages before | pages after | page 1 ink |
|:--|--:|--:|--:|
| `300_prescription_rx` | 2 | **1** | 820.8 of 841.9 |
| `341_shipping_manifest` | 2 | **1** | 564.9 of 595.2 |
| `price-list-right-aligned-amounts` | 2 | **2** | 831.6 of 841.9 |

`300` at 820.8 is **byte-for-byte the number the `-Dp2w.fitreserve=2400` sweep produced** in
`REWRITE-RESERVE-THE-RIGHT-NUMBER-THE-WRONG-SHAVE-12DEC-fixer.md`. That is the tell: this arm, at
this size, *is* the fitreserve sweep — and the fitreserve sweep is the one the gate refused with
40 documents deepening their debt.

The corpus diff says the same thing without Drive. Full `ConvertAll` of 244 with the change against
the corpus `pod-prep` converted from HEAD:

```
CHANGED 72 of 244 word/document.xml
```

The arm fires on 7 pages of the 17 +1-page refusals, but `shaveGapThatCanPay` is not a
refused-page test — it is a "page within 2400 twips of the paper that carries a footer-scale gap"
test — and 65 pages of documents that Google already renders correctly match it. Shaving their
trailing pin moves that block up by up to 120 pt: displacement bought for two pages across 72
documents, which is the trade `OWNERSHIP.md` §5 forbids.

**Reverted whole.** Tree rebuilt to `30b5fab92ee3657c` (verified by fingerprint and by the absence
of any `BODYGAP` line on a fresh conversion). Nothing was committed to the engine.

## 4. What this settles for the next run — do not re-derive

* The `GOOGLE_UNDERCOUNT_TW` arm's double-count is real and its subject is wrong. Both are written
  down here; a future run does not have to find them again.
* **The size is not the lever.** Every size that clears a page moves the page's trailing block, and
  the trailing block is exactly what Google pushes to the next sheet. The reserve and the shave are
  the same knob at two settings, and both were swept.
* **The remaining question is WHERE the trailing block is written, not how much gap is above it.**
  `footPart()` already turns a running foot into a section footer for a one-page document
  (`DocxWriter.java:2589` — `if (result.pages.size() != 1) return xml;`). On `300_prescription_rx`
  the disclaimer is still a body paragraph with `w:before="1371"` that Google can push, and it is
  pushed. A block written as a section footer cannot create a sheet. That is the untried arm and it
  is the one this measurement points at.
* Measured for the record, and it does not work: **`<w:docGrid>` is not Google's height.**
  `eq-matrix-05` renders 2 pages with page 1 ink at 841.2 of 841.9; stripping `<w:docGrid>` from the
  same `.docx` and pushing it through Drive gives **2 pages and the identical ink 841.2**. The
  `linePitch="360"` grid is not what inflates the render.
* `eq-matrix-05` is a different defect from the other nineteen: the model reads `written=8447`
  (422 pt) for a document Google lays across 1463 pt. Its equations are anchored text boxes and the
  Google render tears them apart. It is not a page-count arm's document and should not be counted as
  one when the class is sized.

## 5. Live state at the end of this run

```
Google      : 20 refused, 13 pass every check offered, of 244   (gverify.py --report)
LibreOffice :  7 refused, 66 pass every check offered, of 244   (gverify.py --matrix)
engine      : 30b5fab92ee3657c - unchanged, tree rebuilt from it
```

Attempts recorded: 1, on `00_page_count` (now 29), outcome `reverted`, moved 0, completed 0.
