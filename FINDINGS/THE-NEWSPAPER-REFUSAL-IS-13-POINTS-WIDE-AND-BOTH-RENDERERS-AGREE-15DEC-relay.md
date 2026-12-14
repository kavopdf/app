# THE `newspaper-2col-fullwidth-headline` REFUSAL IS 13 POINTS WIDE, AND BOTH RENDERERS AGREE IT IS THERE

15 Dec 2026 (the :50 slot, relayed after the :50 claim was found dead) — engine in the tree
`ee5a5b45773ee07f`, corpus rebuilt on it this run (244/244, content-identical to the inherited cache).

## Why this document and not another

It is one of only **four** of the 21 refusals that is refused on BOTH renderers
(Google 2 pages for 1, LibreOffice 2 for 1). A Google-only refusal can be a disagreement about a
construct; a refusal both readers make is a defect in the document the engine wrote. Four of the 21
are in that class (`041122`, `Account_Opening_Form_Fillable_filled`, `59_landscape_mixed_portrait`,
`newspaper-2col-fullwidth-headline`), and this is the smallest of them.

Measured, not argued: `soffice --headless --convert-to pdf` on this tree's
`p2w/out/newspaper-2col-fullwidth-headline.docx` gives **2 pages**, and the source PDF has **1**.
Both renderers agree.

## What the second page is

Page 1 of the LibreOffice render carries the whole masthead and nothing else that belongs there:

    35.1 -  46.1   VOL. CXII · No. 47
    38.3 -  45.3   MUMBAI · TUESDAY, 3 NOVEMBER 2026 · 16 PAGES
    49.5 -  80.5   THE MORNING LEDGER
   139.2 - 146.2   CIVIC INFRASTRUCTURE
   149.3 - 172.3   Metro eastern corridor clears its last
   197.7 - 220.7   hurdle, work to begin before monsoon
   249.2 - 258.7   Final alignment approved after seven years; 14.2 km ...
   265.4 - 272.4   By ANANYA IYER and ROHIT DESHPANDE · MUMBAI
   808.8 - 819.8   The Morning Ledger · Mumbai          (running footer)

**The flow stops at y = 272.4 with 570 pt of paper still under it.** Everything below that — the
whole two-column article, 52 lines — is on page 2.

## The arithmetic, from the emitted bytes

The article is one table, one row:

    <w:trHeight w:val="11667" w:hRule="exact"/>        = 583.35 pt
    <w:tblInd w:w="794" w:type="dxa"/>                 (the body column, not the page)

The source draws that body block from y = 343.45 to y = 710.63 — **367.18 pt**, two columns side by
side. So:

| quantity | source | engine | error |
|:--|--:|--:|--:|
| body block top | 343.4 pt | 272.4 pt (the flow's position after the byline) | **-71.0 pt** |
| body block height | 367.2 pt | 583.4 pt (the pinned `w:trHeight`) | **+216.2 pt** |
| bottom | 710.6 pt | 855.8 pt on an 842 pt sheet | **+13.2 pt over** |

The row is written 216 pt taller than the block the page drew, and placed 71 pt higher. Either
error alone still fits (272 + 367 = 639; 343 + 583 = 926 — no, that one does not). Together they
put the row's bottom 13.2 pt below the paper, the flow cannot place it, `fitPage` returns null, and
`breakPage` moves the entire article to a second sheet.

**The refusal is 13 points wide.** That is the useful number: this is not a document that needs
150 pt of shaving, it needs the row height to be computed as the block's own height.

## What this refutes

* The 13 Dec refusal map described this document as "band row at rowTop 169.80 where Google starts
  it at 288.0 → 864.60 on 842". Measured here on the tree engine, the row is placed at 272.4 and is
  583.35 pt tall; the rowTop 169.80 figure is not this build and must not be carried forward.
* A page-count arm that pays a *predicted* overrun has nothing to pay here: the model's own row
  height is what overflows, so `googleExtraTw` is not involved and every `shaveEvenly`/`cellUnpaidTw`
  arm is measuring the wrong quantity on this document. That is consistent with the 14 Dec finding
  that eight shave arms moved 20-77 documents each and cleared one.

## The axis this leaves, named and NOT attempted

The row height is written from a sum over the row's cell paragraphs (`rowContentTw` / `rowGrowTw`,
`DocxWriter.java:9410` / `:9412`), and 583.35 / 367.18 = 1.59. A row whose cells are two
side-by-side columns must be as tall as its TALLEST cell, not as tall as its lines added together;
1.59 is close to what "both columns counted" would give on a 52-line article. That is the
hypothesis, and it is **a hypothesis**: this run did not build it, so it is not measured, and a run
that takes it must convert 244, score the slice, and pass `regress.py --check` before it believes
anything.

No engine change was landed this run, so no `ATTEMPTS.json` row is owed and none was written.

## Falsification

The 583.35 pt is read straight out of `word/document.xml`, and 367.18 pt is measured from the source
PDF's own text bounding boxes; both are reproducible in two commands. The claim that the two errors
together are what breaks the page is wrong if the row would still not fit at 343.4 + 367.2 = 710.6 —
it would, by 131 pt. The claim that both renderers agree is wrong if the LibreOffice render is not
2 pages; it is, and the Google render of the same bytes is 2 pages too (measured through Drive this
run, hash-attributed, `--suffix relay15a`).
