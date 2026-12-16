# THE LINE-BOX ARM IS REFUTED AT CORPUS SCALE — 2 GOOGLE REFUSALS COST 32 DOCUMENTS' INK, AND THE ARITHMETIC SAYS IT MUST

**16 Dec 2026, relay slot (`:10`), claimed 19:11 IST. Stage A.**
Tree engine at the start and at the end: `19282927258e6ed6`. Corpus 244, one exempt.
Live numbers read off the tools, not remembered:

    gverify.py --report   Google 13 pass every check, 8 refused (page count) of 242
    classpick.py          STAGE A - 9 Google refused, 0 LibreOffice refused

## 1. What this run did with the arm the 16 Dec morning run left open

That run measured `-Dp2w.lineBox=1` clearing two of three Google refusals, 6 of 6 on a pixel
screen, changing 112 of 244 bodies, and did not land it because the corpus pass was missing. It
wrote the exact question for the next run: *"If `score-slice.py` on this arm reads no document worse
on the pixel leg, the construct is landable and Google goes 9 -> 7. If it reads even one worse, the
arm is refuted as a trade and this paragraph is its exhaustion reason."*

This run built it as the default and answered that question. **It reads 32 worse.**

## 2. What was built

`DocxWriter.spacing()`, the `!auto` branch, default on, switchable with `-Dp2w.lineBox=0`:

    natural = round(1.18 * size * 20)            twips, the constant the file already carries
    delta   = natural - line
    if delta > 0 and before >= delta:  before' = before - delta,  line' = natural

`before' + line' = before + line`, so every reader that honours `lineRule="exact"` lays the same
advance; Google, which charges `before + max(line, natural)`, now charges `before + line` instead of
`before + natural`. Written only where `w:before` can pay, because a negative `w:before` is a page
break in LibreOffice.

## 3. Google, measured, HEAD control in the same Drive session

| document | source | HEAD | arm | verdict |
|---|---:|---:|---:|---|
| `script-devanagari-heavy-08` | 1 | 2 (last-page ink 83.6 pt) | **1** (715.9 pt) | CLEARED |
| `price-list-right-aligned-amounts` | 1 | 2 (60.5 pt) | **1** (818.8 pt) | CLEARED |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 12 | **11** | improved, still refused |
| `eq-matrix-05` | 1 | 2 | 2 (138.7 pt left over) | not cleared |
| `itr-computation-with-slab-table` | 1 | 2 | 2 (53.6 pt) | not cleared |
| `300_prescription_rx` | 1 | 2 | 2 (41.8 pt) | not cleared |
| `330_cad_drawing_sheet` | 1 | 2 | 2 (106.7 pt) | not cleared |
| `041122-Account_Opening_Form` | 9 | 12 | 12 | not cleared |
| `Account_Opening_Form_Fillable_filled` | 9 | 12 | 12 | not cleared |

Google refused **9 -> 7**. LibreOffice, all nine, measured with `soffice`: page counts identical to
the source (9, 1, 1, 9, 10, 1, 1, 1, 1) — **0 LO refusals**, unchanged, exactly as the construct
predicts.

## 4. What it costs, on the whole corpus

    244 converted (1.5 min, 3 workers), engine c2ba8e6e24dad005
    word/document.xml changed on 120 of 244, byte-identical on 124
    score-slice.py 243/243 scored, rank.py: "REGRESSION: 7 document(s) worse than baseline"
    regress.py --check: REFUSED - "32 document(s) move the debt and are NOT justified"

The seven `share@5px` rises: `mutual-fund-statement` 19.50 -> 34.80, `411_nested_xobject_transforms`
0.00 -> 12.20, `purchase-order` 18.44 -> 29.94, `76_devanagari_table` 12.25 -> 21.68,
`417_rotate180_and_mirrored` 5.50 -> 13.06, `electricity-bill` 28.83 -> 36.30, `form16-part-b`
3.74 -> 10.75. Twenty-five more deepened or joined by smaller amounts.

**Attributed, not assumed.** `measure1.py` on the same engine with `-Dp2w.lineBox=0` reproduces the
committed table exactly — `mutual-fund-statement` 19.50, `411_nested_xobject_transforms` 0.00,
`purchase-order` 18.44, `410_form_xobject_reused` 0.00, `412_page_labels_roman` 0.00 — so the rise
is the flag and nothing else. `measure1.py` converts from the PDF and does not run the carrier merge,
so this control isolates the flag from every other difference in the run.

## 5. Why no narrowing saves it

A reader places the baseline at `LINE_BASE` (0.8) of the **declared box**, not at a fixed ascent. A
line whose box grows by `natural - line` therefore has its ink `(1 - LINE_BASE) * (natural - line)`
higher: 0.45 pt at 8.5 pt type with a 44-twip delta (1.3 px at 150 dpi, under the bar) and 2.35 pt
at 10.5 pt type with the 235-twip hairline delta (4.9 px at 150 dpi, **exactly on the `share@5px`
bar**). The measured LO shift on the two cleared documents is 0.000 pt median, max 0.4 pt
(`price-list`) and max 2.3 pt (`script-devanagari`) — which is why the previous run's 6-document
screen read "same": the shift is at the tolerance, and 6 documents cannot see a 4.9 px tail.

The shift cannot be given back. Adding it to `w:before` restores the baseline and lengthens the
LibreOffice advance by the same `0.2 * delta`, which is the one thing that would add LO refusals —
and LO refusals are the second gate. So the arm's price is intrinsic: **making the two renderers
agree on the advance of a line whose declared box is smaller than its natural line height moves that
line's ink, and nothing buys both.**

## 6. State left behind

Engine reverted (`DocxWriter.java` at HEAD), rebuilt, corpus reconverted on `19282927258e6ed6`,
`regress.py --check` **PASS**. Attempt 84 recorded against `00_page_count` as `reverted`, 0 of 244
moved. The row stays where it was: parked, with one more arm closed and this paragraph as its
reason.

**The next run should not re-open this arm.** Two Google refusals for 32 documents' ink is the same
trade the 15 Dec (1 refusal, 181 documents) and the 16 Dec judged-overrun (2 refusals, 47 documents)
arms were refused for. What is left on this row is in
`FINDINGS/UNTRIED-ARMS-VS-THE-NINE-REFUSALS-16DEC-agent.md`, and the honest reading of this run's
numbers is that **six of the nine are single-sheet overflows of 6–60 pt** (`itr` 53.6, `300` 41.8,
`330` 106.7, `eq-matrix` 138.7 pt of last-page ink as this run measured them) and the two forms are
structural (+3 sheets each with no single deficit).
