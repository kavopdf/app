# 32_stroke_lines: Google's copy of a 4 pt bar is 4.50 pt, and the render-side ceiling was 4.25 pt

**28 Nov 2026 · fixer · engine a05b20eb05fe0fc8 (unchanged) · instrument change only**

## What the document does, and what the check said

`49_coloured_background_block_paragraph` is a shaded block with a 4.00 pt accent strip down its left
edge. The source draws three isolated rules: the strip (`v`, x=52, y 146→262, t=4.00), a 0.9 pt rule
at the top (y=84) and a 0.5 pt rule at the bottom (y=793.9). Google's render keeps the top and bottom
and was scored as having **lost the strip**:

```
32_stroke_lines   source=3   render=1     -> 41/42 FAIL
```

The strip is not lost. It is in the Google export as an anchored-shape image:

```
xref 11  bbox Rect(49.625, 145.625, 54.125, 262.625)   -> 4.50 pt wide, 117 pt tall
```

4.50 > `RULE_BAND_REN` (4.25), so `_stroke_pictures()` never returned it as a band,
`_rule_segments()` never made it a segment, and the source's rule had no candidate on its page.

**Independent confirmation, not the tool's own word.** Both PDFs cropped at 150 dpi over
x 40–80 pt, y 140–270 pt are the same picture: the blue block's left edge sits at the same place, at
the same width, in the source and in the Google export. The ink is right; the measurement was wrong.

## Why this is the second time, and why a constant cannot hold both renderers

`RULE_THIN_REN`/`RULE_BAND_REN` were raised from 4.00 to 4.25 on an earlier run for **this same
document**: LibreOffice exports the strip 4.10 pt wide (0.05 pt fatter on each side). Google is
fatter again — 4.50 pt, one device pixel of rounding. A single global ceiling tracks whichever
renderer was last measured.

## The change

The width test becomes **relative, and only for picture bands**:

* `_rule_segments(..., pic_band=RULE_PIC_MAX=8.0)` — picture bands up to 8 pt are *candidates*,
  tagged `pic: True`; vector bands keep `RULE_BAND_REN` exactly as before.
* `_rules_lost()` — a `pic` candidate may stand in for a source rule only when
  `o.t <= max(RULE_BAND_REN, s.t + RULE_PIC_FATTEN=1.0)`. A band that is not the right width *for
  that rule* does not count.
* `extra_checks()` passes `pic_band`/`pic_thin` on the render side only.

This can only turn LOST into preserved, and only where the ink is at the right position *and* the
right width for that rule. No document that passes today can move through this path.

## Falsification (the test that decides whether this is a check or a rubber stamp)

Took the same Google export, redacted the strip's pixels to white, re-ran 32:

```
49_coloured_background_block_paragraph 40/42 FAIL
    32_stroke_lines   source=3   render=1        <- still LOST
```

A rule that passes whether the ink is there or not is not a check. It still fails when the ink goes.

## Corpus effect — every document that could move, measured

Only 5 of 213 documents fail `32_stroke_lines`, so only 5 can change. All five were re-rendered in
Google in this run and re-scored with the patched instrument:

| document | before | after | 32 |
|:--|:--|:--|:--|
| `49_coloured_background_block_paragraph` | 41/42 | **42/42** | **PASS** (was 1 lost) |
| `407_id_card_front_back` | 41/42 | 41/42 | still FAIL — 8 lost (card frames, see below) |
| `331_pid_diagram` | 33/42 | 33/42 | still FAIL — 9 lost |
| `400_comic_page_speech_bubbles` | 35/42 | 35/42 | still FAIL — 35 lost |
| `600_reviewed_invoice_with_annotations` | 37/44 | 37/44 | still FAIL — 2 lost |

The other four reproduce the store's totals exactly (33/42, 35/42, 37/44, 41/42), so the instrument
is otherwise unchanged. **One document moves, none moves down.**

`49_`'s `.txt` was already 9/9 clean (`RANKING-TXT.csv`), so the document is now clean on both
halves: **42/42 Google, 9/9 txt.**

## The next lead this produced, with its number

`407_id_card_front_back` loses **8 of 46** rules and they are not this bug. They are the two ID-card
frames: `h` at y=70 and y=220 (x 46→274), `v` at x=40 and x=280 (y 76→214), and the same four for the
second card at y 250/400, y 256→394 — 1 pt black rectangles. The render's 38 segments contain no
segment near any of them (tolerance is 24 pt), so Google's export is not drawing the card frames at
all, or is drawing them somewhere this detector cannot see. That is a construct question, not a
width question, and it is worth one document: it is the only other document whose sole failure is
32.

Also untouched and now measured: the barcode-like strip on the same document (18 short vertical
strokes at x 174→267, y 196→210) **is** preserved — all 18 are in the render as picture bands at the
source coordinates, which is why the patched detector finds 38 matched rules instead of 30.
