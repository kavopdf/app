# PRAKASHAN: THE 10,160 MISSING CHARACTERS ARE THE 349 ANCHORED TEXT BOXES

**22 Dec 2026 · relay · pending row 2 `open:Prakashan_Print_Fidelity_Handbook` (1 of 3 attempts)**
**This is a lead with a measurement, not an attempt — no change was built in this slot.**

## Measured

Google, `probe-docx.sh` on the tree's own `.docx`: **28/47**, and

| check | source | render |
|---|---|---|
| `04_chars_missing` | 0 | **10,160 characters** |
| `05_chars_extra` | 0 | 2 |
| `10_font_sizes` | 15 | 10 |
| `17_matched_runs` | 1110 | **611** (499 runs unmatched) |

## Where those characters live

Census of `word/document.xml` (1,008,306 bytes):

| construct | count |
|---|---|
| `w:txbxContent` | **349** |
| `wps:txbx` | 349 |
| `wps:wsp` | 469 |
| `w:drawing` | 502 |
| `w:tbl` | 13 |
| `w:framePr` | 0 |
| `w:p` | 900 |

Text characters in the file: **356,054**. Of those, **12,042 (3%) sit inside `w:txbxContent`** — and
Google's render is missing **10,160**. The two numbers are the same population: about **84% of the
text-box text does not survive the import**, and nothing else in the document is large enough to
account for the loss.

## Why this is the right next probe

`DocxWriter.java:665-676` already records the mechanism — a `behindDoc` `wps:txbx` "comes back from
Drive as pixels with no text layer" — and `inFootBand` (`:681`) already converts the last line of
such a box to flow text. This document has 349 of them and no `w:framePr` anywhere, so the choice is
between (a) extending the flow-text conversion beyond the foot band, and (b) not writing a text box
at all where the page's text can be written as flow.

The probe that decides it, in one Drive round trip: take the three largest boxes, move their text to
flow at the same page coordinates, and read `04_chars_missing` back. If it falls by roughly the
characters moved, the construct is the whole of it and the arm is worth building; if it does not, the
loss is in the import's page handling and the arm is a renderer split.
