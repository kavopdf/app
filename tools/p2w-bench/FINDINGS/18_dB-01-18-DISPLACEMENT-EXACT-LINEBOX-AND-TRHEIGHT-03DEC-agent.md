# `18_displacement` — root cause, OOXML construct, and a patch proposal

**Investigation only. Nothing in the repo was modified, built, deleted or pushed.**
Engine in the tree: `e2e92d44fae74de4`. Population: 21 documents failing `["18_displacement"]` alone +
14 failing `{18_displacement, 59_shape_anchor}` = **35**, read from `benchmarks/gverify/*.json`
(store as of the newest verdict, 03 Dec 2026).

Everything below marked **[measured]** is a number I computed or read out of a real artefact in this
clone. Everything marked **[quoted]** comes from a prior finding in `FINDINGS/` and I name the file.
Where I could not check something I write **not found**.

---

## 0. The answer in five lines

1. The construct is **`<w:spacing w:before="B" w:after="0" w:line="L" w:lineRule="exact"/>` with
   `L < 240`** — an *explicit exact line box shorter than one line of the run*. It is in **100 % of the
   paragraphs** of every document I could open (63/63, 96/96, 95/95, 95/95). **[measured]**
2. Google Docs does not implement `w:lineRule="exact"` the way OOXML specifies. Word and LibreOffice
   advance by `w:before + L/20`; Google charges a box derived from the *face and size*, not from `L`.
   So every point of vertical distance the engine encodes in `w:line` is delivered at a different price
   than it asked, and the error is **per line, so it accumulates down the page**.
3. That is the carrier. But the *delivered share* is not one number, and this is where the class has
   burned 189 attempts: measured on Google, an exact box **larger** than the run's natural line height
   is delivered at **0.223** of its ask **[quoted, 4-arm Google probe]**, while exact boxes **smaller**
   than the natural line height — which is what the flow and cell paragraphs actually use — are
   delivered at **0.95–1.005**, i.e. in full **[measured here, 4 Google-scored documents]**.
4. So: **the evidence does not support one construct explaining all 35.** It supports one construct
   with a *conditional* failure mode, plus at least two other mechanisms on the table-heavy majority.
   The ranked candidates and a discriminating test for each are in §5.
5. The single cheapest decisive test is already compiled into the engine: the system property
   `-Dp2w.lineRule=auto`, which rewrites the same document with `w:line="240" w:lineRule="auto"` and
   moves the remainder into `w:before`. If a document's Google render is unchanged under it, this
   construct is not that document's cause — one build, one render, under ten minutes (§6).

---

## 1. The mechanism, stated as a testable claim

**Claim A (the construct).** Every vertical distance in the produced `.docx` is encoded as the pair
*(gap in `w:before`, box in `w:line` with `w:lineRule="exact"`)*, and `w:line` is written as a
**sub-line box**: `L = min(round(1.38 × size), 13)` twips for flow lines (`DocxWriter.hairlinePt`),
`1..160` twips for cell and spacer boxes. The whole pitch the PDF drew is carried in `w:before`;
`w:line` carries a "hairline" of 0.05–0.65 pt.

**Claim B (why that is a defect in Google and not in Word).** Word and LibreOffice advance a paragraph
by `w:before + L/20` exactly. Google Docs ignores `lineRule="exact"` and charges a box computed from
the run's face and size — the engine's own file states the model as
`w:before + max((L/240) × lineHeight(face, size), 0.069 × size)`
(`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:82-113`). Two consequences follow, and only
the first is measured on Google:

* a box **larger** than the natural line height is delivered short — the gap loses
  `L/20 − natural` per paragraph;
* a box **smaller** than the natural line height is delivered at the floor, `0.069 × size`, not at
  `L/20` — a residue of `0.069 × size − L/20` per line, which is 0.17 pt/line at 12 pt and −2.2 pt/line
  at 7.4 pt in the engine's own calibration.

**Claim C (falsifiable form).** *If* Claim A+B is the cause of `18_displacement` on a document, *then*
changing only the split between `w:before` and `w:line` — keeping `w:before + w:line` constant — must
change that document's Google render by an amount proportional to the accumulated `w:line`, and
changing nothing else must not. **This is directly testable in ten minutes (§6) and it has never been
run on the 35.**

**Claim D (what I measured that constrains it).** On the four shipped, Google-scored documents I can
open, the accumulated `w:line` is **16–31 % of the page's entire vertical distance** — so the construct
has plenty of leverage — yet a least-squares fit of Google's delivered share gives **k = 0.950, 0.974,
0.983, 1.005** (§4). The construct is therefore *delivered in full* on those four, and the 2–12 pt
displacement they carry comes from somewhere else. That is the finding that stops this from being a
one-construct answer.

---

## 2. XML evidence, from named documents

All four `.docx` in this clone are engine output and all four **fail `18_displacement`**:

| document | gverify verdict | med_dy | worst_dy |
|:--|:--|--:|--:|
| `383_api_docs_page` | 6 checks fail, incl. 18 | +2.3 | 5.4 |
| `80_gstin_pan_cin_ifsc_table` | 7 checks fail, incl. 18 | −12.3 | 24.6 |
| `marksheet-subject-left-marks-right` | 18, 46 | −3.2 | 4.8 |
| `payslip-label-left-amount-right` | 18, 46, 53 | −0.4 | 3.0 |

**Caveat, stated plainly: none of these four is in the 21 + 14 population.** The 21 solo documents'
`.docx` are **not in this repository** — `find . -name '*.docx'` returns exactly these four, under
`benchmarks/gverify-stage/`, and their source PDFs are not in the clone either
(`383_api_docs_page.pdf`: **not found**). They are the closest real evidence available offline and they
are all `18_displacement` failures, but they are not the 35. The prior run hit the same wall
(`FINDINGS/18-DISPLACEMENT-13-REACHABLE-...-03DEC-fixer.md`, closing section).

### 2.1 `marksheet-subject-left-marks-right.docx` — the construct in a flow paragraph

`word/document.xml`, first body paragraph, verbatim:

```xml
<w:p><w:pPr><w:tabs><w:tab w:val="left" w:pos="8076"/></w:tabs><w:snapToGrid w:val="0"/>
<w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="1137" w:after="0"
           w:line="13" w:lineRule="exact"/>
<w:ind w:left="1547" w:right="0" w:firstLine="0"/></w:pPr>
<w:r><w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:cs="Arial"/><w:b/>
<w:color w:val="111111"/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr>
<w:t xml:space="preserve">SAVITRIBAI PHULE PUNE UNIVERSITY</w:t></w:r>...
```

`w:before="1137"` = 56.85 pt is the page's top gap; `w:line="13"` = **0.65 pt exact** for a run
declared `w:sz w:val="24"` = **12 pt**. The box is 5 % of the type it must hold. 95 of 95 paragraphs in
this file carry `w:lineRule="exact"`. **[measured]**

### 2.2 The same file, a table row — where the row height comes *from the box*

```xml
<w:tr><w:trPr><w:trHeight w:val="240" w:hRule="atLeast"/><w:cantSplit/></w:trPr>
 <w:tc><w:tcPr><w:tcW w:w="5922" w:type="dxa"/></w:tcPr>
  <w:p><w:pPr><w:pStyle w:val="TableText"/><w:snapToGrid w:val="0"/>
  <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="230" w:after="0"
             w:line="10" w:lineRule="exact"/></w:pPr>
  <w:r>...<w:sz w:val="15"/><w:t xml:space="preserve">Name of candidate</w:t></w:r></w:p></w:tc>
 <w:tc><w:tcPr><w:tcW w:w="4189" w:type="dxa"/></w:tcPr>
  <w:p><w:pPr><w:pStyle w:val="TableText"/><w:snapToGrid w:val="0"/>
  <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="229" w:after="0"
             w:line="11" w:lineRule="exact"/><w:ind w:left="2311"/></w:pPr>
  <w:r>...<w:sz w:val="16"/><w:t xml:space="preserve">KAVITA RAMESH JOSHI</w:t></w:r></w:p></w:tc></w:tr>
```

`w:trHeight w:val="240" w:hRule="atLeast"` = 12.00 pt, and the cell's own box is
`230 + 10 = 240` twips = 12.00 pt. **The declared row height is the exact-line sum, to the twip.**
Measured over all four documents: `trHeight == Σ(w:before + w:line)` in 9/13, **20/20**, 10/20 and
21/21 rows respectively. **[measured]** So a table row's height in Google — which lays a row at its
cell content, not at the declaration (`DocxWriter.java:6974`, and the 03 Dec probe found
`trHeight` 355/360/365 give byte-identical renders) — is *also* controlled by this construct. That is
why every `w:trHeight`-only patch has been inert.

### 2.3 `383_api_docs_page.docx` — the construct at its largest in a cell

```xml
<w:p><w:pPr><w:snapToGrid w:val="0"/>
<w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="210" w:after="0"
           w:line="140" w:lineRule="exact"/></w:pPr>
<w:r><w:rPr><w:rFonts w:ascii="DejaVuSans" .../><w:sz w:val="15"/></w:rPr>
<w:t xml:space="preserve">Filter by zone: ambient, </w:t></w:r></w:p>
```

`w:line="140"` = **7.00 pt exact** holding a 7.5 pt run — 93 % of the type. Note this is *still below*
the run's natural line height (≈ 1.15 × 7.5 = 8.6 pt), which is precisely why it survives (§4).
The largest flow-line boxes in the four documents are 51, 60, 80, 106, 116, 137 twips; the largest cell
boxes 140 and 160 twips. **[measured]**

### 2.4 `80_gstin_pan_cin_ifsc_table.docx` — the page furniture that makes it a *page* problem

```xml
<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>
<w:pgMar w:top="0" w:right="0" w:bottom="0" w:left="0" w:header="0" w:footer="0" w:gutter="0"/>
<w:cols w:space="0"/><w:docGrid w:linePitch="360"/></w:sectPr>
```

Zero margins, and `w:docGrid linePitch="360"` (18 pt) with `w:snapToGrid w:val="0"` on every paragraph —
so the grid cannot quantise anything, and every y in the document is the sum of the paragraphs' own
`before + line`. That sum is the entire page model, which is what makes one construct reachable at all.
**[measured, identical in all four documents]**

### 2.5 The one Google measurement of this construct in isolation (quoted, not mine)

`FINDINGS/18dA18_displacement-01-THE-GAP-LAW-IS-A-LOSS-FIT-28NOV-relay.md` rendered
`403_crossword_puzzle` four ways through Google Docs and exported to PDF. Its spacer paragraph is
`w:before="813" w:line="350"` (58.15 pt asked). The four arms, all Google, scored with the repo's own
`verify_google.py`:

| arm | `w:before` | `w:line` | asked | Google's y for "ACROSS" (source 400.30) | dy |
|:--|--:|--:|--:|--:|--:|
| asis | 40.65 | 17.50 | 58.15 | 390.78 | **−9.52** |
| claimfix | 40.65 | 18.80 | 59.45 | 391.07 | −9.23 |
| line700 | 0 | 35.00 | 35.00 | 354.13 | **−46.17** |
| allbefore | 58.15 | 0.05 | 58.20 | 404.43 | **+4.13** |

Fit: `position = 346.11 + 1.003·before + 0.223·line`, residuals ≤ 0.21 pt. **The same gap, moved from
`w:line` into `w:before`, is delivered 4.5× better** (−9.52 → +4.13 pt). That is the strongest
Google-side evidence in the repo for this construct, and it is a *spacer* — `w:line` 17.5 pt against a
run whose natural line height is ~8 pt.

---

## 3. What the populations actually fail on (this decides which mechanism is even possible)

Read from `benchmarks/gverify/*.json`: **[measured]**

| population | n | page 0 in `bad_pages` | page 0 **only** | no page 0 at all | more than one page |
|:--|--:|--:|--:|--:|--:|
| solo `18_displacement` | 21 | 20 | 19 | 1 | 1 |
| `18` + `59_shape_anchor` | 14 | 13 | 13 | 1 | 0 |
| **total** | **35** | **33** | **32** | **2** | **1** |

**32 of 35 fail on page 0 alone, and 33 of 35 have page 0 in their failing set.** That kills the page-break leg outright for them: Google drops
`w:before` on the first paragraph after a page break (measured slope 0.000, `412_page_labels_roman`,
same finding), and page 0 has no preceding break. `landscape-page-inside-portrait-document` (page 1 only),
`59_landscape_mixed_portrait` (page 1 only) and `legal-pleading-us-01` (pages 0 and 1) are the only three
where the page-top construct can be a contributor, and it is already root-caused and patched
elsewhere (`FINDINGS/GOOGLE-DROPS-THE-PAGE-TOP-GAP-AND-THE-SECTION-MARGIN-RESTORES-IT-03DEC-fixer.md`).

Magnitude of the residual, per document (worst run ÷ its own tolerance):

* **near miss, 1.02–1.26 × tolerance** — `marksheet-university-consolidated` 1.02,
  `72_bank_statement_no_rules_right_amounts` 1.15, `two-tables-stacked-with-no-gap` 1.14,
  `70_magazine_drop_cap_photo_caption` 1.17, `landscape-page-inside-portrait-document` 1.19,
  `gst-invoice-3line-items` 1.26. These need 1–7 runs brought inside a 2.2–2.9 pt tolerance.
* **systematic 2.5–3.5 pt offset** — `74_balance_sheet` 1.52, `table-with-no-header-row` 1.78,
  `eway-bill` 1.86.
* **uniform page-wide 4–9 pt** — `bus-timetable` 2.62, `price-list-2col-dense` 3.38.
* **single outlier run** — `71_invoice` 26.3 pt (8.35 ×), `table-inside-two-column-page` 69.2 pt
  (30.9 ×), `68_journal_wide_table_spanning` −32.6/−35.5. These are a different fault and should be
  left alone until the first group is closed.

---

## 4. What I measured, and the number that constrains the mechanism

I re-implemented the engine's own two layout models in Python over the four shipped `.docx` and solved
for the delivered share **k** of the exact line box that reproduces each document's measured `med_dy`
(`/scratch/work/models.py`). Model: `y(n) = Σ [w:before/20 × 1.003 + k × w:line/20]`, Word's model
being `k = 1`.

| document | Σ`w:line` at median run | Σ`w:before` | line share of page | measured `med_dy` | **fitted k** |
|:--|--:|--:|--:|--:|--:|
| `383_api_docs_page` | 144.2 pt | 515.3 pt | 22 % | +2.3 | **1.005** |
| `80_gstin_pan_cin_ifsc_table` | 287.6 pt | 646.8 pt | 31 % | −12.3 | **0.950** |
| `marksheet-subject-left-marks-right` | 201.7 pt | 690.3 pt | 23 % | −3.2 | **0.974** |
| `payslip-label-left-amount-right` | 176.5 pt | 755.4 pt | 19 % | −0.4 | **0.983** |

Three things follow, and they are the reason this report does not end at "it is the exact line box":

1. **The construct carries 16–31 % of every vertical position in these documents.** It is the right
   place to look and it has ample leverage: a 5 % mis-charge would move a page by 7–26 pt.
2. **It is not mis-charged on these four.** `k = 0.95–1.005`. Under the 0.223 law from §2.5 the same
   model predicts `med_dy` of **−99.1** on `80_gstin`, **−35.5** on `marksheet`, **−23.7** on `payslip`
   and **−35.9** on `383`; the measurements are −12.3, −3.2, −0.4 and +2.3. The 0.223 law over-predicts
   by 3–50× here. **[measured]** The difference between the two populations is the one §1 Claim B names:
   every exact box in these four documents (max 8.00 pt) is **smaller** than its run's natural line
   height (8.05–10.35 pt), whereas `403`'s spacer (17.5 pt against ~8 pt) is more than twice it.
3. **With `k = 1` the model predicts +1.55 to +2.27 pt for all four** — a small, constant
   *positive* (rendered-low) bias, while the measurements spread from +2.3 to −12.3. So on three of the
   four the residual is a near-constant offset of a few points with no drift, and on `80_gstin` there is
   an extra ≈14 pt that is a *block* offset, not a per-line one. That is the same split the 03 Dec run
   reached independently on its six Google renders.

**Honest bottom line: the construct is identified with certainty; the mechanism that displaces these
particular documents is not one thing, and the exact-line charge is measurably *not* it on the four
documents I could check.**

---

## 5. Ranked candidates, with the test that discriminates each

Ranked by how much of the 35 each can explain on the evidence in this clone.

### C1 — the exact line box, *only where it exceeds the run's natural line height* (spacers)

* **Explains:** `403_crossword_puzzle` (−7.7 pt, 27 runs) and, by the engine's own census, the 56
  documents that emit an empty spacer ≥ 6 pt. It **cannot** explain the four table documents in §4.
* **Evidence for:** the 4-arm Google probe (§2.5), delivered share 0.223, same gap 4.5× better in
  `w:before`.
* **Discriminating test (10 min, one document):** take the failing document, list its empty spacer
  paragraphs (`<w:rPr><w:sz w:val="2"/>` with `w:line ≥ 120`), and compare the largest one's
  `w:line/20` against `1.15 × size`. If every spacer's box is **below** its natural line height, C1 is
  refuted for that document without rendering anything. `403` passes this test (17.5 vs ~8);
  `marksheet`, `payslip`, `383` and `80_gstin` fail it (7.0–8.0 vs 8.6–10.4) and are therefore *not*
  C1 documents.

### C2 — the ruled-row border pair: Google lays `w:trHeight + the top/bottom border pair`

* **Explains:** the largest sub-population of the 21 — 14 documents with ruled tables
  (303, 306, 320, 325, 341, 342, `table-with-no-header-row`, `two-tables-stacked-with-no-gap`,
  `landscape-page-inside-portrait`, `marksheet-university-consolidated`, `gst-invoice-3line-items`,
  `eway-bill`, `marksheet-subject-left-marks-right`, `table-inside-two-column-page`) **[quoted,
  `FINDINGS/18-DISPLACEMENT-IS-TWO-CONSTRUCTS-AND-THE-UNRULED-CAP-IS-REFUTED-01DEC-fixer.md`]**.
  The construct is `<w:tcBorders><w:bottom w:val="single" w:sz="3" .../></w:tcBorders>` (0.75 pt pair at
  `sz=3`) on a row whose `w:trHeight` already equals the page pitch — and I verified in
  `marksheet-subject-left-marks-right.docx` that the declaration **is** the pitch to the twip
  (§2.2), with exactly that `w:sz="3"` bottom border. 20 rows × 0.75 pt = **15 pt** of potential drift.
* **Evidence against:** `marksheet-subject` measures `med_dy −3.2`, i.e. text **high**, and an added
  border pair can only push text **down**; and the 03 Dec probe found `w:trHeight` 355/360/365 give
  byte-identical renders on `table-with-no-header-row`, which means the declaration is not being added
  to at all on that document.
* **Discriminating test:** on one ruled failing document, set every horizontal `w:tcBorders` side to
  `w:val="nil"` (the engine already supports per-side ownership via `sideDrawn[]` in
  `DocxWriter.borders()`) and render once. Prediction if C2 is true: the table's lines move **up**
  monotonically by 0.75 pt per row — 15 pt at row 20 on `marksheet-subject`. If the render is
  identical, C2 is dead on that document.

### C3 — the cell rectangles are quantised to whole points before the writer sees them

* **Explains:** the 4 documents of the 13-document Google-carried set where the drift was measured at
  +0.08 to +0.19 pt/row (`table-with-no-header-row` +0.190, `two-tables-stacked` +0.165,
  `price-list` +0.143, `bus-timetable` +0.082) **[quoted, 03 Dec fixer finding]**, and by the same code
  path the column pitches behind `60_text_column_right_edge`.
* **Root cause named in the tree:** `PdfToWord.java:7859` `keyX(pt)/keyY(pt)` decode the rounded
  `pointKey` and `7873` builds the cell rectangle from them, so `rowEdge`/`colX` read whole points.
  The slot means still hold the true edges.
* **Discriminating test:** on one document, dump `rowEdge[r+1] − rowEdge[r]` for the table and compare
  against the source PDF's own rule/baseline pitches (PyMuPDF, no Google needed). If the edges alternate
  18.0/19.0 where the page draws a uniform 18.40, C3 is confirmed and the construct in the `.docx` is
  merely its symptom — `w:trHeight` will carry the alternation and no declaration can remove it.

### C4 — per-paragraph quantisation of `w:before + w:line` by Google

* **Explains:** the near-miss group's uniform 2.5–3.5 pt offset and the constant ≈ +1.6 to +2.3 pt
  intercept my model produces with `k = 1` on all four documents.
* **Not an OOXML construct at all** — it is a renderer property, so no engine change reaches it
  directly; only the number of paragraphs a page is cut into does.
* **Discriminating test:** one document, one render, read the per-line dy out of the exported PDF
  (`dy.py`) and check whether the residual is a sawtooth with period one paragraph. My model's `k = 1`
  intercept (+1.55 … +2.27 pt on all four) is that candidate's fingerprint; a flat offset with no
  sawtooth refutes it.

---

## 6. The patch proposal

**File:** `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`
**Functions:** `spacing(int beforeTw, int lineTw, float size, boolean auto, boolean pageFirst)` at
line **155** (the only place the element is emitted); `hairlinePt(float size)` at line **4119** (the
value that is emitted); `SPACER_SPEND_FRAC` at line **57** (the 0.70 split the spacer path uses).

**The change — one transform, applied in `spacing()`, to every exact-mode paragraph:**

```java
// today (line 157-159)
return "<w:spacing w:beforeAutospacing=\"0\" w:afterAutospacing=\"0\" w:before=\""
        + beforeTw + "\" w:after=\"0\" w:line=\"" + lineTw
        + "\" w:lineRule=\"exact\"/>";

// proposed: keep the sum, move the box into the gap Google honours 1:1
int movedTw = Math.max(0, lineTw - 1);          // leave a 1-twip hairline, keep before+line invariant
return "<w:spacing w:beforeAutospacing=\"0\" w:afterAutospacing=\"0\" w:before=\""
        + (beforeTw + movedTw) + "\" w:after=\"0\" w:line=\"1\" w:lineRule=\"exact\"/>";
```

`beforeTw + lineTw` is preserved **to the twip**, so `resync()` (line 4224), `fitPage()` (line 610),
the page budget and `ctx.flowBoxPt` all keep their accounting — the patch changes the *carrier*, not the
placement, exactly as the existing `auto` mode already does at line 161-174. It is the shape the
`allbefore` arm measured on Google (+4.13 vs −9.52 pt, §2.5) and it is already reachable as an
experiment: **`-Dp2w.lineRule=auto`** converts flow *and* cells to `w:line="240" w:lineRule="auto"` with
the remainder in `w:before`; `autoflow` does flow only. Both exist at HEAD and neither has been scored
on the 35.

**Do not** touch `w:trHeight` alone: six arms were measured on Google on 03 Dec and every uniform
declaration was 4–7× worse in `n_out` than the alternating one. If C2 is true the border pair, not the
height, is the lever.

---

## 7. What the patch would predictably move

Three predictions, in decreasing confidence. The first is measured, the rest are model outputs and are
labelled as such.

1. **Measured (403_crossword_puzzle, Google, same-gap A/B):** the gap moves from −9.52 pt to +4.13 pt,
   i.e. **+13.65 pt**, and `med_dy` from −7.7 to **+3.1**. The document **still fails** `18_displacement`
   — the whole gap error was removed and the per-line drift remained. Any run that lands this patch must
   expect that outcome on spacer documents and not read it as failure of the patch.
2. **Model, per document (from the k-fit in §4):** the shift is `(1 − k) × Σw:line`, in the direction
   that takes every document to the same small positive offset:

   | document | fitted k | Σ`w:line` at median run | predicted shift | `med_dy` today → predicted |
   |:--|--:|--:|--:|--:|
   | `80_gstin_pan_cin_ifsc_table` | 0.950 | 287.6 pt | **+14.4 pt** | −12.3 → ≈ +2.1 |
   | `marksheet-subject-left-marks-right` | 0.974 | 201.7 pt | **+5.3 pt** | −3.2 → ≈ +2.1 |
   | `payslip-label-left-amount-right` | 0.983 | 176.5 pt | **+3.0 pt** | −0.4 → ≈ +2.6 |
   | `383_api_docs_page` | 1.005 | 144.2 pt | **−0.7 pt** | +2.3 → ≈ +1.6 |

   Read the last column: the patch does not remove the offset, it **makes it uniform**. A uniform
   +2 pt is inside `clamp(0.35·size, 1.5, 4.5)` for most runs but the near-miss documents sit at
   1.02–1.26 × tolerance, so a uniform +2 pt would push `marksheet-university-consolidated`,
   `two-tables-stacked-with-no-gap` and `72_bank_statement` **the wrong way** if they are already low.
   **This is the prediction to test before landing, and it is why §6 says run the `auto` arm first.**
3. **Reach:** the transform touches every paragraph, so it is corpus-wide by construction. The engine's
   own census says 56 of 61 spacer-emitting documents have a spacer ≥ 6 pt and are the ones that can
   change; documents whose largest spacer is < 6 pt are byte-identical by the existing floor. Expect
   movement on all 35 and a possible regression on the 13 spacer documents that currently pass — the
   at-risk set named in `FINDINGS/18dA18-...-28NOV-relay.md` §5.

---

## 8. How a fixer refutes this claim in one document in under ten minutes

**Take `marksheet-university-consolidated`** — one of the 21, one check from CLEAN, `med_dy −0.6`,
`worst 2.56`, needs 7 of its 16 out-of-tolerance runs brought inside.

1. Convert it twice, once with the engine as it stands and once with
   `-Dp2w.lineRule=autoflow` (the flag is already in `DocxWriter.lineMode()`, line 139-145; no code
   change, no patch, no commit). The two `.docx` differ **only** in the `w:line`/`w:before` split.
2. Upload both to Google Docs, export both to PDF, score both with
   `python3 tools/p2w-bench/verify_google.py` against the corpus source.
3. Read one number: the difference in `med_dy` and `n_out`.

**Refutation rule, written before the run:**

* **Claim alive** if the `autoflow` render's per-line dy changes by more than 0.5 pt anywhere on the
  page, and the change is in the direction of the accumulated `w:line` — i.e. `med_dy` moves down
  (towards +) on a document whose cells carry `w:line ≥ 100`. Then the exact box *is* the carrier and
  §6's transform is the fix.
* **Claim refuted** if the two renders are identical to a tenth of a point — the exact signature the
  01 Dec `cellPlaced` patch produced on six documents ("identical to the tenth of a point, on every one
  of the 663 matched runs"). Then `w:line` is delivered 1:1 on this document and the residual is C3
  (whole-point cell rectangles) or C4 (per-paragraph quantisation), and the fix is in
  `PdfToWord.java:7873`, not in `DocxWriter.spacing()`.
* **Claim partly alive** if `n_out` falls but `worst_pt` does not — that is the spacer/pitch mix and it
  means the document needs both halves, which is the state the 03 Dec run reached from the other
  direction.

Cost: 2 conversions (~1 min), 4 Drive calls, 2 verifier runs. Under ten minutes, no corpus pass, no
build of the whole corpus, and it settles the one question the 189 previous attempts never asked
directly: **does the `w:before`/`w:line` split move this document's Google render at all?**

---

## 9. What is not established

* **No `.docx` for any of the 21 + 14 documents exists in this repository** — only the four under
  `benchmarks/gverify-stage/`, none of which is in the population, and none of whose source PDFs are in
  the clone. Every claim about the 35 in §3 and §5 is read from `benchmarks/gverify/*.json` and from
  prior findings, not from their XML. **Not found**, and it is the single biggest gap in this report.
* The delivered share of an exact box **above** the natural line height is measured once (0.223, one
  document, four arms). The share **below** it is fitted at 0.95–1.005 on four documents. The boundary
  between the two regimes — `L/20` versus `1.15 × size`, or versus `(L/240) × lineHeight` — is
  **not measured**; §6's `autoflow` arm is the cheapest way to measure it.
* No Java toolchain or `libs/*.aar` is present in this sandbox (`which java` empty; `app/libs`
  absent), so no engine build, no fresh `.docx`, and no corpus conversion was possible here. Every
  measurement above is arithmetic over XML that was already in the tree.
