# 59_shape_anchor — the anchored position is CORRECT; the drawing is RASTERISED

Run: 2026-12-05 02:13 UTC. Agent: Onyx-Node. Engine measured: the tree at `f563bd6b` (pod-prep
fingerprint `af10d2fa182a8c04`; the corpus conversion stamp says `80af8cbfd6c3df35`).
Nothing under `app/` was changed. One instrument was used for Google: `tools/p2w-bench/probe-docx.sh`.

## THE ANSWER IN ONE SENTENCE

**Google honours every anchor attribute this writer emits — `wp:positionH/V relativeFrom="page"`
with `wp:posOffset` in EMU and `wp:wrapNone` — and lays each anchored drawing within 0.4 pt of the
declared offset, but it draws the drawing as a RASTERISED BITMAP rather than as a vector shape, so
(a) the text of an anchored text box leaves the render as pixels and is not text any more, and (b) a
rule/frame anchor loses its vector identity and is no longer a box a vector-shape reader can see —
and 59 then either has no run to judge or judges the run against a box it can no longer match, while
the text inside that correctly placed box has moved for a different reason (row/line height).**

Which of the three it is: **(c)** — Google ignores an attribute the writer relies on — **but not the
anchor attributes and not in the way `reduce-repro.py:85` says.** Google does not drop the drawing.
It keeps all of it and discards only the drawing's *vector/text* nature. (a) is refuted (the emitted
attributes are exactly the ones Google honours). (b) is refuted (the emitted numbers equal the PDF's
own coordinates to 0.8 pt).

## 1. THE STORE: WHICH DOCUMENTS FAIL

`benchmarks/gverify/*.json` = 244 records, 236 with `"status":"ok"` (8 are `page_count_refused`:
`041122-Account_Opening_Form`, `05_round_company_seal_curved_text`, `350_question_paper`,
`401_trifold_brochure`, `60_page_border`, +3).

**55 documents list `59_shape_anchor` in `failed`** (of 236 scored). Full list is reproducible with
`jq -r 'select(.failed|index("59_shape_anchor"))|.name' benchmarks/gverify/*.json`.

Probed in Google this run (committed FAIL reproduced in all three, so the store and the pod agree):

| document | anchors in the .docx | store | this run (Google) |
|---|---|---|---|
| `331_pid_diagram` | 59 (25 text boxes) | FAIL | 34/42, 59 `source=26 render=1` |
| `351_omr_answer_sheet` | 381 (0 text boxes) | FAIL | 40/42, 59 `source=66 render=34` |
| `80_gstin_pan_cin_ifsc_table` | 10 (3 text boxes + 5 frames + 2 hairlines) | FAIL | 35/42, 59 `source=65 render=6` |

## 2. THE DECLARED ANCHOR, AND WHAT THE PDF DREW

Every anchor in all three documents is emitted the same way — `wrapNone`, `relativeFrom="page"` on
both axes, `behindDoc="1"`, absolute `posOffset` in EMU:

```
<wp:anchor behindDoc="1" ...><wp:positionH relativeFrom="page"><wp:posOffset>860140</wp:posOffset>
</wp:positionH><wp:positionV relativeFrom="page"><wp:posOffset>3349696</wp:posOffset></wp:positionV>
<wp:extent cx="890147" cy="87630"/> ... <wp:wrapNone/> ... <wps:txbx><w:txbxContent>CHILLED WATER
```

**Declared position vs the source PDF (PyMuPDF spans/drawings). `331_pid_diagram`, 23 of 25 text
anchors matched by text:**

| run | source x0,y0 | declared x,y | delta |
|---|---|---|---|
| CHILLED WATER | 67.73, 264.72 | 67.73, 263.76 | **+0.00, −0.96** |
| T-101 | 87.08, 275.10 | 87.08, 274.22 | +0.00, −0.88 |
| TT1 | 174.85, 228.48 | 174.85, 227.68 | +0.00, −0.80 |
| FT1 | 394.85, 228.48 | 394.85, 227.68 | +0.00, −0.80 |
| V-101 | 332.62, 256.48 | 332.62, 255.68 | +0.00, −0.80 |
| RETURN | 81.34, 404.72 | 81.34, 403.76 | +0.00, −0.96 |

dx is 0.00 on every matched run (median +0.00, n=23); dy is a constant −0.80…−0.96 pt, which is the
glyph-box-top versus ink-top convention (the box is placed at the line's top, the span bbox starts
at the ascent). **The writer's numbers are the page's numbers.**

## 3. WHAT GOOGLE ACTUALLY LAYS — THE DELTA TABLE

Measured on the PDF exported from the Google Doc (`probe-docx.sh` step 4). PyMuPDF reports
`get_drawings() == 1` (the page background) and `get_images()` = the number of anchors: **Google
converted every anchored drawing into an image XObject.** 331: 59 anchors → 70 unique image
placements; 351: 381 anchors → 381 images; 80: 10 anchors → 10 images, and the export holds no
vector rule at all beyond the page rect.

Nearest-image match, declared box → Google's placed image (page 1, points):

| document | object | source (PDF) | declared (.docx) | Google (export) | delta |
|---|---|---|---|---|---|
| 80_gstin_pan_cin_ifsc_table | card frame 1 | 56.00,122.00,539.28,206.00 | 55.75,121.75 483.78×84.50 | 55.38,121.38,539.88,206.88 | **−0.37, −0.37** |
| 80_gstin_pan_cin_ifsc_table | card frame 5 | 56.00,490.00,539.28,574.00 | 55.75,489.75 483.78×84.50 | 55.38,489.38,539.88,574.88 | **−0.37, −0.37** |
| 80_gstin_pan_cin_ifsc_table | rule at page head | 56.00,80.00,539.28,80.00 | 56.00,79.55 483.28×0.90 | 56.00,79.05,539.00,79.80 | **0.00, −0.50** |
| 80_gstin_pan_cin_ifsc_table | "Status: VERIFIED" box | — | 469.18,557.10 80.72×8.63 | 468.81,556.73,550.56,566.48 | **−0.37, −0.37** |
| 331_pid_diagram | "CHILLED WATER" box | 67.73,264.72 | 67.73,263.76 70.09×6.90 | 67.35,263.38,137.85,270.88 | **−0.38, −0.38** |
| 331_pid_diagram | "V-101" box | 332.62,256.48 | 332.62,255.68 24.04×5.75 | 332.24,255.30,356.99,262.05 | **−0.38, −0.38** |
| 331_pid_diagram | "RETURN" box | 81.34,404.72 | 81.34,403.76 39.60×6.90 | 80.96,403.38,121.46,410.63 | **−0.38, −0.38** |
| 351_omr_answer_sheet | page frame | 20.00,20.00,575.28,821.89 | 19.50,19.50 556.28×802.89 | 19.00,19.00,576.25,823.00 | **−0.50, −0.50** |

**The delta is a CONSTANT.** It is −0.375 pt on both axes for every drawing in every document
(rendered −0.37/−0.38/−0.50 depending on the 0.25 pt grid the exporter snaps to), and the placed
image is the declared box dilated by +0.75 pt in width and height, i.e. +0.375 pt on each side —
the half-pixel border of a rasterised shape, with the CENTRE preserved. It is **not a scale factor**
(331's 70.09 pt box and 80's 483.78 pt frame take the same −0.375) and **not a per-page
accumulation** (351's page frame on page 1 carries it; nothing grows with y, and 80's five frames at
y = 121.75…489.75 all read −0.37).

## 4. SO WHERE DOES 59 LOSE THE RUNS?

**(i) Text-box anchors: the text is no longer text.** `331_pid_diagram` declares 25 text boxes and
0 inline text; the Google export contains **exactly one text span** ("PIPING AND INSTRUMENTATION
DIAGRAM…") and 70 images. Hence the same probe reads `04_chars_missing source=0 render=215`,
`45_char_accuracy source=100 render=18`, `17_matched_runs source=26 render=1`, and 59 `source=26
render=1`. Nothing moved: the words are pictures. 59 cannot judge a run that is not a run, and the
`lost` branch of the check books it.

**(ii) Rule/frame anchors: the box is there, at the right place, but the text inside it moved for a
different reason.** `80_gstin_pan_cin_ifsc_table`, matched run → source box → Google box, using the
check's own `_shapes`/`_anchors`: the render's enclosing box is the **card image** (55.38,121.38,
539.88,206.88) against the source's card frame (56.00,122.00,539.28,206.00) — corners within
0.62/0.62/0.60/0.88 pt, i.e. the *same* rectangle under `ANCHOR_RECT_TOL=2.0`. 55 runs matched:
**median dx −0.49 pt, median dy −5.59 pt, 36 of 55 with |dy| > 3** ("PAN" −5.59, "AABCS4821K"
−5.06, "GSTIN" −2.78). The box is right; the text sits at a different height *inside* it. That is
`18_displacement`'s row-height defect arriving in 59's metric.

**(iii) LibreOffice, for contrast (labelled: LibreOffice, not Google).** `soffice --headless
--convert-to pdf` on the same two .docx: `80_gstin` gives 7 vector drawings with the five card
frames at (56.00,122.00,539.30,206.00) … — the source coordinates, text still text; `331_pid_diagram`
gives 34 vector drawings. So LibreOffice keeps the shapes as shapes and the text as text, and cannot
see either defect. Any claim about how this looks must come from the Google export.

## 5. WHAT THIS REFUTES

- **`reduce-repro.py:85` — "<w:drawing> / wp:anchor: Google does not lay out floating drawings from
  an imported .docx. It drops the shape and leaves the anchor."** **REFUTED.** Nothing is dropped:
  381 of 381, 59 of 59 (70 placements) and 10 of 10 anchored drawings are in the Google export, each
  within 0.5 pt of its declared offset. What Google drops is the drawing's *vector and text* nature,
  not its position.
- **`DocxWriter.java:5944` — "59's smallest-enclosing-box anchors onto the invented 58.5 pt box".**
  **NOT OBSERVED on the Google render of that document.** On `80_gstin_pan_cin_ifsc_table` the
  render's shape population is 29 boxes and none of them is a 58.5 pt tall text-extent box; the
  enclosure 59 uses for every card run is the correctly placed card image. The duplicate frame may
  still be wrong on its own terms (the `pageDrewRule` comment's argument stands on the file), but it
  is not what convicts this document in 59 — the dy of −5.59 pt inside the right box is.
- **`DocxWriter.java:565` / `PdfToWord.java:7446`** name 59 only as collateral of a page overrun
  (bank-statement) and of the 180° mirror (stamps). Both are real 59 populations; neither is the
  general mechanism, and neither is what fails the three documents measured here (all `turn != 180`,
  all one page).
- **The anchor as a discriminator:** 173 of the 236 scored documents carry `wp:anchor` and PASS 59
  (e.g. `041122-Account_Opening_Form` 2653 anchors, `Praxashan…`-class handbooks 502, `403_crossword_puzzle`
  169). Anchor presence is not the defect either.

## 6. WHAT WOULD HAVE PROVED ME WRONG, AND WHY IT DID NOT

The stated falsifier is "if Google's laid position matches the declared anchor within 1 pt, the
anchor is not the defect". **That is exactly what was measured — 0.375–0.50 pt on all three
documents — so the anchor is not the defect.** Stated plainly: the writer's anchor geometry is
correct and Google reproduces it. The remaining defect is that Google renders the drawing as a
bitmap, which costs (i) the text of any anchored text box and (ii) the vector identity of any
anchored rule. If a future run wants a fixable claim, the two fixable items are: **do not put body
text inside `wps:txbxContent`** (331: 25 boxes, 215 chars lost), and **treat text-inside-box dy
(row/line height) as 18_displacement's debt, not 59's** (80: median dy −5.59 in a box placed to
0.4 pt).

## 7. MEASURED vs INFERRED

Measured here: the store census (from `benchmarks/gverify/*.json`, a stored record); the anchor
attributes and offsets (from the .docx the pod built at this engine); source positions (PyMuPDF on
`/scratch/work/p2w/corpus/*.pdf`); Google positions (PyMuPDF on the exported Google PDF from the
probe); LibreOffice positions (labelled). Inferred: that the +0.75 pt dilation is the raster border
rather than a size bug — it is uniform across a 8.63 pt box and a 84.50 pt frame, so a size bug is
excluded; and that 59's `lost` branch is what books 331, which follows from `render=1` of 26 and
from the export holding one text span, not from reading the per-run verdicts.
