# 31 Dec 2026 — audit of the proposed scoped spacer knee: is the law real, and what can the scope reach?

Agent run, read-only. Engine `7e2fef3ec862abd5`, tree at `38c875b9bd97244a51755b6b0b070882bf46c810`
(`finding: 18_displacement constant vs growing census (agent)`). No engine code, no store, no
document was changed; the only file this run writes is this one.

Method: corpus fetched with `tools/p2w-bench/corpus-fetch.sh` (244/244), engine built with
`tools/p2w-bench/build-engine.sh` (8 s), corpus converted with `corpus-convert.py --force -j 6`
(244 converted in 2.2 min, cached for engine `7e2fef3ec862abd5`). Scope was then read off the
built `word/document.xml` with the same regex the engine uses, and joined to
`benchmarks/gverify/*.json`. Counts below are of the 244 built documents.

---

## 0. The four answers, in one place

1. **The law's provenance is the attempt-94 probe, and that probe IS the same construct as the
   table spacer** — an EMPTY paragraph, `<w:rPr><w:sz w:val="2"/></w:rPr>`, `w:lineRule="exact"`,
   no run text, `w:before` varied separately. It was not measured on text paragraphs. The law
   `max(2.65 pt, 2.29 x declared pt)` also reconciles, to <= 0.04 pt, with three other datasets in
   the repo whose published forms look different (15 Dec sweep, 19 Dec single-document probe,
   attempt 94's five real documents) once each is read as an ABSOLUTE charge rather than as a
   difference against a `line=1` arm. **The law stands.** Its floor (2.65 pt) rests on exactly two
   points, and no measurement exists between 1 tw and 47 tw, so the knee at 23 tw is an
   interpolation of the two-segment law — the exact minimiser of it, but an interpolation.

2. **76 of the 244 built documents are inside `spacerFoldOk`; 16 of the 47 documents that fail
   ONLY `18_displacement` are inside it** (the other 31 are outside). The 16 in-scope solo-18
   names are listed in §4.

3. **`59_shape_anchor` DOES have subjects in documents with no anchored shape bigger than 2 pt.**
   It reads its boxes from the PDF and the Google render through `_shapes()`
   (`verify_google.py:657`), which assembles a FACE out of a pair of horizontal rules with a
   vertical rule standing at each end (`:693-708`) — i.e. **table cell borders are anchors**.
   Measured on the 76 in-scope documents: **17 of them have at least one such anchor shape** in
   the source, and **3 of them already fail `59_shape_anchor` in the store**
   (`77_arabic_rtl_document`, `form16-part-b`, `table-across-page-break-repeated-header`).
   The comment at `DocxWriter.java:6250-6252` ("the 59_shape_anchor check has no subject in a
   document of hairlines alone") is **false for 17 of the 76 documents the scope admits**.

4. **Only one of the 16 in-scope solo-18 documents could plausibly be cleared** by the knee
   (`report-2col-table-spanning-both-columns`: med_dy 1.7 pt, 19 of 90 runs out, knee moves its
   spacer's content up 1.72 pt). The knee would move **27 of the 76 in-scope documents**, and on
   **15 of the 17 documents where `59_shape_anchor` has subjects** — including 3 that already fail
   that check, and 3 whose Google dy is already NEGATIVE (the render is high, and the knee moves
   content further up). Per-document spacer totals are in §4.

---

## 1. Provenance and exact conditions of the law

### 1.1 Which file, and what the probe was

`FINDINGS/31DEC-18_DISPLACEMENT-ATT94-SPACER-EXACT-LINE-IS-2.29X-NOT-21.6PCT-31DEC-fixer.md`
(repo root `FINDINGS/`; a copy of the same attempt record is in `tools/p2w-bench/ATTEMPTS.json`
under `18_displacement`, "attempt 94 (31 Dec, this run)").

§1 of that finding, verbatim on the probe document:

> `spacerprobe.docx` (release `p2w-att94-spacerprobe-31dec`, suffix `att94spacer` …)
> The document is a chain of Times New Roman 10 pt markers, each pair separated by ONE empty
> paragraph carrying `<w:rPr><w:sz w:val="2"/></w:rPr>`, with the spacer's `w:before` / `w:line` /
> `w:lineRule` varied. The cost of a spacer is the marker-to-marker advance minus the control
> advance (11.49 pt in Google, 11.50 pt in LibreOffice).

Its measured table (`ATT94` §1):

| spacer | declared before | declared line | Google line box |
|---|---:|---:|---:|
| before=158, line=69 exact | 7.90 pt | 3.45 pt | 7.60 |
| before=0, line=69 exact | 0 | 3.45 pt | 7.59 |
| before=158, line=1 exact | 7.90 pt | 0.05 pt | 2.64 |
| before=0, line=1 exact | 0 | 0.05 pt | 2.65 |
| before=109, line=47 exact | 5.45 pt | 2.35 pt | 5.17 |
| before=0, line=240 auto | 0 | 240 auto | 2.65 |
| before=0, line=200 auto | 0 | 200 auto | 2.21 |

**So, to the four questions the brief asked about the probe:**

* **w:sz of the paragraph: `2`.** The sz lives in the paragraph's own `<w:rPr>` (the paragraph
  mark), exactly where the engine writes it — `DocxWriter.java:10550` and `:10556`, the two
  table-spacer emissions. The 10 pt Times New Roman belongs to the MARKER paragraphs around the
  spacer, not to the spacer.
* **Run text: none.** It is an empty paragraph, the same shape the engine emits. The only sz=2
  construct in this repo that carries a run is the shape carrier (`DocxWriter.java:2485`, `:3114`,
  `:3134`, `:5910`, `:9780`, all `w:line="1"`) — and that is NOT what the probe varied.
* **lineRule: `exact` for the five exact points**, plus two `auto` points to show the auto branch
  is the proportional one. So the law was measured on `lineRule="exact"`.
* **w:before: 0, 109 and 158 twips** (0, 5.45, 7.90 pt), and the two-point comparison at each line
  value shows `w:before` is delivered 1:1 (7.90 pt asked, 7.90 pt delivered, at both line=69 and
  line=1).

**Therefore the law was measured on the spacer's own construct** — an empty `<w:sz w:val="2"/>`
paragraph, `lineRule="exact"`, no run text — and **not** only on text paragraphs. Nothing in the
attempt-94 measurement was taken on a paragraph with a text run.

### 1.2 Where the law is weak, stated rather than hidden

* **The floor rests on two points.** `2.65 pt` is witnessed by `line=1 tw exact -> 2.65` and by
  the auto point `line=240 auto -> 2.65`. No exact-line point exists between 1 tw and 47 tw. The
  knee at 23 tw (1.15 pt) is `2.65 / 2.2888 = 23.2 tw` — the largest integer declaration the
  measured two-segment law still charges at its floor. It is the exact minimiser of that law and
  an interpolation of it, not a measured point.
* **The coefficient was never tested at another size.** `FINDINGS/GOOGLE-EXACT-LINEBOX-IS-2.29X-
  ITS-ASK-22DEC-fixer.md` §3: "All three points are at `w:sz=2` (a 1 pt paragraph mark). Whether
  2.288 is a function of the run size was not measured, and the coefficient should not be used at
  another size until it is." Fine for the spacer (sz=2); it is a reason not to generalise the
  construct to text paragraphs.
* **The probe document itself is not in the repository** (`spacerprobe.docx` is named only in the
  finding; its export lived at `/scratch/work/exp/spacerprobe__att94spacer.pdf`). What is in the
  repository is the finding's table, the attempt record, and the four independent datasets below.

### 1.3 The apparent contradictions in the repo are the same law

Two other findings publish a different-looking formula for the same construct:

* `FINDINGS/19DEC-THE-SPACER-LINE-IS-CHARGED-2.3X-AND-THE-DENOMINATOR-DROPS-ONE-19DEC-relay.md`
  §1: `charge_pt = 2.296 * (L_tw / 20) - 2.77`, measured on `59_landscape_mixed_portrait`'s own
  spacer paragraph — `<w:before="272" w:line="118" w:lineRule="exact"/>` with `<w:sz w:val="2"/>`,
  no text — by varying `w:line` over 118 / 200 / 400 tw against a `line=1` arm.
* `FINDINGS/PAGE-COUNT-GOOGLE-CHARGES-A-FIXED-LINE-2-29X-NOT-21-6-PERCENT-15DEC-relay.md` §2:
  a clean sweep of runless `sz=2` spacer paragraphs, `lineRule="exact"`, `w:line` = 12/24/36/48/60
  pt, Google lays 29.7 / 54.9 / 82.4 / 109.9 / 137.3 pt; and one arm on the real document where
  "the 43.25 pt line box is charged 96.25 pt by Google (2.225x)".

Both are DIFFERENCES against an arm whose `w:line` was 1 or 0, so both subtract the floor. Read as
an absolute charge, with `k = 2.2888` and floor 2.65 pt, every point in the repo lands on the
attempt-94 law:

| source | declared L | `max(2.65, 2.2888 L)` | measured | diff |
|---|---:|---:|---:|---:|
| att94 probe, line=69 tw | 3.45 pt | 7.90 | 7.59 | -0.31 |
| att94 probe, line=47 tw | 2.35 pt | 5.38 | 5.17 | -0.21 |
| att94 probe, line=1 tw | 0.05 pt | 2.65 | 2.65 | 0.00 |
| att94 real 303 (0.3G = 3.40) | 3.40 pt | 7.79 | 7.89 | +0.10 |
| att94 real 342 (2.34) | 2.34 pt | 5.36 | 5.38 | +0.02 |
| att94 real 320 (3.55) | 3.55 pt | 8.14 | 8.14 | 0.00 |
| att94 real 301 (5.36) | 5.36 pt | 12.26 | 12.26 | 0.00 |
| att94 real 325 (3.87) | 3.87 pt | 8.86 | 8.86 | 0.00 |
| 15DEC sweep, 24 / 36 / 48 / 60 pt | 24-60 pt | 54.93 / 82.40 / 109.86 / 137.33 | 54.9 / 82.4 / 109.9 / 137.3 | <= 0.04 |
| 15DEC sweep, 12 pt | 12 pt | 27.47 | 29.7 | +2.23 |
| 15DEC 865 tw arm: 96.25 (vs line=0) + 2.74 floor | 43.25 pt | 98.99 | 98.99 | 0.00 |
| 19DEC 118 tw: 10.76 (vs line=1) + 2.74 floor | 5.90 pt | 13.50 | 13.50 | 0.00 |
| 19DEC 200 tw: 20.14 + 2.74 | 10.00 pt | 22.89 | 22.88 | -0.01 |
| 19DEC 400 tw: 43.03 + 2.74 | 20.00 pt | 45.78 | 45.77 | -0.01 |

The `-2.77` intercept in the 19DEC formula IS the 2.65 pt floor being subtracted: the `line=1`
arm still carries the floor. **The law the knee relies on is the best-supported number in this
family — 14 points, 4 independent datasets, one of them on a real document's own spacer.** The
one point that does not fit is 15DEC's 12 pt sweep point (+2.23 pt), which is the low end of a
sweep and is not explained; it is recorded here and not resolved.

### 1.4 The economics, re-derived

`charge(G, L) = (G - L) + max(2.65, 2.2888 L)` is minimised at `L = 2.65 / 2.2888 = 1.158 pt =
23.2 tw`, for every `G > 23 tw`. The engine's current split is `before = round(0.70 (G-1))`,
`line = G - before` (`DocxWriter.java:10541-10544` with `SPACER_SPEND_FRAC = 0.70` at `:160` and
`SPACER_FOLD_MIN_TW = 301` at `:416`), or `line = 1`, `before = G-1` when the fold fires.

The brief's "knee better iff G > ~3.88 pt = ~78 tw" is derived from `HEAD = 0.7G + 2.29 x 0.3G`,
which drops the 2.65 pt floor. With the floor in, the knee is **never worse than HEAD**:

* `G` below 78 tw: HEAD's line is already below the knee and both arms sit on the floor; the gain
  is 0.00-0.05 pt (checked over every integer G from 24 to 1399 tw: min gain 0.00 pt).
* 78 tw < G <= 301 tw (the split arm): gain 0.05 pt at 78 tw, 0.37 at 93, 1.01 at 128, 4.36 at
  301 tw.
* G > 301 tw in scope (the already-folded arm, `line = 1`): gain is exactly **1.10 pt**
  (`(23-1)/20`).

So the "floor" in the brief is cosmetic, not a safety bound. The knee cannot make Google's charge
larger, on any document, under the law.

---

## 2. The scope: 76 of 244, and 16 of the 47 solo-18

`hasTextBoxShape` (`DocxWriter.java:6253-6261`) returns true when any
`<wp:extent cx="..." cy="..."/>` has BOTH cx and cy > 2 x 12700 EMU; `spacerFoldOk` is set at
`:2569-2575` when that returns false.

* **In scope: 76 of 244 built documents.**
* **Out of scope: 168.**
* **47 documents fail ONLY `18_displacement`** in `benchmarks/gverify` (confirmed: 47).
* **16 of those 47 are in scope; 31 are out of scope.**

Of the 76 in-scope documents: 24 are clean on every check; 16 fail only `18_displacement`; 3 fail
`59_shape_anchor` (with other checks); the rest fail other combinations.

**31 of the 76 in-scope documents carry at least one table-spacer paragraph** (50 spacers in
total, excluding the post-table carrier — see §4.1), and the knee would change **27** of the 76.

---

## 3. `59_shape_anchor`: what it compares, and its subjects

Implementation: `tools/p2w-bench/verify_google.py`.

* `_shapes(page)` at `:657` is the ONLY source of anchors, and it reads the **PDF page drawings and
  images**, never the .docx:
  * `:671-676` — a drawing with `width >= 8` and `height >= 8` pt is a shape; thin rules go to
    `hs` / `vs`;
  * `:693-708` — **a horizontal rule pair with a vertical rule standing at each end is assembled
    into ONE face** `fitz.Rect(x0, a.y0, x1, b.y0)`, capped by `FACE_MAX_H`. This is how a table
    drawn as a rule grid becomes an anchor. **Table cell borders are anchors.**
  * `:709-714` — images >= 8 x 8 pt.
* `_anchors(page, rs, other_shapes)` at `:768` picks, for each run, the SMALLEST shape containing
  the run's centre, preferring boxes the other document can also express.
* The comparison, `:2630-2753`: for each anchored source run it pairs the render run by text
  (`_match`), then
  * `dx = (gxl - gcx) - (sruns[i]["xink"] - scx)`, `dy = (gy - gcy) - (sy - scy)` — the run's
    offset from the CENTRE of its enclosing box on each side;
  * `abs(dx) <= 3.0 and abs(dy) <= 3.0` -> `anchored` (`ANCHOR_TOL_PT = 3.0`, `:2495`);
  * otherwise a conviction only where both sides are the SAME box (`_same_box`, corners within
    `ANCHOR_RECT_TOL = 2.0` pt, `:2496`), same primitive face (`_face`), same enclosed text set
    (`_held`) and a reproduced ink width (`ANCHOR_WIDTH_TOL = 1.5` pt, `:2498`) -> `moved`;
  * a page fails when `n_out > max(2, ceil(0.05 * n_judged))`, or every judged run is out, or
    `hard_out` (`:2756-2758`); the document fails if any page fails (`:2765`).

**Can a document with no `<wp:extent>` box > 2 pt fail it? Yes — measured, not argued.**

* Of the 76 in-scope documents, **17 have at least one `_shapes()` anchor in the source PDF**
  (`_shapes` run over every page with PyMuPDF): `40_devanagari_shaping_font` (7),
  `414_transparency_softmask` (3), `76_devanagari_table` (6), `77_arabic_rtl_document` (9),
  `balance-sheet-and-profit-loss` (49), `boq-tender-bill-of-quantities` (27), `form16-part-b` (33),
  `itr-computation-with-slab-table` (40), `landscape-page-inside-portrait-document` (12),
  `one-page-rotated-180-degrees` (24), `report-2col-table-spanning-both-columns` (8),
  `table-across-page-break-repeated-header` (48), `table-inside-two-column-page` (7),
  `table-with-no-header-row` (26), `text-held-twice-shadow-text` (8),
  `two-tables-stacked-with-no-gap` (16), `very-long-single-column-table` (102).
  **16 of those 17 get their anchors from the assembled rule FACES** — only
  `414_transparency_softmask` has a single drawing or image >= 8 x 8 pt of its own.
* **3 in-scope documents already FAIL `59_shape_anchor`** in the store: `77_arabic_rtl_document`
  (40/47), `form16-part-b` (44/47), `table-across-page-break-repeated-header` (44/47).
* **15 of the 17 are among the 27 documents the knee would change** (only
  `414_transparency_softmask` and `table-inside-two-column-page` are untouched).

The mechanism that connects the two is worth writing down, because it is why the scope cannot
contain this. The engine writes every drawn rule as a page-anchored shape
(`wp:positionH/V relativeFrom="page"`, `wp:wrapNone` — `DocxWriter.java:5917-5923`, `:6308-6310`,
`:9795`), so the rule does NOT move when the flow does. The knee lowers the spacer's Google charge,
which lifts every run below it by 0.05-4.4 pt, while the rule stays at its absolute page offset.
`59_shape_anchor` measures exactly that: `dy` from the box's centre, tolerance 3.0 pt, budget 5 %
of the page's judged runs. A 3.3-4.4 pt lift (which the knee produces for G >= 247 tw) is over the
tolerance on its own. This is a mechanism, not a measurement: it predicts that the loss is a
function of the per-run Google dy at HEAD, which is what attempt 94's sub-agent measured when it
found no docx-visible predicate (26 numeric, 13 boolean, all pairwise thresholds: 0 separating).

---

## 4. The 16 in-scope solo-18 documents: spacer gaps, and what the knee would do

### 4.1 How the spacers were found, and one trap in the count

A spacer paragraph is a `<w:p>` with `<w:rPr><w:sz w:val="2"/></w:rPr>`, no `<w:t>` and no `<w:r>`,
`w:lineRule="exact"`. **The engine writes four different paragraphs of exactly that shape**, and
only two of them are table spacers:

| site | what it is | `before` / `line` |
|---|---|---|
| `DocxWriter.java:10550` | the table spacer, split arm | `before = round(0.70(G-1))`, `line = G - before` |
| `DocxWriter.java:10556` | the table spacer, `spendTw == 0` arm | `before = 0`, `line = spacerTw` (= 1) |
| `DocxWriter.java:5500` | cell filler ("a cell must hold a block-level element") | `before = 0`, `line = 1` |
| `DocxWriter.java:12110` | post-table carrier, `carrierTw = POST_TABLE_TW` (`:12351`, **80 tw**) | `before = 0`, `line = 80` |

`table-inside-two-column-page` carries a `(before 0, line 80)` paragraph; that is the POST-TABLE
CARRIER, not a gap, and it is NOT in the spacer block at `:10541`, so the knee cannot touch it. It
is excluded from the totals below. A naive census of "sz=2, no text, exact" paragraphs counts it
as a spacer and would invent a 3.66 pt saving on that document.

### 4.2 The table (store `displacement` from `benchmarks/gverify/<name>.json`)

`med_dy` / `worst_dy` / `n_out` are the store's Google leg; positive dy = the render sits LOW.
The knee only ever LOWERS the charge, so it lifts the content below each spacer by the delta shown.

| document | med_dy | worst | n_out/runs | spacers (G = before+line) and the knee's effect |
|---|---:|---:|---:|---|
| 16_right_aligned_amounts_txtpos | 8.2 | 32.7 | 53/64 | before 64 + line 29 = G 93 tw; head 6.52 -> knee 6.15 (-0.37 pt) |
| 22_invoice_four_columns_txtpos | 11.8 | 38.9 | 59/71 | G 133: head 9.29 -> 8.15 (-1.14); G 1: 2.65 -> 2.65 (0.00); G 215: head 14.94 -> 12.25 (-2.69) |
| 25_signature_block_underscores_txtpos | 9.8 | 47.4 | 26/39 | G 118: 8.22 -> 7.40 (-0.82); G 1253 (already folded, line=1): 65.25 -> 64.15 (-1.10) |
| 302_radiology_report | 12.6 | 21.0 | 30/33 | G 197: 13.72 -> 11.35 (-2.37) |
| 362_price_list_dense | 4.4 | 7.9 | 255/258 | G 304 (already folded, line=1): 17.80 -> 16.70 (-1.10) |
| 417_rotate180_and_mirrored | 2.3 | 51.5 | 8/8 | **no spacer paragraph at all — untouched** |
| 41_coloured_headings_white_bg | 10.0 | 15.0 | 29/36 | G 70: 5.05 -> 5.00 (-0.05); G 69: 5.05 -> 4.95 (-0.10); G 69: -0.10 |
| 73_marksheet_subject_marks_grade | 4.1 | 8.0 | 54/64 | G 334 (already folded): 19.30 -> 18.20 (-1.10) |
| balance-sheet-and-profit-loss | **-11.9** | 40.0 | 168/172 | G 128: 8.91 -> 7.90 (-1.01) x2; G 1: 0.00 |
| balance-sheet-two-columns-of-figures | 13.0 | 13.6 | 90/94 | G 252: 17.50 -> 14.10 (-3.40); G 1: 0.00 |
| bus-timetable-station-left-times-right | 4.8 | 119.4 | 169/177 | G 127: 8.86 -> 7.85 (-1.01) |
| landscape-page-inside-portrait-document | 6.3 | 80.0 | 92/124 | G 310 (already folded): 18.10 -> 17.00 (-1.10) |
| report-2col-table-spanning-both-columns | 1.7 | 5.1 | 19/90 | G 163: 11.37 -> 9.65 (-1.72) |
| table-inside-two-column-page | 2.5 | 10.7 | 40/64 | only G 1 (0.00); the 80 tw paragraph is the post-table carrier — untouched |
| table-with-no-header-row | 11.1 | 371.7 | 196/215 | G 247: 17.18 -> 13.85 (-3.33) |
| two-tables-stacked-with-no-gap | 14.5 | 50.5 | 67/72 | G 247: 17.18 -> 13.85 (-3.33) |

(Charges computed with the law in §1.3: `before/20 + max(2.65, 2.2888 * line/20)`, and the knee as
`(G-23)/20 + 2.65`. The arithmetic was run in a script, not in the head.)

### 4.3 Which could plausibly be cleared

`18_displacement` fails a page when more than `max(2, ceil(0.05 n))` upright runs are further than
`clamp(0.35 size, 1.5, 4.5)` pt from their source baseline, or every run is out, or one run is
more than twice its own tolerance out (`verify_google.py:36-44`).

* **`report-2col-table-spanning-both-columns`** — the only real candidate. med_dy 1.7 pt, worst
  5.1, 19 of 90 out, and the knee lifts its table's content 1.72 pt toward zero. The other 15 have
  med_dy 4.1-14.5 pt against a lift of at most 3.4 pt, or a worst run of 15-372 pt; a 1-3 pt lift
  cannot close those.
* **`417_rotate180_and_mirrored`** has no spacer at all, so the knee is a no-op on it.
* **`table-inside-two-column-page`** likewise (G = 1 tw; the 80 tw paragraph is the carrier).
* `22_invoice_four_columns_txtpos` gets the largest cumulative lift (up to 3.83 pt at the foot of
  the page) against a med_dy of 11.8 pt — still short.

So the scoped knee's plausible yield on the solo-18 class is **1 of 16**.

### 4.4 The two costs the scope does not price

1. **`59_shape_anchor`.** 15 of the 17 in-scope documents where the check has subjects are moved
   by the knee (§3), including 3 that already fail it. Under attempt 99 the same construct lost
   `59_shape_anchor` on 2 of the 20 documents measured, both OUT of this scope; nothing here says
   the in-scope 15 are immune — the scope predicate is blind to the rule faces that are the
   check's actual subjects.
2. **Documents whose Google dy is already negative get worse.** `form16-part-b` (med_dy -6.8),
   `table-across-page-break-repeated-header` (-14.0) and `balance-sheet-and-profit-loss` (-11.9)
   render HIGH, and the knee moves content up. All three are in scope. None of them is solo-18
   (so none of them would gain a check), and `regress.py --check` refuses a document that loses
   Google fidelity without gaining one (attempt 91 was refused for exactly that on three
   documents).
3. **LibreOffice was never measured on the knee.** Attempt 99's finding says the change is
   "LibreOffice-neutral by construction" (`31DEC-...-ATT99-...md:41`) and reports no LO leg on the
   119 moved documents. That claim is contested by `FINDINGS/GOOGLE-EXACT-LINEBOX-IS-2.29X-ITS-ASK-
   22DEC-fixer.md` §5, which records that collapsing a `w:sz=2` exact carrier from 115 tw to 1 tw
   with the advance preserved "lifts every run by ~4.1 pt" because "in an exact box the baseline
   sits inside the box". That finding's own table, however, shows LO unchanged between its two
   arms (`-3.35` and `68 of 88` on both), so the repository contains both statements and neither
   settles the question. **This is the single largest unmeasured risk in the construct**: the knee
   moves `line` from `0.3G` (up to 76 tw = 3.8 pt) down to 23 tw on 11 of the 16, and LO is the
   second gate.

---

## 5. Verdict

* The law is real, is on the right construct, and is better supported than the brief claims: four
  datasets, 14 points, one of them a real document's own table spacer. The knee is the exact
  minimiser of that law and never costs a twip.
* The **scope is the problem, not the dose.** `spacerFoldOk` says "no anchored shape > 2 pt",
  which is not the same as "`59_shape_anchor` has no subject": 17 of the 76 in-scope documents
  have subjects (table-rule faces) and 3 already fail the check. The knee would move 15 of those 17.
* The **yield is 1 of 16** in-scope solo-18 documents, against a set of costs the scope does not
  exclude: 3 already-failing `59` documents, 3 documents that would be pushed further from their
  source, and an unmeasured LibreOffice leg.
* Nothing was landed, changed or deleted by this run.

## 6. What this audit could not settle

* Whether `59_shape_anchor` is lost by any of the in-scope 15 under the knee — that needs a Google
  render of those documents with the knee applied (20 renders, ~7 min). This audit predicts the
  risk from the mechanism and the existing subjects; it does not measure it.
* Whether LibreOffice moves when `w:line` goes from `0.3G` to 23 tw with `before` taking the
  difference. The two findings in the repo disagree and no LO leg was run for attempt 99.
* The 15DEC 12 pt sweep point (29.7 pt measured against 27.47 pt predicted). Recorded, not
  explained.

## 7. Artefacts

* Corpus: 244 PDFs (`tools/p2w-bench/corpus-fetch.sh`), converted to `/scratch/work/p2w/out` on
  engine `7e2fef3ec862abd5`.
* Scope: computed by scanning `word/document.xml` with the engine's own `wp:extent` regex.
* Store: `benchmarks/gverify/*.json` (244 records).
* `_shapes()` subject counts: `verify_google._shapes` imported from `tools/p2w-bench` and run over
  every page of the 76 in-scope source PDFs with PyMuPDF.
