# 342_packing_list — where the 11.28 pt at the first table row comes from

**1 Jan 2027 · agent run · `342_packing_list` (fails only `18_displacement`) · no engine change, no commit, nothing written to the repo**

---

## 0. Two measurement frames, and why the numbers looked 2.12 pt apart

`18_displacement` scores the **baseline**: `dy18 = g["roy"] - r["roy"]` in
`tools/p2w-bench/verify_google.py`, and `out_runs[].dy` is that same baseline number. The 31 Dec
fixer finding `FINDINGS/18_dA-06-18disp-ATT84-BOLD-CELL-ROW-IS-5PT-TALLER-IN-GOOGLE-31DEC-fixer.md`
reports a `gdisp` profile that is **bbox-top** dy (its table reads "src 111.18 → ren 120.34").

For the 7 pt table runs the two frames differ by the ascent difference between the embedded
DejaVuSans and the face Google substitutes: **2.12 pt**.

| line | 31 Dec bbox dy | + 2.12 | store baseline dy |
|---|---:|---:|---:|
| `Carton nos.` (header row) | 9.16 | | **11.28** |
| `1-40` (row 1) | 14.82 | | **16.94** |
| `41-72` | 15.32 | | **17.44** |
| `73-96` | 15.82 | | **17.94** |
| `97-108` | 16.32 | | **18.44** |

Every row agrees to 0.01 pt. So the `.docx` in the repo
(`tools/engine-verify/--help/342_packing_list.docx`, sha256 of `word/document.xml` =
`183a2be94afde80a05780c27ec75dd1c083d3054d514b6c312204dca173c8085` = the store's `docxml`) **is the
build the 31 Dec live Google renders were made from**. Those renders can be used for this document
without a new render.

## 1. Source geometry (PyMuPDF, `p2w/corpus/342_packing_list.pdf`, page 1, 595.28 × 841.89)

| element | source y |
|---|---:|
| baseline 1 `PACKING LIST` (13 pt) | 16.0 |
| baselines 2–6 (7.5 / 7 / 8.5 / 7 / 8.5 pt) | 27.0, 66.0, 76.0, 88.0, 98.0 |
| **table top rule** (drawn rect `[28, 106, 573, 122]`) | **106.0** |
| header baseline `Carton nos.` | 116.5 |
| item-row baselines | 132.5, 148.5, 164.5, 180.5 (pitch **16.0**) |
| rules | 106, 122, 138, 154, 170, 186 (five rows of 16.0) |

Cross-check of the engine's encoding, from the docx bytes: Σ`w:before` over the six flow paragraphs
= 37.80 tw-pt, Σ 1.15·`w:sz` = 59.225 → **97.025 pt**; the source's own block is
106.0 − 1.2 (pgMar top 24 tw) − 7.80 (the spacer: before 109 tw + line 47 exact = 2.35) = **97.03 pt**.
So the source honours 1.15 em per line and the spacer's full 7.80 pt to 0.03 pt.

## 2. The decomposition of the 11.28

`dy(header) = [Google table top − source table top] + [Google cell offset − source cell offset]`

| # | term | pt | how it was obtained |
|---|---|---:|---|
| 1 | page top margin (`pgMar` top 24 tw = 1.2 pt, identical on both sides) | **0.00** | 1.2 in the docx and in the source (16.0 = 1.2 + 14.8) |
| 2 | **the six flow paragraphs above the table** (`w:line 240 auto`, sz 13 / 7.5 / 7 / 8.5 / 7 / 8.5, `w:before` 0 / 46 / 619 / 6 / 79 / 6 tw) | **+7.47** | Google's block = 116.5 − 1.2 − 10.83 = 104.47 vs the source's 97.03. Both ends measured: the table's top rule (source by PyMuPDF now; Google 116.5 off the drawn rules in the 31 Dec live render) and the spacer's laid height (10.83, below) |
| 3 | the `w:line="47" w:lineRule="exact"` spacer paragraph (`w:sz 2`, before 109 tw) | **+3.03** | 31 Dec deletion test on a live render: deleting that one paragraph moves the header's dy by **10.83**; the docx declares 5.45 + 2.35 = 7.80 → over-charge **3.03** |
| 4 | the header cell's own baseline offset inside the row (before 78 tw = 3.9 pt + ascent) | **+0.78** | Google's baseline 127.78 = 116.5 + 3.9 + **7.38** (ascent 1.054 em at 7 pt); the source's 116.5 − 106.0 = 10.5 = 3.9 + **6.60** (0.943 em). The substituted face's ascent is 0.78 pt taller |
| | **total** | **11.28** | 0.00 + 7.47 + 3.03 + 0.78 |

**Largest term: the six flow paragraphs above the table, +7.47 of 11.28 pt (66 %).**

### Why that is bigger than the 3.35 you measured

3.36 of the 7.47 is exactly Σ(r_face − 1.15)·sz = 0.0653 × 51.5. The other **≈4.1 pt is not an
advance error**; it is box, not advance. The measured Google flow block is 104.47 pt, of which
Σ`w:before` = 37.80, leaving 66.67 pt of line boxes over 51.5 pt of type = **1.2946 em per line**
against the engine's 1.15 em. So on this page Google is laying a substituted face whose metrics are
larger than the 1.2153 em of the face table: the same render puts its ascent at **1.054 em**
(term 4) where DejaVuSans's is 0.943 em. A per-paragraph "advance error" arithmetic with r_face =
1.2153 cannot see that; only the block total can.

Consistency check of the Google geometry, from the same render: table top 116.5, rows
**21.66 / 16.5 / 16.5 / 16.5 / 16.5** (the drawn rules 116.5, 137.5, 154.5, 170.5, 187.5, 203.5 are
those edges rounded to 0.5). Every row's baseline sits **11.28** below its row top — header and item
rows alike — so the whole row-to-row profile is exactly this row height and nothing else.

## 3. Why the header row → row 1 step is 5.66 and not 0.50

Source rows are all 16.0. Google's header row is content-driven at **21.66** (dy-derived: 16.0 + 5.66);
the four item rows are **16.5** (the 330-tw bucket of `trHeight 320`, i.e. the +0.50/row already
explained).

| part of the 5.66 step | pt |
|---|---:|
| `trHeight 320` laid in 15-tw buckets → 330 tw (16.0 → 16.5) | **+0.50** |
| the bold `<w:b/>` 7 pt run: Google content-drives that row to 21.66 (cell before 3.9 + a ~17.8 pt line box ≈ 2.5 em) | **+5.16** |
| **total** | **+5.66** |

5.16 is the number the 31 Dec run measured by removing `<w:b/>` from the header row only
(header dy −5.16; that row's height 21.0 → 16.0 on the drawn rules). It is not `w:line` (Google
ignores `w:line` in a cell), not the face substitution (`rFonts` → Verdana left the row at 21.0),
not the paragraph mark's `w:sz`; it scales with the run's size (7 → 6 pt drops the row to 16.0).
No docx-visible lever exists.

Reconciliation: 11.28 (header) + 5.66 = 16.94 (row 1), then +0.50 per row → 17.44, 17.94, 18.44.
Everything below the table inherits the same ~18.4.

## 4. Same decomposition on 303 and 302

Only the store's per-run baseline dy and the source PDF were used for these two: the `.docx` in the
repo for them (`tools/engine-verify/--help/`) does **not** match their store `docxml` hashes
(303: repo `41429ffc…` vs store `56321262…`; 302: repo `48b51562…` vs store `e8a77fd3…`), so no
byte-level term values are quoted for them.

**303_discharge_summary** — store `med_dy 15.0`, `worst 15.65`, `n_out 37 of 45`. The dy is a
**ramp, not a uniform shift**: 2.75 at y = 92 (`DIAGNOSIS`) → 8.05 at y = 261.4
(`MEDICATION ON DISCHARGE`, i.e. the flow above the table: **+5.3** over 12 paragraphs) → **14.96 at
y = 283.9**, the table's first cell row (**+6.91** across the table entry) → flat 14.96 through all
five rows (source pitch 15.0, Google pitch 15.0 — no row inflation here) → 14.05 / 14.99 / 15.65
below.
**Largest step: the table entry, +6.91** (the exact-line spacer paragraph — before 158 tw, `w:line 69
exact`, `w:sz 2` — plus the first row's cell), with the flow ramp a close second at +5.3.
This is **not** the same largest term as 342, and it also **refutes** the 31 Dec finding
`FINDINGS/31DEC-18_DISPLACEMENT-303-UNIFORM-SHIFT-31DEC-agent.md`: that run had only the med/worst
summary, not the per-run list. Its Heading2-style mechanism (`before 240 + after 60 = 15.0 pt`,
applied as one uniform constant) predicts the top-of-page runs at ~12–15; the store's own `out_runs`
show them at **2.75–3.84**. The 15.0 median is the table block sitting at 14.96, not a constant
offset.

**302_radiology_report** — store `med_dy 12.6`, `worst 20.97`, `n_out 30 of 33`. Top-of-page
paragraphs (the two `Heading2` runs, 13 pt) are inside tolerance (< 4.5), the table runs are 9.07 at
y = 96, then the ramp continues 12.32 (y = 140) → 18.95 (y = 329) → 19.75 / 20.97 (y = 694 / 772).
**Largest: the flow-paragraph ramp below the table, +8.65** (12.32 → 20.97; +6.6 of it between
y = 140 and y = 329).

So of the three, the largest term is the same **class** (the flow paragraph line boxes Google lays
bigger than the engine's 1.15 em) in 342 and 302 — in 342 above the table, in 302 below it — and a
different construct in 303 (the table entry: the exact-line spacer paragraph).

## 5. What is not determined

* The per-paragraph split of the 7.47: the 31 Dec render recorded the flow lines' dy in the bbox
  frame only, so per-line baseline values for the six paragraphs are not recoverable; the block
  total is measured, the split is not.
* Google's exact ascent / line metrics for the substituted face (1.054 em / 1.2946 em) are inferred
  from the two block measurements (terms 2 and 4), not read off a Google layout dump.
* Byte-level terms for 303 and 302: not computed, because the `.docx` builds in the repo are not the
  builds those store records were made from, and no Google render of them was made in this run.
