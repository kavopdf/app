# 18_displacement attempt 59 — w:line 237 is WORSE on all six, and the LO auto line height at 240 is exactly 1.15 em

**29 Dec 2026 · fixer slot 13:58 IST · Stage C** (Google refused 0 of 244, LibreOffice refused 0 of
244, snapshot CLEAR; Google clean 33 of 244, LibreOffice 77 of 244 at the start)
· engine in the tree `315bbe2480f682a8` → arm `2a70a9b0ed5c7b54` → **REVERTED**

## What was tried and why

Attempt 56's plain Arial auto box (w:line=240 auto, w:before = before + line - 1.15*size) cleared
410/413/414 in Google (33 -> 36) and was refused by the pixel ratchet. Attempt 57's finding blamed
the LibreOffice rise on an advance drift: "LibreOffice honours w:line and advances
pitch + (w:line/240)*(1.1641-1.15)*size" using LO_BOX_EM = 1.1641.

Attempt 59 tested that directly: keep attempt 56's box and solve the multiple against LO's own
line height — `w:line = 240*1.15/1.1641 = 237` — so LO's line height would become 1.15 em, the same
as Google's. Google ignores w:line under auto, so Google was expected to be untouched.

`DocxWriter.spacing()` Arial branch, anchor-free scope (`boxExactDocOk`), Arial-family faces >= 9.5 pt:

    arialBoxTw = AUTO_LINE_EM * size * 20
    wline      = round(240 * AUTO_LINE_EM / LO_BOX_EM)   // 237
    wb         = beforeTw + lineTw - round(arialBoxTw)

## Measured: LO share@5, the six documents the ratchet judges (HEAD -> arm)

| document | HEAD | arm (w:line 237) |
|---|---:|---:|
| 410_form_xobject_reused | 0.00 | **20.13** |
| 412_page_labels_roman | 0.00 | **14.57** |
| 413_tagged_pdf_actualtext | 0.38 | **9.23** |
| 414_transparency_softmask | 0.00 | **10.42** |
| 417_rotate180_and_mirrored | 5.50 | **21.61** |
| 602_bookmarked_annual_report | 0.00 | **4.26** |

7 of 244 `word/document.xml` moved (410 412 413 414 416 417 602 — the same seven as attempts
56/57/58). Corpus reconverted, engine reverted to `315bbe2480f682a8`, `docx-moved.py` 0 moved.
Recorded `reverted` on 18_displacement (attempt 59; the class is now at the tally's skip).

## What this settles: LO_BOX_EM 1.1641 does not describe the Arial face

A sub-agent measured LibreOffice 7.4.7.2's auto line pitch on a synthetic document (Arial 11 pt,
w:line auto) with PyMuPDF baselines:

| w:line (auto) | pitch at 11 pt | em |
|---:|---:|---:|
| 240 | 12.65 pt | **1.1500** |
| 237 | 12.35 pt | 1.1227 |

So at w:line=240 LibreOffice's advance for the substituted Arial face (Liberation Sans) is
**exactly 1.15 em — the same as Google's**. 1.1641 em is the DejaVu Sans/Serif ratio (12.80 pt at
11 pt), not the Arial one. w:line=237 quantises to 1.125 em (LO rounds the multiple to whole twips),
i.e. it introduces a -0.025 em per line drift, which is the 20.13 above.

**Therefore the LibreOffice rise of attempt 56 is NOT an advance drift. It is a constant baseline
offset.** The sub-agent's direct simulation of the plain auto box at 11 pt (source pitch 14.0 pt):
HEAD exact-hairline and the arm both advance 14.0, 14.0, 14.0 ... exactly, with a constant
**-2.2 pt** on every rewritten paragraph's first baseline and no accumulation.

Cause: LO places the first baseline of a 240-auto box at **0.936 em** below the box top (ascent +
line gap of Liberation Sans); Google's is 0.905 em. So the arm lifts every rewritten line by
`0.245*size - 0.13` pt in LO (2.57 pt at 11 pt), which sits just over the ratchet's 5 px = 2.40 pt
at 150 dpi.

## The 410 vs 412 question (second sub-agent)

410 has a 6-paragraph chain on one page whose lift accumulates to 2.50-2.60 pt at the 12 pt tail;
412 has a 14 pt title at the top of each of 5 pages lifting 2.49 pt. share@5 is an integer-pixel
EDT (5 px = 2.40 pt), so the outcome is decided by whether the rasterised shift rounds to 6 px —
a 0.1-0.2 pt dial flips a document either way. No single k (or w:line) satisfies both.

## What is left

The lift is the same term that clears Google's 18_displacement: Google is ~2.5 pt LOW at HEAD on
these documents and the auto box lifts it into tolerance. Google and LO disagree on the baseline
of the same box by ~0.03 em (0.905 vs 0.936 em) and by ~2.5 pt at HEAD's exact hairline box.
Google ignores w:line under lineRule=auto, so no w:line can separate the two readers; a flow-level
carry on the NEXT paragraph's w:before moves both readers' baselines together and cannot separate
them either.

**Do not retry w:line != 240 on the Arial auto box.** The next lever has to change Google's
baseline without moving LO's — which no w:spacing attribute does. That is a different question
from the one the last three attempts asked.
