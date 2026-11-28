# FINDING — `600_reviewed_invoice_with_annotations`: the ~100 pt page shift is three annotation paragraphs at the top of `w:body`

Run: 29 Nov 2026, one sandbox session. Repo `git clone https://github.com/kavopdf/app` at tip `c921925`
(engine hash `a05b20eb05fe0fc8`, the same engine as the stored Google record). Corpus prepared with
`bash tools/p2w-bench/pod-prep.sh` (two passes, 214 PDFs). **Nothing committed, nothing pushed to
`kavopdf/app`, no engine source changed, nothing deleted.**

---

## VERDICT (one paragraph)

The displacement is a genuine page-level constant shift, and it is **not** page margins, not a header or
footer, not a table row height, not a section break, and not an anchored object. It is **three body
paragraphs that the engine inserts at the very top of `w:body` from the PDF's annotation `/Contents`** —
one `Text` (sticky-note) annotation, one `FreeText` annotation and one `Stamp` annotation. Each is written
with `p.top = 0` and **no `w:spacing` of its own**, so it inherits the `Heading1`/`Heading3` style's
`w:before` (6 pt / 18 pt) and default line box. Together they occupy **~102 pt of the top of the page**,
and every later block on the page is pushed down by exactly that much, because the engine's vertical
placement is encoded as `w:before` deltas measured from the page's first text line — deltas that no
subsequent `w:before` compensates for. Removing those three paragraphs collapses the median dy from
**+107.26 pt to +5.36 pt** (LibreOffice proxy; Google baseline measured separately at +102.09 pt).

---

## 1. Is it constant across the page, or does it grow/shrink? — CONSTANT (measured)

`tools/p2w-bench/dy.py` is the repo's per-run dy instrument; it reuses `verify_google`'s own matcher so it
cannot disagree with the check it explains.

### 1a. In Google (the truth renderer)

The engine's `.docx` for 600 is byte-identical, in `word/document.xml`, to `probe/600-base.docx` already
committed on `origin/probe/29nov-fb` (md5 of `word/document.xml` = `695867bcdbefdad15ddae6281db804f8`
for both — `python3 -c "zipfile…"`), so the committed public file is this engine's output. It was pushed
through the documented Google loop **without any new push to the repo**:

```
GOOGLEDRIVE_UPLOAD_FROM_URL  source_url=https://raw.githubusercontent.com/kavopdf/app/76a16964…/probe/600-base.docx
                             mime_type=application/vnd.google-apps.document
                             parent_folder_id=1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij
   -> fileId 1iY8Gjf6dgo2FCwyleUp55MYtq_HJZC31drHB36WAuCE
GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE  fileId=1iY8Gjf6dgo2FCwyleUp55MYtq_HJZC31drHB36WAuCE
                             mimeType=application/pdf   -> /scratch/work/gd/600_google.pdf
python3 dy.py p2w/corpus/600_reviewed_invoice_with_annotations.pdf gd/600_google.pdf --docx <engine .docx>
```

```
### 600_reviewed_invoice_with_annotations.pdf  pages src=1 render=1
matched pairs: 56   upright source runs: 56
  page 0: n=56 n_out=56 min=+87.97 p25=+97.51 med=+102.09 p75=+108.30 max=+125.30  span=37.33
  FIT dy = +107.94 +0.01970*y   rms_resid=6.24 pt
  top-of-page dy +98.75  bottom-of-page dy +104.21   (first/last matched run in page order)
```

Bucketed by the source run's y (`y` is PyMuPDF's, negative = distance down from the page top, so
`y -400..-300` is the TOP band of the page):

| band (y) | n | med dy | min | max |
|---|---|---|---|---|
| −400 … −300 (top: TAX INVOICE, invoice header) | 14 | **+97.56** | +97.43 | +98.75 |
| −300 … −200 (the line-item table) | 30 | +108.30 | +92.80 | +125.30 |
| −200 … −100 (tax rows, total, words) | 8 | +102.09 | +87.97 | +116.22 |
| −100 … 0 (bank line, note, APPROVED) | 4 | +100.31 | +100.02 | +104.21 |

**Reading.** The top band is +97.56 and the bottom band is +100.31. Across the 344 pt of page the matched
runs span, the fitted drift is **6.77 pt** — 6.6 % of the 102 pt offset. The shift is a step applied at the
top of the page, not an accumulation down it. The extra ±16 pt spread inside the −300…−200 band
(92.80…125.30) is the separate table-row-placement error, and it is an order of magnitude smaller than the
step.

This reproduces the stored record (`benchmarks/gverify/600_reviewed_invoice_with_annotations.json`:
`med_dy 100.5, worst_dy 124.0, runs_matched 56`) to within 1.6 pt; the live measurement is med +102.09,
worst +125.30.

### 1b. Where the step physically is, read off the Google PDF

```
/scratch/work/gd/600_google.pdf, page 0, span y0 (pt from page top):
  20.43  'Rate for HSN 8536 confirmed with PO.'                                   <- annotation paragraph 1
  51.86  'Checked against PO 4471. Quantity on line 3 raised from 20 to 25.'       <- annotation paragraph 2
  73.71  'Approved'                                                              <- annotation paragraph 3 (22 pt)
 141.63  'TAX INVOICE'                                                          <- first line of the real page
```

`TAX INVOICE` sits at **y = 42.90 in the source PDF** (PyMuPDF `page.get_text('dict')`) and at
**y = 141.63 in the Google render**: **+98.73 pt**, which is the top-band dy exactly. The three annotation
paragraphs own y 20.43…95.71 — 75.3 pt of ink plus 23.4 pt of style spacing — and the page's own content
starts only after them.

---

## 2. Which construct? — the XML, and the engine line that writes it

### 2a. The whole file rules out the short list

`unzip` of the engine `.docx` (`/scratch/work/dx600/`) contains **no `word/header*.xml` and no
`word/footer*.xml`**, and the single `w:sectPr` is:

```
<w:sectPr><w:pgSz w:w="11900" w:h="16840"/>
  <w:pgMar w:top="0" w:right="0" w:bottom="0" w:left="0" w:header="0" w:footer="0" w:gutter="0"/>
  <w:cols w:space="0"/><w:docGrid w:linePitch="360"/></w:sectPr>
```

- one section, no `w:type="nextPage"`, no titlePg → **section break / different first page: ruled out**
- `w:header="0"` / `w:footer="0"`, zero header/footer parts → **header/footer paragraph: ruled out**
- `w:pgMar top="0"` → **page margin: ruled out** (it is 0, not 100 pt)
- 13 `<wp:anchor>` elements, but the **first is at byte 30712** of a 46113-byte `document.xml` — 29 000
  bytes below the three leading paragraphs — and `w:tblpPr` count is **0** → **anchored object reserving
  space, floating table: ruled out**
- 11 `w:trHeight` elements, all inside the tables — the first at byte 5338, inside the first `w:tbl` at
  byte 4522, which is body child 11 and *after* `TAX INVOICE` (byte 1658) → **table row height: ruled out**

What is left is the body's own leading paragraphs — and they are exactly the three annotation paragraphs.

### 2b. The XML excerpt (`word/document.xml`, children 0–2 of `w:body`)

`word/document.xml` is one line on disk; byte offsets: `w:body` at 509, the four leading `<w:p>` at
517 / 744 / 1025 / 1249, `TAX INVOICE` at 1658. Pretty-printed, lines 4–47:

```xml
<w:p>                                                  <!-- child 0 -->
  <w:pPr>
    <w:pStyle w:val="Heading3"/>
    <w:snapToGrid w:val="0"/>
  </w:pPr>
  <w:r><w:rPr><w:b w:val="0"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr>
    <w:t xml:space="preserve">Rate for HSN 8536 confirmed with PO.</w:t></w:r>
</w:p>
<w:p>                                                  <!-- child 1 -->
  <w:pPr>
    <w:pStyle w:val="Heading3"/>
    <w:snapToGrid w:val="0"/>
  </w:pPr>
  <w:r><w:rPr><w:b w:val="0"/><w:color w:val="000000"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr>
    <w:t xml:space="preserve">Checked against PO 4471. Quantity on line 3 raised from 20 to 25.</w:t></w:r>
</w:p>
<w:p>                                                  <!-- child 2 -->
  <w:pPr>
    <w:pStyle w:val="Heading1"/>
    <w:snapToGrid w:val="0"/>
  </w:pPr>
  <w:r><w:rPr><w:b w:val="0"/><w:color w:val="FF0000"/><w:sz w:val="44"/><w:szCs w:val="44"/></w:rPr>
    <w:t xml:space="preserve">Approved</w:t></w:r>
</w:p>
<w:p>                                                  <!-- child 3: the page's first real line -->
  <w:pPr>
    <w:tabs><w:tab w:val="left" w:pos="7940"/></w:tabs>
    <w:snapToGrid w:val="0"/>
    <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0"
               w:before="1190" w:after="0" w:line="13" w:lineRule="exact"/>
    <w:ind w:left="960" w:right="0" w:firstLine="0"/>
  </w:pPr>
  … <w:t>TAX INVOICE</w:t>
```

**The detail that makes it cost 102 pt and not 3 pt:** children 0–2 carry **no `<w:spacing>` element at
all**. Every other paragraph in this document carries an explicit `w:before`/`w:line`/`w:lineRule="exact"`
computed from the page geometry (child 3 has `w:before="1190"`, child 4 `w:before="227"`, and so on).
Children 0–2 therefore fall back to the *style* spacing in `word/styles.xml`:

```
Heading3: <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="360" w:after="60"/>  (18 pt / 3 pt)
Heading1: <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="120" w:after="60"/>  (6 pt / 3 pt)
```

So the three paragraphs are 18 pt + line + 3 pt, 18 pt + line + 3 pt, 6 pt + line + 3 pt — 42 pt of pure
`w:before` and three default line boxes, at the top of a page whose body starts at `pgMar top=0`.

### 2c. The engine line that writes it

`app/src/main/java/com/kavopdf/app/engine/PdfToWord.java`, in `readPage()`, on the **text-layer path**
(`chars >= MIN_TEXT_CHARS`), lines **954–965**:

```java
954            // An annotation's words are not a body paragraph: the appearance knows the size
955            // and colour they are drawn at, and 11 pt black is neither.
956            for (Run ar : annotationRuns(pdPage)) {
957                if (flat.contains(ar.text.replaceAll("\\s+", " ").toLowerCase(Locale.ROOT))) {
958                    continue;
959                }
960                Para p = new Para();
961                p.runs.add(ar);
962                p.top = 0;                    // <<< the whole page is now 0 pt from the top
963                page.blocks.add(p);
964                report.paragraphs++;
965            }
```

and `annotationRuns()` at **2456–2473** reads `/Contents` of **every** annotation that is not hidden and
not a `PDAnnotationWidget`:

```java
2461                if (ann == null || ann.isHidden()) continue;
2462                if (ann instanceof …PDAnnotationWidget) continue;
2463                String c = ann.getContents();
2464                if (c == null || c.trim().isEmpty()) continue;
```

Three things follow, all verified:

1. **They land first in the document.** `page.blocks` is empty when `readPage` reaches line 956; the page's
   own content is appended much later, at `PdfToWord.java:1660` (`for (Object o : ordered)
   page.blocks.add(o);`). `DocxWriter` emits `page.blocks` in list order (`DocxWriter.java:1430–1454`), so
   the annotation paragraphs are literally the first body paragraphs. `p.top = 0` at line 962 is the
   written-down intent.
2. **They are written as ordinary flowed paragraphs.** They have no `Box`, so `DocxWriter.para()`
   (`DocxWriter.java:3163`) skips the `pinned` path at 3178–3181, skips `!p.boxes.isEmpty()` at 3200 and
   3214, and falls through to the plain flowed writer — which is why they carry no `w:spacing`.
3. **The guard that would have stopped two of the three already exists, one function away.**
   `annotationContentsOf()` at `PdfToWord.java:2475–2495` is the *other* (no-text-layer) annotation path and
   it has the FreeText-only rule, with a comment that names this very document:

   ```java
   2491                if (!"FreeText".equals(ann.getSubtype())) continue;
   ```
   > *"Reading them here put them in the document as body text - 600_reviewed_invoice_with_annotations
   > gained 'Rate for HSN 8536 confirmed with PO.' (the note) and 'Approved' (the stamp's caption…)"*

   The fix was applied to the empty-page path and never to the text-layer path at 956.

### 2d. What the three paragraphs actually are (source PDF)

`page.annots()` on `600_reviewed_invoice_with_annotations.pdf` page 0:

| # | subtype | /Rect | /Contents | drawn on the page? | became |
|---|---|---|---|---|---|
| 1 | `Text` (sticky note) | (523, 132, 539, 148) | "Rate for HSN 8536 confirmed with PO." | **no** — metadata, viewer panel only | child 0, Heading3 |
| 2 | `FreeText` | (48, 384, 378, 414) | "Checked against PO 4471. Quantity on line 3 raised from 20 to 25." | yes, ink at y 381.0–396.1 | child 1, Heading3 |
| 3 | `Stamp` | (377, 383.6, 517, 420.4) | "Approved" | yes, ink "APPROVED" at y 386.4–418.3 | child 2, Heading1 |

So the engine takes text that belongs at y ≈ 132, 384 and 384 and puts all three at **y = 0**, in front of
`TAX INVOICE` at y = 42.9.

---

## 3. Counterfactual — the displacement collapses (LibreOffice proxy, plus a live Google baseline)

**PROXY WARNING.** The counterfactuals below are rendered with the repo's LibreOffice path
(`soffice --headless --convert-to pdf`), because Google cannot be given a modified `.docx` here: every
Drive write op that carries bytes requires an `s3key` this session cannot mint
(`GOOGLEDRIVE_UPLOAD_FILE` → *"The file with s3key '/scratch/work/lo/600_noannot.docx' belongs to another
project or session"*), `GOOGLEDRIVE_UPLOAD_FROM_URL` needs a public HTTPS URL, and this task forbids
pushing to the repository. **The baseline is measured in Google; the counterfactuals are LibreOffice.**

**The proxy is calibrated, not assumed.** On the same unmodified `.docx`:

| | Google (live) | LibreOffice | LO − Google |
|---|---|---|---|
| med dy | +102.09 | +107.26 | **+5.17** |
| worst dy | +125.30 | +130.26 | +4.96 |
| min dy | +87.97 | +93.26 | +5.29 |
| span | 37.33 | 37.00 | −0.33 |
| runs matched | 56 | 56 | 0 |

And `verify_google.py --docx` on the LO render reproduces the Google check set almost exactly — Google's
stored failures are `05, 18, 28, 32, 45, 47, 62`; the LO render's are `05, 18, 28, 45, 47, 59, 62`. Six of
seven identical, one swapped. LO reads the same file ~5.2 pt lower than Google and is otherwise the same
instrument.

### 3a. The four counterfactuals

Each variant is a copy of the engine `.docx` with only `word/document.xml` rewritten (script in
`/scratch/work`, kept out of `/scratch/output`); each rendered and measured with the same command:

```
python3 dy.py p2w/corpus/600_reviewed_invoice_with_annotations.pdf lo/<variant>.pdf
```

| variant | what was changed | med dy | min | max | Δ med vs base |
|---|---|---|---|---|---|
| **base** (engine output) | — | **+107.26** | +93.26 | +130.26 | — |
| `dropnote` | child 0 removed (the `Text` note) | +74.26 | +60.26 | +97.26 | **−33.00** |
| `dropfree` | child 1 removed (the `FreeText`) | +74.26 | +60.26 | +97.26 | **−33.00** |
| `dropstamp` | child 2 removed ("Approved") | +71.36 | +57.36 | +94.26 | **−35.90** |
| `zerosp` | all three kept, `w:before`/`w:after` forced to 0 | +65.26 | +51.26 | +88.26 | **−42.00** |
| `noannot` | all three removed | **+5.36** | −3.54 | +28.26 | **−101.90** |
| `append2` | all three moved to the end of the body, `w:before`/`w:after` = 0 | **+5.36** | −3.54 | +28.26 | **−101.90** |

The four single changes are **exactly additive**: 33.00 + 33.00 + 35.90 = **101.90**, which is the whole
shift. Each annotation paragraph costs its own height and nothing else; there is no interaction term. And
`zerosp` = −42.00 pt is exactly `360 + 360 + 120` twips = 18 + 18 + 6 pt — the three `w:before` values the
paragraphs inherit from their heading styles, confirming that the `w:spacing`-less paragraphs are the
mechanism.

Per-band dy after the counterfactual (same bucketing as §1):

```
== LO base        y -400..-300 med=+105.65 | -300..-200 med=+114.36 | -200..-100 med=+107.26 | -100..0 med=+104.97
== LO noannot     y -400..-300 med=  +3.70 | -300..-200 med= +12.46 | -200..-100 med=  +5.36 | -100..0 med=  +3.07
== LO append2     y -400..-300 med=  +3.70 | -300..-200 med= +12.46 | -200..-100 med=  +5.36 | -100..0 med=  +3.07
```

The whole page comes back; the residual +5.36 pt median is a different, pre-existing small offset (the
`w:before="1190"` on `TAX INVOICE` lands it ~4.4 pt low), and the ±16 pt table-row sawtooth is untouched
because it is a different construct.

### 3b. Check-level effect (LO proxy, `verify_google.py --docx`)

| build | score | failing checks |
|---|---|---|
| base (engine) | 37/44 | 05, 18, 28, 45, 47, 59, 62 |
| `noannot` (text deleted) | 40/44 | 18, **50**, 59, 62 |
| `append2` (text kept, not above content) | 37/44 | 05, 18, 28, 45, 47, 59, 62 |

This separates two effects that the recorded diagnosis ran together:

- **`18_displacement` is the page shift.** It collapses with `append2` as well as `noannot`
  (med 107.26 → 5.36). In LO the residual 5.36 still exceeds the 8 pt tolerance of 2.8 pt, so LO still
  fails the check; with LO running +5.17 pt low against Google, the Google residual is expected to be
  ≈ 0.2 pt — **inferred from the calibration in §3, not measured**.
- **`05_chars_extra` (91 extra chars), `28_clipped_at_edge`, `45_char_accuracy`, `47_margins` are the
  annotation TEXT, not the shift.** They survive `append2` (text present, page correct) and clear only when
  the text is deleted (`noannot`). So a placement-only fix buys `18_displacement` and nothing else; only
  not putting the note/stamp-caption into body text at all buys those four — and that in turn fails
  `50_annotation_text`, which asks for all three strings to be present in the `.docx`
  (`verify_google.py:1716–1756`).

---

## 4. Recommendation — the minimal engine change, and its risk

**The change.** Stop the annotation paragraphs charging the page's flow at the top of the body. In
`PdfToWord.readPage()` (line 956–965), either (a) give the annotation `Para` a real `Box` at its own
annotation `/Rect` and mark it `p.pinned` so `DocxWriter.para()` routes it through `pinnedBoxes()`
(`DocxWriter.java:3178–3181`) — the path already used for a line drawn beside a table and for a rotated
stamp, and which charges the flow nothing — or (b) at minimum write them with an explicit
`<w:spacing w:before="0" w:after="0" w:line="…" w:lineRule="exact"/>` instead of inheriting the heading
style, which is worth the measured 42.0 pt of the 101.9 pt. Do **not** delete the strings: `50_annotation_text`
asks for every annotation `/Contents` in the `.docx`, and it is the only reason the hoist exists. The
FreeText-only guard already in `annotationContentsOf()` (line 2491) should **not** be copied into
`annotationRuns()` without checking `50` first — copying it removes 2 of the 3 strings and fails the check
(measured: `noannot` → `50_annotation_text source=3 render=1`).

**The risk.** Low, and it is bounded by a measurement rather than by an opinion: a census of all 214 corpus
PDFs (`pymupdf`, every page with ≥ 20 characters of text, every non-`Link`/non-`Widget` annotation with a
non-empty `/Contents`) finds **exactly one document in the corpus that has any annotation `/Contents` on a
text page — 600 itself** (2 non-FreeText + 1 FreeText). So this construct has a regression surface of one
document and no other document in the 214 can move because of it. The two real risks are: (i) `50_annotation_text`
is asked of every document, so the text must stay in `word/document.xml`; and (ii) if the annotation is
anchored at its `/Rect`, the sticky-note's text (which the page never draws) will become *visible ink* at
y ≈ 132, over the invoice table — a faithful-to-`/Contents`, unfaithful-to-the-page trade that needs a
decision, and is the one thing here that a placement-only fix cannot settle.

---

## Reproducing every number in this file

```bash
git clone https://github.com/kavopdf/app /scratch/work/CS && cd /scratch/work/CS
bash tools/p2w-bench/pod-prep.sh        # twice; the corpus converts in 53-document slices
mkdir -p /scratch/work/sh600
ln -sf /scratch/work/p2w/corpus/600_reviewed_invoice_with_annotations.pdf /scratch/work/sh600/
cd tools/engine-verify && /scratch/work/.p2w-jdk/jdk/bin/java -cp \
  "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
  ConvertAll /scratch/work/sh600 /scratch/work/p2w/out
#   -> 600_reviewed_invoice_with_annotations  pages=1 paragraphs=14 …  (14 paragraphs: 11 real + 3 annotation)

cd /scratch/work/CS/tools/p2w-bench
soffice --headless --convert-to pdf --outdir /scratch/work/lo \
  /scratch/work/p2w/out/600_reviewed_invoice_with_annotations.docx
python3 dy.py /scratch/work/p2w/corpus/600_reviewed_invoice_with_annotations.pdf \
              /scratch/work/lo/600_reviewed_invoice_with_annotations.pdf \
              --docx /scratch/work/p2w/out/600_reviewed_invoice_with_annotations.docx   # §1b, §3a base
python3 verify_google.py /scratch/work/p2w/corpus/600_reviewed_invoice_with_annotations.pdf \
              /scratch/work/lo/<variant>.pdf --docx /scratch/work/lo/<variant>.docx       # §3b
# Google baseline (§1a): GOOGLEDRIVE_UPLOAD_FROM_URL + GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE, then dy.py
```

Variants were built by rewriting only `word/document.xml` in a copy of the `.docx`
(`zipfile` + `xml.etree`), deleting children 0–2 of `w:body`, or forcing `w:before`/`w:after` to 0, or
re-inserting them before `w:sectPr`.

### Google Drive objects created by this run (in `1OoSHtsv-qEUwk8CnNa9d5hsCKu8PFeij`, not the Drive root)

- `600_reviewed_invoice_with_annotations` — Google Doc, fileId `1iY8Gjf6dgo2FCwyleUp55MYtq_HJZC31drHB36WAuCE`
  (converted from the public `probe/600-base.docx`). **Left in place; nothing deleted.**

### Not proven

- The counterfactual dy in **Google** itself. Measured in LibreOffice only; the Google baseline and the
  LO↔Google calibration (§3) are measured, the transfer of the counterfactual is inferred.
- The exact accounting of how Google collapses the annotation paragraphs' `w:after` against
  `TAX INVOICE`'s `w:before="1190"` — the total (+98.73 pt at `TAX INVOICE`) is measured, the per-margin
  arithmetic inside Google Docs is not.
