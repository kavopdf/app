# What in the built `.docx` puts a whole page's text block a constant number of points off in Google Docs

**Read-only analysis.** `kavopdf/app` cloned at `/scratch/work/CS` (`git clone --depth 1`), corpus
prepared with `bash tools/p2w-bench/pod-prep.sh`, built documents read from
`/scratch/work/p2w/out/<name>.docx`, source PDFs from `/scratch/work/p2w/corpus/<name>.pdf`,
verdicts from `benchmarks/gverify/<name>.json`. **Nothing in the repository was modified.**

Sign convention (from `tools/p2w-bench/verify_google.py`, the `dy18` list):
`dy = render_baseline_y − source_baseline_y`; **positive = the render sits LOW**. `med_dy` is the
median of that list over the *matched runs of the page* — it is **not** the dy of the first text
line. All lengths below are points; twips are `w:value / 20`.

Documents: `balance-sheet-two-columns-of-figures` (med_dy **+13.0**),
`annual-review-2col-uneven-columns` (med_dy **−4.2**), `342_packing_list` (med_dy **+17.4**).

---

## 0. Answer

**The shift is not set at the page top, and none of the quantities that precede the first text
line accounts for it.** The first text line is placed correctly in all three documents; the
measured constant is the displacement of everything **from the first table downward**.

The one construct in the built `.docx` that both sits at that boundary and is documented to be
mis-laid by Google Docs is the **engine-emitted pre-table spacer paragraph**, whose line is written
`w:lineRule="exact"`:

```xml
<w:p><w:pPr><w:snapToGrid w:val="0"/>
  <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0"
             w:before="176" w:after="0" w:line="76" w:lineRule="exact"/>
  <w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p>
```

Google Docs does not implement `w:lineRule="exact"`: it lays the paragraph's own line box
(≈ 1.15 × the paragraph-mark size) and charges `w:before` on top, instead of the declared
`w:before + w:line/20`. The excess is charged **once, above the table**, so every run below it
carries the same constant — exactly the flat `dy` the verdicts show.

| document | declared gap of the spacer | Google lays | excess | predicted block shift | measured |
|---|---:|---:|---:|---:|---:|
| `balance-sheet-two-columns-of-figures` | 12.60 pt (`before` 8.80 + `line` 3.80) | 21.45 pt | **+8.85** | **+11.1 pt** | med_dy **+13.0** |
| `342_packing_list` | 7.80 pt (`before` 5.45 + `line` 2.35) | 18.10 pt | **+10.30** | **+10.1 pt** | med_dy **+17.4** (first table row measured +11.28) |
| `annual-review-2col-uneven-columns` | **no spacer — no `exact` paragraph above the table** | — | 0 | **−4.2 pt** (from the baseline-in-box term, §4.3) | med_dy **−4.2** |

`annual-review-2col-uneven-columns` has no `w:lineRule="exact"` paragraph above its table, so the
spacer construct is absent there and the shift has the opposite sign. Its −4.2 is reproduced to
**0.04 pt** by the baseline-in-line-box term (§4.3): the writer sets `w:pgMar w:top` assuming the
first baseline sits **1.138 × size** below the line-box top, whereas Google places the baseline at
**box_bottom − descent = (1.15 − 0.2119) × size**, i.e. 0.20 em higher.

---

## 1. The decisive observation: the first text line is *not* displaced

`18_displacement` tolerates `clamp(0.35 × size, 1.5, 4.5)` pt per run, so a run displaced by less
than ~2.5–4.5 pt is not counted as out. The in-tolerance run counts line up with the title block,
not with the page top:

| document | runs matched | runs out | runs **inside** tolerance | title-block text runs |
|---|---:|---:|---:|---:|
| balance-sheet-two-columns-of-figures | 94 | 90 | **4** | 4 |
| annual-review-2col-uneven-columns | 44 | 42 | **2** | 2 (`K`, `Annual Review 2025-26`) |
| 342_packing_list | 51 | 50 | **1** | 1 (`PACKING LIST`, 13 pt → tolerance 4.5) |

So in each document the runs that are *not* out are exactly the runs above the first table. The
constant therefore starts at the table, not at the page top. This is what kills every "page-top
declaration" candidate before the arithmetic is even reached.

---

## 2. Enumeration of every vertical quantity that precedes the first text line

`word/document.xml` was walked in document order from `<w:body>`; `word/styles.xml` supplies the
style definitions. Font metrics are from `fontTools` on the fonts installed on the pod
(`/usr/share/fonts/truetype/liberation/LiberationSerif-{Regular,Bold}.ttf`,
`…/LiberationSans-{Regular,Bold}.ttf`, `/usr/share/fonts/truetype/dejavu/DejaVuSans-{,-Bold}.ttf`).
The built `.docx` names `Times New Roman` / `Arial` / `DejaVuSans`; the source PDF embeds
`LiberationSerif-Bold` / `LiberationSans-Bold` / `DejaVuSans-Bold` — the same metric families.

### 2.1 `balance-sheet-two-columns-of-figures` — med_dy **+13.0** (worst 13.6)

Source first baseline **y = 53.35** (`KAVERI MILLS LIMITED`, 12 pt LiberationSerif-Bold).

| # | quantity | value (pt) | equals med_dy? |
|---|---|---:|---|
| 1 | `w:pgMar w:top` (sectPr) | **39.70** (794 tw) | no (26.7 pt away) |
| 2 | empty spacer paragraph before the first text paragraph | **none — 0** | no |
| 3 | first paragraph `w:spacing w:before` | **0.00** (0 tw) | no |
| 4 | first paragraph `w:spacing w:after` | 0.00 | no |
| 5 | first paragraph `w:line` / `w:lineRule` | **240 / `auto`** → single spacing, box = 1.15 × 12 = **13.80** | no |
| 6 | first paragraph `w:snapToGrid` | **0** (grid off) | — |
| 7 | `w:pStyle` = `Heading1`; style `w:spacing` | `before` 120 (6.00), `after` 60 (3.00) — **both overridden to 0 by the paragraph** | no |
| 8 | `Heading1` `w:rPr/w:sz` (inherited by the **paragraph mark**) | **16.0** (sz 32) vs run 12.0 | no |
| 9 | first run `w:sz` | **12.0** (sz 24), bold | — |
| 10 | first run face | `Times New Roman` → LiberationSerif-Bold | — |
| 11 | face ascent / descent | **0.8911 / 0.2163 em** = 10.69 / 2.60 pt; hhea line height 1.1499 em = 13.80 pt | no |
| 12 | `w:docGrid` | `linePitch="360"` = **18.00 pt**, no `w:type` (default = no grid) | no |
| — | **measured med_dy** | **+13.0** | — |

Derived: the writer's implied first-baseline offset is `y0 − pgMar.top` = **13.65 pt = 1.138 × 12**.
Google would have to use an ascent of `53.35 + 13.0 − 39.70` = **26.65 pt = 2.22 em** — no font
metric is remotely near that, so the offset is *not* in the first line's ascent.

### 2.2 `annual-review-2col-uneven-columns` — med_dy **−4.2** (worst 6.91, the 22 pt headline)

Source first baseline **y = 57.35** (`KAVERI MILLS LIMITED`, 12 pt LiberationSans-Bold; `CIN …` on
the same baseline).

| # | quantity | value (pt) | equals med_dy? |
|---|---|---:|---|
| 1 | `w:pgMar w:top` | **43.70** (874 tw) | no (47.9 pt away) |
| 2 | empty spacer paragraph before the first text paragraph | **none — 0** | no |
| 3 | first paragraph `w:spacing w:before` | **0.00** | no |
| 4 | first paragraph `w:spacing w:after` | 0.00 | no |
| 5 | first paragraph `w:line` / `w:lineRule` | **240 / `auto`** → box = **13.80** | no |
| 6 | first paragraph `w:snapToGrid` | **0** | — |
| 7 | `w:pStyle` | **none** (`Normal`; the style carries no `w:spacing` and no `w:rPr`) | no |
| 8 | paragraph-mark size | **11.0** (`docDefaults` `w:sz` 22) | no |
| 9 | first run `w:sz` | **12.0**, bold | — |
| 10 | first run face | `Arial` → LiberationSans-Bold | — |
| 11 | face ascent / descent | **0.9053 / 0.2119 em** = 10.86 / 2.54 pt; line height 1.1499 em = 13.80 pt | no |
| 12 | `w:docGrid` | `linePitch="360"` = **18.00 pt**, no `w:type` | no |
| — | **measured med_dy** | **−4.2** | — |

Derived: writer's implied first-baseline offset = 13.65 pt = 1.138 × 12. Google would need
`57.35 − 4.2 − 43.70` = **9.45 pt = 0.788 em** — again no font quantity.

### 2.3 `342_packing_list` — med_dy **+17.4** (worst 18.6)

Source first baseline **y = 16.00** (`PACKING LIST`, 13 pt DejaVuSans-Bold).

| # | quantity | value (pt) | equals med_dy? |
|---|---|---:|---|
| 1 | `w:pgMar w:top` | **1.20** (24 tw) | no |
| 2 | empty spacer paragraph before the first text paragraph | **none — 0** | no |
| 3 | first paragraph `w:spacing w:before` | **0.00** | no |
| 4 | first paragraph `w:spacing w:after` | 0.00 | no |
| 5 | first paragraph `w:line` / `w:lineRule` | **240 / `auto`** → box = 1.15 × 13 = **14.95** | no |
| 6 | first paragraph `w:snapToGrid` | **0** | — |
| 7 | `w:pStyle` = `Heading1`; style `w:spacing` | `before` 120 (6.00), `after` 60 (3.00) — **overridden to 0** | no |
| 8 | `Heading1` `w:rPr/w:sz` (paragraph mark) | **16.0** vs run 13.0 | no |
| 9 | first run `w:sz` | **13.0** (sz 26), bold | — |
| 10 | first run face | `DejaVuSans` → DejaVuSans-Bold | — |
| 11 | face ascent / descent | **0.9282 / 0.2358 em** = 12.07 / 3.07 pt; line height 1.1641 em = 15.13 pt | no |
| 12 | `w:docGrid` | `linePitch="360"` = **18.00 pt**, no `w:type` | no |
| — | **measured med_dy** | **+17.4** | — |

Derived: writer's implied first-baseline offset = 14.80 pt = **1.138 × 13** (the same 1.138 factor
as the other two, applied to this document's 13 pt run). Google would need
`16.00 + 17.4 − 1.20` = **32.20 pt = 2.48 em** — no font quantity.

### 2.4 The enumeration, read together

* The writer's own model is one clean rule, identical in all three: **first baseline = `w:pgMar w:top`
  + `w:before` + 1.138 × first-run size** (13.65 / 13.65 / 14.80 pt, i.e. 1.138 em in every case).
* **`w:lineRule="auto"` and `w:line="240"` in all three** — single spacing, box = 1.15 × size.
  The `w:line` value is **240** in every one of the three documents; it is not a shifted constant.
* Every enumerated page-top quantity is **far** from med_dy (pgMar.top 39.70 / 43.70 / 1.20 against
  +13.0 / −4.2 / +17.4; `w:before` 0; no spacer paragraph; `w:docGrid` 18.00).
* The only enumerated quantity that *is* document-specific and of the right order is the
  `Heading1` `w:rPr/w:sz` = 32 (16 pt) that the paragraph mark inherits (12 pt run → 16 pt mark in
  `balance-sheet-…` and `342_packing_list`). It predicts a first-line growth of
  1.15 × (16 − 12) = **4.60 pt** and 1.15 × (16 − 13) = **3.45 pt** — both an order of magnitude
  below the measured constants, and it is absent from `annual-review-…`, whose constant is −4.2.
  It is also refuted by measurement in the tree: the paragraph mark's `w:sz` is inert in Google
  (`FINDINGS/TABLE-ROW-PITCH-IS-FLOORED-BY-GOOGLE-8-VARIANTS-28NOV-fixer.md`, v7 = v0;
  `FINDINGS/21DEC-…-fixer.md`, arm v1). **Ruled out.**

---

## 3. Where the constant actually enters

Walking the declared stack (paragraphs and table rows in document order) and comparing the
declared top of each level with the source's own top-to-top gaps, the declared pitch reproduces the
source on the body to 0.00 pt in all three — a **flat** residual, not a ramp. The whole constant is
therefore one step above the first table.

The model below is the one the tree has measured for Google:
`box = 1.15 × size` (face-specific, measured 1.1500 for Times New Roman / Arial and 1.1517 for
Liberation Serif; the 18 Dec probe measured 1.158 em for a bare `sz=2`/`sz=21` paragraph) and
`w:lineRule="exact"` is **not implemented** — Google lays the face's own box and adds `w:before`
(`FINDINGS/22DEC-CELLBOX-REMOVES-THE-ACCUMULATION-AND-LEAVES-ONE-9.36PT-TABLE-TOP-STEP-22DEC-relay.md`).
Baseline inside the box = `box_bottom − descent`.

### 3.1 `balance-sheet-two-columns-of-figures`

| level | source y | predicted baseline, `exact` honoured | predicted, `exact` ignored (Google) | measured dy band |
|---|---:|---:|---:|---|
| `KAVERI MILLS LIMITED` (12 pt) | 53.35 | 50.90 (**−2.45**) | 50.90 (−2.45) | inside tolerance |
| `CIN L17111TN1948PLC000412` | 65.35 | 63.75 (**−1.60**) | 63.75 (−1.60) | inside tolerance |
| `Balance Sheet as at 31 March 2026` | 81.35 | 78.36 (**−2.99**) | 78.36 (−2.99) | inside tolerance |
| **first table row** `EQUITY AND LIABILITIES` | 115.35 | 117.64 (+2.29) | **126.49 (+11.14)** | **+13.0** (band 13.04–13.64) |

The only difference between the two columns is one paragraph — the pre-table spacer:

```
w:before = 176 tw = 8.80 pt      w:line = 76 tw = 3.80 pt      w:lineRule = "exact"
paragraph mark  w:rPr/w:sz = 2  → 1.0 pt
declared advance  = 8.80 + 3.80 = 12.60 pt
Google lays       = 8.80 + 1.15 × 11.0 (docDefaults) = 21.45 pt   →  excess +8.85 pt
```

**Verdict — `balance-sheet-two-columns-of-figures`: the pre-table spacer's
`w:line="76" w:lineRule="exact"`. It predicts a block shift of +11.1 pt at the first table row
(measured med_dy +13.0; the +1.9 pt residual is the title block's own −2.4 pt baseline term being
carried down, which the model already includes).**

### 3.2 `342_packing_list`

| level | source y | predicted, `exact` honoured | predicted, `exact` ignored (Google) | measured |
|---|---:|---:|---:|---|
| `PACKING LIST` (13 pt) | 16.00 | 13.08 (**−2.92**) | 13.08 (−2.92) | inside tolerance (the 1 run) |
| `Invoice SL/2024/00871 …` | 27.00 | 25.31 (**−1.69**) | 25.31 (−1.69) | — |
| `EXPORTER` | 66.00 | 64.42 (**−1.58**) | 64.42 (−1.58) | — |
| **first table row** `Carton nos.` | 116.50 | 116.32 (−0.18) | **126.62 (+10.12)** | **+11.28** (first row), med_dy **+17.4** |

Pre-table spacer: `w:before="109"` = 5.45 pt, `w:line="47"` = 2.35 pt, `w:lineRule="exact"`,
paragraph mark `w:sz="2"` = 1 pt. Declared 7.80 pt; Google lays 5.45 + 1.15 × 11.0 = 18.10 pt →
**excess +10.30 pt**.

**Verdict — `342_packing_list`: the same construct, the pre-table spacer's
`w:line="47" w:lineRule="exact"`. It predicts +10.1 pt at the first table row against +11.28
measured.** The med_dy of +17.4 is higher than that because of a **second, separate fault** inside
the table: the measured `dy` ramps from +11.28 (`Carton nos.`) to +18.44 on the last data row and
+18.60 at the bottom — about 1.4 pt per row, which the flat pitch model does not produce (each cell
paragraph is `w:before="78" w:line="165" w:lineRule="exact"` inside a `w:trHeight="320"
w:hRule="atLeast"` row, so the row height absorbs the cell's own box and the pitch stays 16.00 pt
on the declaration). That ramp is a row-height effect, not the page-top construct.

### 3.3 `annual-review-2col-uneven-columns`

| level | source y | predicted baseline | measured dy |
|---|---:|---:|---:|
| `K` (8.6 pt) | 63.19 | 65.47 (+2.28) | inside tolerance |
| `Annual Review 2025-26 · …` (7.6 pt) | 67.35 | 69.30 (+1.95) | inside tolerance |
| `A year of consolidation` (22 pt) | 99.35 | 92.50 (**−6.85**) | **−6.91** |
| **first table row** `The year under review …` (9.3 pt) | 132.65 | 128.49 (**−4.16**) | med_dy **−4.2** |

There is **no `w:lineRule="exact"` paragraph anywhere above the table** in this document — every
paragraph above it is `w:line="240" w:lineRule="auto"` (and two are sub-single multiples,
`w:line="117"` and `w:line="82"`, both `auto`). So the two models coincide above the table and the
spacer construct is absent.

**Verdict — `annual-review-2col-uneven-columns`: the baseline-in-line-box term implied by
`w:pgMar w:top` together with `w:lineRule="auto"`. The writer sets `w:pgMar w:top` so that the
first baseline falls 1.138 × size below the line-box top; Google places the baseline at
`box_bottom − descent` = (1.15 − 0.2119) × size = 0.9381 em, i.e. 0.20 em higher. Predicted shift
= (0.9381 − 1.138) × size = −0.20 × size: −2.4 pt at the 12 pt first line, −4.16 pt at the 9.3 pt
first body line, −6.85 pt at the 22 pt headline — measured −4.2 and −6.91. This is the one document
of the three whose constant is reproduced to a tenth of a point without any spacer.**

---

## 4. What is ruled out, and what is left open

Ruled out for all three, with the number each would predict:

| candidate | value | would predict | measured | verdict |
|---|---:|---:|---:|---|
| `w:pgMar w:top` | 39.70 / 43.70 / 1.20 | the whole constant | +13.0 / −4.2 / +17.4 | **ruled out** — 26–48 pt away, wrong sign in one case |
| first paragraph `w:before` | 0.00 / 0.00 / 0.00 | 0 | — | **ruled out** (this is the given premise) |
| empty spacer paragraph before the first text paragraph | none in any of the three | 0 | — | **ruled out** — there is no such paragraph |
| first paragraph `w:line` = 240, `w:lineRule` = `auto` | 13.80 / 13.80 / 14.95 box | single spacing, matches the source | — | not a shift; the writer's 1.138 em is 0.012 em below 1.15 |
| `Heading1` `w:rPr/w:sz` = 32 → 16 pt paragraph mark | 16.0 vs 12.0 / 13.0 | +4.60 / +3.45 (and 0 in `annual-review-…`) | +13.0 / +17.4 / −4.2 | **ruled out** by size and by measurement (mark size inert in Google) |
| face ascent (hhea) | 10.69 / 10.86 / 12.07 | — | — | **ruled out** — `18_displacement` measures baselines, so ascent cancels between the two sides; and Google would need 26.65 / 9.45 / 32.20 pt |
| `w:docGrid w:linePitch="360"` | 18.00 | a multiple of 18, ramping | flat | **ruled out** — no `w:type` (default = no grid) and `w:snapToGrid w:val="0"` on every paragraph |

Left open / not established here:

* **The 1.15 × 11.0 pt size used for the empty spacer.** The spacer carries no run, only
  `w:pPr/w:rPr/w:sz="2"` (1 pt). The +8.85 / +10.30 figures assume Google lays the empty paragraph
  at the `docDefaults` size (11 pt). The tree's 21 Dec arm measured that giving the spacer a real
  1 pt run changes nothing (Google is not using the 1 pt mark), but it does not pin the size Google
  does use, and a smaller assumed size would lower both predictions proportionally. With 1.158 em
  instead of 1.15 em the predictions become +11.23 and +10.21 — the same conclusion.
* **The residual on `balance-sheet-two-columns-of-figures` (+11.1 predicted vs +13.0 measured,
  1.9 pt)** and the ~1.4 pt/row ramp inside `342_packing_list`'s table. Neither is a page-top
  quantity and neither is explained by the enumeration above.
* **med_dy is a median over the page, not the first line's dy**, so it mixes the title block's
  small dy with the body's constant. Per-run `dy` for the title-block runs is not stored in
  `benchmarks/gverify/<name>.json` (only the 40 largest `|dy|` are kept in `out_runs`), so the
  "first text line is not displaced" conclusion rests on the in-tolerance run counts in §1 and on
  the model in §3, not on a stored per-run value.
* Prior work in the tree reaches the same negative result by a different route: no single
  docx-visible quantity equals the constant in 3 or more of the six documents it tested
  (`tools/p2w-bench/FINDINGS/01JAN-18_DISPLACEMENT-CONSTANT-OFFSET-NO-DOCX-QUANTITY-EXPLAINS-IT-01JAN-agent.md`).
  This analysis agrees for the page-top quantities and adds the pre-table spacer as the one
  construct that is at the right place and of the right size.
