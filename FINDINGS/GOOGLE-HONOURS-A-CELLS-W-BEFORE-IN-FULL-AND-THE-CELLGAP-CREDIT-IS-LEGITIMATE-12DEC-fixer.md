# Google honours a cell's `w:before` in full. The CELLGAP arm's credit is legitimate.

**12 Dec 2026 · fixer slot 03:54 IST · STAGE A · `[page-count]` · attempt on `page-count:payslip-label-left-amount-right`**

## The question this answers

The landed CELLGAP arm (`DocxWriter.java:1944`, `shaveTableGaps` at `:1016`) pays a page's unpinned
table growth out of `w:before` **inside table cells**, and then subtracts that payment from the
page-fit ledger:

```java
   cellPaidTw = shaveTableGaps(pg, cellPinnedTw);
   if (cellPaidTw > 0) {
       writtenTw -= cellPaidTw;
       ctx.flowTw -= cellPaidTw;
   }
```

The 01:58 run's finding (`FINDINGS/12DEC-FOUR-GOOGLE-LEVERS-DEAD-ON-TABLE-ROWS-AND-THE-ROW-PITCH-IS-THE-CAUSE-fixer.md`)
asserted that this payment is invisible to Google - *"paid=3904 was paid where Google cannot follow
it"* - and the pending row for `76_devanagari_table` says the same in the queue's own words: *"the
height the page is JUDGED against under-counts Google by ~700-930 twips."* If that is true, the model
believes pages fit that do not, `ctx.autoPage` never fires on them, and the fix is to stop crediting
the payment. **It is not true, and the change that rests on it must not be made.**

## The measurement

One `.docx`, two identical six-row tables, `Ag 1,234.00` at 10 pt in one cell per row. The only
difference is the cell paragraph's `w:before`: **table 1 = 0, table 2 = 300 twips (15.00 pt)**. Same
document, so both tables are laid by the same renderer in the same export. Row pitch is the delta
between consecutive text baselines.

| renderer | table 1 (`w:before="0"`) | table 2 (`w:before="300"`) | difference |
|:--|--:|--:|--:|
| LibreOffice 7.4.7.2 (`soffice --convert-to pdf`) | 14.1-14.2 pt | 29.1-29.2 pt | **+15.0 pt** |
| Google Docs (Drive: upload -> copy to Doc -> export PDF) | 12.47-12.48 pt | 27.47-27.48 pt | **+15.0 pt** |

**Both renderers charge the cell's `w:before` in full, to the twip.** 300 twips is 15.00 pt and both
laid exactly 15.00 pt more. The CELLGAP payment is therefore real in Google, the ledger is right to
subtract it, and the under-count the queue describes has some other cause.

Two numbers worth keeping, from the same export:

* **Google lays a 10 pt cell line at 12.47 pt = 1.247 em**, and LibreOffice lays the same line at
  14.20 pt = 1.420 em. In a table cell Google is the SHORTER renderer - so a table document that
  spills in Google is not spilling because Google's cell box is taller than the one LibreOffice used.
* The 02:55 probe's finding stands: `w:line` in a cell moves nothing in Google (0 to 300 twips, flat
  at 12.4-12.5 pt). **The cell's declared line box is ignored; its space-before is not.** Those two
  halves are what the model must keep apart, and today it does.

## What this closes

* The "stop crediting the shave to the Google test" arm: **refuted before a build**, on a live Drive
  render. Landing it would have fired the page rewrite on pages whose Google height really does fit,
  which is the exact regression `DocxWriter.java:1408-1410` records twice
  (`76_devanagari_table` 8.10 -> 63.28, `script-devanagari-heavy-08` 1.69 -> 93.31).
* The row-pitch finding's claim that the CELLGAP arm "cannot clear this document" because it pays
  inside the row: the payment does reach Google. That sentence in the 01:58 finding is wrong on its
  mechanism and should be read with this file. (Its other four refutations - `noWrap`, autofit,
  `trHeight exact` in Google, and anchored shapes - are unaffected and still stand.)

## What is still open, named

The under-count is real and unlocated. Measured this run with `-Dp2w.debugBudget=1` on the tree
engine `fd52b32025558764`:

```
320_balance_sheet_statutory       written=15640 extra=1271 pinned=1814 cellGrow=3507 budget=16836
330_cad_drawing_sheet             written=11339 extra=766  pinned=654  cellGrow=1640 budget=11904
341_shipping_manifest             written=11507 extra=750  pinned=1300 cellGrow=3450 budget=11904
payslip-label-left-amount-right   written=15365 extra=1323 pinned=3153 cellGrow=3706 budget=16836
bus-timetable-station-left-times  written=16159 extra=1299 pinned=4224 cellGrow=6303 budget=16836
price-list-2col-dense-right       written=16215 extra=933  pinned=5561 cellGrow=7262 budget=16836
```

`payslip` is the one to read: the CELLGAP arm paid all 3153 twips, so the ledger reads
15365 + 1323 = 16688 against 16836 - **148 twips of slack** - and the page was written as it stood
(`w:lineRule="auto"` count in its own `.docx`: **0**). Google renders it at **2 pages**, and its
surplus page carries 17 words, 108 chars and 1 drawing. On the same page the other five documents'
rewrites DID fire (auto paragraphs: 320 = 7, 330 = 5, 341 = 4, bus-timetable = 7, price-list = 5) and
Google refuses them too. So the construct fires and the refusal survives: **the remaining height is
something the model does not charge at all**, and it is not the cell's line box, its space-before, its
row height or its width - all four are now measured.

The next arm should measure the flow the model charges nothing for at all: `flowParagraph`
(`DocxWriter.java:6353`) writes **no `w:spacing`**, so `spacingTw` charges it 0 and `googleExtraTw`
charges it 0, while Google lays a full line box for it. That is the only emitter in the writer that
both halves of the model are blind to, and it is one function.

## Reproduction

The Google leg is one upload and one export:

    python3 tools/p2w-bench/gmeasure.py --drive probe3-cellbefore.docx <s3key>
    # then read the baseline deltas out of /scratch/work/exp/probe3-cellbefore.pdf

The LibreOffice leg needs no Drive:

    soffice --headless --convert-to pdf --outdir /scratch/work /scratch/work/probe3-patched.docx

The build is 40 lines of python-docx plus a `word/document.xml` patch that inserts
`<w:spacing w:before="N" w:after="0"/>` into every cell paragraph of one table.
