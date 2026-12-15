# THE `w:before` CLAMP IS PROVEN ON THE GOOGLE RENDER FOR THREE OF THE SIX SINGLE-SHEET REFUSALS

**16 Dec 2026, relay slot. Stage A. Google refused 9, LibreOffice refused 0, both read live off
`gverify.py --report` on engine `7cef7b3b4a2da27c`, 244 of 244 measured.**

Every number below is a Google Docs page count taken this run, by `gpage.py`, with a unique name per
arm and the arms published as release assets, so each count is attributable to the bytes that
produced it:

    control  p2w-clamp-base-16dec-relay   the tree build (engine 7cef7b3b4a2da27c), unmodified
    arm      p2w-clamp-arm-16dec-relay    ONE w:before integer changed per document
    dose     p2w-clamp-dose-16dec-relay   script-devanagari-heavy-08 at 0, 120 and 180 tw

Each arm was built by rewriting a single `w:before="N"` in `word/document.xml` of the tree's own
`.docx` and nothing else - proved by undoing that one integer in the arm and getting the control's
XML back byte for byte (`identical after undoing the single integer: True`, all three).

## The measurement

| document | gap now (tw) | gap written (tw) | control | arm | result |
|---|---:|---:|---:|---:|---|
| `300_prescription_rx` | 1371 | 205 | **2** | **1** | **CLEARED** |
| `price-list-right-aligned-amounts` | 1898 | 879 | **2** | **1** | **CLEARED** |
| `script-devanagari-heavy-08` | 358 | 241 | 2 | 2 | not cleared at 241 |

Dose sweep on the third, same route, same day:

| `script-devanagari-heavy-08` gap | Google pages |
|---:|---:|
| 358 (control) | 2 |
| 241 | 2 |
| 180 | **1** |
| 120 | **1** |
| 0 | **1** |

So the construct clears **three of the six** single-sheet refusals on the primary renderer, and the
dose for the third is **at most 180 tw, not the 241 the arithmetic in
`THE-SIX-SINGLE-SHEET-OVERFLOWS-ARE-SIX-MECHANISMS-...` predicted**. That file derived 241 from a
117-tw deficit; the render needs at least 178 tw taken out. The arithmetic under-estimated the
renderer by about 60 tw, and that is the number the next arm has to respect.

## What this does and does not establish

* **It establishes the construct.** A `w:before` that would cross the bottom of the sheet is not
  spent: Google breaks the page for it and then discards it at the top of the new sheet, so the gap
  buys a whole sheet and draws nothing. Clamping that one integer removes the sheet, and the ink
  above it does not move - this is not the refuted `w:before` shave, which took space from gaps with
  ink under them.
* **It does not land the rule.** The engine cannot write 205 or 180 today: `fitPage` clamps a gap to
  `budgetTw - flowTw - lineTw`, and on all three of these documents the model's own room leaves the
  gap at its full value - it thinks the gap and the line fit. The model under-estimates the
  renderer's laid height by 117-1202 tw on these six, so a rule that writes `min(before, model room)`
  changes **nothing** on the three that need it.
* **What the engine rule therefore needs is a reserve**, and the reserve is now measurable rather
  than guessable: 178 tw on `script`, and the cleared doses on the other two. The next arm is
  `min(before, budgetTw - flowTw - lineTw - reserve)` with the reserve set from this table, and its
  falsification is the three documents in the table above plus a full-corpus `regress.py --check`,
  because a reserve applied to every gap is exactly the family of arms already refuted.

## The three documents this does NOT touch

`330_cad_drawing_sheet` and `itr-computation-with-slab-table` overflow through a **row set** that
does not fit (no gap to clamp), and `eq-matrix-05` through 35 carrier paragraphs holding only a
`wp:anchor` `wrapNone` box, each written `w:line="1" exact`, which Google lays at 13-23 pt while the
model charges 1 twip. Folding those carriers was measured and is worse on the pixel leg
(share@5 25.08 -> 46.31 on `eq-matrix-05`). Those are three separate mechanisms and this arm is not
their fix.

## The two multi-sheet families

`041122-Account_Opening_Form` and `Account_Opening_Form_Fillable_filled` (12 pages for 9) and
`Prakashan_Print_Fidelity_Handbook` (12 for 10) each lose one surplus sheet to a shave and then
plateau (15 Dec, Drive). They are not in this arm.
