# THE LINE BOX WRITTEN AT THE HEIGHT GOOGLE LAYS IT: FIXES `23_line_pitch` IN GOOGLE, REFUTED ON THE LIBREOFFICE LEG

**09 Dec 2026, fixer run, row 1 of `pending.py`: `open:364_event_ticket`.**
Two arms measured on the full corpus and one of them on Google. **Neither can land.**
The artefact is on `fixer/linebox-1p18em-09dec`.

---

## The construct

`hairlinePt()` writes every flow line with `w:lineRule="exact"` and
`w:line = 1.38 * size` twips (0.069 em), and the pitch solver puts the whole of the rest of
the pitch into `w:before`:

```
extra = pitch - (1 - LINE_BASE) * lastLinePt - LINE_BASE * linePt
```

LibreOffice and Word honour `exact` to the twentieth of a point, so the local render is
correct. **Google Docs does not implement `exact` at all** and lays its own box, which the
previous run measured at 1.18 em. So every line is written at `before + 0.069 em` and laid at
`before + 1.18 em`: the unpaid `1.111 em` accumulates down the page. On `364_event_ticket`
the agent's arithmetic puts that at **132.72 pt over 15 lines**, against an observed
last-line dy of **147.73 pt** at HEAD.

The change: write the box at the height Google lays it, and let the solver take the difference
out of `w:before`. For a run of one size, `before + line` - the only quantity LibreOffice reads
- is unchanged, so the local leg should not move.

    app/src/main/java/com/kavopdf/app/engine/DocxWriter.java
      + private static final float GOOGLE_EXACT_EM = 1.18f;
      + private static final boolean HAIRLINE_BOX = "1".equals(System.getProperty("p2w.hairline"));
        private static float hairlinePt(float size) {
      +     if (!HAIRLINE_BOX) return Math.max(4f, GOOGLE_EXACT_EM * Math.max(1f, size));
            ... the 0.069 em hairline
        }

---

## ARM A - the tall box document-wide

Whole corpus, 244 converted / 243 scored on the patched engine, compared with HEAD's
`benchmarks/RANKING.csv`.

| | |
|---|---:|
| documents worse | **107** |
| documents better | **19** |
| net share5 | **+983.1** |

Worst: `legal-pleading-us-01` 0.00 -> 66.16, `12_stamp_across_page_break` 0.04 -> 65.05,
`price-list-right-aligned-amounts` 2.72 -> 57.88, `script-malayalam-06` 6.54 -> 50.27,
`purchase-order` 0.92 -> 39.92.

**Why it broke, and it is the obvious arithmetic in hindsight.** `w:before` cannot be negative.
Where the page's pitch is under 1.18 em - which is most dense body text - the solver wants a
negative gap, the `if (extra > 0f)` guard drops it, and the line advances by the whole tall box
instead of the pitch. A box taller than the pitch is a box that cannot be paid for.

## ARM B - the same box, clamped to the pitch

    private static float boxForPitch(float box, float pitch) {
        return pitch > 0f ? Math.min(box, pitch) : box;
    }

applied in both pitch branches, with the three **placement** branches (first line on a page,
first line after a table, first line of a new sheet) left on the hairline, because there the
box top is absolute and a tall box pushes the line below its own baseline.

| | |
|---|---:|
| documents worse | **100** |
| documents better | **20** |
| net share5 | **+749.4** |

Worst: `price-list-2col-dense-right-aligned` 2.50 -> 75.69, `12_stamp_across_page_break`
0.04 -> 65.05, `script-malayalam-06` 6.54 -> 50.27, `legal-pleading-us-02` 0.04 -> 39.44.

The clamp recovered the largest single casualty of Arm A (`legal-pleading-us-01` 66.16 -> 11.96)
and one whole document (`price-list-right-aligned-amounts` 57.88 -> 2.05, better than HEAD), and
moved nothing else. The placement fix changed **not one document** - measured on the five worst
movers before and after: identical to the hundredth of a point.

**So the damage is not the negative gap alone.** It is that LibreOffice's baseline inside an
`exact` box is not at `LINE_BASE * line`. With a hairline box the baseline is pinned near the
top of the box and `w:before` carries everything, which is the assumption the whole solver is
built on. A box of 1.18 em moves each baseline down inside its own box by an amount the model
does not describe, and it does so on every line.

---

## THE GOOGLE MEASUREMENT, WHICH IS THE PART WORTH KEEPING

Arm B on `364_event_ticket`, real Drive round-trip (upload, convert, export, `gverify.py
--collect`), engine `99f9ab3c55a7760d`:

    before, engine in the tree at HEAD:   37/42  failing 04_chars_missing, 18_displacement,
                                                 23_line_pitch, 45_char_accuracy (+1 unnamed)
    after,  Arm B:                        38/42  failing 04_chars_missing, 18_displacement,
                                                 45_char_accuracy, 59_shape_anchor

**`23_line_pitch` flips to PASS.** The construct does exactly what the arithmetic said it would,
in the renderer that is the truth. `59_shape_anchor` appears where it did not before - the
rotated sidebar line is written as a page-anchored `wps:txbx`, and moving the flow lines under it
moves what that check measures.

So the class is **not** a renderer limit and the mechanism is right. What is wrong is the price:
the same change is a catastrophe on the LibreOffice leg, 100 documents worse, and the gate
refuses it. `18_displacement` and `04/45` are a different construct and were never in scope for
this patch (the sidebar's 44 characters, page-anchored, unreachable by any line-box change).

---

## WHAT A NEXT RUN SHOULD DO INSTEAD

The page-scoped precedent is the only one that has ever landed here: `6fc88ecea` reached
`share5 moved 0 of 243` by applying its construct to **one page**, when that page's own written
height plus the excess Google will lay exceeded the paper. The same scoping question is
unanswered for this one:

* apply the tall box only where `1.18 em <= pitch` (the clamp, which is Arm B) **and** where the
  page's total unpaid height exceeds one pitch - i.e. only on pages that are already drifting.
  Arm B applied it everywhere the pitch allowed, which is nearly every document.
* the residual is `(1 - LINE_BASE) * (line - prevLine)` only if LibreOffice's baseline really is
  at `LINE_BASE * line`; the 100-document damage says it is not, and that is the thing to
  measure on one document before writing the next patch.

Do not re-derive: the clamp, the placement branches, and `-Dp2w.hairline=1` as the A/B switch are
all in the branch.
