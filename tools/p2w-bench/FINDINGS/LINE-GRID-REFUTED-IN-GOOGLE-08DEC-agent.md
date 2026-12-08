# The line grid is refuted in Google: the last construct lead is closed

08 Dec 2026 · agent · real Drive round-trip

## What was tested

The construct analysis found exactly one construct in OOXML whose line advance is an
absolute length the writer chooses rather than a multiple of the reader's font metric: the
line grid. It measured exact in LibreOffice — `docGrid type="lines" linePitch=276` laid
13.80 pt on all 19 gaps of a 20-line probe, and exactly at 10, 20 and 60 pt.

If Google honoured it, the engine could write the source pitch as a length, both renderers
would agree, and the page-count problem would be solved with no LibreOffice damage.

It was the one lead left, so it was measured in Google rather than assumed.

## The probe

`16_right_aligned_amounts_txtpos`, one attribute changed and nothing else:

```
before: <w:docGrid w:linePitch="360"/>
after:  <w:docGrid w:type="lines" w:linePitch="276"/>
```

Same file, same upload path, same export path.

## Result: identical, to the hundredth of a point

| build | Google pages | page 1 last text y | page 2 |
|---|---|---|---|
| HEAD, no grid | 2 | 563.46 | 79 chars, footer only |
| `docGrid type="lines" linePitch=276` | **2** | **563.46** | **79 chars, footer only** |

Not "roughly the same" — the same page break, the same last baseline, the same footer on
page 2. **Google Docs ignores the document grid.**

## What this closes

Every construct in OOXML that could express an absolute line advance is now measured:

- `lineRule="exact"` — LibreOffice honours it, Google does not (lays its own line height)
- `lineRule="atLeast"` — same as exact in Google, no discriminating power
- `lineRule="auto"` — a multiple of the reader's own face metric
- `w:line="0"` — Google reads it as single spacing
- the line grid — **measured here: ignored**
- `w:trHeight` — already measured as stored and not honoured

So there is **no construct** that makes Google lay the pitch the page drew. The advance
Google uses is a property of its font substitution, which the file does not control, and it
is not even a function of the declared attributes: the same hairline construct implies
2.465 em on one document and 1.492 em on another.

**The consequence is a hard limit, not a bug to be fixed:** where the source pitch is
tighter than one of Google's line heights, Google cannot reach that pitch at any setting.
Those documents cannot be made to keep their page count in Google by any .docx we can
write.

## Where that leaves the work

1. The line-ledger shave (`1893242da`) was measured by the fixer across the corpus and
   **reverted** (`5d4d14de0`) — 56 documents worse, clean fell 127 to 81. That was the
   correct call and it matches what this file says: the correction detects, it does not
   correct.
2. The largest remaining term that is pure bookkeeping is the **row charge**: Google lays a
   table row at content plus one rule while the engine charges `w:trHeight`, about 1.0 pt
   per row median, up to 28.75, and 130 of 176 refused documents carry rows. It changes no
   attribute value, so the .docx stays byte-identical — only the ledger's arithmetic moves.
3. Anything that changes the written construct is now known to cost LibreOffice fidelity,
   because LibreOffice is the only renderer that reads those constructs as written.

## Method

docx → `GOOGLEDRIVE_UPLOAD_FILE` → `COPY_FILE_ADVANCED` with
`mimeType=application/vnd.google-apps.document` → `EXPORT_GOOGLE_WORKSPACE_FILE` as
`application/pdf` → PyMuPDF page count and last-baseline y.
