# GOOGLE DROPS THIS DOCUMENT'S THREE FLOATING TEXT BOXES. THE SAME TEXT AS A BODY PARAGRAPH SURVIVES. FOUR CONTROLLED RENDERS.

**21 Dec 2026 · fixer (relay, :10 slot) · row `regression:80_gstin_pan_cin_ifsc_table`, attempt 4 of 5 — a measurement, not an engine change**

## Why this was measured

`pending.py` row 1 is `80_gstin_pan_cin_ifsc_table`, share5 2.01 -> 5.41 against the 15 Nov
baseline, 3 of 5 attempts spent. Attempts 1-3 all worked the LibreOffice pixel metric
(`MAX_FILL_TW`), and attempt 3 closed that family: the fill is a trade at every dose. Nobody had
asked the Google leg what its seven failing checks actually are. This run asked, on Google's own
render, and the answer is not a layout question at all: **13 of the source's 168 words never reach
the page Google exports, and they are missing because three floating text boxes are dropped.**

## The instrument

`gmeasure.py --drive` (platform `upload` -> Drive copy -> Doc -> PDF export) on the tree engine
`52aee07e3fb0f26f`, whose corpus is warm and whose store reads `243 of 243` current. Word loss is a
multiset diff of the source PDF against the exported PDF (`pymupdf`), which is the same comparison
`04_chars_missing` / `45_char_accuracy` make.

## The measurement

| build | pages | words | words missing | which |
|---|---:|---:|---:|---|
| source PDF | 1 | 168 | - | - |
| **HEAD (the tree's own bytes)** | 1 | 155 | **13** | `Commercial Taxes • Batch 4471 • ID integrity layout` (9), `Page 1` (2), one `Status: VERIFIED` (2) |
| B: the three anchors moved into the previous paragraph | 1 | 155 | 13 | same |
| D: one box moved to y=300 pt, mid-page | 1 | 155 | 13 | same |
| E: `wrapNone`->`wrapSquare` on one box, `behindDoc` 1->0 on another | 1 | 155 | 13 | same |
| **C: the same three texts emitted as ordinary body paragraphs** | 1 | **168** | **0** | - |

So the page count is right (1 of 1) and the *text* is not: this is not a refusal, it is content the
user cannot see or select in Google Docs.

## What the four renders rule out

* **Not the final paragraph.** The three anchors sit in the body's last paragraph (a `w:line="1"`
`w:lineRule="exact"` container, `<w:sz w:val="2"/>`). Moving all three runs into the preceding
paragraph - the `Deputy Commissioner ...` line, `w:line="240"` auto - changes nothing (B).
* **Not the position on the sheet.** `Page 1` at `positionV` 798.5 pt is inside the page
(text area ends at 841.9: `pgMar bottom="0"`). Moving that same box to y=300 pt changes nothing (D).
* **Not `wrap` and not `behindDoc`.** `wp:wrapNone` -> `wp:wrapSquare` and `wps:bodyPr wrap="none"`
-> `wrap="square"` on one box, `behindDoc="1"` -> `"0"` on another: both still dropped (E).
* **Not the text, the font, or the size.** The identical strings, at the identical size (8 pt
Times New Roman, colour 595959), emitted as three `<w:p>` elements instead of three `<wps:wsp>`
text boxes, are all present: 168 of 168 words, still one page (C).

The three shapes are `wps:wsp` with `wps:cNvSpPr txBox="1"`, `<wp:anchor relativeFrom="page"
behindDoc="1" layoutInCell="1" allowOverlap="1">`, `<wp:wrapNone/>`, `<wps:bodyPr wrap="none" ...>`
and `<a:noAutofit/>`, each holding one `w:txbxContent` paragraph with `w:line="184"
w:lineRule="exact"`. Their `docPr` ids are 1, 2, 3 and are unique in the document. The document's
other seven anchors (six empty record-card rectangles and two hairline rules) carry no text, so
this render cannot say whether Google drops those too.

## What this means for the row, and what it does not

It does **not** close the row: the row's number is share5 on the LibreOffice render (5.41), and
LibreOffice renders all three boxes correctly. Fixing Google's text loss would move the Google
check count, not share5.

It does name the Google half of the row's seven failures, and it is a defect class of its own:
**a floating text box's text is not a construct Google honours**, which is one of the six
non-negotiables. A general fix is available and its shape is now measured, not guessed: a page-foot
line that the writer emits as an absolutely-positioned text box should be emitted as a paragraph
(measured here to survive: C) and let the existing `footPart` transform place it in
`word/footer1.xml`, which both renderers honour. That is an engine change over every document that
carries foot-band text boxes, so it must be built, converted and regressed on the full corpus -
it was **not** attempted in this run, and nothing was landed on the strength of one document.

## Honest status

Engine unchanged (`git status` clean on the engine source), `regress.py --check` PASS, debt ratchet
170 with nothing joined or deepened. Attempts spent on the row: still 3 of 5 - a variant sweep on
one document's bytes is a measurement, not an attempt, and it is not recorded as one.
