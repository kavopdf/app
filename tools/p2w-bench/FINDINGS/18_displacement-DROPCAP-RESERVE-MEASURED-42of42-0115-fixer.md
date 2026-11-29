# The drop cap is where 70_magazine's 3 pt comes from — measured, 41/42 → 42/42 in Google

**30 Nov 2026, 01:15 IST. Fixer run.** Closes the "cheapest document in the class" question that
`FINDINGS/18_displacement-RESIDUAL-8-MEASURED-IN-GOOGLE-2350-relay.md` left open:

> Two of the 8 are inside 5 pt (`70_magazine_drop_cap_photo_caption` 2.9/3.1,
> `brochure-3col-with-sidebar-box` 0.9/4.1). They are not a tolerance question ... they are small real
> offsets, and the cheapest of the class to chase because one document fails nothing else.

This run chased `70_magazine_drop_cap_photo_caption` and found the offset's source. It is not the
page-top gap and it is not the table spacer: **it is the drop-cap paragraph's line reserve, and Google
charges it to every paragraph below.**

## Before — reproduced, not trusted

`probe-docx.sh 70_magazine_drop_cap_photo_caption`, engine `f4ce54f257d15f1c`, Google render, 15 s:

| | |
|---|---|
| Google | **41/42 FAIL** — `18_displacement` only |
| runs matched, upright | 24 |
| `n_out` of 24 | **8** |
| med_dy / worst_dy | **+3.00 / +3.27** pt (tol 3.22 at sz 9.2; footer sz 7.5 tol 2.62, dy +3.09) |

The per-run dy (`dy.py`), in page order top to bottom:

    MALNAD (24 pt)                +0.79
    subtitle (9 pt)               +1.60
    headline (16 pt)              +1.37
    photo caption (8 pt)          +1.47
    first body line               +1.66
    line 2                        +1.63
    line 3                        +1.60     <- last line beside the drop cap
    drop cap "T" (34 pt)          +2.79
    first full-width line below   +3.27     <- STEP +1.67 pt in one line pitch
    ... every line below          +3.06 .. +3.27
    footer (7.5 pt)               +3.09

So the page does not drift and it is not shifted at the top: **one step of +1.67 pt is created inside the
drop-cap paragraph and everything after it inherits it.** The top block is within 1.6 pt of the PDF and
was never the problem.

## The document's own geometry, which explains why

`w:pgMar` is `top=right=bottom=left=0` and every paragraph is positioned by `w:before` plus a
**hairline** `w:line … w:lineRule="exact"` (10–13 twips = 0.5–0.65 pt). The drop-cap paragraph is
paragraph 7: `w:before="47"`, `w:line="13"` (0.65 pt), and a run at `w:sz="68"` = **34 pt**. A 34 pt
glyph in a 0.65 pt exact line box is a reserve Google cannot honour as declared, and the excess lands
below it.

## After — one attribute changed, and nothing else

Same engine output. The only change: paragraph 8's `w:before` **195 → 161 twips** (−34 twips = −1.7 pt),
the measured step.

| | before | after |
|---|---:|---:|
| Google | 41/42 | **42/42 PASS** |
| `n_out` of 24 | 8 | **0** |
| med_dy | +3.00 | **+1.42** |
| worst_dy | +3.27 | **+2.79** (the drop cap itself, tol 3.22 → passes) |
| footer dy | +3.09 | **+1.39** |
| MALNAD / subtitle / headline | +0.79 / +1.60 / +1.37 | **+0.79 / +1.60 / +1.37 — unchanged** |

The top three runs are identical to the twip, which is the control: the change moved only what is below
the drop cap. `42/42` is the independent confirmation — the pass is the instrument's verdict, not a
number this run computed.

## Where the engine would carry this

`DocxWriter.java:155-176` (`spacing(…, pageFirst)`) writes `w:before` and the hairline `w:line` for every
paragraph; the drop-cap test is `DocxWriter.java:1672` (`dropCap(PdfToWord.Para q)` — a single box under
20 pt wide, and it currently has no caller in this file, which is itself worth a look). A general rule is
one line of arithmetic: when a paragraph's tallest run exceeds its declared exact line box, charge
`glyph − declared` to the **next** paragraph's `w:before` and leave the total unchanged, so Word and
LibreOffice lay the identical page and only Google's reserve disappears. That is the same shape as the
spacer split at `:6183` — move a length out of a property Google does not honour 1:1.

## Why it is a LEAD and not a landed change

- The 34 twips is **this glyph's** reserve. The general rule needs the reserve as a function of
  (glyph height − declared line), and nothing has yet measured that on a second document. Landing the
  constant would be fitting one document.
- `regress.py --check` needs a full-corpus docx re-measure — 2 `corpus-slice.py` calls (~8 min) plus
  `score-slice.py`, which the 30 Nov 01:24 relay measured at **2.8 s/doc, ~10 min, not the 43 min the
  23:45 row assumed**. That does fit in a slot, so this is now a sequencing job, not a budget wall.
- The Google half is now cheap and proved: **15 s a document, no `s3key`**, so the next run can measure
  the second document's reserve in the time this one spent on the first.

## Next run, concretely

1. ~~`probe-docx.sh brochure-3col-with-sidebar-box`~~ — **done in this same run and it is NOT a drop
   cap.** Its 18_displacement is a +0.306 pt/row gradient in a bottom-anchored sidebar, and the
   `w:line -> w:before` correction was tried and doubled the gradient. See
   `FINDINGS/18_displacement-BROCHURE-SIDEBAR-IS-NOT-A-DROPCAP-AND-THE-PITCH-LAW-INVERTS-0215-fixer.md`.
   **The curve below still has one point on it** — the second point has to come from a document that
   actually opens with a decorative initial (`annual-review-2col-uneven-columns` is named as one in
   `DocxWriter.java:1666`).
2. Add the arithmetic at `DocxWriter.java:155-176`, then the full-corpus measure in a slot of its own:
   2 `corpus-slice.py` calls, `score-slice.py` to DONE, `rank.py`, `regress --stamp --only docx`,
   `regress --check`.
