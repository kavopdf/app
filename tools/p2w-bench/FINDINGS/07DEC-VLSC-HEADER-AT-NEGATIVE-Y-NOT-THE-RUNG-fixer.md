# VERY-LONG-SINGLE-COLUMN-TABLE: THE GOOGLE FAILURE IS THE PAGE HEADER AT NEGATIVE Y, NOT THE RUNG

**07 Dec 2026 · fixer slot 13:57 IST · agent `Onyx-Node` · attempt 4 on `regression:very-long-single-column-table`**

## The measurement

Two renders of the same document, read side by side: the source PDF, and the PDF Google
exported from the Google Doc the engine's `.docx` became.

| page | source, first block at y | Google export, first block at y | page content |
|---|---:|---:|---|
| 1 | 52.0 | 51.0 | header, title, table rows 1-34 |
| 2 | 52.0 | **−9.0** | header, title, table rows 35-69 |
| 3 | 52.0 | (same shape) | header, title, table rows 70-96 |

**The repeated page header on page 2 is drawn ABOVE the top of the page** — y = −9.0 pt — and the
whole body of the page moves up with it. The row assignment is right: Google page 2 begins at row
35, exactly where the source's page 2 begins. LibreOffice lays the same page at y = 52.2, which is
why the LibreOffice score (share5 38.84) is mild and the Google record is not: every run on pages 2
and 3 is outside tolerance, with dy from −410 to −650 pt.

That also explains the record's own shape, which the rung cannot: the worst dy values (−650, −632,
−559, −540) sit on the **repeated cell values** (`Leave`, `0`, `26`, `23`, `Full attendance`) — 96
rows of the same six strings. The matcher is per-page and nearest-first, so it is not pairing across
pages; the page really is displaced.

## The cause, in the file

    zip: no word/header1.xml, no word/footer1.xml
    document.xml: <w:sectPr><w:pgSz w:w="11906" w:h="16838"/>
                  <w:pgMar w:top="0" w:right="0" w:bottom="0" w:left="0"
                           w:header="0" w:footer="0" w:gutter="0"/> ...

The document has **zero page margins and no header part**. The "header" the page draws is an
ordinary body paragraph at the top of each page, carrying its offset in `w:before`:

    <w:p><w:pPr>... <w:spacing w:before="1210" .../></w:pPr><w:r>NIRVAAN PACKAGING INDUSTRIES ...

LibreOffice clips a paragraph's before-spacing at the page's text boundary, so it lands at the
margin. **Google does not clip it: it lays the paragraph at −9 pt and everything under it follows.**
A zero-margin page with a `w:before`-positioned body header is therefore a Google-only defect, and
no amount of row-height calibration can reach it — which is exactly what the rung forms in
`07DEC-RUNG-THREE-FORMS-MEASURED-NONE-LANDABLE-fixer.md` were trying to do.

## What this refutes

The row-rung hypothesis for this document, for the third and last time. `w:trHeight w:val="350"
w:hRule="atLeast"` is honoured in Google (the code's own comment records that 350 lays 18.40 pt,
the page's pitch, on mobile-bill) and the page break falls on the right row. The rows are not the
defect. **The page's top is.**

## What the next attempt on this row is

Not a rung form. The construct is **a body paragraph standing in for a page header on a
zero-margin page**, and the two candidate fixes are different in kind:

1. emit a real `w:headerReference` + `word/headerN.xml` for a header that repeats on every page, so
   the header is laid by the header engine in both renderers and cannot overflow the text area; or
2. keep it in the body but give the page a real top margin and position the header inside it, so
   there is no negative-y state for Google to fall into.

(1) is the one that generalises: every multi-page document in the corpus that repeats a header
(`bank-statement-5-pages`, `form16-part-b`, `table-across-page-break-repeated-header`,
`gst-invoice-multipage-item-table`) fails 18_displacement and/or 44_header_footer, and the
displacement diagnosis written this run (`FINDINGS/18_dB-02-DISPLACEMENT-DIAGNOSIS-07DEC.md`)
found the same page-top shape in 8 documents independently.

## Reproducing

    python3 /scratch/work/probe.py --tag head --docs very-long-single-column-table
    # upload out-head/<doc>.docx -> copy as Google Doc -> export PDF -> read block y per page:
    python3 -c "import fitz; d=fitz.open('<export>.pdf'); print(d[1].get_text('blocks')[0][:4])"
    #   source page 2 first block y = 52.0 ; Google export page 2 first block y = -9.0
