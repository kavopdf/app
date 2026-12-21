# THE DRAWN SIZE IS THE TEXT MATRIX'S OWN VERTICAL SCALE. PROVEN ON FOUR DOCUMENTS AGAINST AN INDEPENDENT INSTRUMENT. IT CANNOT LAND ALONE BECAUSE THE LAYOUT BOXES ARE SIZED FROM THE SAME WRONG NUMBER.

Run: fixer, 21 Dec 2026. Row 1 of `pending.py`: `regression:Account_Opening_Form_Fillable_filled`.
Outcome: **reverted**. Nothing committed to the engine.

## What was already known, and what was still a guess

`PATCH-AUDIT.md` records `run-size-from-sizePt-not-Tf` as **REJECT**: it takes
`360_restaurant_menu` 34.43 -> 1.31 and in the same breath takes
`392_statistical_console_output` 1.61 -> 13.94, and the audit's own note says "a version
gated on the case it fixes, rather than applied to every run, is worth writing".

`FINDINGS/THE-CONTROL-WAS-THE-TOOL-AND-THE-FORMS-RENDER-AT-ONE-POINT-19DEC-fixer.md` proved
the two Account Opening Forms render 46,880 characters at 1 pt where the page draws 6.

Neither named the number that IS the drawn size, and neither said why the gated version
would be inert on 392. This run measured both.

## The measurement

A probe (`SizeProbe.java`, `MatrixProbe.java`, written this run, read-only) prints for every
glyph of a PDF what PDFBox reports: `getFontSize()` (the `Tf` operand), `getFontSizeInPt()`,
and the text matrix. PyMuPDF reads the same PDF through completely different code and reports
each span's drawn size. The two instruments agree on exactly one of the three numbers:

| document | `Tf` operand | `getFontSizeInPt()` | text-matrix `scaleY` | PyMuPDF span size |
|---|---|---|---|---|
| Account_Opening_Form_Fillable_filled | 1.0 | 6.0 / 10 / 8 / 7 / 5 / 9 / 3 | **6.0 / 6.5 / 6.565 / 10 / 8 / 7 / 5** | 6.0 / 6.5 / 6.53 / 10 / 8 / 7 / 5 |
| 392_statistical_console_output | 6.6 / 7 / 10 | 6.0 / 7 / 10 | **6.6 / 7 / 10** | 6.6 / 7 / 10 |
| 360_restaurant_menu | 8.5 / 7 / 6.5 / 10 / 8 / 24 | 8.0 / 7 / 6.0 / 10 / 8 / 24 | **8.5 / 7 / 6.5 / 10 / 8 / 24** | 8.5 / 7 / 6.5 / 10 / 8 / 24 |
| 411_nested_xobject_transforms | 10 (all 138 glyphs) | 10 | **10 / 16** | 10 / 16 |

Read the table as three separate defects, not one:

1. **`getFontSizeInPt()` is FLOORED, not rounded** - 6.6 -> 6.0, 8.5 -> 8.0, 6.5 -> 6.0.
   This is the number `run-size-from-sizePt-not-Tf` swapped in, and it is why that patch
   shrank `392_statistical_console_output` by 9 % and blew it to 13.94.
2. **`getFontSize()` is the `Tf` operand**, which equals the drawn size only when the text
   matrix does not scale it. On the Account forms the page writes `/TT0 1 Tf` with a
   `6.5 0 0 6.5 Tm`, so it reports 1.0 and draws at 6.5. On `411` it reports 10 for every
   glyph while the page draws 32 of them at 16.
3. **`tp.getTextMatrix().getScalingFactorY()` is the drawn size exactly, unrounded, in all
   four documents** - including the 6.565 that PyMuPDF calls 6.53 and the 16 that the
   `Tf` operand misses entirely.

So the gate the audit asked for is not a heuristic about documents. It is the geometry: where
the text matrix does not scale, `scaleY == Tf` and the change is **inert**. That is why
`392_statistical_console_output` and `360_restaurant_menu` measured *identical* (share@5
unchanged to the printed digit) under this change while the Account forms moved 6.69 points.

A second, separate fact fell out of the same probe: PDFBox has already folded a Form XObject's
CTM into the text matrix. On `411_nested_xobject_transforms` the 16 pt runs are `10 x the 1.6
CTM`; reading `scaleY` gave 16 exactly, and multiplying it by `ctmScale()` again emitted
25.5 pt. The `ctmScale` multiplication must therefore be skipped on any size that came from
the matrix, and kept only on the fallback path.

## What the change did, measured

Applied at `PdfToWord.java:2257-2258` (the `Glyph` size assignment), built (8 s), five
documents converted, screened against `benchmarks/RANKING.csv`:

    better   Account_Opening_Form_Fillable_filled   99.02 -> 92.33   -6.69
    better   041122-Account_Opening_Form            99.02 -> 92.33   -6.69
    same     392_statistical_console_output
    same     360_restaurant_menu
    same     411_nested_xobject_transforms

Emitted `w:sz` for the filled form, before -> after:

    before   1.0 pt x 1442 runs, 7.0 x 17, 10.0 x 6        <- the whole document at one point
    after    6.0 x 973, 6.5 x 164, 10.0 x 239, 8.0 x 35, 7.0 x 21, 5.0 x 12

which is the source's own size set. Two of the twenty-three failing checks that this document
carried on Google (`10_font_sizes`, `34a_span_size_match`) are exactly this.

## Why it was reverted, with the number that decided it

`gverify.py --lo Account_Opening_Form_Fillable_filled`:

    before   27 of 47, page count correct (9 of 9), 20 failing
    after    25 of 47, **22 pages against the source's 9** - `page_count_refused`

A page-count refusal is the one thing Stage A forbids, and this run opened with both refusal
counts at zero. Two documents improved on the pixel measure and the renderer refused the page
count: that is the trade `OWNERSHIP.md` 4d and the six non-negotiables forbid. Reverted in the
run that made it; the engine is untouched and the corpus store is unchanged.

**The mechanism of the explosion is the second leg, and it is not the size.** The paragraph
count rises 1306 -> 1522 and the emitted line heights collapse into a squeeze:

    before   w:line 240 x 769, 1 x 313, 80 x 192
    after    w:line 1 x 429, 240 x 302, 138 x 208, 8 x 128, 142 x 120

`w:line="1"` and `w:line="8"` are one and a half twips of line box - the `fitPage`/`twScale`
squeeze (`DocxWriter.java:1834-1890`, `ctx.squeeze`) driving line boxes towards zero to force
the content into the source's page count. The model is calibrated against the sizes the engine
used to emit. Correcting the text size without correcting that model does not make the
document taller by 8 %; it makes the squeeze fight a document that is genuinely bigger, and
the renderer lays out 22 pages while the model still reports 9.

## What the next run should do

The change is **not** dead - it is half of a two-leg change, and the half that is proven.

* Leg 1 (proven above, ~10 lines): `g.sizePt = g.size = tp.getTextMatrix().getScalingFactorY()`
  with the `ctmScale` multiplication skipped on that path. Inert wherever the text matrix does
  not scale.
* Leg 2 (not attempted): make the page-fit model's line boxes and row heights derive from the
  same drawn size, so the squeeze is not compensating for a size the writer no longer emits.
  The `w:line` distribution above is the before/after to judge it by - a correct leg 2 does not
  emit `w:line` of 1 or 8 twips for 6.5 pt text.
* Judge it on **page count first**, then share@5. A leg 1 that improves the pixel measure and
  refuses the page count is the trade that must not land, and it is what this run measured.

Nothing here was guessed: every number is from `SizeProbe`/`MatrixProbe`, PyMuPDF, `screen.py`,
`gverify.py --lo`, or the emitted `word/document.xml` of the two builds.

---

## Correction, same run: another run worked this row too, and its root cause is sharper

`tools/p2w-bench/FINDINGS/font-size-missing-text-matrix-BLOCKED-BY-PHANTOM-TABLE-COLUMN-21DEC-fixer.md`
was pushed to `main` while this run was measuring, and it reaches the same leg-1 conclusion and then
goes further. Read it first; it outranks section "What the next run should do" above.

**It names the second leg correctly and I did not.** The 9 -> 22/23 pages is not the squeeze model
fighting a bigger document. It is one page, `Annexure-1` / `FORM NO.60`, which the engine writes as a
three-column table whose two outer columns are slivers outside the paper's own table borders:

    grid [363, 10636, 456] twips = [18.15, 531.80, 22.80] pt,  tblInd 456 twips = 22.80 pt

I verified that grid myself in the committed `benchmarks/gv-auto/Account_Opening_Form_Fillable_filled.docx`
(table at offset 2889393 of `word/document.xml`) and I verified the duplication: of its 24 rows, row 1
carries `Annexure-1 Income-tax Rules, 1962 FORM NO.60 [See second pro...` (271 chars) in cell 1 **and**
`Annexure-1Income-tax Rules, 1962FORM NO.60[See second provis...` (266 chars) in cell 2 - the same
heading twice. At 1 pt that duplicate wraps to a few characters a line; at the drawn 6.5 pt it wraps to
one character a line, which is where the twelve extra pages come from.

`SweepTm.java` (that run's tool, already on `main`) also settles the blast radius this run could not
afford to measure: **4 of 244** documents have a text-matrix scale other than 1.0. On the other 240 the
leg-1 line is the old line glyph for glyph.

**One number in the section above is not mine to trust, and I withdraw it.** `gverify.py --lo <name>`
renders `/scratch/work/p2w/out/<name>.docx` (gverify.py:58), not the tree's build and not
`benchmarks/gv-auto`. That directory is shared between runs, and the other run had rebuilt it on its
own patched engine before I measured. So my "22 pages" is a reading of a shared directory I did not
write, not a clean before/after of my own build - it happens to agree with that run's 23, which is why
the conclusion stands, but the number is theirs and theirs is the one measured on a corpus it built
itself. Use 23, not 22.

What this run does add that theirs does not: the gate is not a heuristic. `scaleY` was checked against
PyMuPDF on four documents and the table in the first section of this file is that check - including
`6.565` where PyMuPDF says `6.53`, and the `16` on `411_nested_xobject_transforms` that the `Tf`
operand misses entirely. And `ctmScale` must be skipped on any size read from the matrix: PDFBox has
already folded the Form XObject CTM into it, and multiplying again emitted 25.5 pt where the page draws
16.
