# 18_displacement, attempt 91 (31 Dec 2026): the spacer fold scoped to documents whose shapes
# are all hairlines — 29_dot_leaders CLEAN (43 -> 44) but three documents lose Google fidelity
# without gaining a check -> regress.py REFUSED -> reverted

Built, corpus converted (244, engine 38ed6782d2570d00), **30 of 244 `word/document.xml` moved**,
all 30 measured in Google and LibreOffice (release `p2w-att91-spacerfold-hairline-31dec`, suffix
`att91hairfold`). **Reverted**: `regress.py --check` REFUSED.

Tree back at `6ba4baa7553355bf`; store restored from git; corpus reconverted (0 changed);
`gverify.py --report`: 244 verified / 43 clean / 0 refused; `regress.py --check` PASS.

## 0. Where the run started

Stage C: `gverify.py --report` google 0 of 244 refused, libreoffice 0 of 244 refused, 43 clean of
244 in Google, 77 in LibreOffice. `snapshot.py`: 68 frozen, 0 still open, **CLEAR**. `selfcheck.py`:
221 tools, 0 broken. `.txt` 243 of 244 — its own goal met.

Attempt 90 (31 Dec 01:34) measured that Google charges the table spacer's exact line at 1.49x its
declaration: folding the whole gap into `w:before` moved 131 documents, cleared
`29_dot_leaders_txtpos`, and lost `59_shape_anchor` on `306_clinical_protocol_synopsis` — reverted.

## 1. The attempt: the fold, scoped to documents with no shape that can hold text

`59_shape_anchor` compares the offset of text inside a drawn box against the source. A fold moves
flow text relative to a page-anchored box, so the check only has a subject where a drawn shape can
enclose text. A document whose every `wp:extent` is a hairline (width or height <= 2 pt) has no such
shape. `DocxWriter.write()` reads that off the first-pass bytes (`hasTextBoxShape(documentXml)`) and
writes the document again with the fold on; every other document is byte-identical to HEAD.

The spacer emitter's `spendTw > 0` branch writes `before = spacerTw - 1`, `line = 1` when the
document is admitted (the att90 construct), the 70/30 split at HEAD otherwise.
`-Dp2w.spacerfold=0` turns it off.

Two bugs of my own, both measured and fixed before the arm was measured:
* the flag was reset after the first pass, so the first pass of document N inherited document N-1's
  fold (49 documents moved instead of 30, 306 and 303 among them). Reset moved to the top of
  `write()`.
* after the fix exactly 30 moved; no moved document carries a shape taller than 2 pt.

## 2. The measurement — 30 of 244 moved, all 30 rendered in Google and LO

| | before | after |
|---|---:|---:|
| clean, every check, Google | 43 | **44** (`29_dot_leaders_txtpos` 41/42 -> 42/42) |
| checks gained | - | 3: `29_dot_leaders_txtpos` 18_displacement; `74_balance_sheet_indented_subitems` 43_within_10pt_x; `table-across-page-break-repeated-header` 59_shape_anchor |
| checks lost, Google | - | **0** |
| checks lost, LibreOffice | - | **0** |
| page-count refused, either | 0 | 0 |

`306_clinical_protocol_synopsis` and `07_stamp_over_table` are both excluded by the guard and are
byte-identical to HEAD (the att90 loss is gone).

`regress.py --check`:

    docx: 3 document(s) lose Google fidelity without gaining a check: more runs outside
    the 4-run displacement budget than the committed results had
    eq-fraction-03           runs out 74 -> 75, worst 260.80 -> 257.60 pt
    form16-part-b            runs out 98 -> 99, worst 144.50 -> 145.10 pt
    table-with-no-header-row runs out 196 -> 200, worst 371.70 -> 296.00 pt
    REFUSED.

So the guard that removes the att90 loss is real and cheap, and the fold still cannot land: the
gate refuses a rise in `n_out` on a document that gains no check.

## 3. Is there a docx-visible predicate that separates 29 from the three?

No, over the 30 moved documents (measured this run):

| document | folded spacers | total shift (pt) | tables | paras | n_out before -> after |
|---|---:|---:|---:|---:|---|
| 29_dot_leaders_txtpos | 1 | 7.08 | 1 | 29 | 12 -> 0 |
| eq-fraction-03 | 1 | 6.71 | 1 | 66 | 74 -> 75 |
| form16-part-b | 2 | 7.45 | 2 | 153 | 98 -> 99 |
| table-with-no-header-row | 1 | 5.51 | 1 | 214 | 196 -> 200 |

The three losers are documents with 74-196 runs already out; the fold moves them by 1, 1 and 4
runs and buys nothing. No threshold on shift, spacer count, table count or paragraph count
separates 29 from them: 29 sits in the middle of the shift range (7.08 against 5.51-7.45).

## 4. What this leaves

* **The fold + hairline guard is a measured +1 clean that the fidelity gate refuses.** Its cost is
  three documents at +1..+4 runs out, on documents that already fail 18_displacement.
* **The 3 losers are the gate's rule, not a defect in the fold**: `displacement_worse()` refuses a
  rise in `n_out` unless the document's failing-check count fell in the same change.
* **The next arm on this fold** would have to reduce the shift so the three do not cross a run
  boundary while 29 still clears all 12 of its runs (29 needs the whole 7.08 pt: its n_out falls
  12 -> 0). Those two requirements point in opposite directions on the same 1.49x overcharge.
* Files: release `p2w-att91-spacerfold-hairline-31dec`; moved list `/scratch/work/att91_moved.txt`;
  the arm's 244 Google records saved at `/scratch/work/att91_store/`.
