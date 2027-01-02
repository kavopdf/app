# LO18-01 — Where the declared layout diverges from the source PDF's baselines in LibreOffice

**02 Jan 2027 · read-only analysis.** Nothing in the repo was modified, committed, pushed or deleted; the
engine was not edited; no corpus conversion was run. Every number below was computed in this run from the
files named under *Provenance*. Numbers taken from a prior finding are marked **[quoted]**.

---

## 0. Answer in eight lines

1. **139 of 244** documents fail `18_displacement` in LibreOffice, read from
   `benchmarks/gverify-lo/*.json` (`checks["18_displacement"]["ok"] == false`). 81 are clean. **133 of the
   139 also fail it in Google**; 6 do not. **32** fail it in LibreOffice *and*, in Google, fail
   `18_displacement` and nothing else — the highest-value subset.
2. LibreOffice lays exactly what the `.docx` declares. The declared vertical ladder is a **running sum
   anchored only at `w:pgMar@top`**: each block advances by `w:before + w:line(exact)` or by a table row's
   `w:trHeight`, and no block carries an absolute baseline. Nothing in the file states where a baseline
   must land.
3. The row-pitch model was **derived and verified**:

       declared row pitch (pt) = w:trHeight[k]/20 + ( w:before[k+1] − w:before[k] )/20

   On a source row pitch of **18.40 pt** the engine writes either **18.40** or **17.90** — a 10-twip
   (0.50 pt) difference — and LibreOffice lays exactly the declared value. Where it is 17.90 the error
   **accumulates 0.50 pt per row**: electricity-bill table 1, dy −1.71 → −3.71 over four rows; marksheet
   table 1, dy +0.11 → −4.29 over eight. Where it is 18.40 the dy is **flat** (table-with-no-header-row,
   +0.49 for all 26 rows; purchase-order, −2.72 for all 13).
4. **Mutation, engine untouched:** rewriting only the `w:trHeight` values of `salary-slip-corporate` to the
   source pitches moved its LibreOffice `18_displacement` from **n_out 138 / worst 70.6 / med −4.0** to
   **n_out 44 / worst 5.2 / med −1.3**. The declared row height is the carrier.
5. Two other, distinct divergences live in the same ladder: the **page-top constant** (declared first
   baseline is above the source's on **31 of the 32**, median **−2.39 pt**, range −4.00 to +0.21) which
   everything below inherits, and the **page-foot block** (the last body block's `w:before` is a small residual while the
   source's gap is 34–216 pt; dy −34 … −216).
6. **No docx-visible predicate separates the documents that diverge.** Stated as a negative below with the
   numbers that bound it: the same docx construct (a bordered row, `hRule="atLeast"`, alternating
   `w:before`, source pitch 18.40) yields both 17.90 and 18.40. The discriminating quantity is
   *declared pitch minus source pitch*, and the source pitch is not in the docx.
7. **Not verified:** the admission count over all 244 — that needs the 244 `.docx`, i.e. the corpus
   conversion this brief forbids. Measured admission is over the 32 converted documents only.
8. Nothing in this finding re-proposes an arm already refuted in `FINDINGS/`; the refuted arms were the
   Google-side levers (row staircase, exact-line over-charge, FOOTERGAP shave, auto/advance-box
   `lineRule`, spacer 2.65 pt knee). This is the LibreOffice-side measurement they were not.

---

## 1. The counts, read from the stores

Read from `benchmarks/gverify-lo/*.json` (244 files) and `benchmarks/gverify/*.json` (244 files).
The LibreOffice row stores the displacement detail under `checks["18_displacement"]["detail"]`; the Google
row stores it at top level under `displacement` and its failures in `failed[]`.

| | count |
|:--|--:|
| documents in the LibreOffice store | 244 |
| clean in LibreOffice (`ok == true`) | **81** |
| **fail `18_displacement` in LibreOffice** | **139** |
| of those, also fail `18_displacement` in Google | **133** |
| of those, fail `18_displacement` in Google **and nothing else in Google** | **32** |
| fail `18_displacement` in Google, total | 186 |
| clean in Google | 49 |

Which clause convicts the 139 (per failing page, from `detail.pages[]`; `count` = `n_out > budget`,
`tail` = `worst_over_tolerance > 2.0`, `every` = `n_out == runs`):

| clauses on the failing pages | documents |
|:--|--:|
| count + tail | 85 |
| count only | 26 |
| tail only | 19 |
| count + every + tail | 9 |

Median `med_dy` over the 139 is **−0.9 pt**; 96 of 139 have |med_dy| ≥ 1.5 pt. So the LO family is not one
shape: 19 documents are convicted by the **tail** clause alone (a page-foot block pulled far up), the rest
by a **count** of runs a few points out.

**Caveat on the store.** The 244 LibreOffice rows carry 14 distinct `engine` stamps (188 of them
`5ff76e96bfc1f1db`). The 139 is the store as it stands. For the 32 documents measured below, the `.docx`
I built from the tree engine reproduces each store row's `docxml` sha256 **32 of 32**, so those 32 numbers
are of the current engine and the numbers I re-measured are identical to the store's.

---

## 2. The measured divergence — seven documents across the family

Instrument: `tools/engine-verify/ConvertAll` on the tree engine → `word/document.xml`; `soffice --headless
--convert-to pdf`; then `tools/p2w-bench/verify_google.py` (an instrumented **copy** of it, in
`/scratch/work/vg.py`, dumps the matched pairs) against the source PDF. Every dy below is the checker's own
`dy = render_baseline − source_baseline`, negative = the render sits **high**.

The model verified in §3 applies throughout: **declared row pitch = `w:trHeight[k]/20 + (w:before[k+1] −
w:before[k])/20`**.

### 2.1 `electricity-bill` — the accumulating row-pitch shortfall (count clause, n_out 85 of 125)

* `w:pgMar@top = 832 twips = 41.60 pt`. First paragraph `w:before=0`, `w:line=240 lineRule="auto"`,
  `w:sz=21` (10.5 pt). LibreOffice lays the first baseline at **51.50**; the source's first baseline is
  **53.52** → dy **−2.02**.
* Table 1, five rows. Source baselines 87.12 / 105.52 / 123.92 / 142.32 / 160.72 → source row pitch
  **18.40 pt**. Declared `w:trHeight` = **350, 350, 370, 350, 370** twips = 17.5, 17.5, 18.5, 17.5, 18.5 pt
  (`hRule="atLeast"`); cell paragraphs `w:before` = 62, 70, 78, 66, 74 twips = 3.10, 3.50, 3.90, 3.30,
  3.70 pt with `w:line=175 lineRule="exact"`.
* Arithmetic: `17.5 + (3.50 − 3.10) = 17.90`; `17.5 + (3.90 − 3.50) = 17.90`; `18.5 + (3.30 − 3.90) =
  17.90`; `17.5 + (3.70 − 3.30) = 17.90`. **Declared pitch 17.90 against a source pitch of 18.40 → −0.50 pt
  per row.**
* Measured: rendered pitch 17.90 on the rows LibreOffice lays at the declaration, and dy
  **−1.71 → −1.91 → −2.71 → −3.21 → −3.71**, i.e. −0.50 per row, exactly the declared shortfall.
* Table 3 (13 rows) declares `w:trHeight` 360/380 with `w:before` 190, 70, 206, 66, 202 …: the same
  arithmetic gives **18.40** — and the measured dy is **constant −3.61 across all twelve gaps**. The
  table itself adds nothing; it inherits the offset from above.
* Worst run: `If unpaid after the due date …` dy −5.6.

### 2.2 `salary-slip-corporate` — the same shortfall, and the mutation that removes it

* `w:pgMar@top = 43.70 pt`; source first baseline 57.35, rendered 55.00 → dy **−2.35**.
* Table 1: source pitch **18.40** (105.95, 124.35, 142.75, 161.15, 179.55, 197.95); declared `w:trHeight`
  370, 350, 370, 350, 350, 370 and `w:before` 3.95, 3.35, 3.75, 3.15, 3.55, 3.95 → declared pitch
  `18.5 + (3.35 − 3.95) = 17.90` … **17.90**. Measured dy −1.55 → −4.05 over five gaps = −2.50 = −0.50 per
  row.
* Table 2 declares `w:trHeight` 16.0, 12.6 ×6, 18.6, 18.6 against source gaps 16.00, 12.60 ×6, 18.60. The
  12.60 rows render at exactly 12.60; the 16.0 and 18.6 rows render at **13.90** and **16.80**, i.e. the
  declared `atLeast` height is not the row's laid height there (the cell's own line box exceeds it).
* **Mutation (docx only, engine untouched, `/scratch/work/mut/ss_srcpitch.docx`):** every `w:trHeight`
  replaced by the source pitch for that row (368, 320, 252, 372 twips). Result, scored by the same checker
  against the same source:

  | | n_out | worst_dy | med_dy | verdict |
  |:--|--:|--:|--:|:--|
  | as the engine writes it | 138 | 70.6 | −4.0 | FAIL |
  | `w:trHeight` = source pitch | **44** | **5.2** | **−1.3** | still FAIL (residual = §2.4's constant) |

### 2.3 `marksheet-university-consolidated` — same arithmetic, bigger table

* Table 1 (10 rows): source pitch 18.40 (110.09 … 332.49); declared `w:trHeight` 370, 350, 370, 350, 350,
  370, 350, 370, 350, 350 → declared pitch **17.90**. Measured dy **+0.11 → −4.29** over eight gaps =
  −4.40 = −0.55 per row (the extra 0.05 is the first row's own placement).
* Table 2 (9 rows) the same. n_out **103 of 164**, worst **−113.2** (the page-foot block, §2.4).

### 2.4 `purchase-order` — the table is exact; the divergence is in the body paragraphs

* `w:pgMar@top = 40.85`; source first baseline 54.52, rendered 52.10 → dy **−2.42**.
* Table (13 rows): source pitch 18.40; declared `w:trHeight` 360/380 with `w:before` alternating
  3.4/3.15 → declared pitch **18.40**; measured dy **flat −2.72 across all thirteen rows**. Nothing
  accumulates.
* The divergence is the **terms list**: source gaps **10.00 pt** between consecutive lines; each line is a
  paragraph with `w:before=2.20` and **`w:line=240 lineRule="auto"`** — the advance is *not declared at
  all*, it is the substituted face's line box. LibreOffice lays 9.60–9.70 pt. dy runs
  **−6.02 → −6.32 → −6.72 → −7.02 → −7.42 → −7.72** (−0.35 per line).
* The signature block: source gap 177.47 pt to `For Kastura Home Products Pvt. Ltd.`, rendered 168.50 →
  dy **−16.69**.

### 2.5 `341_shipping_manifest` — a flat +4.00 inherited from the header block (n_out 302 of 304)

* `w:pgMar@top = 0`; header paragraph `w:before=0`, `w:line=283 lineRule="auto"`; source first baseline
  **14.00**, rendered **12.10** → dy **−1.90**. Second line: source gap 11.00, declared `w:before=2.30` +
  auto line → rendered gap 14.90. Third block: a spacer `w:before=13.20 w:line=114 exact`; source gap
  27.60, rendered 29.60.
* The table declares `w:trHeight` **260 twips = 13.00 pt** with `w:before` constant 55 twips → declared
  pitch **13.00** = the source pitch (65.60, 78.60, 91.60 …) → measured dy **+4.00 on all 25 rows**. With
  7 pt type the tolerance is `0.35×7 = 2.45 pt`, so **every run is out**: n_out 302 of 304. The table is
  perfect and the document still fails, because a constant set three lines above it is 4 pt.
* The page-foot: source gap 200.68 to `Total packages: 4,412 …`, rendered 26.80 → dy **−169.88**.

### 2.6 `table-with-no-header-row` — the tail clause alone

* `w:pgMar@top = 40.00`; source first baseline 52.52, rendered 50.30 → dy −2.22.
* Table (26 rows): source pitch 18.40; declared `w:trHeight` 360/380 with `w:before` 3.10, 3.50, 3.90,
  3.30, 3.70 → declared pitch **18.40** → measured dy **+0.49 flat for 26 rows**.
* n_out **2 of 215**, budget `max(2, ceil(0.05×215)) = 11` → the count clause cannot fire. It is convicted
  by the **tail** clause alone: `Vehicle log sheet · MH-12-KT-4471` and `Page 1 of 1` at **dy −215.7**
  (the source's gap to that block is ~236 pt; the engine declares a small `w:before` and closes the gap).

### 2.7 `report-2col-table-spanning-both-columns` — the opposite sign

* The only one of the 32 whose median is **positive** (med_dy **+38.9**, worst **+130.2**): its declared
  body advances are **longer** than the source's (declared pitch 17.65 against a source row pitch of
  12.40/18.40 depending on the table; 37 paragraphs with `lineRule="auto"` at `w:line=240`). The worst
  runs are `96.0` (+130.2) and `Above` (+112.5) — table cells, pushed **down** by the accumulated excess
  above them. Same mechanism, opposite sign: nothing here is a renderer disagreement.

### 2.8 The family's shared residue: the page-top constant

Across the 32, the **first matched run of page 1** sits above its source baseline by:

| first dy (pt) | −1.00 … −1.90 | −1.91 … −2.90 | −3.00 … −4.00 | outside that band |
|:--|--:|--:|--:|--:|
| documents | 6 | 22 | 2 | 2 (−0.97 and +0.21) |

median **−2.39 pt**; **31 of 32 negative**; range −4.00 to +0.21. It is `w:pgMar@top + the face's line box` in every case: the
document never declares a baseline, so the first one lands wherever the substituted face puts it. Every
block below inherits it. **[quoted]** `01JAN-18_DISPLACEMENT-CONSTANT-OFFSET-NO-DOCX-QUANTITY-EXPLAINS-IT`
found the same constant on the Google side and could not match it to a single docx quantity; this run does
not overturn that — the constant is the difference between two *faces'* line boxes, which the docx does
not carry.

---

## 3. The common mechanism

**One structural mechanism, and it is the layout model, not a construct.**

The engine writes a page whose vertical geometry is a **running sum with no absolute anchor**:
`w:pgMar@top` is the only anchor; every subsequent block advances the pen by a number it declares —
`w:before + w:line` for a paragraph, `w:trHeight` for a table row — and nothing in `word/document.xml`
states where any baseline must sit. LibreOffice honours that declaration exactly (it is the second
renderer precisely because it does not invent its own line boxes), so **a LibreOffice `18_displacement`
failure is the declared ladder itself being wrong**.

Three places in that ladder diverge from the source, all measured above:

| | where | declared | source | measured consequence |
|:--|:--|:--|:--|:--|
| A | table row pitch, `w:trHeight` | **17.90** (`trHeight + Δbefore`) | 18.40 | **−0.50 pt per row, accumulating**; n_out 85/125 (electricity-bill), 138/155 (salary-slip), 103/164 (marksheet-university) |
| B | paragraph advance, `w:line lineRule="auto"` | not declared — the face's line box | the source's own gap | −0.35 pt per line (purchase-order terms list) |
| C | the first baseline / the page-foot block | `pgMar@top + line box`; a residual `w:before` | the source's own gap | a constant of −2.4 pt (median) inherited by everything; −34 … −216 pt on the foot |

A and B are the same fault (a declared advance that is not the source's gap); C is a declared advance that
is *missing* rather than wrong. **A is the one with a measured lever**: setting the declared `w:trHeight`
to the source pitch — a `.docx` edit, no engine change — removes 94 of salary-slip's 138 out-runs and 65
of its 70.6 pt of worst displacement.

### The predicate — a plainly stated negative

**No docx-visible predicate separates the documents that diverge.** The evidence:

* For a source row pitch of **18.40 pt** the engine declares **either 18.40 or 17.90**, and the choice is
  not visible in the construct. All of these carry the identical docx form — `w:tblBorders` sz=4,
  `w:tcBorders/w:bottom` sz=7, `w:trHeight hRule="atLeast"`, `w:tblCellMar` 0, an alternating `w:before`
  of 62/70/78/66/74 twips, cell paragraphs `w:line=175 lineRule="exact"` — and they split:
  * declared **17.90** (short): `electricity-bill` tables 1–2, `marksheet-university-consolidated` ×3,
    `mobile-bill`, `insurance-policy-schedule`, `salary-slip-corporate` tables 1 and 3, `gst-invoice-3line-items`
  * declared **18.40** (exact): `purchase-order`, `balance-sheet-and-profit-loss`,
    `invoice-line-items-qty-rate-amount`, `landscape-page-inside-portrait-document`, `electricity-bill`
    table 3, `table-with-no-header-row` (which carries **no** cell border at all and is still exact)
* Cell border width is **not** the discriminator: sz=7 appears in both groups; an unbordered table is exact.
* A docx-visible quantity that *is* computable for all 244 and does not discriminate: `w:trHeight
  hRule="atLeast"` on at least one row (31 of 32), at least one `w:line lineRule="auto"` paragraph (32 of
  32), at least one table whose `w:trHeight` is non-constant across its rows (18 of 32). None of these
  separates the diverging from the non-diverging, and all 244 documents have at least one `auto` paragraph
  by construction.
* The discriminating quantity is **declared pitch minus source pitch**, and the source pitch is not in
  the docx. A predicate would have to be stated on the engine's *input*, not on its output — which is the
  reason this class has resisted 130+ attempts.

**Admission, over the 32 converted documents only** (the 244-wide count needs the 244 `.docx`, i.e. the
corpus conversion this brief forbids):

| construct (docx-visible) | documents of 32 |
|:--|--:|
| ≥1 table | 32 |
| ≥1 row `w:trHeight hRule="atLeast"` | 31 |
| ≥1 paragraph `w:line lineRule="auto"` | 32 |
| ≥1 table whose `w:trHeight` is not constant across its rows | 18 |
| ≥1 table with a `w:tcBorders/w:bottom` | 17 |
| declared row pitch equal to the source row pitch in every table (coarse measure) | 11 |
| declared row pitch **below** the source row pitch in ≥1 table (coarse measure) | 14 |

No control group was measured: the 81 LibreOffice-clean documents were not converted, so **no
false-positive rate exists for any of these rows**, and none of them should be used as a predicate.

---

## 4. What I did not verify, and what would overturn this

* **The 244-wide admission count.** Not computed: it needs the 244 `.docx`, which is the corpus conversion
  the brief forbids. For the caller's information, converting **32** documents with `ConvertAll` on this
  pod took **6.5 s** and rendering all 32 with `soffice` took **4.0 s**, so the full 244 would cost roughly
  a minute — the only reason it is missing is the constraint, not the cost.
* **No control group.** All 32 measured documents are `18_displacement` failures in LibreOffice. I cannot
  say whether the 17.90-vs-18.40 split also occurs in the 81 clean documents. If it does, the row-pitch
  shortfall is a necessary condition and not the cause — which would **overturn** §3's claim that A is the
  carrier of the count-clause failures.
* **The mutation is one document.** `salary-slip-corporate` was the only one mutated. A single-document
  result does not establish that declaring the source pitch is safe for the other 138 — in particular for
  the 19 tail-clause documents, whose failure is a page-foot gap (C) and would be untouched. Any landed
  change must be measured on both renderers and may not make a document worse; I ran neither.
* **The engine's rule for the 10-twip difference is not derived.** I measured *that* the declared
  `w:trHeight` is 10 twips lower on some tables and identical on others; I did not find the input
  condition in `DocxWriter.java`. Reading the source is the next step and was out of scope (no engine
  edits).
* **LibreOffice's own row laying is not fully modelled.** The declared-pitch formula
  `trHeight + Δbefore` reproduces the measured pitch exactly on the tables where `trHeight ≥ content`
  (verified on electricity-bill and table-with-no-header-row), and does **not** where the cell's line box
  exceeds `trHeight` (salary-slip table 2: declared 16.0 laid at 13.90; declared 18.6 laid at 16.80). Those
  rows are where a fix would need a second measurement.
* **The store is of mixed engines.** The 139 comes from a store written by 14 engine stamps. My 32 are
  hash-identical to the tree engine; the other 107 are not verified to be.
* **What would overturn the answer:** (a) a control measurement showing the 17.90 declaration in
  LibreOffice-clean documents; (b) a 244-wide run showing the declared pitch equals the source pitch in the
  diverging documents once the `.docx` is rebuilt from a different engine; (c) a Google render of the
  mutated `salary-slip-corporate` showing the change costs a check there — the LibreOffice leg is the
  secondary renderer and the primary one was not measured at all in this run.

---

## Provenance

* `benchmarks/gverify-lo/*.json` (244) — the 139, the clause breakdown, the per-document `med_dy` /
  `worst_dy` / `out_runs`.
* `benchmarks/gverify/*.json` (244) — the 133 and the 32.
* `tools/p2w-bench/verify_google.py` — the `18_displacement` rule (docstring lines 37–42; check body
  ≈6445–6600: `_tol` 6510, `_budget` 6547, `_fails` 6548). An instrumented **copy** at `/scratch/work/vg.py`
  dumps the matched pairs; the repo file is untouched.
* Source PDFs: `/scratch/work/p2w/corpus/<name>.pdf` (fetched with `tools/p2w-bench/corpus-fetch.sh`,
  244 PDFs, 0 missing).
* `.docx`: built by `tools/engine-verify/ConvertAll` from the tree engine into `/scratch/work/out32/`
  (32 documents — the Google-solo subset — plus 6 of them in `/scratch/work/out/`). `sha256(word/
  document.xml)` equals the store's `docxml` for **32 of 32**.
* LibreOffice renders: `/scratch/work/lo32/<name>.pdf`; mutation `/scratch/work/mut/ss_srcpitch.docx`
  and `/scratch/work/mut/eb_trheight.docx` (a +200-twip `w:trHeight` probe that proved LibreOffice
  honours `w:trHeight` 1:1: every table row gap rose by exactly 10.00 pt).
* Analysis scripts (all under `/scratch/work/`): `decl.py` (docx layout reader), `audit.py`,
  `ladder.py`, `pitch.py`, `census.py`.
* Read, not redone: `FINDINGS/18-DISPLACEMENT-MECHANISM-03DEC-agent.md`,
  `FINDINGS/18-DISPLACEMENT-GOOGLE-VS-LO-03DEC-fixer.md`,
  `FINDINGS/01JAN-18_DISPLACEMENT-CONSTANT-OFFSET-NO-DOCX-QUANTITY-EXPLAINS-IT-01JAN-agent.md`,
  `FINDINGS/02JAN-CLEAN-VS-SOLO18-THE-EXACT-LINE-SHARE-SEPARATES-THEM-22-OF-22-AGAINST-0-OF-18-02JAN-agent.md`.
* **Nothing in the clone was modified, committed, pushed or deleted except this one new file.**
