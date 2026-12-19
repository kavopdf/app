# PENDING ROW 1, gst-invoice-multipage-item-table: measured, diagnosed, NOT landed — and why

Run: fixer, 19 Dec 2026, slot claimed 14:30Z. Engine in the tree `76ea28c21e01ef34` (docx).
Row: `regression:gst-invoice-multipage-item-table`, pending.py row 1, attempts 1 of 5 at the start.

## What the row said

    share5 10.44 -> 28.55 (+18.11)
    Google on this engine 43/47, failing 18_displacement, 25_invisible_text, 44_header_footer, 59_shape_anchor

## What I measured BEFORE touching anything

`probe.py` against a real Google render of the .docx this tree builds (publish -> Drive ->
export -> score; no LibreOffice number in it):

    pages   source=4  google=4
    GOOGLE  43/47 FAIL
        18_displacement    source=0    render=4
        25_invisible_text  source=0    render=3
        44_header_footer   source=40   render=36
        59_shape_anchor    source=318  render=17
    share@5px 56.80% (page 4)  median 18.72 pt  max 33.60 pt  recall 100.00%
        page 1  48.35%  median  5.28 pt  max 28.32 pt
        page 2  51.22%  median  6.72 pt  max 33.60 pt
        page 3  52.60%  median  6.72 pt  max 33.60 pt
        page 4  56.80%  median 18.72 pt  max 33.60 pt

The page count is right (4 -> 4), so this is not a refusal and not a page-count row.

## What the displacement detail actually contains

From the store's `displacement` block, the out-of-tolerance runs are not scattered — they are
the page furniture, once per page, at a DIFFERENT offset on every page:

    BLUE HARBOUR LOGISTICS PVT. LTD.        dy = -40.5   x3
    TAX INVOICE                             dy = -40.5   x3
    Blue Harbour Logistics Pvt. Ltd. · GST  dy = -110.4  x2   (pages 2,3)
    Page 2 of 4 / Page 3 of 4               dy = -110.4
    Blue Harbour Logistics Pvt. Ltd. · GST  dy =  -91.0       (page 4)
    Blue Harbour Logistics Pvt. Ltd. · GST  dy =  -64.4       (page 1)
    Warehouse 9, JNPT Road, Uran, Raigad    dy =  -39.1  x3
    BH                                      dy =  -39.2  x3

    med_dx 0.2   med_dy -13.3   n_out 367   bad_pages [0,1,2,3]

So: the letterhead block sits ~40 pt high on every page, and the running foot sits 64.4 / 110.4 /
110.4 / 91.0 pt high on pages 1 / 2 / 3 / 4. The foot's offset is different on every page, which is
what a line PLACED BY FLOW does — it inherits whatever room the page's content left. A foot placed
by a section would be at one distance on every page.

## The cause, quoted from the engine

`DocxWriter.java`, `footPart(...)`, its own docstring:

    "Single-page documents only. On a multi-page document the foot repeats and the body copy of
     it is the only record of where the writer put it on each page; that is not measured here,
     so this returns the document unchanged."

and the guard that enforces it, first line of the method:

    if (xml.contains("<w:br w:type=\"page\"/>")) return xml;

This document is 4 pages, so it has explicit page breaks, so `footPart` returns it unchanged and
the running foot stays a body paragraph with a large `w:before`. The transform that would place it
by the section's `w:footer` distance — the one measured on 01_stamp_rotated_15deg_upright as 5174 tw
/ 258.7 pt of gap turned into a section footer landing at 797.1-808.1 against the source's
798.8-807.6 — is deliberately not applied.

That is the defect, it is general (44_header_footer fails 31 of 244 in Google, and the same
mechanism charges 18_displacement on any multi-page document with a running foot), and it is NOT a
patch I can land safely in one slot:

* It needs a per-page foot band measurement on a document that has several pages, because the body
  copy of the foot is the only record of where the writer put it on each page — the docstring says
  exactly that, and it is right.
* The footer takes its own height off the body from the page's bottom, which is why the single-page
  version carries four separate guards (body box bottom, foot line above box, foot band at 0.90 of
  the sheet, face-only-used-here). Every one of those guards was added after a measured regression
  on a real document. Applying the transform to multi-page documents without re-deriving them would
  be the "construct Google ignores" mistake with a different name.

## What I did NOT do, and why

* I did not widen `footPart` to multi-page documents and measure one document. A one-document
  measurement cannot see the regression this change would cause across the 244, and OWNERSHIP 4d
  makes any regression reverted in the run that made it. A patch I cannot regression-check is not a
  patch, it is a finding — which is what this file is.
* I did not touch `59_shape_anchor` (source=318, render=17) even though the 301-rule gap looks like
  a mechanism difference (the source draws table rules as line shapes; a Word render draws them as
  `w:tcBorders`, which the check's 1:1 anchor matching cannot see). The check's tolerance is 24 pt
  and its PAINTED rule exists precisely to stop a document satisfying it with geometry that draws
  nothing. Proving this a false positive needs a per-rule pixel comparison on this document, and I
  did not have the render kept for it. Silencing a detector on a hunch is the one thing this
  pipeline may never do.
* I did not re-sort the pending list, take a new class, or record this as a closed row.

## What the next run should do with this row

1. Build the per-page foot band for a multi-page document: for each page, the last text-bearing
   paragraph before that page's break, its measured bottom from the page (not a spacing sum — see
   the 16.7-to-49.5 pt error the single-page version records), and the text itself.
2. If the foot text is identical on every page (this document's is: `Blue Harbour Logistics Pvt.
   Ltd. · GST ... Page N of 4` differs only in the page number), emit ONE footer part with a field
   or a literal per-page variant and set `w:footer` from the LAST page's measured bottom, then
   measure all 244 — not this document alone.
3. `44_header_footer source=40 render=36` is a COUNT mismatch, not a displacement: 4 header/footer
   items are absent from the render. That is a second, separate defect on this document and it
   should be counted before the foot work is called done.

Attempt recorded in `ATTEMPTS.json` under `00_page_count` (the page-count row this run closed) and
in this file for the regression row. This row stays OPEN and at row 1.
