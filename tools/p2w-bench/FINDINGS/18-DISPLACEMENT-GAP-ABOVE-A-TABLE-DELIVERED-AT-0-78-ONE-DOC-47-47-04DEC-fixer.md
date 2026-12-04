# THE GAP ABOVE A TABLE IS DELIVERED AT 0.78 — PROVEN IN GOOGLE, AND THE ONE CHANGE THAT FIXES IT IS BLOCKED BY THE PROXY LEG

**04 Dec 2026 · fixer slot 15:00 IST · engine `ffc0602ac3221d26`**

One document was taken from **46/47 to 47/47 in Google** by a hand-edited `.docx` this run, and the
change that produced it is named and sized. It was **not committed**, and the reason is at the end: the
same change makes LibreOffice lay every spacer 30.7 % taller, and the gate's `share5` leg is measured in
LibreOffice. That is a decision for a run that can afford the 47-minute re-measure, not for this one.

Everything below is measured. Where a claim is a model rather than a measurement, it says so.

---

## 1. The law, re-derived from one export without trusting any prior fit

`two-tables-stacked-with-no-gap`, source PDF against the real Google export of our own `.docx`:

| | source PDF | Google render |
|:--|--:|--:|
| heading baseline (`Packing list and weight statement`) | 74.52 | 74.88 |
| table's top rule | **86.52** | **84.50** |
| header row baseline | 97.12 | 94.22 |
| gap heading -> table top | **12.00 pt** | **9.62 pt** |

The `.docx` asks for that gap with an empty spacer paragraph:

    <w:p><w:pPr><w:snapToGrid w:val="0"/>
      <w:spacing ... w:before="172" w:after="0" w:line="75" w:lineRule="exact"/>
      <w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p>

172 + 75 = 247 tw = **12.35 pt declared**, **9.62 pt delivered**. Ratio **0.779**.

That agrees with the engine's own model in the comment at `DocxWriter.java:6185-6195`
(delivered = `before` 1:1 + `line` at 21.6 %) evaluated at `SPACER_SPEND_FRAC = 0.70`:

    0.216 + 0.784 * 0.70 = 0.762      measured 0.779

So the *split* model is right and the *total* is wrong: the spacer declares the page's own gap and then
loses about 23 % of it in Google. Every block under such a spacer sits high by `0.221 x gap`. On this
document that is 2.38 pt, and it is the whole of the header row's failure.

## 2. The probe that fixes it — 46/47 -> 47/47 PASS

One edit, the spacer only, the 70/30 split untouched, the **total** scaled by 1/0.765 = 1.307:

    before 172 -> 216,  line 75 -> 92      (declared 308 tw = 15.4 pt -> delivers 12.0 pt)

Predicted before the render was taken: header `dy` -2.95 -> about -0.55, rows 1-5 +2.4 pt, document
47/47. Measured on the export:

| run | source | before | after |
|:--|--:|--:|--:|
| `Carton` / `Contents` / `Qty` / `Net weight (kg)` / `Gross weight (kg)` | 97.12 | **-2.95** | **-0.50** |
| body row `2` | 133.92 | ~-1.2 | **+0.19** |
| **document** | | **46/47** | **47/47 PASS** |

`verify_google.py` on the export: `two-tables-stacked-with-no-gap.pdf 47/47 PASS`.

## 3. The patch spec for a run that has the time

In the spacer emitter, `DocxWriter.java:6191` and the two `append` sites at `:6204-6219`:

    int wantTw      = Math.max(0, spacerTw - spacerHairTw);
    int declaredTw  = Math.round(wantTw / SPACER_DELIVERY);      // SPACER_DELIVERY = 0.765
    int spendTw     = Math.round(SPACER_SPEND_FRAC * declaredTw);
    ...  w:before = spendTw,  w:line = max(spacerHairTw, declaredTw - spendTw)

`before + line` must stay `declaredTw`, so the split arithmetic is unchanged; only the total grows.
`ctx.flowTw` should keep charging `spacerTw` — the page's own budget must not grow.

**The open question, and it is the only one.** `before + line = declaredTw` is 30.7 % larger than the
gap the page drew, so LibreOffice and Word lay every spacer 30.7 % taller. The comment at `:6200-6203`
says that invariant is deliberate — "a reader that honours both lays the identical page and cannot
regress". That invariant is exactly what this patch gives up. It cannot be answered from Google, because
Google is the renderer being fixed; it needs the full `score-slice.py` -> `rank.py` -> `regress.py
--stamp` cycle (~47 min) that this slot did not have. **Do not land it without that cycle.**

A variant that keeps the invariant is impossible: the extra 30 % has to be declared in `w:before` or
`w:line`, and both renderers honour both.

## 4. Four things this run refuted, with the numbers

**(a) Gating the cell deficit raise on `!cellPlaced` — REFUTED, 0 cells of 1753.**
`18disp_rank1.py` (instrumented copy of the engine, per-cell dump) over all 24 documents that fail
`18_displacement` and nothing else, variants `A` and `B`: **verdicts NO CHANGE 24/24**, 0 cells changed
on `two-tables-stacked-with-no-gap` (65 cells) or `marksheet-university-consolidated` (151). The raise
cannot fire on those documents at all: their cell deficits are 88-160 tw against a 350 tw row, i.e. more
than a quarter of the row, so the `deficitTw * 4 <= rowHeightTw` guard already excludes them. The
proposed patch would have touched only `362_price_list_dense` and `16_right_aligned_amounts_txtpos`,
the two documents the raise was written for.

**(b) The engine's cell baseline is the page's own — 1655 of 1753 cells (94.4 %) within 0.1 pt.**
Same instrument. The model's placement is not the defect; the loss is downstream of it.

**(c) Declaring the page's own row pitch — REFUTED, and it costs a check.**
`two-tables` rows declare 350/370 tw (17.5/18.5 pt) for a page pitch of 18.4 pt (368 tw). Setting every
`w:trHeight` to 368: **45/47**, `23_line_pitch` source 18.4 render **19.9**, and `18_displacement` still
fails (header -2.90). Independently confirmed in the render's own rules: 84.5, 104.5, 123.5, 143.5 ...
i.e. Google lays **19.0/20.0 pt alternating** for a 368 declaration. Google's laid height is
`(round(D/0.75) + 1) * 0.75`, so 18.4 pt is **unreachable by any declaration** — the neighbours are
18.0 and 18.75 — and the row heights are not this document's problem anyway: row 0's own declaration
cannot move row 0.

**(d) Lifting the cell's line box above its type — REFUTED, it makes it worse.**
Header cell `w:line` 90 -> 200 tw with `w:before` 130 -> 42 (the intended baseline preserved,
10.1 pt from the row top): header `dy` **-2.95 -> -4.29**. Solving the two probes gives
`baseline = before + k * box` with **k ~= 0.56**, not the 0.8 the engine assumes; so a larger box
does not hold the baseline, it moves it.

**(e) Spending the whole gap into `w:before` — REFUTED, it costs two clean documents.**
`before = total - 1, line = 1` on every spacer: `two-tables` **47/47 PASS**, but `mobile-bill`
**46/47** and `electricity-bill` **46/47**, both of which are 47/47 in the store today. The split
fraction cannot be moved globally; this is the regression the 27 Nov 70 % was chosen to avoid, now
measured on the same two documents.

## 5. What that leaves

The prize is real and it is general: **any document whose failing row sits under a spacer** is short by
`0.221 x gap`, and a 2.4 pt gap shortfall is enough to fail a 7.4 pt row at a 2.59 pt tolerance. The
population is every document with a spacer before a table — the `18_displacement` class is 119 documents
at HEAD, 24 of them failing nothing else. One document is proven at 47/47. The blocker is not the
mechanism, it is that the gate measures the fix in the renderer the fix does not change.

Probe artefacts (not committed): `probe-twotables-gapcomp.docx` is the 47/47 variant;
`probe-twotables-linelift.docx`, `probe-twotables-rowpitch.docx`,
`probe-{twotables,mobilebill,electricitybill}-fullspend.docx` are the four refutations.
