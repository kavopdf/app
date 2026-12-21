# Row 1, attempt 2: the invented cell charge is found and measured — and it cannot land yet

**21 Dec 2026, fixer run 17:02 IST.** Row `regression:351_omr_answer_sheet`. Attempt 2 of 5.

Row 1's own record says Google 40/42, failing `18_displacement` and `59_shape_anchor`. Its 26 Nov
verdict was **41/42, failing `59_shape_anchor` only**, with `med_dy -0.2, worst_dy 2.4, bad_pages []`.
So `18_displacement` is the new loss and `59_shape_anchor` predates the rung. This attempt is about
the new one.

## What attempt 1's premise was, and what this run proved wrong

The engine's own `-Dp2w.debugFlow` on this document:

    FOOTERGAP grow=1830 gave=1830 auto=14649 budget=16836
    BUDGET written=16106 flow=16106 extra=800 pinned=1020 cellGrow=1830 budget=16836

The foot-gap move gives up 1830 twips (91.5 pt) and the footer is 86.8 pt high in Google. That is
close enough to look like cause and effect. It is not.

**Measured, not argued.** An arm with that move suppressed (`-Dp2w.footgap=0`, release tag
`fix21dec-351-nofootgap`, `gcheck.py --suffix nofg351`) moves the emitted footer gap by **299
twips, not 1830**, and the page re-lays down a different branch (`flowTw 16106 -> 13833`). The first
form of the arm — skipping the whole block — changed which branch the page enters, so its bytes
could not be compared with HEAD's at all; the form that works keeps the path and suppresses only the
subtraction. With that form the footer moves 7.2 pt. **The shave is not the cause.**

## The cause, measured on the renderer the user opens

| | source | LibreOffice | Google |
|---|---:|---:|---:|
| digit grid, "60" | 277.8 | 277.3 | 286.1 |
| "Signature of candidate" | 767.3 | **666.8** | **680.5** |
| "OMR/2024/CS401/4471" | 800.6 | **699.9** | **715.3** |

The table is laid exactly where the page drew it, in both renderers. The **footer** is 100.5 pt high
in LibreOffice and 86.8 pt high in Google. Because both renderers agree on the direction, this is
not a Google-vs-LibreOffice difference: **the gap in the bytes is too small.**

The engine charges `cellGrowTw = 1830` twips for this table: 15 rows, each holding 5.5 pt digits in a
`w:line="240"` (12 pt) box, charged `googleLineExcessTw(5.5) = 6.11 pt` a row. That number is the
line box over **Google's hairline floor**, which is the right question for a page's *flow*. It is the
wrong question for a **table cell**, whose line box is declared by its row: a renderer cannot lay a
cell box taller than the declared one unless the *run* is taller, so a run that fits its box adds
nothing however far above the floor it is. Both renderers prove it here — 14 pt rows, as declared.

The invented 1830 twips are then placed into the page's flow, which is what the footer's gap is
computed from. The gap comes out 1830 twips short and the footer lands 91.5 pt high.

## The arm: bound the cell charge by the declared box

`tools/p2w-bench/PATCHES/21DEC-cell-line-excess-bounded-by-declared-box.patch` — two hunks, kept in
the repo because it did not land:

    private static int googleLineExcessTw(float size, float declaredPt) {
        if (declaredPt <= 0f) return googleLineExcessTw(size);
        float real = Math.max(4f, size * GOOGLE_LINE_EM);
        if (declaredPt >= real) return 0;          // the declared box already holds the run
        return googleLineExcessTw(size);           // a run taller than its box: unchanged
    }

Called from the simple-cell path as `googleLineExcessTw(cellSz, cellBoxTw / TWIPS_PER_PT)`.

**Built and measured on the document:**

| | HEAD | arm | source |
|---|---:|---:|---:|
| `w:before` of the footer paragraph | 7631 | **9605** | — |
| LibreOffice, "Signature of candidate" | 666.8 | **765.5** | 767.3 |
| LibreOffice, "OMR/2024/CS401/4471" | 699.9 | **798.6** | 800.6 |
| LibreOffice, digit "60" | 277.3 | 277.3 | 277.8 |
| pages | 1 | **1** | 1 |

Exactly one attribute of the document changes. The table is untouched, the page count holds, and the
footer lands 1.8 pt from the source instead of 100.5 pt.

## Why it did not land

`regress.py --check` **REFUSED**, and it was right to:

    314_tender_rfp_boq:            w:before-any 82 now, the mark has 81
    325_demat_holdings_statement:  w:before-any 81 now, the mark has 80
    326_itr_computation:           w:before-any 70 now, the mark has 69
    333_datasheet_spec_tables:     w:before-any 140 now, the mark has 139
    381_incident_report_timeline:  w:before-any 63 now, the mark has 62

**This was checked against a stale mark and cleared first.** `GOOGLE-SAFE-MARK.json` was recorded on
engine `30b5fab92ee3657c`, not the tree's `bd92cc90`, so a cross-engine rise is not evidence. The
corpus was rebuilt on HEAD and the five re-scanned: **81 / 80 / 69 / 139 / 62 — exactly the mark.**
The rise is this change's, not the mark's.

Narrowed twice, neither helped: single-line cells only, then "declared box holds the run" only. The
five move either way, so they carry the same construct as `351_omr_answer_sheet`.

Reverted. Engine rebuilt, corpus rebuilt (244, engine `bd92cc904b0c3beb`), `regress.py --check` PASS.

## What the next run should do, in order

1. **Measure those five in Google, before and after.** `google_safe.py`'s own docstring says
   `w:before-any` is *"ANY paragraph or cell before-gap - not a defect on its own (Google honours it
   1:1 except at a page top)"*. If their 42 checks do not move, the rise is a bookkeeping count, not
   a fidelity regression — and the fix is to prove that and re-stamp the mark, **not** to narrow the
   arm further. Five documents, ten Drive measurements, about three minutes.
2. If their Google verdicts do move, the arm needs the one before-gap identified: diff the arm's
   `word/document.xml` against HEAD's for one of the five and read which paragraph gained the
   attribute. It is one paragraph a document.
3. `59_shape_anchor` is a **separate** defect on this row and predates the rung — it was failing on
   26 Nov at 41/42. Do not read this finding as covering it.

## What would overturn this finding

If a renderer ever lays a cell line box taller than the box its paragraph declares, for a run that
fits inside it, then the charge is real and the bound is wrong. Both renderers were measured here and
neither does: LibreOffice puts the digits at 277.3 pt against the source's 277.8, Google at 286.1,
on 14 pt rows that match the declared `w:trHeight 280`.

---

# Addendum, same run: both halves measured in Google

The section above named one measurement as the next step. It was taken in this run, so the decision
to keep the arm out of the tree is now measured rather than assumed.

## The row's own document, with the arm, through Drive

Release `fix21dec-351-arm`, engine `618accc0`, `gcheck --suffix arm351`:

| | HEAD | arm | source |
|---|---:|---:|---:|
| Google verdict | 40/42 | **40/42** | — |
| worst `dy` | 85.4 pt | **15.1 pt** | — |
| "Signature of candidate" | 85.4 pt high | **13.3 pt low** | 767.3 |
| digit grid | 9.56 pt low | 9.56 pt low | 277.8 |
| runs out of tolerance | 65 of 66 | 65 of 66 | — |

**The charge is real and removing it takes 70 of the 85 pt off.** What is left is not this term: the
digits sit 9.56 pt low in Google on both builds, which is Google laying a taller line box over a
5.5 pt run than the engine models — the one-argument `googleLineExcessTw` question, not the
declared-box one. **No check flips**, so the row stays open.

## The five documents that made the gate refuse, through Drive

Releases `fix21dec-five-base` (engine `bd92cc90`) and `fix21dec-five-arm` (engine `618accc0`), ten
Drive measurements, same instrument both sides:

| document | HEAD | arm | lost | gained |
|---|---:|---:|---|---|
| `314_tender_rfp_boq` | 44/47 | 44/47 | — | — |
| `325_demat_holdings_statement` | 46/47 | 46/47 | — | — |
| `326_itr_computation` | 44/47 | 44/47 | — | — |
| `333_datasheet_spec_tables` | 45/47 | 45/47 | — | — |
| `381_incident_report_timeline` | 45/47 | 45/47 | — | — |

**Not one check lost or gained, on any of the five, in the renderer the user opens.** The
`w:before-any` rise is exactly what `google_safe.py` says it is in its own docstring: *"ANY
paragraph or cell before-gap - not a defect on its own (Google honours it 1:1 except at a page
top)"*. The gate's refusal was therefore not a fidelity regression, but it was also not worth
arguing around: **the arm buys 70 pt of displacement on one document and no check anywhere**, so it
does not earn the mark it would need. Kept in `PATCHES/`, reverted from the tree.

## The next step is now one term, not one document

`googleLineExcessTw(size)` — the one-argument form — is what charges Google's line growth over the
floor for these 5.5 pt runs, and it is the term that is left. It is used at four sites that feed the
page flow, not just the cell charge, so it is a page-wide change and needs its own before/after on
the full corpus. `351_omr_answer_sheet` is the proof document: it needs the digits to stop sitting
9.56 pt low in Google, and that is what this term decides.
