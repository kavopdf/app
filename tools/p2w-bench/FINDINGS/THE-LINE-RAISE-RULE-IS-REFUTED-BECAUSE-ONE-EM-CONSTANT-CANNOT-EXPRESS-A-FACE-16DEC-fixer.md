# 16 DEC (fixer) — "RAISE `w:line` TO 1.15 em AND CUT `w:before` BY THE SAME" IS REFUTED: LO MOVES ON 6 OF 10, AND ON `300` IT ADDS A PAGE

**Engine in the tree:** `7cef7b3b4a2da27c`. **Stage:** A (Google refused 9, LibreOffice refused 0).

Two audit sub-agents measured, from **Google Docs' own PDF exports** (`gpage-local.py` writes them),
where each of the six one-sheet refusals gains its extra height. Their numbers are real and they are
the first per-line accounting this class has had. Both then named the same repair, and one of them
said plainly it had **not** run LibreOffice. This file runs it. **The repair fails**, and the reason
it fails is the finding.

---

## 1. Where the height is — measured from Google's own export

| document | src | extra height Google inserted | largest single component |
|---|---:|---:|---|
| `300_prescription_rx` | 1 | **83.69 pt** | +45.11 pt, one 26 pt run declaring `w:line="477"` `lineRule="auto"` (= 1.9875 lines) |
| `script-devanagari-heavy-08` | 1 | **202.29 pt** | +149.65 pt across nine 11 pt body paragraphs declaring `w:line="13"` **exact** (0.65 pt) against a 17.10 pt face |
| `price-list-right-aligned-amounts` | 1 | **50.66 pt** | 16 table rows declaring `w:line="156"` exact (7.8 pt) against a 9.775 pt face, +1.974 pt/row measured |
| `330_cad_drawing_sheet` | 1 | **93.71 pt** | 0 pt from the line box — structural (side-by-side blocks in the flow) |
| `itr-computation-with-slab-table` | 1 | **52.99 pt** | 0 pt from the line box — `w:trHeight` 353/373 laid at 18.75/19.5 pt |
| `eq-matrix-05` | 1 | **873.02 pt** | 59 extra baselines (30 -> 89): the matrix grid was serialised into the flow |

Sources: `GOOGLE-EXPORT-GROWTH-300-AND-SCRIPTDEV.md` and `GOOGLE-EXPORT-GROWTH-FOUR-DOCS.md`.
The two audits agree on the mechanism for four of the six and both say it is **not** one mechanism:
`330` and `itr` are table/structural, `eq-matrix` is a line **count**, not a height.

## 2. The repair both audits named

*"Raise `w:line` to the face's natural height and cut `w:before` by the same amount, so
`before + line` is unchanged: LibreOffice lays the identical box, and Google's advance falls to the
declared pitch."*

Applied as a post-pass to 276 paragraphs across ten documents (`/scratch/work/raise_line.py`,
`EM = 1.15`, `w:line` raised to `1.15 * w:sz`, `w:before` cut by the difference and floored at 0),
both builds rendered with `soffice --headless`, text lines matched by string and their tops compared:

| document | pages HEAD -> arm | median shift | max shift | LibreOffice-neutral |
|---|---:|---:|---:|---|
| 21_form_labels_x60_values_x300_txtpos | 1 -> 1 | 0.00 | **0.00** | YES |
| 313_power_of_attorney | 1 -> 1 | 0.00 | **0.00** | YES |
| 342_packing_list | 1 -> 1 | 0.00 | **0.00** | YES |
| price-list-right-aligned-amounts | 1 -> 1 | 0.00 | 0.30 | YES |
| 330_cad_drawing_sheet | 1 -> 1 | 1.10 | 2.20 | no |
| admit-card | 1 -> 1 | 2.20 | 2.20 | no |
| itr-computation-with-slab-table | 1 -> 1 | 0.00 | 4.70 | no |
| script-devanagari-heavy-08 | 1 -> 1 | 9.60 | 9.60 | no |
| eq-matrix-05 | 1 -> 1 | 139.90 | 207.60 | no |
| **300_prescription_rx** | **1 -> 2** | 6.00 | 817.60 | **no — it adds a LibreOffice page** |

**4 of 10 neutral, 6 of 10 not, and one of them breaks LibreOffice outright.** A rule that takes
`300_prescription_rx` from a correct 1 page to 2 is the trade `OWNERSHIP.md` §5 forbids: it clears
Google by breaking the renderer that is currently right.

## 3. Why it fails — one EM constant cannot express a face

The repair needs the face's **natural line height**. The audits used `1.15 * w:sz`. Google's own
export says the natural line for the 11 pt Devanagari body is **17.10 pt = 1.555 em**, and the
`1.15` used in the transform is 12.65 pt. So the transform did not raise the line box to the height
the renderer lays — it raised it to a third, smaller number, and LibreOffice, which had been
clamping 0.65 pt up to the glyph height, now had a declared box that was neither. Every document
whose face is not ~1.15 em moves; `eq-matrix` (139.90 pt) and `script-devanagari` (9.60 pt) are the
two Devanagari/maths faces where the gap is widest.

The measured per-face naturals in this corpus span **1.117 to 1.555 em**. There is no single
`AUTO_LINE_EM` that works, which is also why `-Dp2w.autoEm=1.18` failed on 15 Dec and why
`AUTO_LINE_EM`'s own comment records it as a guess.

**The next attempt is therefore not a constant, it is a lookup:** the face's own
ascender/descender/line-gap from the font file (`probe-face-em.py` already exists in this directory
for exactly this), per run, per face. With the true natural, `w:before = pitch - natural` and
`w:line = natural` makes `before + line` the drawn pitch for **both** readers, and the Google charge
`before + natural` also equals the drawn pitch — so the two renderers agree by construction instead
of by a tuned constant.

## 4. What this file is worth

It stops the next run from building the thing two audits recommended and nobody had measured.
`4 of 10 neutral` is also the shape of a landing: the four that are neutral are the ones whose faces
sit at 1.15 em, which is the population where a constant works and outside which it does not.

## What would overturn this

A transform that uses each face's measured natural height and is neutral on 10 of 10 in LibreOffice.
This file does not claim that fails — it claims the constant does.
