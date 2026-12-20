# THE SCAN'S OCR TRANSCRIPT WAS DRAWN ON TOP OF THE SCAN. EIGHT DOCUMENTS, ONE CONSTRUCT, `w:vanish`.

**20 Dec 2026, fixer (`:50` slot).** Engine `a252139c6eb989ca` -> `52aee07e3fb0f26f`. Every number
below is copied from the tool that printed it.

## The defect, seen before it was measured

`p2w/out/scan-form-clean-05.docx` opened in LibreOffice is the scanned receipt with its whole
transcript typed across it in 11 pt black: "ANNAPURNA POLYMERS PVT." through the table's item codes
and "White copy : Stores | Yellow copy : Accounts | Pink copy : Supplier" laid over the image of the
same words. The page is a picture of a form and the .docx drew a second, typed copy of the form on
top of it.

That is not a metric artefact. It is what the user opens.

The cause is three lines in `PdfToWord.readPage()`:

    Para p = new Para();
    p.runs.add(new Run(t.replaceAll("\\s*\\n\\s*", " "), false, false, 11f));
    p.top = 0;

The OCR blocks come from `<stem>.ocr.json` beside the PDF, are built as ordinary paragraphs with no
position, and `DocxWriter` sends them through `flowParagraph` - ordinary visible body text. `Page.ocr`
is set by the reader and read by nobody.

## The measurement, before the change

All eight scan documents in the corpus, on the engine in the tree, in **both** renderers:

| document | Google | LibreOffice | failing |
|---|---|---|---|
| hand-note-mixed-03 | 38/41 | 38/41 | 05_chars_extra, 13_text_colours, 28_clipped_at_edge |
| hand-note-plain-02 | 38/41 | 38/41 | same |
| hand-note-ruled-01 | 38/41 | 38/41 | same |
| hand-note-stamp-04 | 38/41 | 38/41 | same |
| scan-form-clean-05 | 38/41 | 38/41 | same |
| scan-form-shadow-06 | 38/41 | 38/41 | same |
| scan-receipt-07 | 38/41 | 38/41 | same |
| scan-tilted-08 | 38/41 | 38/41 | same |

The check that names the cause exactly: `05_chars_extra` reads **source 0 characters, render 569**.
The source PDF is an image with no text layer. The .docx carried 569 characters the page never had.

## The change

`w:vanish` on those runs, and nothing else. The text stays in the file - it is the searchable layer a
scanned page needs - and it draws nothing, which is what the page did.

    PdfToWord.Para.hidden          new flag, set on both OCR block sites, carried by copyForWrite()
    DocxWriter.runXml(..., hidden) emits <w:vanish/> after w:i and before w:color (schema order)
    DocxWriter.flowParagraph       passes p.hidden

Two of the four edits were needed because the first build emitted `w:vanish` 0 times: the OCR
paragraphs do not go through the two `runXml` call sites the body uses, they go through
`flowParagraph` - the "no page coordinates" path at `DocxWriter.java:5925`. Measured on the rebuild
that only had the first two: `vanish 0`, `len 5676`, byte-identical to the previous build.

## Measured after

Rebuilt the corpus (`244 converted in 4.1 min`), recorded the byte proof, and measured:

    corpus-changed.py --record  -> 244 .docx recorded: 8 changed since the last record, 0 to measure
    the eight are exactly the documents whose page carries an OCR transcript

    gcheck.py --tag fixer-20dec-ocr-vanish --suffix ocrvanish20dec --jobs 4
      measured 8 of 8 (0 not measured, 0 refused-or-failed)
      every one of the eight: GOOGLE 41/41, LIBRE 41/41

| document | Google before | Google after | LO before | LO after |
|---|---|---|---|---|
| hand-note-mixed-03 | 38/41 | **41/41** | 38/41 | **41/41** |
| hand-note-plain-02 | 38/41 | **41/41** | 38/41 | **41/41** |
| hand-note-ruled-01 | 38/41 | **41/41** | 38/41 | **41/41** |
| hand-note-stamp-04 | 38/41 | **41/41** | 38/41 | **41/41** |
| scan-form-clean-05 | 38/41 | **41/41** | 38/41 | **41/41** |
| scan-form-shadow-06 | 38/41 | **41/41** | 38/41 | **41/41** |
| scan-receipt-07 | 38/41 | **41/41** | 38/41 | **41/41** |
| scan-tilted-08 | 38/41 | **41/41** | 38/41 | **41/41** |

`Google honours w:vanish`: the eight were measured through Drive, not inferred from LibreOffice.

## The corpus, both renderers, on one engine

    gverify.py --report
      244 verified | 21 pass every check offered | 223 fail at least one | 0 refused (page count)
      current against the engine in the tree (52aee07e3fb0f26f): google 244 of 244, libreoffice 244 of 244
      refused (page count), both gates: google 0 of 244, libreoffice 0 of 244

    gverify.py --matrix
      LibreOffice : 70 of 244 pass every check offered
      Google Docs : 21 of 244 pass every check offered
      measured on : the bytes this tree builds - both halves, 244 of 244 pairs

    regress.py --check -> PASS - nothing got worse in both formats, and the table matches this engine.
    docx: 235 of 243 .docx unchanged in this build (8 of 244 moved)
    debt ratchet: 170 frozen, no document joined or deepened the debt

Google clean 13 -> **21 of 244**. LibreOffice clean 62 -> **70 of 244**. Refusals stay **0 and 0**.
The eight documents are the whole of the difference, and no other document moved a byte.

## The trade this run refused to make, and why it is written down

Pending row 1, `regression:table-across-page-break-repeated-header`, was diagnosed and **not**
changed. It is not a footer defect and not a table defect; it is the `FOOTERGAP` arm paying for cell
growth the renderer never applies. Measured with `-Dp2w.debugFlow` on the tree engine:

    FOOTERGAP grow=3171 gave=3171 auto=13169 budget=16836

`cellGrowTw` is 3171 twips (158.6 pt) - growth the writer believes Google's line boxes will add to
45 rows of declared `w:trHeight` 352-382 tw. Both renderers place the rows at their declared height:
the source's rows are at 18.4 pt pitch, LibreOffice's at 18.0, and Google's own export puts page 2's
"Nos" at 114.6 against the source's 114.8. The growth is invented for this document, and the arm pays
it out of the foot band's placement gap, which moves the running footer from y=811.4 to y=643.0 - 168
pt - failing `18_displacement` and, because the foot is no longer in the foot band, `44_header_footer`
(source 17 header/footer items, render 15).

The arm's own guard - `cellGrowPinnedTw * 4 >= cellGrowTw`, "the growth is real" - passes here, so
the guard's premise is what is wrong, not its threshold. Removing the payment is not available: the
four page-count refusals this arm was measured to clear (320, 341, 360, 390) are cleared by it. What
would overturn this finding: a Google render of this document in which the 45 rows come back taller
than their `w:trHeight`. They do not - the page-2 rows land within 0.2 pt of the source.

Row 1 is therefore left open with its diagnosis, and the eight scans were taken instead because they
are a product defect with one cause, one construct and a measured 8-document win. Row 1 needs the
growth model fixed, which is a bigger arm than this run could measure end to end.
