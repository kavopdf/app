# 18_displacement on `417_rotate180_and_mirrored`: is there a scoped construct, or is the rotated/mirrored frame not a spacing defect at all?

**1 Jan 2027** · read-only agent run · repo `kavopdf/app` @ `9478df4f873b58127cab5c648884fb5bb7f55e5b`
(engine stamp of the build used here: `0bb317f05f7da4c8`) · **no engine change, no repository change, no commit.**

## 0. The answer, first

**The rotated/mirrored reading frame is NOT the cause. It is a spacing defect, and the frame is already
handled correctly by the writer.** Both pages are emitted as ordinary upright flow paragraphs — no
`w:drawing`, no `wps:txbx`, no `w:anchor`, no `rotate`, no `flipV`, no `w:textDirection` anywhere in the
document. The frame is carried by `w:ind w:left` (x) and `w:before` (y) only. LibreOffice, which honours
`w:lineRule="exact"`, lays **all eight baselines exactly on the source's own baselines on both pages**
(61.9 / 101.9 / 119.9 / 137.9 pt), which is a direct proof that the rotated and the mirrored page are
placed correctly by the document.

**And no construct scoped to this document can clear the check.** The failure is two independent spacing
terms, both of them Google-render rules and neither of them about rotation:

1. `w:line="13" w:lineRule="exact"` — a **0.6485 pt** line box under 11 pt and 16 pt Arial runs. Google
   does not implement `lineRule="exact"`; it lays its own `1.1499 × size` box. Each 11 pt line therefore
   advances **12.0 pt more** than the writer solved for, and the excess accumulates: this is the
   "12.35 pt per line" the census measured.
2. Page 2's first paragraph **loses its whole `w:before="1227"` (61.35 pt)** at the top of the page after
   the page break. Measured exactly: page 2's `dy` is page 1's `dy` minus **61.35** on all four runs.

Term 1 is repairable by a construct that **already exists** in the engine (the box-exact arm) — and it was
already measured on 417: *"417 unchanged in Google at 41/42 — but 417's LibreOffice share@5 rose 5.50 ->
13.06 with no Google gain"* (`DocxWriter.java:594-596`). Term 1 cleared, term 2 left page 2 with 4 of 4
runs out (`every_run_out`), so the document stayed 41/42. That is the measurement that proves no scoped
construct clears this document.

---

## 1. Page geometry of the source PDF

`/scratch/work/p2w/corpus/417_rotate180_and_mirrored.pdf`, 2 pages, PyMuPDF:

| page | `/Rotate` | MediaBox = CropBox | PyMuPDF `rotation_matrix` | line `dir` | baselines as PyMuPDF reports them (display frame) |
|---|---|---|---|---|---|
| 1 | **180** | 595.2756 × **841.8898** pt | `[-1, 0, 0, -1, 595.2756, 841.8898]` | `(1.0, 0.0)` upright | y = **61.89** (16 pt Helvetica-Bold), **101.89, 119.89, 137.89** (11 pt Helvetica), x = 56.0 |
| 2 | **0** | 595.2756 × **841.8898** pt | identity | `(-1.0, 0.0)` **mirrored** | y = **61.89** (16 pt), **101.89, 119.89, 137.89** (11 pt), origin x = **539.0** (all four) |

Source page height: **841.89 pt** (A4 portrait), both pages.

* Page 1 is rotated 180° by the page dictionary. Its text layer is stored upright at the bottom of the
  unrotated page; PyMuPDF's `rotation_matrix` maps display `(x, y)` to stored `(595.28 − x, 841.89 − y)`,
  so the display-frame baselines are the ones above and the text reads upright once `/Rotate` is applied.
* Page 2 is `/Rotate 0`; the mirror is in the content stream (a negative horizontal scale), which is why
  PyMuPDF reports the line direction as `(-1, 0)` and every origin at x = 539.0 (the right edge of the
  line box, with the glyph box extending leftwards: bboxes 374.5–539.0, 276.74–539.0, 378.85–539.0,
  332.98–539.0).
* **In the display frame the two pages have identical baselines.** Every vertical measurement below is
  therefore comparable across pages, and any difference between the pages is not a rotation effect.

Raw dump of the four lines per page (origin, size, text):

    page 1  [56.00, 61.89] 16.0 'Page 1 - rotated 180 degrees'
            [56.00,101.89] 11.0 'This page is stored upright but the page dictionary says /Rotate 180.'
            [56.00,119.89] 11.0 'A reader shows it upside down; the text layer is unchanged.'
            [56.00,137.89] 11.0 'A converter that ignores /Rotate outputs an upright document - ...'
    page 2  [539.0, 61.89] 16.0 'Page 2 - mirrored text'
            [539.0,101.89] 11.0 'This page is mirrored with a negative horizontal scale.'
            [539.0,119.89] 11.0 'It reads correctly only in a mirror.'
            [539.0,137.89] 11.0 'The characters are stored in normal order.'

Source pitch: **40.0 pt** (16 pt heading → first body line), then **18.0 pt**, **18.0 pt**.

---

## 2. What the engine emits for this page

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` — the construct is **flow text with
`w:before` + a hairline `w:line`**, and nothing else. There is no anchored text box, no `wps:txbx`, no
rotated or flipped drawing for this document.

The exact branch of `spacing()` (`DocxWriter.java:791-825`):

```java
791:    private static String spacing(int beforeTw, int lineTw, float size, boolean auto, boolean pageFirst,
792:                                  float boxExactEm, float autoFaceEm, float autoBoxFaceEm) {
793:        if (!auto) {
794:            // THE BOX-EXACT LINE BOX IN THE EXACT BRANCH (attempt 64). See boxExactExactEm().
795:            if (boxExactEm > 0f) {
796:                int eb = (int) Math.round((beforeTw + lineTw)
797:                        - boxExactEm * Math.max(1f, size) * TWIPS_PER_PT);
798:                int el = (int) Math.round(boxExactEm * Math.max(1f, size) * TWIPS_PER_PT);
...
822:            return "<w:spacing w:beforeAutospacing=\"0\" w:afterAutospacing=\"0\" w:before=\""
823:                    + beforeTw + "\" w:after=\"0\" w:line=\"" + lineTw
824:                    + "\" w:lineRule=\"exact\"/>";
825:        }
```

`lineTw` is the **hairline** box, `DocxWriter.java:7035` and `DocxWriter.java:7542-7554`:

```java
7035:        int lineTw = (int) Math.max(1L, Math.round(linePt * TWIPS_PER_PT));
...
7542:    private static float hairlinePt(float size) {
...
7553:        return Math.min(HAIRLINE_EM * Math.max(1f, size), 0.6485f);
```

with `HAIRLINE_EM = 0.069f` (`:288`). At 11 pt and at 16 pt the clamp bites: `min(0.759, 0.6485)` =
`min(1.104, 0.6485)` = **0.6485 pt** = **13 twips** — exactly the `w:line="13"` in the emitted XML. The
rest of the pitch goes into `w:before`.

The box-exact arm that *would* replace that construct is gated on the face, `DocxWriter.java:580-600`:

```java
580:        if (!boxExactOn() || LINE_MODE != 0 || p == null) return 0f;
584:        String fn = faceName(f);
585:        if ("DejaVuSerif".equals(fn)) return BOXEXACT_EM;
586:        if ("DejaVuSans".equals(fn)) return 1.215f;
587:        if ("DejaVuSansMono".equals(fn)) return 1.215f;
588:        // ATTEMPT 81, 30 Dec: the three substituted faces, on a document that carries no
...
592:        // Build 1 wrote the widened faces on every document with no anchored text and no table
593:        // and measured 5 of 244 moved: checkbox-blank-05 CLEAN (39 -> 42), 412 39 -> 41,
594:        // 416 39 -> 41, 602 39 -> 40, 417 unchanged in Google at 41/42 - but 417's LibreOffice
595:        // share@5 rose 5.50 -> 13.06 with no Google gain, which is a REGRESSION with no
596:        // allowance, so 417 must not be written this way. 417 carries no wps:wsp (it is
597:        // admitted by the arm's FIRST scope, not the widened one), so requiring the widened
598:        // scope excludes it, and excludes 412/416/602 with it.
600:        if (boxExactWideOnly && boxExactWideFaceOk) {
```

and the document scope, `DocxWriter.java:2613-2619`:

```java
2613:        if (boxExactOn() && LINE_MODE == 0 && !documentXml.contains("wps:wsp")) {
2614:            boxExactDocOk = true;
...
2619:        } else if (boxExactOn() && LINE_MODE == 0 && !anchoredText(documentXml)) {
```

417 carries no `wps:wsp`, so it takes the **first** branch, which leaves `boxExactWideOnly = false`; its
face is Helvetica→Arial, which is only in the widened table, so `boxExactExactEm()` returns `0f` and 417
is written by the plain `:822` return — hairline `w:line`, whole pitch in `w:before`. **Confirmed by the
built .docx (§3): every paragraph is `w:line="13" w:lineRule="exact"`.**

`w:pgSz` is written by `DocxWriter.java:5771`:
`return "<w:pgSz w:w=\"" + w + "\" w:h=\"" + h + "\"" + orient + "/>"` → `<w:pgSz w:w="11906" w:h="16838"/>`,
A4 **portrait**, with `w:pgMar` all zero. No landscape page, no section rotation, no `w:textDirection`.

---

## 3. The built .docx, paragraph by paragraph

Built with `tools/p2w-bench/build-engine.sh`, converted with `ConvertOne` (see §6). Document:
`417_rotate180_and_mirrored.docx` — **8 paragraphs, no `w:tbl`, no `w:drawing`, no `wp:anchor`, no
`wps:wsp`, no `txbx`, no `rot=` / `flipV` / `flipH` / `w:textDirection`** in `word/document.xml`.

| # | page | text | `w:before` | `w:line` | `w:lineRule` | `w:sz` (half-pt → pt) | `w:ind w:left` | table? | text box? |
|---|---|---|---:|---:|---|---|---:|---|---|
| 1 | 1 | `Page 1 - rotated 180 degrees` | 1227 | 13 | exact | 32 → **16** | 1120 | no | no |
| 2 | 1 | `This page is stored upright but the page dictionary says /Rotate 180.` | 787 | 13 | exact | 22 → **11** | 1120 | no | no |
| 3 | 1 | `A reader shows it upside down; the text layer is unchanged.` | 347 | 13 | exact | 22 → **11** | 1120 | no | no |
| 4 | 1 | `A converter that ignores /Rotate outputs an upright document - which is what the user wants.` (carries `<w:br w:type="page"/>`) | 347 | 13 | exact | 22 → **11** | 1120 | no | no |
| 5 | 2 | `Page 2 - mirrored text` | 1227 | 13 | exact | 32 → **16** | 7597 | no | no |
| 6 | 2 | `This page is mirrored with a negative horizontal scale.` | 787 | 13 | exact | 22 → **11** | 5596 | no | no |
| 7 | 2 | `It reads correctly only in a mirror.` | 347 | 13 | exact | 22 → **11** | 7638 | no | no |
| 8 | 2 | `The characters are stored in normal order.` | 347 | 13 | exact | 22 → **11** | 6721 | no | no |

`w:sectPr` (document-level, both pages):

```xml
<w:pgSz w:w="11906" w:h="16838"/>
<w:pgMar w:top="0" w:right="0" w:bottom="0" w:left="0" w:header="0" w:footer="0" w:gutter="0"/>
<w:cols w:space="0"/>
<w:docGrid w:linePitch="360"/>
```

**Every paragraph is a flow paragraph. There is no table and no text box on either page.** The mirror is
carried entirely by `w:ind w:left` (5596–7638 tw = 279.8–381.9 pt, the left edge of each mirrored line's
glyph box) and the rotation by nothing at all: page 1's four paragraphs are written with the same
`w:before`/`w:line`/`w:ind` as page 2's.

### The writer's own arithmetic is exact

`w:before + w:line`, cumulative, against the source baselines:

| paragraph | before+line (tw) | writer's cumulative baseline | source baseline | error |
|---|---:|---:|---:|---:|
| 1 (16 pt) | 1240 | 62.00 | 61.89 | +0.11 |
| 2 (11 pt) | 800 | 102.00 | 101.89 | +0.11 |
| 3 (11 pt) | 360 | 120.00 | 119.89 | +0.11 |
| 4 (11 pt) | 360 | 138.00 | 137.89 | +0.11 |

**LibreOffice, rendering this exact .docx, lands the baselines at 61.9 / 101.9 / 119.9 / 137.9 pt on both
pages** — the source baselines to the tenth of a point, page 2 included. So the document is a faithful
layout for a reader that honours `w:lineRule="exact"`. The displacement is introduced by the Google
render, not by the frame and not by the writer's solve.

---

## 4. What `benchmarks/gverify/417_rotate180_and_mirrored.json` measured

`passed 41 / total 42`, `failed: ["18_displacement"]`, `want 2`, `pages 2`, `runs_matched 8`,
`med_dy 2.3`, `worst_dy 51.5`, `med_dx 1.2`, `bad_pages [0, 1]`, `n_out 8`.

Tolerance is `clamp(0.35 × size, 1.5, 4.5)` pt (`verify_google.py`, `_tol`): **3.85 pt** at 11 pt, **4.5 pt**
at 16 pt. Per-run:

| # | page | text | size | tolerance | **dy** | \|dy\|/tol |
|---|---|---|---:|---:|---:|---:|
| 1 | 1 | `Page 1 - rotated 180 degrees` | 16 | 4.50 | **+14.42** | 3.20 |
| 2 | 1 | `This page is stored upright but the page` | 11 | 3.85 | **+27.48** | 7.14 |
| 3 | 1 | `A reader shows it upside down; the text ` | 11 | 3.85 | **+39.48** | 10.25 |
| 4 | 1 | `A converter that ignores /Rotate outputs` | 11 | 3.85 | **+51.47** | 13.37 |
| 5 | 2 | `Page 2 - mirrored text` | 16 | 4.50 | **−46.93** | 10.43 |
| 6 | 2 | `This page is mirrored with a negative ho` | 11 | 3.85 | **−33.87** | 8.80 |
| 7 | 2 | `It reads correctly only in a mirror.` | 11 | 3.85 | **−21.87** | 5.68 |
| 8 | 2 | `The characters are stored in normal orde` | 11 | 3.85 | **−9.88** | 2.57 |

Per-page report as stored:

| page | runs | n_out | budget | every_run_out | worst_pt | worst_over_tolerance |
|---|---:|---:|---:|---|---:|---:|
| 1 | 4 | 4 | 2 | **true** | 51.47 | **13.37** |
| 2 | 4 | 4 | 2 | **true** | 46.93 | **10.43** |

`budget = max(2, ceil(0.05 × runs)) = 2` on each page; `n_out = 4 > 2` **and** `n_out == runs`
(`every_run_out`), so each page fails on two clauses independently. The tail clause
(`worst_over_tolerance > 2.0`) fires as well. Document level: `n_out 8`, `worst_over_tolerance 13.37`.

---

## 5. What produces the measured per-line drift, and why no scoped construct clears it

### 5.1 The mechanism, measured to 0.5 pt on all eight runs

Google charges `w:before` and then lays **its own** line box, ignoring `w:line` under
`lineRule="exact"`. With `r_g = 1.1499` em for Arial (the figure the engine itself carries,
`DocxWriter.java:600-603`) and the first baseline at 0.905 em inside the box:

    baseline_i  =  Σ_{j<i} (before_j + 1.1499 × size_j)  +  before_i  +  0.905 × size_i

| run | page | model baseline | model dy | **measured dy** | Δ |
|---|---|---:|---:|---:|---:|
| heading 16 pt | 1 | 75.83 | +13.94 | **+14.42** | 0.48 |
| body 11 pt | 1 | 129.05 | +27.16 | **+27.48** | 0.32 |
| body 11 pt | 1 | 159.05 | +39.16 | **+39.48** | 0.32 |
| body 11 pt | 1 | 189.05 | +51.16 | **+51.47** | 0.31 |
| heading 16 pt | 2 | 14.48 | −47.41 | **−46.93** | 0.48 |
| body 11 pt | 2 | 67.70 | −34.19 | **−33.87** | 0.32 |
| body 11 pt | 2 | 97.70 | −22.19 | **−21.87** | 0.32 |
| body 11 pt | 2 | 127.70 | −10.19 | **−9.88** | 0.31 |

The residual is a constant 0.3–0.5 pt on every run (the first-baseline fraction is ~0.93, not 0.905); there
is **nothing unexplained**. Two terms, both in the table:

* **Term 1 — the hairline line box.** Each 11 pt paragraph advances `1.1499 × 11 = 12.65` pt where the
  writer budgeted `0.6485` pt in `w:line`. Excess **12.00 pt per line**, one sign, cumulative. The 16 pt
  heading adds `1.1499 × 16 − 0.6485 = 17.75` pt once. That is why the per-line step inside a page is
  **12.00 pt** while the census's OLS slope over the four points is **12.35 pt** — the slope is inflated
  by the 16 pt heading step (`(51.47 − 14.42)/3 = 12.35`). The mechanism is the 12.00, not the 12.35.
  This also **refutes the engine's own model of Google** at `DocxWriter.java:256-288`, which assumes Google
  charges `max((w:line/240)·r·size, 0.069·size)` — i.e. the 0.069 em floor would bind at 13 twips and the
  drift would be ~0.11 pt a line. The measurement says Google charges the **full face box** and ignores
  `w:line` entirely.
* **Term 2 — the page-top `w:before`.** Page 2's heading keeps `w:before="1227"` (61.35 pt) in the XML, and
  Google drops it at the top of the page after the page break: **page 2's dy = page 1's dy − 61.35 on all
  four runs** (14.42−61.35 = −46.93; 27.48−61.35 = −33.87; 39.48−61.35 = −21.87; 51.47−61.35 = −9.88 —
  exact to the hundredth). Page 1's first paragraph is the document's first, and its `w:before` **is**
  honoured, so the two pages differ by exactly one `w:before`.

The sign flip between the pages — which is what makes this document look like a "rotated frame" failure in
the census — is **term 2 alone**: the two pages have identical baselines and identical XML, and page 2 is
61.35 pt too high. It is not the mirror.

### 5.2 No docx-visible predicate isolates this document

Scanned all 244 converted `word/document.xml` (built this run, §6):

| candidate docx-visible predicate | documents it is true of | 417 in it? |
|---|---|---|
| a flow paragraph with `w:line < 0.1 em` exact under a ≥ 9 pt run | **141 of 244** | yes |
| **every** paragraph hairline-exact, no `w:tbl`, no `wp:anchor`, no `w:drawing` | **4 of 244**: `412_page_labels_roman`, `416_many_tiny_pages`, `417_rotate180_and_mirrored`, `602_bookmarked_annual_report` | yes |
| a flow `w:ind w:left ≥ 5000` tw (the "mirrored" indent) | **86 of 244** | yes |
| a `rot=` / `flipV` / `w:textDirection` construct in the document | **25 of 244** — and **417 is not one of them** | **no** |

The tightest natural predicate selects **4** documents, not 1, and one of them (`416_many_tiny_pages`) is
the exempt document with 900 such paragraphs. The construct that would repair term 1 is therefore not
"scoped to this document" by anything the docx shows.

### 5.3 The repair construct already exists and was already measured on 417

The box-exact construct (`w:before = pitch − r_g·size`, `w:line = r_g·size`, `lineRule="exact"`) is exactly
the repair for term 1: it makes a reader that ignores `exact` advance the solved pitch. Predicted on 417
with `r_g = 1.1499`:

| | box-exact predicted dy | inside tolerance? |
|---|---|---|
| page 1, 16 pt | −3.81 | yes (tol 4.5) |
| page 1, 11 pt ×3 | −2.58 | yes (tol 3.85) |
| **page 2, all four** | **−47.41, −46.19, −46.19, −46.19** | **no — 4 of 4 out, `every_run_out`** |

Term 1 cleared, **term 2 untouched**, page 2 still fails, document still 41/42. And that is what the engine
records having measured, on 417, at attempt 81 build 1: *"417 unchanged in Google at 41/42"*
(`DocxWriter.java:594`), at the cost of a LibreOffice regression (share@5 5.50 → 13.06, `:595`).

Term 2 cannot be repaired inside the flow at all: a page-top gap written as `w:before` is suppressed by the
renderer, and writing the 61.35 pt as a spacer paragraph or as `w:line="1227"` exact is charged by Google
as 12.65 pt (the same term-1 rule). The only routes are an anchored frame, a table row, or a page-level
construct — the writer's own `ctx.positioned` / `anchorBox` path, whose trigger is "a gap wider than the
flow may spend", which fires on many documents and is not scoped to 417 either.

**Conclusion: this is a spacing defect, not a rotated-frame defect; and there is no construct scoped to
`417_rotate180_and_mirrored` that clears it. The two measurements that prove it are (a) the two-term model
reproducing all eight measured `dy` to ≤ 0.5 pt — including the exact 61.35 pt page-2 step — with a
LibreOffice render of the same .docx landing every baseline on the source's own, and (b) the recorded
measurement of the drift-repair construct applied to 417 and leaving it at 41/42.**

---

## 6. Reproducing

    git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS
    bash tools/p2w-bench/jdk-fetch.sh && bash tools/p2w-bench/build-engine.sh
    bash tools/p2w-bench/corpus-fetch.sh                       # 244 PDFs -> /scratch/work/p2w/corpus
    cd tools/engine-verify
    /scratch/work/.p2w-jdk/jdk/bin/java \
      -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
      ConvertOne /scratch/work/p2w/corpus/417_rotate180_and_mirrored.pdf /tmp/out417

    # source geometry
    python3 -c "import pymupdf; d=pymupdf.open('/scratch/work/p2w/corpus/417_rotate180_and_mirrored.pdf'); \
      [print(p.number+1, p.rotation, p.rect, [(s['origin'],s['size']) for b in p.get_text('dict')['blocks'] \
       if b['type']==0 for l in b['lines'] for s in l['spans']]) for p in d]"

    # paragraph dump
    unzip -p /tmp/out417/417_rotate180_and_mirrored.docx word/document.xml

    # the LibreOffice check used in §3 (honours lineRule="exact")
    soffice --headless --convert-to pdf --outdir /tmp/lo417 /tmp/out417/417_rotate180_and_mirrored.docx

    # the whole-corpus predicate scan of §5.2
    python3 tools/p2w-bench/corpus-convert.py --ensure -j 8   # 244 docx -> /scratch/work/p2w/out (2.0 min here)

Stored measurement: `benchmarks/gverify/417_rotate180_and_mirrored.json`. Census background:
`tools/p2w-bench/FINDINGS/01JAN-18_DISPLACEMENT-RESIDUAL-CENSUS-46-SOLO-DOCS-01JAN-agent.md` (its §a.2
slope table and its "never tried: the rotated/mirrored reading frame (417)" recommendation) and
`.../01JAN-18_DISPLACEMENT-AUTOPAGE-REWRITE-PAGE-SUM-CENSUS-46-01JAN-fixer.md` (§1: the AUTOPAGE rewrite
does not fire on 417 at all).

## 7. Open questions / not stated

* **Not measured this run:** the Google render itself. Every Google-side number here is the stored
  `benchmarks/gverify/417_rotate180_and_mirrored.json` plus the engine's recorded attempt-81 measurement;
  the model in §5.1 is fitted to those eight `dy` values and matches them to ≤ 0.5 pt, but no fresh Google
  render was taken.
* **Not stated in any source read:** where `r_g = 1.1499` em for the Arial/Helvetica substitute is
  calibrated (`calibrate.py` is cited in the source comment but its table was not re-derived here). The
  fitted value from these eight runs is ~1.15 em, consistent with it.
* **Not attempted:** whether a construct on the writer's `ctx.positioned` / `anchorBox` path could carry
  page 2's 61.35 pt page-top gap — out of scope here (read-only run, no engine change), and its trigger
  ("gap wider than the flow may spend") is not scoped to one document.
* **Not measured:** the `dy` of the runs inside tolerance on the other 43 documents, so the blast radius
  of a page-top-gap construct is not quantified here.
