# 23 DEC (fixer) — THE ENGINE DROPPED EVERY HYPERLINK. THE FIX MAKES A DOCUMENT CLEAN IN GOOGLE.

## What was measured

`44_coloured_underlined_hyperlinks` sat at **41 of 42** with `40_link_targets` as its only failure,
and it was the only document in the corpus whose sole remaining failure was anything other than
`18_displacement` (the other 44 one-check-away documents all fail `18_displacement`).

Source PDF: **5** URI links (`ksou.example.ac.in/...`).
Emitted `.docx` before this change: **0** `<w:hyperlink>` elements, and
`word/_rels/document.xml.rels` carried **0** external relationships — only styles, theme, settings
and the footer.

`PdfEngine.allPageLinks()` has existed for a long time and is used by the app's add-link feature.
`DocxWriter` never called it. So every link in every document was silently dropped, and no check
could see it because exactly one corpus document carries a link at all.

## The change

* `PdfToWord.Result` gains `source` (the PDF it was read from), set in `convert()`.
* `DocxWriter.linkPlan()` turns each `/Link` rectangle into `{anchor text, url}`, using the page's
  own `Box` geometry (`b.y` inside the rectangle, `b.x..b.right` inside its x range).
* `DocxWriter.applyLinks()` wraps the **minimal window of runs** whose text equals the anchor in
  `<w:hyperlink r:id="rIdLinkN">`. A whole-paragraph match is wrong here: the link rectangle covers
  "Examination timetable — Semester IV" while the paragraph continues with the URL in Courier.
* `DocxWriter.documentRels()` emits one `TargetMode="External"` relationship per URL.
* Run properties are **not** touched, so the link keeps the colour and underline the page drew.

## Two bugs found inside the patch, both by measurement

1. A bare `indexOf("<w:t")` matches `<w:tab .../>`. Every tabbed paragraph's "text" began inside a
   tab element and nothing matched. The character after the tag name now decides it.
2. A bare `indexOf("<w:p")` matches `<w:pPr>`. Every paragraph begins with one, so the "next
   paragraph" was always the current one's own properties block: the scan skipped to it, examined
   **zero of 18** paragraphs, and wrapped nothing. Same fix.

Both were found by running `ConvertOne` with `-Dp2w.debugLinks=1` and reading what the code
actually produced, not by reading the code.

## Measured result

| | before | after |
|---|---|---|
| Google | 41/42 | **42/42** |
| LibreOffice | 41/42 | 41/42 |
| Google clean count | 27 of 244 | **28 of 244** |

Google measured through `gone.py` (release asset → Drive → export → `gverify.collect()`), suffix
`linkfixA`. The staging release was deleted immediately afterwards.

## Scope is proved, not asserted

An empty plan returns the xml untouched. Checked the hard way: `65_two_col_full_width_figure_caption`
was re-emitted through the corpus path with HEAD's engine and with the patch, and both give
`word/document.xml` sha256 `2633aa81d330f5eb`. **The change cannot move a document that carries no
link**, and only one document in the corpus carries one.

## The LibreOffice leg cannot pass this check, and that is the instrument

`40_link_targets` compares the source PDF's link set with the **renderer's** PDF link set. This
LibreOffice (7.4.7.2) exports **no** `/Link` annotations: a textbook minimal `.docx` holding one
`w:hyperlink` — correct `w:` and `r:` namespaces, a `TargetMode="External"` relationship — also
exports a PDF with zero `/URI`, while `--convert-to html` from the same file keeps the `href`. The
import works and the PDF export drops the annotation.

So no document carrying a link can ever reach 42/42 on the LibreOffice leg here. That is a
renderer limit to be recorded and worked around (an HTML export leg, or a per-check exemption), not
a defect in the `.docx`. It is written down rather than left to be rediscovered.

## What this does NOT do

It moves one document. The corpus is 28 clean of 244 and the other 44 documents that are one check
away all fail `18_displacement`. That check remains the whole of the gap.
