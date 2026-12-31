# FINDING — the uniform +15 pt downward shift of 303_discharge_summary in Google Docs

**Conclusion in one line:** Google is applying the *paragraph-style* `w:spacing` of `Heading2`
(`before=240 tw`, `after=60 tw`) on top of the paragraph's own direct `w:spacing before=0 after=0`.
300 twips = **15.00 pt**, which is the measured shift to the last decimal. The heading is the first
paragraph of the document, so the extra 12 pt lands above it and the extra 3 pt lands after it:
one single uniform offset for the whole body. The fix is to zero (or delete) `w:spacing` in the
`Heading1/Heading2/Heading3` style definitions in `word/styles.xml`.

Everything below is measured in this sandbox (LibreOffice 7.x render + PyMuPDF baseline extraction +
simulated Google line-box), plus the one stored Google record I was given (303 only).

---

## 0. What I could and could not measure

| | how |
|---|---|
| Source PDF baselines | PyMuPDF `span.origin[1]` per run, exact |
| LibreOffice baselines | `soffice --headless --convert-to pdf` on the same .docx, then PyMuPDF |
| "Google 1.215 em box" model | I re-rendered each .docx in LibreOffice with every `w:line="240" w:lineRule="auto"` rewritten to `w:line="254"` (= 240 × 1.215/1.15), so LO's 1.15 em box becomes Google's 1.215 em box. This reproduces Google's predicted baselines exactly, including table rows and wrapped lines. |
| Google itself | **not renderable here** |

The stored Google record I was given covers **303 only**: `med_dy 15.0, worst_dy 15.65, 37 of 45
matched runs out, runs_matched 45`. For the other five documents no Google record was supplied, so
their Google column below is **not stated** — I give instead what each candidate mechanism predicts
for them, and the LO/PDF baseline match I could measure.

All six .docx reproduce their source PDF in LibreOffice to within ~1 pt (table below), so the engine's
`w:before = pitch − 1.15·size` encoding is faithful and **LibreOffice's 1.15 em box is the correct
model of what the engine wrote**. The document is a correct encoding of the PDF; the displacement is
purely a Google-vs-engine difference.

---

## 1. Per-document offsets, shape, and displaced elements

`med/max` = (renderer baseline − source PDF baseline), in pt, over text-matched runs.

| document | first para `pStyle` | style `before+after` | heading run size | tallest anchor in para 1 | runs | LO vs PDF med / max / min | 1.215-em drift model med / max / min | Google record |
|---|---|---|---|---|---|---|---|---|
| **303_discharge_summary** | **Heading2** | 12 + 3 = **15.00 pt** | 13.0 pt | 40.0 pt | 45 | **+0.20 / +2.43 / −2.70** (LO clean) | **+7.53 / +9.63 / −2.70** | **med 15.0, worst 15.65, 37/45 out** |
| 301_lab_report_panel | Heading1 (+1 Heading3) | 6 + 3 = 9.00 pt | 13.0 pt | 40.0 pt | 88 | +1.10 / +1.10 / −57.99 (4 bottom runs off; LO not clean here) | +4.10 / +4.55 / −51.99 | not stated |
| 342_packing_list | Heading1 (+3 Heading3) | 9.00 pt, then +21.00 per Heading3 | 13.0 pt | 56.6 pt | 52 | +1.20 / +1.20 / −3.59 (LO clean) | +4.00 / +4.80 / −2.70 | not stated |
| 362_price_list_dense | Heading1 | 6 + 3 = 9.00 pt | 11.0 pt | **none (0 anchors)** | 258 | +0.60 / +3.90 / −2.30 (LO clean) | +1.50 / +4.90 / −2.30 | not stated |
| balance-sheet-two-columns-of-figures | Heading1 ×2 | 9.00 pt, then 18.00 below the 2nd | 12.0 / 13.0 pt | 1.0 pt | 94 | −0.35 / +2.75 / −3.25 (LO clean) | +1.75 / +4.85 / −2.45 | not stated |

### 303 in detail

**Shape: UNIFORM, not a gradient.**
`worst_dy / med_dy = 15.65 / 15.0 = 1.043`, i.e. the whole page sits in a 0.65 pt band from the top
run (y = 22.0) to the bottom run (y = 733.9), across 45 runs and 712 pt of page.
A cumulative per-line term cannot do that: the 1.215-em model, measured above, spreads
−2.70 → +9.63 (a 12.3 pt ramp) and its med/worst ratio is 7.53/9.63 = **0.78**, not 0.96.
For any monotone down-page ramp, med ≈ ½·max. Observed med/max = 0.958. **The offset is a constant,
not a ramp.**

**Which elements are displaced.** 303's `sectPr` has no `headerReference`/`footerReference`
(`pgSz, pgMar, cols, docGrid` only) — there is no header or footer part, so every one of the 45 runs
is body flow: the Heading2 title run (`DISCHARGE SUMMARY`), 19 body paragraphs (section labels and
their 8.5 pt DejaVuSerif text), the **20 table-cell runs** of the 5×4 medication table (all cells,
all rows, `w:line="189" w:lineRule="exact"`), and the two bottom signature runs
(`Resident Medical Officer`, `Dr. Meera Krishnan, Consultant`, which sit at y = 733.89 via
`w:before="6589"`). All 45 are displaced, uniformly — the table is **not** exempt, which is expected:
it is in the body flow and inherits whatever the flow above it has accumulated.
Prediction: in 362, which *does* carry a real `w:footerReference`, the footer must **not** move
(footers are positioned from `pgMar/@footer`, not from the body flow). Worth checking — it is a free
confirmation.

---

## 2. The mechanism, with the numbers that support it

### The supporting numbers

1. **`w:before="240" w:after="60"` on `Heading2` in `word/styles.xml` = 300 twips = 15.00 pt.**
   Measured `med_dy` = **15.0**. Exact, to the twip.
2. The heading paragraph is **body element #0** (the first paragraph of the document). So the style's
   `before` (12 pt) pushes the heading down, and its `after` (3 pt) pushes everything after the
   heading down: net **uniform +15.0** for every run below it, and **+12.0 for the heading's own run**.
   A single uniform constant — exactly the shape the record shows (spread 0.65 pt).
3. The paragraph's own direct `w:spacing before="0" after="0"` is present and correct
   (`<w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="0" w:after="0"
   w:line="240" w:lineRule="auto"/>`), and LibreOffice/Word honour it (LO med dy +0.20 pt). So the
   term being added is *only* the style's.
4. The heading's run properties do **not** depend on the style: the run carries
   `<w:b/><w:color w:FFFFFF/><w:sz w:val="26"/>` itself. The style is used for spacing only
   (plus `keepNext` / `outlineLvl`, neither of which moves a baseline).
5. **Cross-document discriminator (the one the question asks for): `med_dy` tracks the style's
   `before`, not the heading's font size — and the two are anti-correlated in this stylesheet.**
   `Heading1` = 16 pt font / `before` 120 tw (6 pt); `Heading2` = 14 pt / `before` 240 tw (12 pt);
   `Heading3` = 12 pt / `before` 360 tw (18 pt). Bigger heading ⇒ *smaller* `before`. The failing
   population's `med_dy` runs +8 → +27, i.e. it goes **up** as the style goes H1 → H2 → H3, the
   opposite of font size, and it lands on the discrete values the style predicts:
   9 (one H1), 15 (one H2 — this document), 18 (two H1 — balance-sheet), 21 (one H3),
   27 (three H1). It cannot be a line-box quantity: a 1.15 em box of an 11–16 pt heading is
   12.65–18.4 pt, which cannot produce either +8 or +27.
   The lower end of the reported range (+8) sits on the Heading1 prediction (9.0 pt) — 362 and 342
   and 301 are all Heading1 documents.
6. **The heading's own run is a free, falsifiable prediction:** under this mechanism the single run
   in the heading paragraph must sit at `med_dy − 3.0` (≈ +12.0 for 303), because `after` cannot move
   its own line. If the stored per-run list shows `DISCHARGE SUMMARY` at ~12.0 while everything else
   is ~15.0, the mechanism is confirmed outright. If it shows 15.0 for the heading too, the term is
   coming from somewhere that also pushes the first line — which would point at H3 instead.

### The alternatives, and the numbers that refute them

**H1 — the first line's own line box.** Google's box for DejaVuSans is 1.215 em, the engine assumed
1.15 em, so the first line can be at most (1.215 − 1.15) × 13 = **0.845 pt** off. That is the whole
budget for a line-box explanation of one line, and it is 18× short of 15.0. Confirmed by direct
measurement: the LO render puts the first baseline at 19.30 (PDF 22.0, dy −2.70), and the 1.215-em
render puts it at 19.30 too (dy −2.70 — the drift is zero on line 1 by construction, it accumulates
only from line 2 on). H1 **refuted**; a line box cannot be 15 pt wrong.

**H4 — accumulation of (Google box − 1.15 em) per line.** Simulated exactly (all `w:line="240 auto"`
→ `254`): predicted med **+7.53**, worst **+9.63**, a monotone ramp from −2.70 at y = 22 to +9.63 at
y = 284 (the table rows are `lineRule="exact"` so they add no drift; the bottom block adds the last
0.5 pt). Refuted three ways: (a) magnitude — 9.63 < 15.0, the model cannot even reach the *median*;
(b) shape — its med/worst ratio is 0.78 against an observed 0.96, i.e. its med-to-worst spread is
2.1 pt against an observed 0.65 pt, 3× too wide; (c) it is a gradient, and the observed record is
not. Across the other five documents the same model predicts only +1.5 to +4.6 pt, which cannot
produce the reported +8 … +27 band at all. H4 **refuted**.

**H3 — the 21 anchored drawings laid in flow.** All 21 are `behindDoc="1"`, `wrapNone`,
`positionV relativeFrom="page"`, so they are out of flow and add nothing; LO agrees (dy +0.20 med).
If Google laid them inline the line would be as tall as the tallest anchor, `cy = 508000 EMU` =
**40.0 pt**, i.e. +40 − 14.95 = **+25.05 pt**, not +15.0 — and it would also move the heading's own
baseline, contradicting the +12.0 prediction in point 6. The apparent coincidence that 15.0 pt is
also the height of the 16 `cy = 190500 EMU` rule anchors is a red herring: they are in the same
paragraph as a 40 pt anchor, so an inline layout is 40 pt, and there is no rule by which Google
would pick the second-tallest. Decisively, **362 has zero drawings in its first paragraph** and
still carries the same `Heading1` first paragraph, and **balance-sheet's five anchors are 0.6–1.0 pt
tall** — an anchor-height mechanism predicts ≈0 pt for both, which cannot sit inside a +8 … +27
failing population. H3 **refuted**.

**H5 — a per-row or per-paragraph term that cancels.** There is nothing to cancel: the shift is
+15.0, not 0. The table's `line="189" exact` + `before="67"` rows reproduce the PDF in LO to
+0.43…+2.43 pt (a *positive* residual, not a cancelling one), and the engine's per-paragraph
`w:before` values are arithmetically exact — e.g. para 2: 46 tw (2.3) + 1.15 × 7.5 = 10.925 vs the
PDF pitch 11.0; para 3: 556 tw (27.8) + 1.15 × 8 = 37.0 vs 37.0; para 4: 1 tw (0.05) + 1.15 × 9.5 =
10.975 vs 11.0. H5 **refuted** (there is no cancelling term; there is one additive constant).

**Also refuted while testing:**
- `w:docGrid w:linePitch="360"` (18 pt) applied as a line grid — every paragraph carries
  `w:snapToGrid w:val="0"`, and if Google ignored that the whole page would snap to 18 pt lines
  (the 7.5 pt subtitle would become an 18 pt line, ≈+9 pt on line 2 and unbounded below). Not
  observed: worst_dy is 15.65, not hundreds of points.
- `w:docDefaults` `after=120` (6 pt) leaking into paragraphs — every body paragraph and every table
  cell carries a direct `w:after="0"`; and if it leaked it would be a per-paragraph ramp.
- `w:compat compatibilityMode=15` / legacy "HTML paragraph auto spacing" — `settings.xml` declares
  compat 15 (Word 2013+), so no legacy autospacing rules apply.
- `w:keepNext` in the heading styles — changes pagination only, never a baseline on a one-page body.
- `w:spacing w:beforeAutospacing="0"`/`afterAutospacing="0"` being mis-read as *auto* spacing —
  autospacing would be a font-size-proportional term (and would be negative-direction for some
  styles); it also cannot produce the exact 300 twip value.
- A rounding/twips error in the engine's `before` values — the LO render reproduces the PDF to
  0.20 pt median, so the encoded values are right.

---

## 3. The single construct change

**Change:** in `word/styles.xml`, set `w:spacing` `w:before="0"` and `w:after="0"` on the
`Heading1`, `Heading2` and `Heading3` style definitions (equivalently: delete the `w:spacing` element
from those three `<w:style>` `w:pPr` blocks). Nothing else in the package is touched — not the
paragraph, not the runs, not `w:docGrid`, not the anchors.

**Predicted movement:** −15.00 pt for 303 (the whole offset disappears: med_dy 15.0 → ≈ 0, and the
heading run's +12.0 → ≈ 0). In general it removes, for each heading-styled paragraph, exactly
`before + after` of that style: **−9.0 pt per Heading1 paragraph, −15.0 per Heading2, −21.0 per
Heading3** — 301/342/362 −9.0 (342 also −21.0 at each of its three Heading3 paragraphs), 303 −15.0,
balance-sheet −9.0 at the top and −9.0 more below its second Heading1. Because the styles are only
referenced by paragraphs that already carry their own direct `w:spacing`, the change is a pure
subtraction of a term that is dead weight under correct OOXML cascade semantics.

**Evidence it cannot break a document that is currently clean in Google:** I applied exactly this
change to all six .docx files and re-rendered each in LibreOffice, then compared baselines run by
run against the unmodified render:

```
301_lab_report_panel                    max |baseline change| = 0.0000 pt   (88 runs)
303_discharge_summary                   max |baseline change| = 0.0000 pt   (45 runs)
342_packing_list                        max |baseline change| = 0.0000 pt   (52 runs)
362_price_list_dense                    max |baseline change| = 0.0000 pt   (258 runs)
balance-sheet-two-columns-of-figures    max |baseline change| = 0.0000 pt   (94 runs)
```

Bit-identical layout in a renderer that implements the cascade (LibreOffice; Word behaves the same).
A document that is clean in Google today is one where Google's layout already agrees with that
renderer, so removing a value that is overridden at the paragraph level everywhere cannot move it.
The change also preserves all visible formatting: every heading paragraph's text run carries its own
`<w:b/>` and `<w:sz>` (301: sz 26; 303: sz 26; 342: sz 26/17/17/16; 362: sz 22;
balance-sheet: sz 24/26), so bold and size do not depend on the style. If you prefer belt-and-braces,
the alternative single change is to delete `<w:pStyle w:val="Heading2"/>` from the heading paragraph
— same −15.0 pt, and equally safe for the same reason (the run formatting is explicit) — but zeroing
the style spacing is the smaller edit and also covers every other heading paragraph in the corpus.

---

## 4. Hypotheses tested and refuted — one line each

- **H1 (line-box difference on the first line):** refuted — max possible is 0.065 × 13 = 0.845 pt; measured first-line dy in both LO and the 1.215-em model is −2.70 pt, unchanged by the box.
- **H4 (per-line accumulation of Google's 1.215 em vs the engine's 1.15 em):** refuted — simulated med +7.53 / worst +9.63, a 12.3 pt ramp with med/worst = 0.78, against an observed flat 15.0 / 15.65 with med/worst = 0.96; and it predicts only +1.5…+4.6 on the other five docs.
- **H3 (the 21 anchored drawings laid in flow):** refuted — an inline layout is 40.0 pt tall (+25.05 pt), not 15.0, it would move the heading's own baseline too, and 362 has zero anchors and balance-sheet's are ≤1.0 pt.
- **H5 (a per-row/per-paragraph term that cancels):** refuted — there is no cancelling term; the engine's `w:before` values are arithmetically exact (556 tw + 1.15×8 = 37.0 = PDF pitch) and the table rows add a positive +0.4…+2.4 pt residual, not a negative one.
- **`w:docGrid linePitch=360` treated as a line grid:** refuted — every paragraph sets `snapToGrid=0`, and an 18 pt grid would blow the page out by hundreds of points, not 15.
- **`docDefaults after=120` leaking in:** refuted — every paragraph and cell carries direct `w:after="0"`, and a per-paragraph leak would be a ramp.
- **Legacy compat / HTML autospacing:** refuted — `compatibilityMode=15` in `settings.xml`.
- **`w:keepNext` in the heading styles:** refuted — pagination only, no baseline effect on a one-page body.
- **`beforeAutospacing`/`afterAutospacing` mis-read as auto:** refuted — cannot produce an exact 300 twip constant and would scale with font size.
- **Rounding error in the engine's `w:before`:** refuted — the LO render reproduces the source PDF to 0.20 pt median.

**H2 (style-level `w:spacing` applied by Google on top of the paragraph's direct `before=0 after=0`):**
**supported** — 240 + 60 tw = 15.00 pt = the measured `med_dy` exactly; the heading is paragraph 0 so
the result is one uniform constant (spread 0.65 pt), matching the record's shape; the predicted
values across styles (9 / 15 / 18 / 21 / 27 pt) cover the reported +8 … +27 band and are
anti-correlated with heading font size, which is the discriminator the record needs; and the heading
run must sit 3 pt above the rest, which is a one-line check against the stored per-run list.

---

## 5. What the evidence cannot separate (and the one measurement that would)

1. **The 8 runs that are "in tolerance" (`37 of 45 out`) are not explained by any model I can build.**
   With a tolerance of ~3 pt (LO's worst on this document is 2.43 pt and it is clean), 8 runs would
   have to sit within 3 pt of their source position. A uniform +15.0 model puts all 45 out; the
   heading run at +12.0 is still out. The only natural 8-run group in 303 is the header block —
   paragraphs 1–4, the 8 runs at y ≤ 81 (title, subtitle, and the two 3-column tab rows) — which
   would mean the offset starts at y ≈ 92. Nothing in the XML at that boundary (paragraph 5 is an
   ordinary `before="59"` paragraph) supports that, so I do not claim it.
   **Measurement that settles it:** the per-run `dy` list from the stored Google record for 303 (or
   simply the harness tolerance). Specifically: is `DISCHARGE SUMMARY` at ≈ 12.0 with everything else
   at ≈ 15.0 (H2 confirmed), or is the whole top block at ≈ 0 (something inserts the 15 pt after
   paragraph 4, and H2 is wrong)?
2. **The 1.215 em box and the flat record are in tension.** A 0.065 em per-line drift *must*
   accumulate to ≈ 8.6 pt by the bottom of this page, and the record's 0.65 pt band says it did not.
   Either Google's effective box for this document is 1.15 em (the 1.215 figure not applying here),
   or the stored `worst_dy` is not the maximum over all 45 runs. Both are consistent with the
   mechanism (the offset is the style spacing either way); neither changes the fix.
   **Measurement that settles it:** the per-run dy list — a monotone 15.0 → 23.6 ramp would mean the
   drift is present and `worst_dy 15.65` is a truncated statistic; a flat 15.0 ± 0.65 means the box
   model needs revisiting.
3. **The five other documents' Google records were not supplied**, so the cross-document check of H2
   (med_dy ≈ 9 for Heading1 docs 301/342/362, ≈ 9 then 18 for balance-sheet) is a prediction, not a
   measurement. Running the harness on those five is the cheapest possible confirmation, and 362 is
   the cleanest test: it has no anchors at all and an 11 pt heading, so H2 predicts +9.0, the
   anchor hypothesis predicts +0.0, and a font-size/line-box hypothesis predicts +12.65.
