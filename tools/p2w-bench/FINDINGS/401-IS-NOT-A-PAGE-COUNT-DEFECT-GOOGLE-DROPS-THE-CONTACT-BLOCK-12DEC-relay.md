# 401_trifold_brochure IS NOT A PAGE-COUNT DEFECT - GOOGLE DROPS ITS CONTACT BLOCK - 12DEC-relay

Engine in the tree: `30b5fab92ee3657c`. Every number below was measured in this run through
Google Docs itself (upload the .docx, convert to a Google Doc, export as PDF, count pages with
PyMuPDF), not read from the store.

## What was measured

The store calls `401_trifold_brochure` a page-count refusal: source 1 page, Google 2
(`pagecount.py`). The last open hypothesis for it (digest item 5,
`WHY-GOOGLE-BREAKS-EARLY-341-330-401-12DEC-geneA-01-fixer.md`) was that the empty trailing
paragraph carrying 21 anchored drawings **is** page 2. Three variants were built from the HEAD
.docx and each was rendered through Drive.

| variant | what changed | LibreOffice | Google | page 2 |
|---|---|---:|---:|---|
| HEAD | - | 1 | **2** | empty |
| A - anchors moved onto the last text-bearing paragraph | carrier `<w:p>` removed, its 21 runs appended to `ESFR, throughout` | 1 | **3** | page 1 EMPTY, page 2 holds the text, page 3 empty |
| B - full-sheet anchor shrunk 1 pt | `cy="7560000"` -> `cy="7548000"` on both full-sheet anchors | 1 | **2** | empty |
| C - trailing carrier dropped entirely | last `<w:p>` (21 anchors) deleted, 26 -> 5 anchors | 1 | **2** | empty |

Variant C is the decisive one: with the carrier paragraph and all 21 of its anchors gone, Google
still answers two pages and page 2 is still empty. **The carrier is not page 2. The hypothesis is
refuted.**

Variant A is worse in a way that is worth keeping: attaching the anchored panel to a paragraph
that carries text makes Google move that whole paragraph to a new sheet, and the document becomes
three pages with an empty first one. So "fold the carriers onto the last text paragraph" - the
shape `merge-anchor-carriers.py` implements - is not a safe fix for this document either.

## The defect this document actually has

    source page 1            444 characters
    docx, all <w:t>          421 characters
    Google page 1            342 characters
    Google page 2              0 characters

Google's page 1 is missing the whole contact block - `CONTACT US`, `Meridian Industrial Parks Pvt
Ltd`, `Survey 142/2, Chakan, Pune 410501`, `leasing@meridian.example`, `+91 20 4123 8890`. Those
words are present in the .docx and absent from Google's render, and page 2 is empty, so they are
not paginated: they are dropped.

`401_trifold_brochure` therefore cannot be cleared by any page-count arm, because the page count is
not what is wrong with it. It is filed under `[page-count]` and its row will never close from that
side. It belongs with the content-loss class (`04_chars_missing`, `31_pages_lost_their_text`).

## Two facts about the cost of any engine change, measured the hard way

1. **An engine edit costs 244 Google renders.** A one-word comment change to
   `DocxWriter.java` moved `gverify.py --report` from
   `on the engine in the tree (30b5fab92ee3657c): google 244 of 244` to
   `244 record(s) in the store, 0 of them measured on the engine in the tree (c139310659febcc0)`.
   The verdict is stamped per ENGINE, not per .docx, so every engine change invalidates all 244
   Google verdicts at once. The edit was reverted and the store is back at 244 of 244.

2. **`-Dp2w.autoEm` is not a narrow knob.** 185 of 244 converted documents carry at least one
   paragraph written in the auto construct (`lineRule="auto"` present in `word/document.xml`), so
   the constant that sizes that box is touched on 185 documents, not on the 20 refused ones.

## The autoEm=1.30 arm, measured and not landed

Open item 3 of the 12 Dec digest proposed sizing the auto line box to the ratio the renderer
actually lays instead of the 1.15 em that matches LibreOffice. Measured on the 20 Google-refused
documents:

    LibreOffice page counts, 20 refused documents
        HEAD            16 of 20 at their source page count
        -Dp2w.autoEm=1.30   17 of 20   (newsletter-3col-header-footer 2 -> 1; nothing worse)

    Google, 300_prescription_rx through Drive
        HEAD            2 pages
        -Dp2w.autoEm=1.30   2 pages

and the .docx delta on 300 is 252 twips of `w:before` out of 17 802 - 1.4 %. So the arm clears one
LibreOffice refusal and moves Google not at all on the document it was aimed at. It was **not
landed**: it would cost a 244-document Google re-measure (fact 1) for one LibreOffice page count,
and the Google leg - the number that matters - is unchanged.

This is consistent with, and does not overturn, the ledger's own conclusion on
`page-count:newspaper-2col-fullwidth-headline`: 17 of the 20 refused pages are already over the
budget in the writer's own model before the rewrite, the rewrite fires, and Google still answers
two pages. The line box is not the lever on those.

## What the next run should take

`401_trifold_brochure` should be moved off the page-count row and onto the content-loss class, and
the page-count rows should stop being spent on it. That is a classification change, and it is the
one thing this measurement licenses.
