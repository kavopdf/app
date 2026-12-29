# 18_displacement attempt 55 (ledger: attempt 54) — KEPT: the BOX-EXACT line box with LibreOffice's own box restored

**29 Dec 2026 · fixer slot 06:51 IST · Stage C** (snapshot CLEAR; Google refused 0 of 244, LibreOffice
refused 0 of 244; Google clean 30 of 244, LibreOffice 77 of 244 at the start)
· engine in the tree `315bbe2480f682a8` · **KEPT**

## The wall, and what attempts 49–54 left open

Attempts 49–52 raised `AUTO_LINE_EM` to the face's measured GOOGLE box (DejaVuSerif 1.2002 em) and
cleared 310/313/321 in Google — LibreOffice then lost the same three. Attempt 53/54 wrote the box
under `lineRule="exact"`: Google ignores `w:line` there and lays its own `r_g*size`, LibreOffice
honours it as twips and advances `before + w:line/20`. That made LibreOffice advance exactly the
engine's pitch, where HEAD's auto construct makes it advance
`pitch + (LO_BOX − AUTO_LINE_EM)·size` — and **HEAD passes 18_displacement on 370/405 with that
advance**. Measured at attempt 53: 370_offer_letter `n_out` 0→8 worst 4.92, 405 0→3 worst 5.40, both
= 0.0141 em a line over ~32 and ~14 lines.

## The change

`DocxWriter.spacing()`, auto branch, when the paragraph's tallest run is DejaVuSerif at ≥ 9.5 pt:

    w:before = (beforeTw + lineTw) − 1.2002·size·20          (the pitch the engine solved)
    w:line   = (1.2002 + (1.1641 − 1.15))·size·20           ← LO's own box put back
    w:lineRule = "exact"

`LO_BOX_EM = 1.1641` is LibreOffice's own single line box for DejaVuSerif, measured on this pod.
`w:before` makes **Google** advance exactly the pitch the page drew (HEAD advanced pitch + 0.0502 em
a line); `w:line` leaves **LibreOffice's** advance exactly where HEAD had it (pitch + 0.0141 em).

**The scope.** The arm's one cost is 312_affidavit_stamp_paper, which loses 59_shape_anchor: the
construct moves every paragraph top by 0.0502 em a line and an anchored shape is positioned against
its paragraph. That is a property of the document's structure, not of the document, so the arm is
scoped to **a document that carries no anchored shape**: `write()` runs the first pass with the arm
off (HEAD byte for byte), and if its own bytes contain no `wp:anchor` the document is written again
with the arm on. 16 of 244 documents carry none, so the second pass costs 16 documents, not 244.

## Measured

Byte arm on the HEAD `.docx` (release `p2w-boxlo-29dec`, suffix `boxlo29decA`, `gcheck.py`):

| document | Google | LibreOffice |
|---|---|---|
| 310_court_judgment | 42/42 | 42/42 |
| 321_auditors_report | 42/42 | 42/42 |
| 370_offer_letter | 46/47 | **47/47** (attempt 53 lost 18_displacement here) |
| 405_sheet_music_lyrics | 38/42 | **42/42** (attempt 53 lost it here) |
| 312_affidavit_stamp_paper | 37/42 (+59_shape_anchor) | 40/42 |

Engine `315bbe2480f682a8`, 244/244 reconverted, **3 of 244 `word/document.xml` moved**
(`docx-moved.py`: 310, 313, 321). `gcheck.py` on the engine's own bytes (release
`p2w-boxlo-eng-29dec`, suffix `boxloeng29dec`):

    310_court_judgment      GOOGLE 42/42   LIBRE 42/42
    313_power_of_attorney   GOOGLE 42/42   LIBRE 42/42
    321_auditors_report     GOOGLE 42/42   LIBRE 42/42

| | HEAD `d18f7d0f42813e8d` | this engine |
|---|---:|---:|
| Google clean | 30 of 244 | **33 of 244** |
| LibreOffice clean | 77 of 244 | **77 of 244** (unchanged) |
| refused (page count) | 0 / 0 | 0 / 0 |

`regress.py --check` **PASS** on the full corpus: "nothing got worse in the .docx only, and the table
matches this engine". LO leg re-measured 244/244 with `gverify.py --lo-stale`; table stamped
`91f6a3c5c9a62ac7`.

## What it settles

1. The 0.2·box "LO baseline" term the attempt-53 finding named was not the cost; the cost was the
   **advance**, and putting LibreOffice's own box back into `w:line` pays it exactly.
2. A document that carries anchored shapes is not a candidate for a construct that moves paragraph
   tops — that is the structural predicate, not a document id.
3. `classpick.py`'s ceiling read 38 of 244 while 18_displacement was skipped; it is now open
   (skip.py --reset, 54 attempts kept).

## Next

The scope leaves 13 anchor-free documents that still fail 18_displacement with another check
(304, 317, 362, 392, 410, 412, 413, 414, 416, 417, 602, 76, 78 — see
`benchmarks/gverify/*.json`). 362, 413, 414, 417 fail 18_displacement ALONE and are anchor-free but
their docxml did not move: the tallest run is not DejaVuSerif ≥ 9.5 pt. The next lever is those
four — measure what face/size their paragraphs actually are before assuming the same construct.
