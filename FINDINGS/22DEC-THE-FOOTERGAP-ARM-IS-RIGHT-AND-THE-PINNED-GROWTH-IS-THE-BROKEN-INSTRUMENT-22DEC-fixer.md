# THE FOOTERGAP ARM IS RIGHT, AND THE PINNED GROWTH IS THE BROKEN INSTRUMENT

**22 Dec 2026, fixer run. Stage B, queue row 1: `open:bank-statement-5-pages`.**

Attempt 1, recorded `reverted`. Nothing landed. This file is what the next run needs so it does not
spend its first hour on the same four measurements.

---

## 1. The row, and what is actually wrong with the document

`pending.py` row 1 on the engine in the tree (`bd92cc904b0c3beb`):

    Google fails 4 check(s): 18_displacement, 25_invisible_text, 44_header_footer, 59_shape_anchor
    LibreOffice: 45 of 47, failing 18_displacement, 44_header_footer

The source PDF is 5 identical pages (5 pages, 595.28 x 841.89 pt). Every page carries a running
header (9 lines, y 45.60-81.57) and a running foot at **y = 811.41**:

    HDFC Bank Ltd.  ·  A/c 50100234567890        Page N of 5

The body of the page ends at **y = 598.10**. The gap the page draws from the last body baseline
(596.69) to the foot row's baseline (816.38) is **219.69 pt = 4394 twips**.

Measured in LibreOffice, page 1, source vs render, engine `bd92cc904b0c3beb`:

| line | source y | render y | dy |
|---|---:|---:|---:|
| every body line, 115 of them | 45.60-591.70 | 42.70-588.80 | **-0.21 to -2.90** |
| `HDFC Bank Ltd. · A/c ...` | 811.41 | **615.30** | **-196.11** |
| `Page 1 of 5` | 811.41 | **619.30** | **-192.11** |

So this document is not a layout problem. **115 of its 117 lines are within 2.9 pt. The running foot
is 196 pt high, and that single line is all four failing checks.**

## 2. Where the 196 pt goes - measured, not reasoned

Two instruments, both needed, both cheap:

    -Dp2w.debugFlow=1 -Dp2w.debugBudget=1        # the per-page arms
    -Dp2w.debugTable2=1 (added this run)          # the table-to-flow anchor
    -Dp2w.debugPara2=1   (added this run)         # the row/paragraph that is written

The chain, with every number printed by the engine:

    ROW2 y=816.38 afterTable=-1.00 lastBaseline=596.69 newPage=false pitch=219.69 cols=2
         txt=HDFC Bank Ltd.  ·  A/c 50100
    FIT  enter budgetTw=16836 flowTw=12191 room=4645 beforeTw=4385 lineTw=9 squeeze=1.0
    FIT  exit gapM=4385                     <- fitPage reduces NOTHING
    SPACING-AUTO b=4247                     <- beforeTw + lineTw - boxTw(147)
    FOOTERGAP grow=3775 gave=3775 auto=13035 budget=16836
    SHAVELASTGAP want=3775 lastBeforeOnPage=4247 give=3775 -> 472
    emitted word/document.xml:  w:before="472"  on all 5 pages

**`fitPage()` is not the reducer.** It was handed 4385 tw and returned 4385 tw: the page has 4645 tw
of room and the gap fits. The 4385 -> 472 collapse is the FOOTERGAP arm at `DocxWriter.java:2763`,
which calls `shaveLastGap(pg, cellGrowTw)` with `cellGrowTw = 3775`, and `shaveLastGap` takes it out
of the only footer-scale gap on the page - the foot line's own 4247-tw placement gap.

## 3. The change that was tried, and why it is wrong

The arm's own comment (`:2771`) says the growth "must be real", and `cellGrowPinnedTw` is the part of
it "a row's own trHeight cannot absorb". On this page the engine prints **`pinned=0`** while the
charge is **3775 tw**. Read as "the debt is the pinned growth", that says the shave should not fire at
all - so the change was: use the pinned growth as the debt in the FOOTERGAP gate, in the amount
shaved, and in the `autoScopeTw` term that pays the same debt a second way at `:3365`.

Measured, all four legs:

| | before | after |
|---|---|---|
| LO, bank-statement-5-pages | 45/47, 44 + 18 | **46/47, 18 only** |
| LO, table-across-page-break-repeated-header | 45/47, 44 + 18 | **46/47, 18 only** |
| LO, gst-invoice-multipage-item-table / -with-qr-code / mutual-fund-statement | 45 / 43 / 43 | 45 / 43 / 43 (neutral) |
| LO foot line, bank-statement page 1 | 615.30 (196.11 pt out) | **800.5 (10.9 pt out)** |
| **Google, bank-statement-5-pages** | **ok, 5 pages** | **page_count_refused, 6 pages** |
| **Google, table-across-page-break-repeated-header** | **ok, 3 pages** | **page_count_refused, 4 pages** |

**The change cleared the scored check on the secondary renderer and added a page-count REFUSAL on the
primary one.** Google is primary; a refused document is never compared line by line, so the trade is
the wrong way round and the change was reverted in full. `regress.py --check` PASS after the revert.

Measured through Drive, release `fixer-22dec-pinned-debt`, suffix `pd1` - the five documents whose
`word/document.xml` the build moves are exactly: bank-statement-5-pages, gst-invoice-multipage-item-table,
gst-invoice-with-qr-code, mutual-fund-statement, table-across-page-break-repeated-header.

## 4. WHAT THIS PROVES - the next run's starting point

**The FOOTERGAP arm is not the defect. It is doing its job.** Giving up the foot's 213 pt gap is what
keeps that page at 5 pages in Google. Spending the gap puts the page over the sheet and Google answers
with a sixth page. Any future attempt that restores the gap without fixing the thing below will
reproduce exactly this result.

**`cellGrowPinnedTw` reads 0 on a page where Google demonstrably applies about 189 pt of growth.**
That is the contradiction this run leaves behind, and it is the whole of the row:

* the arm charges `cellGrowTw = 3775` tw (188.75 pt) of table growth for this page;
* `cellGrowPinnedTw = 0`, i.e. the instrument says the renderer will apply none of it;
* LibreOffice renders the table row for row at the source's own y - so LO applies none of it;
* **Google's page count says it applies all of it** - restoring 188.75 pt of gap pushes a 5-page
  document to 6.

So the pinned measurement is not a property of the document, it is a property of a renderer, and it is
being computed as if the renderer were LibreOffice. On a page whose rows are written
`w:trHeight w:val="360" w:hRule="atLeast"` (18 pt) against 18.4 pt of content, LibreOffice absorbs the
0.4 pt into the row and Google lays its own line box - which is the 1.18 em term `googleLineExcessTw`
already computes (`:6645`). **The next attempt should measure `cellGrowPinnedTw` against Google's own
render of the table rather than against the `atLeast` slack**, and the instrument to do it with is the
one this run built: release + `gcheck.py --tag <tag> --suffix <label> --stems-from <file>`.

Do not spend an attempt on the shave dose, on `fitPage`, or on `GAP_CAP_TW`. All three were measured
this run and none of them is what moves this line: `fitPage` returned the gap unchanged, and the cap
is 20000 tw because `pageFits` is true on every one of the five pages
(`GAPS fits=true bands=true spend=true ph=841.8898` x5).

## 5. Instruments added this run, worth reusing

All are `-D`-gated prints with no behaviour change; they were used from a dirty tree and are not
committed, so re-add them:

* `-Dp2w.debugTable2=1` at `DocxWriter.java:10762` prints `TBLBOTTOM rowBottom=573.75 t.bottom=574.00
  lastRowTop=555.0 lastRowHeightTw=375 lastRowContentTw=208 extent=460.00 inColumn=false flowY=114.00`
  - the table-to-flow anchor, which is where a foot line's placement starts.
* `-Dp2w.debugPara2=1` prints one `PARA2`/`ROW2` line per written paragraph/row with `y`,
  `afterTable`, `lastBaseline`, `newPage`, `pitch`, `flowY` and the text. This is what showed the foot
  is written by `flowRow()` (it is a two-field tab row), not by `flowFromBox()`, which is why a
  `flowFromBox`-only instrument reads nothing.

## 6. Cost of this row so far

Attempts 1 of 3. Engine builds are 8 s; a full corpus convert is 4.1-4.6 min at `-j 4`; the Google
leg for five documents is one `gh release create` + five uploads + one `gcheck.py` call, about 60 s.
There is no excuse for reasoning about this class without measuring both renderers.

---

## 7. THE DOSE, MEASURED IN GOOGLE'S OWN EXPORT - read this before attempt 2

The falsified build's Google export is kept at
`/scratch/work/p2w/gverify/gd/bank-statement-5-pages.refused.pdf` (6 pages). It says exactly how much
the page overflowed by, and it turns this row from "the arm is wrong" into a dose.

| | measured |
|---|---:|
| LO, last body line | 588.8 |
| **Google, last body line** | **624.0** |
| Google's real table growth on this page | **35.2 pt** |
| the arm's charge, `cellGrowTw` | **188.75 pt** (3775 tw) |
| `cellGrowPinnedTw` | **0** |

**All three numbers disagree, and that is the whole row.** The charge over-states Google's real growth
by 5.4x; the pinned term says there is none. Neither is the number the arm needs.

And the overflow is tiny. On page 1 of that export the body ends at **624.0** and the foot row did not
fit, so Google broke the page and put the two foot lines alone on page 2 at y 0.7 and 2.4 - a page
carrying one line, which is the classic refusal shape. Page 1 had `841.89 - 624.0 = 217.9 pt` left and
the foot needed its 213 pt gap plus its own line box. **It missed by a few points, not by 189.**

**AND A DOSE OF THE SHAVE CANNOT FIX THIS ROW. Work the arithmetic before spending attempt 2 on it.**

The foot is drawn at y 811.41 and Google's body ends at 624.0. The gap between them is
`811.41 - 624.0 = 187.4 pt`, and the foot's own line box takes it past 820. The sheet is 841.89. So the
foot is placeable in Google only if the body ends near `841.89 - 213 = 629` - and it ends at 624, which
is 5 pt short. **That is the whole margin, and it is why a shave of 3775 tw refused the page while a
shave of zero refused it too: there is no shave in between that both keeps the foot at 811.41 and keeps
five pages.**

Give up more and the foot leaves the band (44 fails anyway); give up less and the page breaks (the
document is refused, which is worse than any check). Measured: the band's floor is 0.90 x 841.89 =
757.7, so the foot can be anywhere from 757.7 to 811.41 - and `18_displacement`'s tolerance on a 6.4 pt
run is 4.48 pt, so a foot parked at 758 is 53 pt out and fails 18 regardless. **There is no position
that clears both 44 and 18 on this page.**

**The row's real subject is the 35.2 pt.** Google lays this table 35.2 pt taller than the source and
taller than LibreOffice, and every other number in this file is downstream of that. Attempt 2 should
attack the table's line box in Google - the 25 cell paragraphs written `w:trHeight w:val="360"
w:hRule="atLeast"` against 18.4 pt of source row pitch, with `googleLineExcessTw` charging 151 tw per
cell paragraph where the measured growth is 1.4 pt per row. `cellGrowTw` (188.75 pt) and
`cellGrowPinnedTw` (0) are both wrong about it by an order of magnitude in opposite directions, so
neither can be the dose.

**Do not spend attempt 2 on the shave dose.** It was worked through above and there is no value of it
that clears this document. Spend it on the 35.2 pt.
