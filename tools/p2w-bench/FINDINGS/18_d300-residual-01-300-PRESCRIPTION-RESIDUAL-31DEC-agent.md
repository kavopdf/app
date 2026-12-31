# 300_prescription_rx — the +28.4 pt that blocks attempt 88, block by block

**Answer in one line.** The +28.4 pt is not one term, it is the near-cancellation of two large
ones: **+45.10 pt** at the 26 pt `Rx` paragraph (written `w:line="477" w:lineRule="auto"` for a
23.85 pt pitch — Google lays `(477/240) × 1.215 × 26 = 62.81 pt`) and **−34.82 pt** at the
signature paragraph whose `w:before` the engine re-solved from 6395 to 7047 tw when the attempt-88
construct went in. **A construct that closes it exists and has already been built and measured in
Google**: attempt 89's floor-rule change (`w:lineRule="exact"` on the auto-floor path when the
pitch exceeds 240 twips). On 300 it removes 31.20 pt of line box — more than the whole residual —
but it also moves 10 other documents, and it is blocked by `59_shape_anchor` on
`312_affidavit_stamp_paper`, not by 300.

Everything below is **MEASURED** unless marked DERIVED.

---

## 0. What was actually measured here

I did not model this from a summary. I took a real Google render of the exact .docx attempt 88
published:

* the attempt-88 release asset `p2w-att88-dvs-nolo-31dec/300_prescription_rx.docx`
  (`word/document.xml` sha256 `9ecc5dda…241ee94`), uploaded to Drive, converted to a Google Doc,
  exported as PDF (the same three calls `tools/p2w-bench/gcheck.py` makes), measured with PyMuPDF;
  the Drive files were deleted afterwards and **no release was published, nothing was committed**;
* the source `tools/engine-verify/real/pdfs/300_prescription_rx.pdf`, same extraction;
* the HEAD build: my own compile of the tree (`tools/p2w-bench/build-engine.sh`) converts 300 to
  `word/document.xml` sha256 `9b67cc74…ac440160a`, which is **the `docxml` in the stored HEAD
  verdict** `benchmarks/gverify/300_prescription_rx.json` — so the HEAD numbers I quote are the
  numbers the repo's own Google measurement was taken on;
* **I reproduced attempt 88's construct from its description and my build emits the identical
  `word/document.xml` (`9ecc5dda…`)** — so the byte-level effect of the construct is confirmed, not
  inferred;
* LibreOffice renders of the HEAD .docx, the att88 .docx and an arm I built.

The Google render of att88 is **2 pages**: page 1 holds all the text, page 2 holds one image and
nothing else — the signature picture, drawn at its page-relative offset 647.9 pt
(`positionV posOffset 8228200` EMU), i.e. its anchor paragraph was pushed onto page 2. That is the
page-count refusal.

Two confirmations of the numbers in the question:

| quantity | measured here | the question's number |
|---|---:|---:|
| last text **block** top, Google att88 | 815.37 | 815.4 |
| last text block top, source | 786.95 | 787.0 |
| **difference** | **+28.42** | **+28.4** |
| last text **baseline** difference | **+31.73** | (not quoted) |
| last text ink bottom, Google / source | 833.99 / 802.45 | 830.9 / 802.5 |

So "+28.4" is the drift of the last text **block top**; the baseline drift at the same line is
+31.73 and the ink-bottom drift is +31.5. They are three different quantities of the same page.
Page 1's remaining space below the last ink is **8.0 pt** (842 − 833.99), and the 1-twip anchor
paragraph did not fit in it.

---

## 1. The residual, block by block

Source baseline y vs Google baseline y in the att88 render. `step` = how much the drift moved
between this block and the one above it, i.e. **what the block above costs Google against the pitch
the page drew**. Every value is a measured glyph origin from the two PDFs.

| # | block (size) | docx construct (att88) | source y | Google y | dy | step |
|---:|---|---|---:|---:|---:|---:|
| 1 | P00 SHRIRAM MULTISPECIALITY HOSPITAL (13 pt) | `before=0 line=316 exact` | 28.00 | 27.88 | −0.12 | — |
| 2 | P01 14 Residency Road… (7.5 pt) | `37 / 182 exact` | 39.00 | 41.27 | +2.27 | **+2.39** |
| 3 | P02 Dr. Meera Krishnan, MBBS, MD (9 pt) | `241 / 219 exact` | 62.00 | 63.94 | +1.94 | −0.33 |
| 4 | P03 Reg. No. KMC/44821/2009 (7 pt) | `50 / 170 exact` | 73.00 | 75.38 | +2.38 | +0.44 |
| 5 | T1 row 0 NAME / AGE-SEX / DATE / UHID (7 pt) | `trHeight 200 atLeast`, cell `35 / 165 exact` | 96.00 | 107.46 | +11.46 | **+9.08** |
| 6 | T1 row 1 ANANYA RAO / 34 F / … (8.5 pt) | `trHeight 230`, cell `29 / 201 exact` | 106.00 | 118.93 | +12.93 | +1.47 |
| 7 | T1 row 2 ADDRESS / WEIGHT (6 pt) | `trHeight 170`, cell `28 / 142 exact` + 2 hairline cells | 118.00 | 128.15 | +10.15 | −2.78 |
| 8 | T1 row 3 Flat 402… / 62 kg (7.5 pt) | `trHeight 170`, cell `0 / 162 exact` + 1 hairline cell | 127.00 | 140.46 | +13.46 | **+3.31** |
| 9 | P06 **Rx (26 pt)** | **`before=0 line=477 auto`** | 152.00 | 170.09 | +18.09 | **+4.63** |
| 10 | T2 row 0 # Medicine Strength Dosage Duration (8 pt) | spacer P07 `249 / 108 exact`; row `trHeight 340 atLeast`, cell `79 / 189 exact` | 181.50 | 244.69 | +63.19 | **+45.10** |
| 11 | T2 row 1 Tab. Augmentin 625 (8 pt) | same, ruled row | 198.50 | 262.69 | +64.19 | **+1.00** |
| 12 | T2 row 2 Tab. Paracetamol (8 pt) | same, ruled row | 215.50 | 280.69 | +65.19 | **+1.00** |
| 13 | T2 row 3 Syp. Ascoril LS (8 pt) | same, ruled row | 232.50 | 298.69 | +66.19 | **+1.00** |
| 14 | T2 row 4 Cap. Pantoprazole (8 pt) | same, ruled row | 249.50 | 316.69 | +67.19 | **+1.00** |
| 15 | P09 Advice: (8.5 pt) | `156 / 207 exact` | 273.00 | 339.04 | +66.04 | −1.15 |
| 16 | P10 bullet 1 (8 pt) | `86 / 194 exact` | 287.00 | 353.19 | +66.19 | +0.15 |
| 17 | P11 bullet 2 (8 pt) | `26 / 194 exact` | 298.00 | 364.21 | +66.21 | +0.02 |
| 18 | P12 bullet 3 (8 pt) | `26 / 194 exact` | 309.00 | 375.24 | +66.24 | +0.03 |
| 19 | P13 **Dr. Meera Krishnan** signature (8 pt) | **`before=7047 line=194 exact`** | 705.89 | 737.31 | +31.42 | **−34.82** |
| 20 | P14 MBBS, MD - Reg. KMC… (6.5 pt) | `42 / 158 exact` | 715.89 | 747.62 | +31.73 | +0.31 |
| 21 | P15 Not valid for medico-legal… (6.5 pt) | `1362 / 158 exact` | 791.89 | 823.62 | +31.73 | 0.00 |
| 22 | P16 pharmacy along with a photo ID… (6.5 pt) | `22 / 158 exact` | 800.89 | 832.62 | **+31.73** | 0.00 |

Positive steps sum **+70.93**, negative steps sum **−39.08**; net **+31.85** (the 0.1 is rounding in
the two-decimal readings). **The residual is not an accumulation — it is two large terms that
almost cancel.**

### 1a. What attempt 88 bought on this document

The same blocks at HEAD, from the stored Google verdict `benchmarks/gverify/300_prescription_rx.json`
(engine `6766bc01…`, `docxml 9b67cc74…` = my HEAD build):

| block | HEAD dy | att88 dy | the construct took |
|---|---:|---:|---:|
| T1 row 0 NAME | 13.74 | 11.46 | −2.28 |
| T1 row 1 ANANYA RAO | 15.21 | 12.93 | −2.28 |
| T1 row 3 Flat 402 | 15.74 | 13.46 | −2.28 |
| Rx | 20.37 | 18.09 | −2.28 |
| T2 row 0 header | 65.47 | 63.19 | −2.28 |
| T2 rows 1-4 | 66.47 / 67.47 / 68.47 / 69.47 | 64.19 / 65.19 / 66.19 / 67.19 | −2.28 each |
| Advice: | 68.92 | 66.04 | −2.88 |
| bullets | 69.55 / 70.07 / 70.59 | 66.19 / 66.21 / 66.24 | −3.36 / −3.86 / −4.35 |

So the construct removed the whole `(1.215 − 1.15) × size` gradient: the bullets step +0.52 a line
at HEAD and **+0.02** after it. What it left at the foot is +31.7.

---

## 2. The mechanism of the largest terms

### 2.1 +45.10 pt — the 26 pt `Rx` paragraph (the single biggest term)

`Rx` is written **`w:before="0" w:line="477" w:lineRule="auto"`**, i.e. the engine wrote the pitch
the page drew (477 tw = 23.85 pt) into `w:line` **and left the rule `auto`**. Under `auto`,
`w:line` is not a length: both readers read it as 1/240ths of their own single line height.
Google's own box for this face is 1.215 em, so the line is laid at

    477/240 × 1.215 × 26 = 1.9875 × 31.59 = 62.81 pt

for a 23.85 pt pitch — **+38.94 pt on one line**, and the paragraph's box alone (62.81 pt) is
**2.13× the entire 29.50 pt gap** the page drew between the `Rx` baseline and the table-2 header.

The 74.60 pt Google lays between those two baselines decomposes as

| term | pt | evidence |
|---|---:|---|
| the `Rx` line box below its own baseline (62.81 − ascent) | ≈ 39 | box law, see 2.4 |
| the empty flow spacer P07 (`249 / 108 exact`, mark `sz=2`): before 12.45 + Google's empty exact box | 23.66 | 1.87 + 1.73 × 5.4, the repo's own law (attempt 76) |
| table-2 row 0 cell offset (`before=79` = 3.95) + ascent of the 8 pt run | ≈ 11.9 | measured |
| **sum** | **≈ 74.6** | measured 74.60 |

The page drew 29.50 pt there. **Excess +45.10.**

This is exactly the class attempt 89 named and attacked ("the floored auto pitch is a multiple").

### 2.2 −34.82 pt — the signature gap, and why the residual is 28.4 and not 66.2

The drift at bullet 3 is **+66.24**. The engine's next paragraph is the signature block, written
with `w:before="7047"` (352.35 pt) where the page's own gap is 396.89 pt — the engine
deliberately places an absolutely-positioned block by solving a gap. Measured advance
352.35 + 1.215×8 = 362.07 against 396.89 → **−34.82**, which is what is left of the drift.

**And that gap is what attempt 88 changed.** At HEAD the same paragraph was `before=6395`
(319.75 pt), advance 329.47 against 396.89 = **−67.42**. So:

| | HEAD | att88 | change |
|---|---:|---:|---:|
| drift at bullet 3 (Google, measured) | +70.59 | +66.24 | **−4.35** |
| gap absorbed at the signature paragraph | −67.42 | −34.82 | **+32.60** |
| **drift at the signature** | **+3.17** | **+31.42** | **+28.25** |

`+28.25` against the **+28.42** measured at the block top. The construct really removed 4.35 pt
above the signature; the engine's own solver, believing the flow above had shrunk, **gave back
32.60 pt** by raising `w:before` from 6395 to 7047 tw. That give-back is the residual. It is also
why HEAD (foot drift +4.52, **DERIVED** from the stored bullet-3 dy 70.59 and the HEAD `w:before`
6395 — consistent with HEAD's stored verdict `pages: 1`) is **1 page** and att88 (drift +31.73,
measured) is **2**: nothing about the anchor paragraph changed between the two builds — the text
above it moved down 27.2 pt.

### 2.3 +4.00 pt — the four ruled rows of table 2 (a known, unfixable sub-class)

Table 2 carries `tblBorders` `sz=3` on all six sides including `insideH`; table 1 carries
`w:val="nil"` on all six and its rows show **no** excess (rows 5-8 step 1.47 / −2.78 / 3.31, all
explained by the cell type sizes). Table 2's four `trHeight 340` (17 pt) rows measure
**18.00 pt** each — the four +1.00 steps above. This is the sub-class HYPOTHESES §18_displacement
already records as Google-only and not fixable by tuning `trHeight`.

### 2.4 The line-box law the table rests on (validated on this render)

For a paragraph written `lineRule="exact"` with text, Google advances **`w:before + 1.215 × size`**,
independent of `w:line`. Three exact confirmations in this one render:

* P14 → P15: 823.62 − 747.62 = **76.00**; `before` 1362 tw = 68.10; 68.10 + 1.215 × 6.5 = 76.00 ✓
* P15 → P16: 832.62 − 823.62 = **9.00**; `before` 22 tw = 1.10; 1.10 + 7.90 = 9.00 ✓
* P11 → P12: 364.21 − 353.19 = **11.02**; `before` 26 tw = 1.30; 1.30 + 9.72 = 11.02 ✓

`r = 1.215` is the repo's measured DejaVuSans Google box (attempt 50) and it is what this render
obeys to 0.01 pt. Under `lineRule="auto"` Google multiplies: `(w:line/240) × 1.215 × size`.

### 2.5 The smaller terms, in order

* **+9.08** at table 1's top: the empty flow spacer P04 (`219 / 95 exact`, sz=2) plus the table
  top. P04 alone is 10.95 + (1.87 + 1.73 × 4.75) = 21.04 pt in Google for a 15.70 pt declaration.
* **+4.63** into `Rx`: table 1's last two rows carry three hairline empty cell paragraphs
  (`w:line="1"`, no `w:sz`), each a paragraph Google charges ≈ 1.96 pt (the repo's measured
  empty-exact law), and `Rx` is the first paragraph below them.
* **+3.31** into table 1 row 3, which is the same hairline paragraphs one row lower.
* **+2.39** at P01: the first-line placement under the 13 pt Heading1 style.
* **+0.02 / +0.03** at the bullets and **−0.33 / +0.44** at the first four flow lines: the attempt-88
  construct working exactly as designed (it removed 0.52/line there).
* **+0.31** P13 → P14 and **0.00 / 0.00** P14 → P15 → P16: the footer flow is at the pitch.

---

## 3. Is there a construct that closes it?

### 3.1 Yes — and it is already built and measured

**The construct is attempt 89's floor rule**: in `DocxWriter.spacing()`, the AUTO branch's floor
path, when the pitch is longer than one 240-twip line, write `w:lineRule="exact"` instead of
`"auto"` (same `w:line`). Attempt 89 built it and rendered **11 of 244 documents through Google**
(release `p2w-att89-floorrule-31dec`; `FINDINGS/31DEC-18_DISPLACEMENT-ATT89-FLOORED-AUTO-PITCH-IS-A-MULTIPLE-31DEC-fixer.md`).

Its measurement of **300_prescription_rx**: Google 45/47 → 45/47, **`med_dy` 65.5 → 34.7**,
LibreOffice 46/47 → 46/47, **no page-count refusal**. The 30.8 pt of med_dy it removes is the
31.20 pt of `Rx` line box.

The numbers on this document, from the att88 render:

| | before the floor rule | after it |
|---|---:|---:|
| `Rx` line box in Google | (477/240) × 1.215 × 26 = **62.81 pt** | 1.215 × 26 = **31.59 pt** |
| change on that line | | **−31.20 pt** |
| last text baseline drift | +31.73 | **+0.53** |
| last text block-top drift | +28.42 | **−2.78** |
| last ink bottom | 833.99 | **802.79** |
| free space below it | 8.0 pt | **39.2 pt** |
| pages | 2 (refusal) | **1** |

39.2 pt of free space is **more than HEAD has** (HEAD's foot drift is +4.5, ≈ 35 pt free, and HEAD
renders 1 page in the stored verdict), so the trailing 1-twip anchor paragraph fits.

I confirmed the byte-level effect by building it: my arm (attempt 88 + the floor rule) converts
300 to a `word/document.xml` that differs from the attempt-88 asset in **exactly one attribute** —
the `Rx` paragraph's `w:lineRule` `"auto"` → `"exact"`. No other `w:spacing` changes, the signature
gap stays at 7047, so the 31.20 pt lands entirely on the drift below `Rx`.

**Note that Google does not lay the 23.85 pt pitch even then.** It ignores `lineRule="exact"` and
lays its own 31.59 pt box (attempt 89's finding says so explicitly, and my 22-block table is
consistent with it). The floor rule does not make the line right — it makes it **not multiplied**.

### 3.2 Does it touch the other 35?

**Yes, 5 of them** — but the measured effect on those five is small and, at HEAD, harmless.

Scanning all 36 attempt-88 `.docx` for the shape the rule fires on (a paragraph written
`lineRule="auto"` with `w:before ≤ 0` and `w:line > 240`):

| document | the paragraph | pitch | Google advance now | after the rule | Δ |
|---|---|---:|---:|---:|---:|
| **300_prescription_rx** | 26 pt `Rx` | 477 tw (23.85 pt) | 62.81 | 31.59 | **−31.20** |
| 341_shipping_manifest | 13 pt "CARGO MANIFEST…" | 283 tw (14.15 pt) | 18.63 | 15.80 | −2.83 |
| 361_product_catalogue_grid | 13 pt "MERIDIAN INDUSTRIAL…" | 283 tw | 18.63 | 15.80 | −2.83 |
| 381_incident_report_timeline | 13 pt "INCIDENT REPORT…" | 283 tw | 18.63 | 15.80 | −2.83 |
| 375_attendance_register | 13 pt "ATTENDANCE REGISTER…" | 243 tw (12.15 pt) | 15.99 | 15.80 | −0.20 |
| 390_wide_data_appendix | 13 pt "APPENDIX B…" | 243 tw | 15.99 | 15.80 | −0.20 |

Attempt 89 measured these same documents in Google at HEAD and **none lost a check** (341
46/47 med_dy 20.8 → 17.3; 361 **gained** `59_shape_anchor` and became LibreOffice-clean; 375
LibreOffice-clean; 381 med_dy 13.5 → 10.5; 390 LibreOffice gained `59_shape_anchor`).

### 3.3 The real blocker is not 300 and not the 35

Attempt 89's 11 moved documents included **`312_affidavit_stamp_paper`, which lost
`59_shape_anchor` in Google** (38/42 → 37/42) — a 20 pt `w:line="441"` line — and
`regress.py --check` refused on that one document. `newspaper-2col-fullwidth-headline` also got
much worse (med_dy −49.4 → −135.3, failed set unchanged).

So the honest answer to "is there a construct that closes it without touching the other 35" is:
**the construct exists, it closes 300, and the other 35 are not what stops it — one document
outside that set (312) is, through a check that is not a displacement check.**

### 3.4 A 300-only scope: what would separate it, and what does not

I searched for a predicate over the 6 documents the rule touches (measured on their own .docx):

| candidate guard | 300 | the five 13 pt others | separates? |
|---|---:|---:|---|
| `w:line > 240` (attempt 89's guard) | yes | yes (all five) | no |
| pitch / (1.215 × size) < 0.85 | 0.755 | 0.896 (341/361/381), **0.769** (375/390) | **no** |
| over-charge `pitch × (1.215×size/12 − 1)` > 10 pt | **38.94** | 4.47, 4.47, 4.47, 3.84, 3.84 | yes, but arbitrary |
| `size ≥ 24 pt` | 26 pt | 13 pt | yes, but a coincidence (agent B reached the same conclusion by a different route: no mechanism-shaped predicate separates 300 from the rest) |

The `pitch/box` ratio is the mechanism-shaped one and it **fails**: 375 and 390 are at 0.769
against 300's 0.755. The only guards that isolate 300 are a size threshold or a magnitude
threshold, and neither is a statement about the mechanism. I would not land one.

### 3.5 The LibreOffice cost of the rule on 300 (measured here)

`soffice --headless` on the three .docx:

| .docx | pages | last text baseline |
|---|---:|---:|
| HEAD | 1 | 769.0 |
| att88 | 1 | 800.6 (source 800.89) |
| att88 + the floor rule on `Rx` | 1 | **764.0** |

LibreOffice honours `w:line` under `exact`, so it lays 23.85 pt instead of its own 59.2 pt: the
whole page below `Rx` rises 36.6 pt and the footer lands 36.9 pt above the source. 300's
LibreOffice verdict already fails only `18_displacement` (46/47, med_dy 35.2), so the failed set
does not grow — and attempt 89's own measurement recorded 300 LO 46/47 → 46/47 — but the LO
displacement on this document gets materially worse in magnitude. That is a real cost and it is
the price of the Google fix.

---

## 4. What I could NOT establish

1. **Why a 1-twip anchor paragraph will not fit in 8.0 pt of page.** The repo's own measured law
   (attempt 76) charges an empty `w:line="1"` paragraph ≈ 1.96 pt, which would fit in 8.0 pt. It
   spilled. I ruled out the obvious explanation by measurement inside this same document: the
   anchored pictures are **not** charged to their paragraph's height — P00 holds a 595 × 46 pt
   anchored banner (`behindDoc`, `wrapNone`, page-relative) and its paragraph still advanced
   13.39 pt. I did not test what the trailing paragraph's height actually is in Google; that needs
   a Google render of a variant, and I could not upload a document of my own (see 3 below). The
   bound that matters is measured instead: HEAD has ≈ 35 pt free there and fits, the fix leaves
   39.2 pt, so the fix clears whatever the threshold is between 8 and 35 pt.
2. **The exact attribution of the 74.60 pt `Rx`→table-2 gap to the last 2 pt.** The three
   components I list sum to ≈ 74.6, but the ascent fraction is not independently measured, so the
   split between "box below baseline" and the rest is DERIVED, not measured. The total, the box
   (62.81) and the empty-spacer term (23.66) are measured.
3. **A corpus-wide Google measurement of the combined arm (attempt 88 + floor rule).** That needs
   the arm's 244 `.docx` published as a release and rendered through `gcheck.py`, and publishing a
   release is a write to the repository, which this task forbids. So the claim "300 becomes 1 page
   with both" is DERIVED from two measured facts (the floor rule removes 31.20 pt on 300; the
   att88 residual at the foot is 31.73 pt; HEAD with 4.5 pt drift is 1 page) plus a build I did
   make, not from a Google render of the combination.
4. **Whether the 5 other 13 pt documents would still be neutral once attempt 88's construct is
   also in.** Attempt 89 measured the floor rule alone at HEAD. I did not measure the combination
   on them.
5. **Whether 312's `59_shape_anchor` loss has a shape-level guard.** I did not investigate 312.
   Attempt 89's own finding says no document-visible guard separated it from the other ten.
6. **The attempt-88 `med_dy` for 300.** It was never stored (the store was restored on revert), so
   the "+28.4" in the finding and the "+28.4" here are the block-top drift I measured, not a
   stored `med_dy`. The post-construct `med_dy` would still be dominated by the table-2 block
   (≈ +63 to +67) — the 50 matched runs are mostly table cells.

---

## 5. Files and how to re-run

* HEAD build of 300: `word/document.xml` sha256 `9b67cc74b0a141fc…ac440160a` (= the stored verdict's
  `docxml`); att88 asset `9ecc5dda8648f3d1…241ee94`; my arm reproduces the att88 hash exactly.
* Google render used for the table: exported from Drive by the same three calls `gcheck.py` uses
  (upload from the release URL → copy as Google Doc → export PDF), Drive files deleted after.
* LibreOffice renders: `soffice --headless --convert-to pdf` on HEAD, att88 and att88-with-`Rx`-
  `lineRule="exact"`.
* No repository file was modified, no commit, no push, no release published; the `p2w-bench` state
  files are untouched. The engine was built and patched only in a scratch copy of the clone.
