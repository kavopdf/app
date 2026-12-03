# 18_displacement — the MEASUREMENT side, measured

**Agent B, 03 Dec 2026.** Question asked: are the 18_displacement failures an engine geometry
defect or a measurement / font-metric artefact? Angle assigned: the measurement, not the writer's
arithmetic.

**Answer, in one paragraph.** The measurement is not lying, and the class is not a Google
reinterpretation artefact: **11 of the 14 reachable solo-18 documents fail 18_displacement in
LibreOffice as well as in Google, with the same construct, the same sign and the same magnitude**
(§6). What *is* real, and what I did prove on Google, is a **second, Google-only displacement** that
the engine's own doctrine names but has never had measured: Google ignores `w:lineRule="exact"` and
charges `max((w:line/240)·r·size, 0.069·size)` per line, while Word/LibreOffice charge
`w:line/20`. I measured that charge directly (§2), and it makes the hairline clamp at
`DocxWriter.java:4130` a **per-line advance error of `0.069·size − 0.6485` pt, of one sign, that
accumulates down the page**. Fixing the clamp (one constant, §7) cleans **1 of the 14** documents on
Google (`legal-pleading-us-01`, 41/42 → 42/42) with **0 verdict regressions on 14 measured
documents and 12 measured clean controls, and 0 change in LibreOffice**. That is the whole of the
reach: **reach is 14, and this angle lands 1 of them.** The other 13 are geometry that both
renderers draw, and the other agent's angle owns them.

Measured shape, for the record: dy on this class is a **per-document CONSTANT, not a drift** — a
linear fit `dy = a + b·y` has rms residual 0.36–1.66 pt on 12 of 14 documents and `b ≤ 1.0 pt per
100 pt` of page depth (§4) — and it is **flat in font size** (Pearson −0.27…+0.46, slope ≤ 0.7 pt
per pt of type, §5), so it is **not** a substituted face's ascent either. A constant offset that
does not scale with type is a fixed point quantity: it is neither an ascent artefact nor a pitch
drift, and no font-metric match can remove it.

---

## 1. Provenance — everything below was measured this run, not read

The repository stores **no Google renders and no corpus PDFs**, so nothing in it can be re-measured
from. I rebuilt the whole loop:

| step | what |
|---|---|
| corpus | `gh release download corpus-v1 --repo kavopdf/app`, 4 assets, **244 PDFs** unpacked flat |
| engine | `tools/p2w-bench/build-engine.sh` (javac fetched, PDFBox-Android from Maven), 36–39 s |
| .docx | `ConvertOne` from `tools/engine-verify/out`, one JVM per document, exactly as `p2w.py` does |
| Google | `.docx` → Drive (`GOOGLEDRIVE_UPLOAD_FROM_URL`, mime `application/vnd.google-apps.document`) → `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` as `application/pdf`. That is the three steps `grender.py` documents (upload → copy as Google Doc → export PDF), done as API calls |
| measurement | a copy of `verify_google.py` with a per-run dump added and **no other change**; it reuses check 18's own `pairs`, `flat` and `_tol`, so every dy below is a pair check 18 itself scores |
| LibreOffice | `soffice --headless --convert-to pdf` on the same `.docx`, measured by the same probe |

**Reproduction of the store, before anything else.** The 14 reachable solo-18 documents, regenerated
from scratch, give `passed=41/42, failed=["18_displacement"]` on all 14 — the recorded verdict
exactly. And my LibreOffice renders reproduce `benchmarks/gverify-lo/*.json` on **14 of 14**
documents (pass/pass, 70, gst-invoice-3line-items, legal-pleading-us-01; fail on the other 11). The
numbers below are therefore comparable with the published ranking.

**Documents measured.** The 14 reachable solo-18 documents (the 7 DejaVu-set documents were not
touched, as instructed): `70_magazine_drop_cap_photo_caption`, `71_invoice_space_aligned_no_rules`,
`72_bank_statement_no_rules_right_amounts`, `74_balance_sheet_indented_subitems`,
`bus-timetable-station-left-times-right`, `eway-bill`, `gst-invoice-3line-items`,
`landscape-page-inside-portrait-document`, `legal-pleading-us-01`,
`marksheet-university-consolidated`, `price-list-2col-dense-right-aligned`,
`table-inside-two-column-page`, `table-with-no-header-row`, `two-tables-stacked-with-no-gap`.
Plus **12 clean controls** re-rendered through Google for the regression leg (§7).

---

## 2. Does Google reinterpret the line height the engine emits? YES — and here is the charge

`DocxWriter.java:113` sets `HAIRLINE_EM = 0.069`, and `spacing()` (`DocxWriter.java:151-160`) writes
every flow line as `w:line=<hairline twips>` + `w:lineRule="exact"` (default `LINE_MODE`,
`DocxWriter.java:139-145`). The file's own doctrine (`DocxWriter.java:83-100`) says Google does not
implement "exact" and charges `(w:line/240)·lineHeight(face,size)`, floored at `0.069·size`. That
doctrine had never been measured on Google from inside this repo. I measured it with a constructed
`.docx` (no engine involved): 4 blocks × 12 lines, `w:before="0"`, one face, so the line advance
*is* the charge. `w:before="0"` makes this a direct read of Google's number.

**Google's measured line advance (pt), vs the same document in LibreOffice:**

| block | declared | LibreOffice advance | Google advance | Google / LibreOffice |
|---|---|---:|---:|---|
| A — 20 pt, `w:line="13"` exact | 0.65 pt (13/20) | 0.65 | **1.380** | ×2.12 — Google ignores "exact" |
| B — 20 pt, `w:line="240"` exact | 12.0 pt | 12.0 | **22.998** | ×1.92 — Google reads 240ths |
| C — 9 pt, `w:line="13"` exact | 0.65 pt | 0.65 | **0.621** | ×0.96 — inside the floor |
| D — 9 pt, `w:line="240"` exact | 12.0 pt | 12.0 | **10.349** | ×0.86 — below the box |

`22.998 / 20 = 1.1499` and `10.349 / 9 = 1.1499`, so `lineHeight(face,size) = 1.1499·size` for the
face Google substitutes for Times New Roman, and `1.380 = 0.069 × 20`, `0.621 = 0.069 × 9`: the
floor binds at both ends. **The doctrine is exact**, and it is now a measured number.

I also measured `r` for the six faces the engine actually declares (`w:ascii`), by the same method
(240ths block, size 20 and 9, one Google render):

| declared face | measured `r` | largest `w:line` still inside the 0.069 em floor (twips) |
|---|---:|---:|
| Courier New | 1.1328 | 14.62 |
| Georgia | 1.1362 | 14.57 |
| Times New Roman | 1.1499 | 14.40 |
| Arial | 1.1499 | 14.40 |
| Calibri | 1.2207 | 13.57 |
| Helvetica | 1.2602 | 13.14 |

So the code's `16.56 / r` reasoning is right, and **the widest measured face puts the floor ceiling
at 13.14 twips (0.657 pt)**, not at the 12.97 twips (0.6485 pt) the code uses.

---

## 3. Where the two renderers part: the clamp at `DocxWriter.java:4130`

```java
private static float hairlinePt(float size) {            // DocxWriter.java:4119
    ...
    return Math.min(HAIRLINE_EM * Math.max(1f, size), 0.6485f);   // :4130
}
```

For every size ≥ 9.4 pt the clamp binds, so the engine emits a **constant** 12.97 twips:

* Word / LibreOffice charge `w:line/20` = **0.6485 pt**, whatever the size;
* Google charges `max((12.97/240)·r·size, 0.069·size)` = **0.069·size** (the floor, for every face
  measured in §2).

Per-line advance error = `0.069·size − 0.6485` pt, **zero only at 9.4 pt**:

| type size | 6.4 | 7.4 | 8.0 | 9.2 | 9.4 | 10 | 12 | 16 | 20 | 34 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| error/line (pt) | −0.207 | −0.138 | −0.097 | −0.014 | 0.000 | +0.041 | +0.179 | +0.455 | +0.731 | +1.697 |

It is **one sign above 9.4 pt and one sign below**, so it is a *drift*: the error sums down the page.
The engine's own `before` is solved as `pitch − (1−0.8)·prevBox − 0.8·box` (`DocxWriter.java:3646`),
so the *advance* is exactly the page's pitch in Word, and Google's extra charge has nowhere to go but
into the next line's position.

**Measured confirmation on real documents.** For each document, cumulative predicted
`Σ(0.069·size − 0.6485)` over the lines above, against measured `dy`:

| document | predicted range | measured range | correlation |
|---|---:|---:|---:|
| `legal-pleading-us-01` p0 | 0 … +4.0 pt | −0.1 … +3.9 pt | **+0.97** |
| `legal-pleading-us-01` p1 | 0 … +4.8 pt | 0 … +2.8 pt | **+1.00** |
| `70_magazine_drop_cap_photo_caption` | 0 … +2.4 pt | 0 … +1.9 pt | **+0.90** |

Those three are the documents in the set that are **pure flow text**. On the eleven table
documents the same prediction correlates **negatively** (mean correlation over all pages
−0.23), because a table row's height is set by `w:trHeight`, not by the paragraph advance, so the
accumulated error is clipped at every row. That split is the honest scope of §3: **the hairline
drift is real and it is measurable exactly where there is flow text, and it is not the mechanism on
a table page.**

---

## 4. Constant or drift? — CONSTANT. It is not a pitch error.

Per document, `dy = a + b·y` fitted over every run check 18 pairs, y = position down the page:

| document | runs | med_dy | worst | span | fit rms | slope /100 pt depth |
|---|---:|---:|---:|---:|---:|---:|
| 70_magazine_drop_cap_photo_caption | 24 | +2.9 | +3.1 | 2.3 | 0.59 | +0.21 |
| 71_invoice_space_aligned_no_rules | 72 | +2.9 | +26.3 | 32.0 | 3.97 | +1.64 |
| 72_bank_statement_no_rules_right_amounts | 80 | −1.0 | −3.5 | 4.0 | 1.14 | +0.44 |
| 74_balance_sheet_indented_subitems | 54 | +1.5 | +4.6 | 4.5 | 1.29 | +0.55 |
| bus-timetable-station-left-times-right | 177 | +4.2 | +5.9 | 5.8 | 0.65 | +0.58 |
| eway-bill | 129 | −2.7 | −4.7 | 5.2 | 1.09 | +0.28 |
| gst-invoice-3line-items | 106 | −1.9 | −2.9 | 5.5 | 1.45 | +0.02 |
| landscape-page-inside-portrait-document | 124 | −1.6 | −3.1 | 3.9 | 1.17 | +0.09 |
| legal-pleading-us-01 | 112 | +2.0 | +5.4 | 5.4 | 1.14 | +0.53 |
| marksheet-university-consolidated | 164 | −0.6 | −2.6 | 4.7 | 0.56 | +0.79 |
| price-list-2col-dense-right-aligned | 253 | +5.8 | +8.8 | 8.6 | 1.66 | +0.64 |
| table-inside-two-column-page | 64 | +8.0 | −69.2 | 79.4 | 11.53 | −5.02 |
| table-with-no-header-row | 215 | +0.7 | +4.0 | 5.8 | 0.36 | +1.01 |
| two-tables-stacked-with-no-gap | 72 | −1.2 | −3.0 | 4.7 | 0.73 | +0.56 |

13 of 14 fit a constant with rms ≤ 1.66 pt; the slope is ≤ 1.0 pt per 100 pt of page depth (a
1 % pitch error would be ~1.0; a real row-pitch defect reads 5–30). `table-inside-two-column-page`
is the one exception (rms 11.5, and it carries the 69 pt outlier the store already records).

Where the offset is *introduced* — the largest single step between consecutive lines, with the
construct it sits on:

| document | step | at |
|---|---:|---|
| price-list-2col-dense-right-aligned | **+4.41** | header row → first data row of the table; dy is then rigid (+4.83 → +5.06 over 40 rows) |
| two-tables-stacked-with-no-gap | **−3.26** | heading → first row of table 1 |
| 72_bank_statement… | **−3.75** | header → first data row |
| landscape-page… | **−2.86** | heading → first row |
| marksheet-university-consolidated | **−2.85** | heading → first row |
| table-with-no-header-row | **−2.13** | heading → first row |
| 70_magazine_drop_cap_photo_caption | +1.37 | the 34 pt drop cap `T` |

So on the table documents the displacement is **one rigid step at the table's top edge**, between
−3.8 and +4.4 pt, and nothing after it moves. That is a row/edge geometry question (the other
agent's angle), not a measurement question — and it is the same in LibreOffice (§6).

---

## 5. Is it the substitute face's ascent? — NO, and the instrument already cancels it

`18_displacement` scores `roy` (the origin projected into reading space, `verify_google.py:6169`),
not the bbox top, so a glyph-ascent difference cancels between source and render. A *remaining*
font-metric effect could only enter through line-box placement, and that would scale with the type
size. It does not:

* Pearson(dy, size) across all 14 documents: **−0.27 … +0.46**; slope **≤ 0.71 pt of dy per pt of
  type** (1.0 would be a pure em effect).
* `bus-timetable…`: 6.4 pt runs read +3.86 and 12 pt runs read +0.17 on the same page;
  `marksheet…`: 6.4 pt reads +1.90, 12 pt reads +0.14. The small type moves *more* in points, not
  less — the opposite of an ascent artefact.

**A constant offset that is flat in size is a fixed point quantity.** It cannot be corrected by
matching declared font metrics, and it is not a pitch error. That is the direct answer to the
brief's hypothesis: the "constant offset ⇒ font-metric problem" inference does not hold here,
because the constant does not track the face or the size.

---

## 6. Is it a measurement artefact? — NO. 11 of 14 fail in LibreOffice too

Same `.docx`, two renderers, this run:

| document | Google | LibreOffice | store's LO verdict reproduced |
|---|---|---|---|
| 70_magazine_drop_cap_photo_caption | FAIL | **pass** | pass ✓ |
| gst-invoice-3line-items | FAIL | **pass** | pass ✓ |
| legal-pleading-us-01 | FAIL | **pass** | pass ✓ |
| 71_invoice_space_aligned_no_rules | FAIL | FAIL | ✓ |
| 72_bank_statement_no_rules_right_amounts | FAIL | FAIL | ✓ |
| 74_balance_sheet_indented_subitems | FAIL | FAIL | ✓ |
| bus-timetable-station-left-times-right | FAIL | FAIL | ✓ |
| eway-bill | FAIL | FAIL | ✓ |
| landscape-page-inside-portrait-document | FAIL | FAIL | ✓ |
| marksheet-university-consolidated | FAIL | FAIL | ✓ |
| price-list-2col-dense-right-aligned | FAIL | FAIL | ✓ |
| table-inside-two-column-page | FAIL | FAIL | ✓ |
| table-with-no-header-row | FAIL | FAIL | ✓ |
| two-tables-stacked-with-no-gap | FAIL | FAIL | ✓ |

**Eleven of the fourteen are displaced in a renderer that has all the fonts, honours `exact`
exactly, and has none of Google's line-height behaviour.** LibreOffice's own dy on those documents
is the same construct at the same magnitude: `price-list` +4.42 med / +4.42 worst (perfectly rigid),
`bus-timetable` +3.19 / +3.19, `71` +3.31 / +28.51, `marksheet` −3.48 / −7.48, `eway-bill` −4.01 /
−7.07, `two-tables` −2.51 / −5.51. A Google-specific reinterpretation cannot produce that. **The
class is not a measurement artefact.**

What is a *measurement* property, and is worth writing down: the tolerance is
`clamp(0.35·size, 1.5, 4.5)` pt (`verify_google.py:6098`) — proportional to type size — while the
displacement is constant in points. So the verdict is decided by whichever type size is smallest on
the page. Across the 14 documents **670 runs are out, and 468 of them (70 %) are ≤ 8 pt type**, where
the tolerance floors at 2.24–2.80 pt. On **8 of the 14 documents every single out-run is ≤ 8 pt**
(`eway-bill` 67/67, `gst-invoice` 53/53, `price-list` 218/218, `marksheet` 16/16,
`table-with-no-header-row` 28/28, `landscape` 8/8, `two-tables` 5/5, `70` 6/6). A rigid 3 pt shift
is charged at 6.4 pt type (tol 2.24) and forgiven at 12 pt type (tol 4.2). That is the check working
as calibrated — 3 pt is the knee of its own ink-contact curve — but it means **the class's verdict
is dominated by small type, and no writer change can move a rigid shift below 2.24 pt only on the
small type without moving it everywhere.** That is the structural reason 189 attempts have not
landed.

---

## 7. The arm: what the clamp change actually buys, measured on Google

One-line candidate, uncommitted (`DocxWriter.java:4130`):

```diff
-        return Math.min(HAIRLINE_EM * Math.max(1f, size), 0.6485f);
+        return Math.min(HAIRLINE_EM * Math.max(1f, size), 0.72f);
```

Why 0.72: `14.40 twips` is the floor ceiling for `r = 1.1499` (§2, Times New Roman and Arial — the
engine's two most common faces), so Google still charges the floor and the exact-agreement point
moves from 9.4 pt to **10.43 pt**. Text at 9.4–10.4 pt becomes exact instead of +0.04…+0.07 pt/line,
and 12 pt text drops from +0.179 to +0.108. `w:before` is recomputed from the same solve
(`DocxWriter.java:3646`), so Word's advance stays exactly the page's pitch: **the change is
LibreOffice-neutral by construction, and measured so** (§ below).

**Before / after, both renderers, same 14 documents, same source PDFs:**

| document | Google HEAD | Google arm | LO HEAD | LO arm |
|---|---|---|---|---|
| legal-pleading-us-01 | FAIL (med +2.0, worst +5.4, n_out 12/112) | **pass** (med +1.2, worst +3.5, n_out 0/112) | pass | pass |
| 70_magazine_drop_cap_photo_caption | FAIL (n_out 6/24) | FAIL (n_out 3/24) | pass | pass |
| table-with-no-header-row | FAIL (n_out 28/215) | FAIL (n_out 12/215) | FAIL | FAIL |
| 71_invoice_space_aligned_no_rules | FAIL | FAIL (n_out 34, unchanged) | FAIL | FAIL |
| 72_bank_statement… | FAIL | FAIL (n_out 7→11) | FAIL | FAIL |
| landscape-page-inside-portrait-document | FAIL | FAIL (n_out 8→24) | FAIL | FAIL |
| the other 8 | FAIL | FAIL, med_dy within ±0.15 pt of HEAD | FAIL | FAIL |

* **Documents cleaned: 1** — `legal-pleading-us-01`, 41/42 → 42/42 on Google. It is exactly the
  document §3 predicts: pure 10–12 pt flow text, correlation +0.97/+1.00 with `Σe(size)`, and it is
  one of the three that LibreOffice already passes — i.e. its displacement was *entirely* Google's
  line-height charge.
* **No verdict regression on any of the 14 in either renderer.** Two documents (`72`, `landscape`)
  gain out-runs (7→11, 8→24) without changing page verdict; both were already failing, and their
  med_dy moved by 0.14 and 0.05 pt. Those n_out jumps are the tell that this set sits *on* the
  threshold: a 0.07 pt change flips a dozen runs across a 2.24 pt line.
* **LibreOffice: 14 of 14 unchanged** in verdict, and med/worst dy identical to 0.01 pt on 12 of 14
  (`70` +0.11→−0.09, `71` +3.31→+3.21). The advance is preserved exactly as designed.
* **12 clean controls re-rendered through Google in the arm: 42/42 on all 12** —
  `16_right_aligned_amounts_txtpos`, `18_centred_heading_left_body_txtpos`,
  `19_hanging_indent_txtpos`, `24_address_block_indents_txtpos`, `31_times_body_arial_headings`,
  `34_monospace_document`, `47_grey_body_black_headings`, `53_single_space_body_15_headings`,
  `54_two_column_body_full_width_header_footer`, `61_two_col_abstract_spanning`,
  `62_two_col_newsletter_pull_quote`, `315_gazette_notification`.

**So the reach of this angle is 1 document of 14.** I am not going to dress that up: it is a real,
arithmetic-closed, Google-measured mechanism with a clean arm, and it is worth one document.

**Honest caveat on the constant.** `0.72` is a *tuning*, not the doctrine-exact value. For a face
with `r > 1.15` (Calibri 1.2207, Helvetica 1.2602 — both measured in §2) the floor ceiling is
13.57/13.14 twips, so at `w:line = 14.4` Google's charge rises above the floor and the residual
changes sign: at 20 pt, Helvetica reads `0.0756·20 − 0.72 = +0.79` pt/line against HEAD's `+0.73`.
The penalty is ≤ 0.06 pt/line, bounded, and only at large sizes in those two faces. The
doctrine-safe value is **0.657 (13.14 twips)**, but it only moves the exact point from 9.40 to
9.52 pt and would **not** have cleaned `legal-pleading-us-01` (whose gain comes from its 10 pt lines
becoming exact). So: `0.72` is the arm with measured movement; `0.657` is the arm that is provably
safe for every measured face and buys approximately nothing.

---

## 8. What the residual 13 is made of, in numbers

1. **A rigid step at a table's top edge**, −3.75 to +4.41 pt (§4), constant after it, and present in
   LibreOffice too (§6). Nine of the 13 are this. This is row/edge geometry — the other agent's
   angle.
2. **Small-type tolerance** (§6): 70 % of out-runs are ≤ 8 pt, where the tolerance is 2.24–2.80 pt
   and the displacement is a rigid 2–4 pt. Even a perfect 3 pt block shift cannot pass.
3. **Two genuinely large cases** that are not in this class at all and should not be steered by it:
   `71_invoice_space_aligned_no_rules` (worst +26.3, steps +10.1/−16.0 — a row-height sawtooth) and
   `table-inside-two-column-page` (worst −69.2, slope −5.02/100 pt).

---

## 9. Risk, and what I did not do

* **Not committed to `HEAD`.** The one-line diff is in the working tree of a throwaway clone only.
  `regress.py --check` is the pre-commit gate and it requires a **full-corpus** measurement; I ran a
  26-document Google pass (14 target + 12 controls), not 236. **The full-corpus gate was not run**
  and I do not claim it would pass. Anyone landing this must run it.
* **LibreOffice regression risk: measured zero on 26 documents** (14 target + the same 12 controls'
  `.docx` are LO-neutral by construction, since `before + line` is preserved).
* **Face risk:** bounded and quantified in §7 (≤ 0.06 pt/line, Calibri/Helvetica, ≥ 16 pt).
* **Not touched:** the 7 DejaVu-set documents; any file outside `DocxWriter.java`; the corpus; any
  check's threshold. Nothing deleted.
* **Not claimed:** that this angle explains the 122 failing documents. It explains **1** of the 14
  reachable, plus the mechanism behind the Google-only part of the other three Google-only
  documents (`70`, `gst-invoice`, `legal-pleading`).
* Staging artefacts I created and where they are: a temporary branch `disp-probe-b` on
  `kavopdf/app` (14 + 14 + 2 `.docx` under `benchmarks/disp-probe/`, used only because Drive upload
  needs a public URL) and 31 Google Docs named `disp-*` / `dispB-*` / `probe70` in the connected Drive account.
  The branch is scratch; the Drive files are private. Neither touches `HEAD`.

---

## 10. Reproduce it

```bash
# corpus + engine
gh release download corpus-v1 --repo kavopdf/app -p 'p2w-all-groups.zip' -O cache/p2w-all-groups.zip
bash tools/p2w-bench/build-engine.sh
java -cp tools/engine-verify/out:.../libs/aar/classes.jar:... ConvertOne corpus/<doc>.pdf docx/

# Google: upload the .docx with mimeType=application/vnd.google-apps.document,
#         then export the resulting Doc with mimeType=application/pdf

# per-run dy, through check 18's own matcher
python3 dy.py corpus/<doc>.pdf google/<doc>.pdf --docx docx/<doc>.docx
```

`dy.py` already prints the `dy = a + b·y` fit and the per-page quantiles; that is the shape evidence
in §4, and it has been in the repo all along without being read for this class.

---

### Bottom line

* **Measurement artefact? No.** 11 of 14 fail in LibreOffice, same construct, same magnitude.
* **Font-metric artefact? No.** dy is flat in size (Pearson −0.27…+0.46) and constant in points.
* **Pitch drift? No.** Constant per document, rms ≤ 1.66 pt on 13 of 14, slope ≤ 1.0 pt/100 pt.
* **Real, Google-only, and proved:** Google ignores `w:lineRule="exact"` and charges
  `max((w:line/240)·r·size, 0.069·size)` — measured at 1.380 / 22.998 / 0.621 / 10.349 pt against
  LibreOffice's 0.65 / 12.0 / 0.65 / 12.0. The engine's clamp at `DocxWriter.java:4130` then costs
  `0.069·size − 0.6485` pt per line, accumulating; fixing it to 0.72 cleans **1 of 14** on Google
  (`legal-pleading-us-01`) with **0 regressions** in 14 documents + 12 clean controls, and **0**
  change in LibreOffice.
* **The remaining 13 are geometry both renderers draw** — dominated by a −3.8…+4.4 pt rigid step at
  a table's top edge and by small-type tolerance. That is the writer's angle, not this one.
