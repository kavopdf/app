# Line-pitch drift under the "auto line box" construct — script-devanagari-heavy-08

Engine: kavopdf/app HEAD, built with `tools/p2w-bench/build-engine.sh`; corpus via `corpus-fetch.sh`.
Renders: `measure1.py` (HEAD) and `P2W_JAVA_OPTS="-Dp2w.lineRule=autoflow"` (construct), both rendered
through LibreOffice. Reproduced the reported scores exactly:

| leg | share@5px | share@10px | median | max |
|---|---|---|---|---|
| HEAD | 1.69 | 0.81 | 0.96 | 21.12 |
| auto (autoflow) | 93.31 | 89.52 | 38.40 | 142.08 |

All three PDFs are 1 page, 18 text lines, 1:1 in content (no reflow, no line loss).
Line tops from PyMuPDF `get_text("dict")` spans, rows merged when their vertical bands overlap >60%
(`get_text("words")` bucketed by y0 split the header's page number into a spurious extra line).

## Line tops and pitch (pt)

| i | src top | head top | auto top | src gap | head gap | auto gap | HEAD/SRC | AUTO/SRC | src size | auto size |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 58.20 | 58.20 | 56.50 | 29.50 | 35.50 | 39.80 | 1.203 | 1.349 | 11.0 | 11.0 |
| 1 | 87.70 | 93.70 | 96.30 | 57.80 | 51.80 | 56.60 | 0.896 | 0.979 | 19.0 | 11.5 |
| 2 | 145.50 | 145.50 | 152.90 | 31.40 | 31.40 | 36.30 | 1.000 | 1.156 | 11.5 | 11.5 |
| 3 | 176.90 | 176.90 | 189.20 | 31.50 | 31.50 | 36.30 | 1.000 | 1.152 | 11.0 | 11.0 |
| 4 | 208.40 | 208.40 | 225.50 | 38.80 | 39.20 | 43.60 | 1.010 | 1.124 | 11.5 | 11.0 |
| 5 | 247.20 | 247.60 | 269.10 | 32.20 | 32.20 | 36.70 | 1.000 | 1.140 | 11.5 | 11.0 |
| 6 | 279.40 | 279.80 | 305.80 | 42.20 | 41.80 | 46.20 | 0.991 | 1.095 | 11.0 | 11.0 |
| 7 | 321.60 | 321.60 | 352.00 | 30.50 | 30.50 | 35.00 | 1.000 | 1.148 | 11.0 | 11.0 |
| 8 | 352.10 | 352.10 | 387.00 | 30.70 | 30.70 | 35.10 | 1.000 | 1.143 | 11.0 | 11.0 |
| 9 | 382.80 | 382.80 | 422.10 | 40.50 | 41.30 | 48.00 | 1.020 | 1.185 | 11.0 | 11.0 |
| 10 | 423.30 | 424.10 | 470.10 | 28.90 | 28.90 | 28.90 | 1.000 | 1.000 | 11.0 | 11.0 |
| 11 | 452.20 | 453.00 | 499.00 | 28.90 | 28.90 | 28.90 | 1.000 | 1.000 | 11.0 | 11.0 |
| 12 | 481.10 | 481.90 | 527.90 | 28.90 | 28.90 | 28.90 | 1.000 | 1.000 | 11.0 | 11.0 |
| 13 | 510.00 | 510.80 | 556.80 | 28.90 | 28.90 | 28.90 | 1.000 | 1.000 | 11.0 | 11.0 |
| 14 | 538.90 | 539.70 | 585.70 | 28.90 | 28.90 | 28.90 | 1.000 | 1.000 | 11.0 | 11.0 |
| 15 | 567.80 | 568.60 | 614.60 | 28.90 | 28.90 | 28.90 | 1.000 | 1.000 | 11.0 | 11.0 |
| 16 | 596.70 | 597.50 | 643.50 | 33.90 | 33.90 | 31.70 | 1.000 | 0.935 | 11.0 | 11.0 |
| 17 | 630.60 | 631.40 | 675.20 | — | — | — | — | — | 11.0 | 11.0 |

Gap lists (first 15):
- SOURCE: 29.50, 57.80, 31.40, 31.50, 38.80, 32.20, 42.20, 30.50, 30.70, 40.50, 28.90, 28.90, 28.90, 28.90, 28.90
- HEAD:   35.50, 51.80, 31.40, 31.50, 39.20, 32.20, 41.80, 30.50, 30.70, 41.30, 28.90, 28.90, 28.90, 28.90, 28.90
- AUTO:   39.80, 56.60, 36.30, 36.30, 43.60, 36.70, 46.20, 35.00, 35.10, 48.00, 28.90, 28.90, 28.90, 28.90, 28.90

## Ratio spread

| ratio | min | max | mean | stdev | spread |
|---|---|---|---|---|---|
| HEAD/SRC | 0.896 | 1.203 | 1.007 | 0.0552 | 0.307 |
| AUTO/SRC | 0.935 | 1.349 | 1.083 | 0.1024 | 0.414 |

Restricted to the flow-paragraph region only (gaps 2..9): AUTO/SRC = 1.095 .. 1.185 (stdev 0.027).
The table block (gaps 10..15) is exactly 1.000 on every line.

Best single scale about the page origin: k = 1.0883, residual per line runs -11.05 .. +9.44 pt (spread 20.50 pt).

## Cumulative displacement vs source (pt)

| i | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11..16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| HEAD | 0.0 | 6.0 | 0.0 | 0.0 | 0.0 | 0.4 | 0.4 | 0.0 | 0.0 | 0.0 | 0.8 | 0.8 | 0.8 |
| AUTO | -1.7 | 8.6 | 7.4 | 12.3 | 17.1 | 21.9 | 26.4 | 30.4 | 34.9 | 39.3 | 46.8 | 46.8 | 44.6 |

Drift accumulates monotonically through the 10 flow paragraphs and then saturates at +46.8 pt (about
1.65 body lines) because the table block below is still on exact hairlines and cannot absorb it.

## What the docx shows (measured, `word/document.xml`)

`head.docx`: 37 paragraphs, all `w:line="13" w:lineRule="exact"`.
`auto.docx`: the same 37 paragraphs, of which **11 flow paragraphs** become `w:line="240" w:lineRule="auto"`
and **26 table paragraphs stay `w:line="13" w:lineRule="exact"`** (unchanged, byte-identical).

`w:before` per flow paragraph, HEAD -> AUTO (twips):
705->452, 1015->775, 623->383, 609->369, 771->531, 631->391, 823->583, 597->357, 601->361, 358->119.
The decrement is 253 then a constant 240 twips (12 pt), i.e. the construct subtracts the assumed
1.15 em box from the pitch remainder and lets LibreOffice supply the real line box.

## Answer

**It varies from line to line. No single per-document ratio can fix it.**

AUTO/SOURCE runs 0.935 to 1.349 across the 18 line gaps (stdev 0.102, spread 0.414) - roughly a 44%
swing. The variation is not noise around a constant: it is three distinct regimes on one page.

1. The 10 flow paragraphs inflate by 1.095-1.185 (a ~9% band within themselves, not one value).
2. The 16 table rows inflate by exactly 1.000 - the construct never touches them (`autoFlowLines()`
   only, `autoCellBoxes()` untouched), so they stay on the exact hairline.
3. The heading gap is the outlier at 1.349, because the source heading is 19 pt and the render is 11.5 pt,
   so the auto box is being asked to reproduce a pitch whose type size it no longer has.

That mixture is why a scalar cannot work. Sweeping `p2w.autoEm` rescales the flow block and leaves the
table block and the heading at their fixed pitches, so no single value moves all three onto the source.
The best single scale (k=1.0883) leaves up to 11 pt of error per line and 20.5 pt peak-to-peak.

Type sizes: source has one large line, the 19 pt heading at y=87.70; every other line is 11.0-11.5 pt.
The renders flatten the heading to 11.5 pt, so on this document the auto box's large-type behaviour is
not exercised in the render at all - the largest type it actually lays is 11.5 pt.

Head is stable: HEAD/SOURCE is 1.000 (to +-0.02) on every gap in the flow and table regions; the two
outlying ratios (0.896, 1.203) are the heading rows and come from the heading's size change, not pitch.

---

## Why this closes the constant, in the engine's own terms

Measured on `script-devanagari-heavy-08`'s own `.docx`, one page, 37 paragraphs: the auto construct
reaches **11 flow paragraphs** and leaves **26 table paragraphs** on the exact hairline
(`autoCellBoxes()` is deliberately untouched). The page therefore carries three regimes at once -
flow at 1.095-1.185 of the source pitch, table at exactly 1.000, and one heading at 1.349 - and a
single `AUTO_LINE_EM` can move only the first. That is the non-monotone `autoEm` sweep in
`FINDINGS/THE-FLOW-ONLY-AUTO-BOX-COSTS-41-DOCUMENTS-ON-THE-LO-LEG-14DEC-fixer.md` explained, and it
is why the answer to "what constant should the auto box use" is "there is no such constant".
