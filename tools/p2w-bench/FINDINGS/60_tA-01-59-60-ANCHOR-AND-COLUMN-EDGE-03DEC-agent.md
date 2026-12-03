# 59_shape_anchor and 60_text_column_right_edge — root cause and the cheaper fix

Investigation at `kavopdf/app` HEAD, shallow clone, 3 Dec. Read: `tools/p2w-bench/FIXER-BRIEF.md`,
`DEFECT-CLASSES.md`, `classpick.py --leverage`, `report.py` inputs, `verify_google.py` (§59 :2345–2644,
§60 :2680–2978), `ATTEMPTS.json`, `FINDINGS/`, engine `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`.

**Provenance note, stated up front.** The shipped `.docx` corpus for these documents is **not in the
clone**. `benchmarks/` carries 244 `gverify/*.json` records (verdict + counts, no XML) and exactly four
rendered `.docx` under `benchmarks/gverify-stage/` (`383_api_docs_page`, `80_gstin_pan_cin_ifsc_table`,
`marksheet-subject-left-marks-right`, `payslip-label-left-amount-right`). Everything below marked
**[measured-XML]** is quoted from one of those four or from the engine source that writes the XML;
everything marked **[measured-store]** is from `gverify/*.json` / `ATTEMPTS.json` / `FINDINGS/`;
everything marked **[inferred]** is reasoning from check code plus those two evidence sets. No XML is invented.

---

## 0. Headline

Both classes are **check-measured constructs, not the constructs the question names.**

* **59** measures *text offset inside its own enclosing shape, in points*. It never compares a shape's
  position to the PDF. The shipped anchor XML is already correct (`relativeFrom="page"`, `<wp:wrapNone/>`
  present, `behindDoc="1"`), so a wrong anchor, a missing wrap and `behindDoc` semantics are all
  **refuted** as the mechanism. What actually convicts is a **3.2–3.65 pt vertical offset** on same-box
  runs (just past a 3.0 pt tolerance) plus a check-side tripwire (`_box_moved` / `hard_out`) with no budget.
* **60** measures *the right edge of the longest body line*. No `w:` attribute can move that edge except
  the glyph advances of the face. The dominant measured mechanism is **face substitution**: 68 of 214
  source PDFs are set in DejaVu, which Google Docs does not carry, and Google renders the same words with
  the same breaks **15.2 % narrower** — an `under` failure against the 8.0 pt branch.

**Cheaper to close: 60.** The patch is one function (`DocxWriter.faceName`, a metric-twin entry), it has
already been measured in live Google at **41/42 → 42/42 on two documents**, and 59 has no landed engine
lever at all (three engine probes on `52_one_cm_margin_wide_body`, all inert or destructive).

---

## 1. What each check actually measures

### 1.1 `59_shape_anchor` — `verify_google.py:2345–2644`

Tolerances (`:2374–2377`), verbatim:

```java
    ANCHOR_TOL_PT = 3.0        # points, not a fraction of whatever box encloses the run
    ANCHOR_RECT_TOL = 2.0      # pt; the two boxes are the same object within this
    ANCHOR_BUDGET = 5          # per cent of the page's judged runs, as 18 uses
    ANCHOR_WIDTH_TOL = 1.5     # pt; the render reproduced the run's own ink width
```

The measurement itself is a **text-inside-box offset taken from the box's centre** (`:2581–2584`):

```java
            scx, scy = (sb.x0 + sb.x1) / 2.0, (sb.y0 + sb.y1) / 2.0
            gcx, gcy = (gb.x0 + gb.x1) / 2.0, (gb.y0 + gb.y1) / 2.0
            dx = (gxl - gcx) - (sruns[i]["xink"] - scx)
            dy = (gy - gcy) - (sy - scy)
```

and the acquittal (`:2589`): `if abs(dx) <= ANCHOR_TOL_PT and abs(dy) <= ANCHOR_TOL_PT: anchored += 1`.

Four exits, from the header at `:2368–2372`:

| exit | condition | budget |
|---|---|---|
| `lost` | text is in the render and **no shape encloses it** | counted, page fails on budget |
| `unjudged` | render's enclosing box is a different object | no verdict |
| `moved` | **same box**, text > 3.0 pt off it, and ink width reproduced to 1.5 pt | page fails if `n_out > max(2, 5 % of n_judged)` **or** `n_out == n_judged` **or** `hard_out` |
| `hard_out` | boxes differ, text is where it was, **and** `_box_moved(sb, gshapes, sshapes)` | **no budget — one run fails the page** |

`_box_moved` (`:2471–2496`) is a size-class test only: `_class_count(a, gshapes) >= _class_count(a, sshapes)`
— "a shape of the source box's size still exists on the render page, at least as many as the source had".
It has **no position term**.

**What this means for the question.** Because `dx`/`dy` are offsets *relative to the box's own centre*, a
shape whose anchor is 40 pt wrong moves the box **and** the text together and reads `0.00`. Anchor
placement error is invisible to this check. So:

* *wrong `wp:positionH/positionV` `relativeFrom`* — **refuted**; and the shipped value is the correct one
  (`relativeFrom="page"`) **[measured-XML]**.
* *missing `wp:wrap*`* — **refuted**; `<wp:wrapNone/>` is emitted and present **[measured-XML]**.
* *`behindDoc` / `relativeHeight` semantics* — **refuted as a position mechanism**; `behindDoc="1"` is
  z-order, and z-order does not move ink. `relativeHeight` is monotonic per shape (`100034465`, …).

### 1.2 `60_text_column_right_edge` — `verify_google.py:2680–2978`

Tolerances (`:2713–2718`), verbatim:

```python
    RIGHT_OVERRUN = 6.0
    RIGHT_UNDERRUN = 8.0
    COL_MIN_LINES = 3       # a left-edge cluster is a column if it holds this many lines
    COL_MIN_SHARE = 0.05    # ... or this share of the page's body lines, if larger
    SLACK_CAP = 40.0        # one word wider than this is a token, not a word - see edge()
```

The estimator, `edge()` (`:2811`, docstring `:2820`): **"THE EDGE IS THE COLUMN'S WIDEST LINE."**

```python
        v = sorted(b[2] for b in col)
        w = sorted(b[2] - b[0] for b in words if abs(b[0] - left) <= 10)
        one_word = w[len(w) // 2] if w else 0.0
        return v[-1], min(SLACK_CAP, one_word)
```

The verdict (`:2965–2974`):

```python
            if rg > rs + RIGHT_OVERRUN + slack:
                over += 1
            if rg < rs - RIGHT_UNDERRUN - slack:
                under += 1
        s_max = max((b[2] for b in page_lines(src[i])), default=0)
        far = sum(1 for b in page_lines(gd[i]) if b[2] > s_max + 3 * RIGHT_OVERRUN)
        if far >= 2 and not over:
            over += 1
    c["60_text_column_right_edge"] = (over, under, over == 0 and under == 0)
```

Columns are **clusters of left edges** (`columns()`, `:2778`): `if groups and b[0] - groups[-1][0][0] <= 10`,
minimum `max(COL_MIN_LINES, 5 % of body lines)`. Header/footer bands are `BAND = 0.06` of page height.
Lines are ink runs split at any internal gap `>= GUTTER = 2.0` pt (`page_lines_t`, `:2747`).

**What this means for the question.** The quantity compared is `max(right edge of a line's ink)`. That is a
**glyph-advance** quantity: it is the sum of the advances of the words on the line plus where the line
starts. The candidates therefore reduce as follows:

| candidate | can it move `rg`? | evidence |
|---|---|---|
| `w:cols w:w` | **No.** The engine never emits a column count — `<w:cols w:space="0"/>`, one column **[measured-XML]** — and the check buckets by **left edge**, never by a declared column. `DocxWriter.java:2441` says so: "…one column, so a page that reads ACROSS was written as a page…" | check code + XML |
| `w:tblW` / `w:tcW` | **No** for the body column. These are dxa on tables (`:2214`, `:2303`) and only reach cell text, which `page_lines` splits into its own runs and which no column cluster of ≥3 left-aligned lines holds. | engine source |
| `w:jc` | **No.** Measured in Google: `w:jc=distribute` is normalised to `both` on import, and `both` leaves a one-line paragraph unwrapped (ATTEMPTS 28 Nov 22:39). Right-alignment is inert for the same reason: the paragraph has no right indent to align against. | **[measured-store]** |
| trailing space | **No.** Trailing spaces add no ink; `page_lines_t` filters `sp["text"].strip()`. | check code |
| `w:pgMar w:right="0"` + `w:ind w:right="0"` | **Yes, as a permission** — it removes the only thing that could stop a line, so a *wider* face overruns instead of wrapping. Measured in the XML and named in the check's own comment. | **[measured-XML]** `<w:pgMar w:top="0" w:right="0" w:bottom="0" w:left="0" w:header="0" w:footer="0" w:gutter="0"/>` and `<w:ind w:left="1547" w:right="0" w:firstLine="0"/>` |
| **the face's advances** | **Yes — this is the mechanism.** | **[measured-store]**, §2.2 |

---

## 2. The XML construct found, with documents and snippets

### 2.1 59 — the shape is an anchored drawing, and the anchor is already right

From `benchmarks/gverify-stage/marksheet-subject-left-marks-right.docx`, `word/document.xml`
**[measured-XML]**, 10 `wp:anchor`, 5 `<wp:wrapNone/>`:

```xml
<wp:anchor distT="0" distB="0" distL="0" distR="0" simplePos="0" relativeHeight="100034465"
           behindDoc="1" locked="0" layoutInCell="1" allowOverlap="1">
  <wp:simplePos x="0" y="0"/>
  <wp:positionH relativeFrom="page"><wp:posOffset>576000</wp:posOffset></wp:positionH>
  <wp:positionV relativeFrom="page"><wp:posOffset>576001</wp:posOffset></wp:positionV>
  <wp:extent cx="304800" cy="304800"/>
  <wp:effectExtent …/>
  <wp:wrapNone/>
  <wp:docPr id="100001" name="Shape 100001"/>
```

`576000` EMU = 45.35 pt; `304800` EMU = 24 pt square. Engine origin: `DocxWriter.java:2666–2676`,
`:3026–3036`, `:5692–5704` — all three emitters write the same shape:
`<wp:positionH relativeFrom="page">`, `<wp:positionV relativeFrom="page">`, `<wp:wrapNone/>`,
`behindDoc="1"`, `relativeHeight` monotonic. The class comment at `:26–27` states the design:
"a `wp:anchor` whose `positionH`/`positionV` are taken straight from the page, `relativeFrom="page"`, in
EMU (1 pt = 12700 EMU)".

**No construct in this XML can produce a 59 conviction.** Not found: any `wp:positionH` with
`relativeFrom` of `paragraph`, `margin`, `column` or `character`; any anchor missing its `wrap*` child; any
`behindDoc="0"` on a background or stamp. What 59 actually convicts on is a **vertical** offset, and the
vertical construct is the one the parallel investigation already established: `w:spacing w:before` +
`w:line` + `w:lineRule="exact"`.

### 2.2 60 — the construct is `w:rFonts`, not a width

Same file **[measured-XML]**, the paragraph prologue and the run properties:

```xml
<w:ind w:left="1547" w:right="0" w:firstLine="0"/></w:pPr>
<w:r><w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:cs="Arial"/><w:b/>
     <w:color w:val="111111"/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr>
```

The section has **zero margin on all four sides**, so the text area is the full 11906 twip page:

```xml
<w:sectPr><w:pgSz w:w="11906" w:h="16838"/>
  <w:pgMar w:top="0" w:right="0" w:bottom="0" w:left="0" w:header="0" w:footer="0" w:gutter="0"/>
  <w:cols w:space="0"/><w:docGrid w:linePitch="360"/></w:sectPr>
```

The family written into `w:rFonts` is decided in exactly one place, `DocxWriter.faceName(String)`,
`DocxWriter.java:7534–7594`: it strips `ABCDEF+` subset tags, strips the `PSMT/PS/MT` foundry suffixes,
looks the base name up in `BASE14`, strips style suffixes, and **otherwise returns the PDF's own family
name verbatim**. There is no metric-twin table beyond `BASE14` (the 14 PostScript faces) — a grep for
`DejaVu` in the writer finds only comments, and `Libre Baskerville` appears nowhere in the tree.

So a PDF set in `DejaVuSerif` is written as `w:rFonts w:ascii="DejaVuSerif"`, a family Google Docs does
not carry. Measured consequence **[measured-store]**, ATTEMPTS 2 Dec 13:34:

> "68 of 214 source PDFs are set in DejaVu faces Google Docs does not carry; the .docx declares DejaVuSerif
> faithfully and Google substitutes ArialMT, rendering the same words with the same breaks 15.2 % narrower
> (313_power_of_attorney: source max right 538.6 pt vs Google 480.1 pt, 30 of 30 line texts identical).
> 60_text_column_right_edge is therefore RIGHT, not a false positive, and 29 of its 48 corpus-wide failures
> are inside the 68."

−58.5 pt against a branch of `8.0 + slack` (slack = median word width, p50 24.0 pt) — an `under` by ~26 pt
beyond tolerance, on a page whose line **texts and break points are identical**. That is the mechanism.

---

## 3. Ranked mechanism candidates, each with a one-document, <10-minute test

### 59_shape_anchor

**M1 — the text sits 3.2–3.65 pt low inside an unchanged box, just past the 3.0 pt tolerance. [rank 1]**
Measured on `52_one_cm_margin_wide_body` (ATTEMPTS, 26 Nov 01:45): "All convictions are same-box,
dy +3.2 to +3.65 pt". 3.0 pt is the acquittal, so every one of those runs is over by 0.2–0.65 pt.
*Discriminating test:* render one document; print, per judged run, `dy` and the enclosing box's
`y0/y1` and the run's baseline. If the render's box top is **identical** to the source's and the text is
3.2 pt low, the cause is the line box (`w:spacing w:line` / `w:lineRule="exact"`), not the shape.
One `w:before` −64 twip edit on **one** paragraph, re-render, expect `dy ≈ 0`.

**M2 — `hard_out` via `_box_moved`: the box is a different object and a same-size shape elsewhere convicts with no budget. [rank 2, check-side]**
The repo's own audit, `FINDINGS/59-C-SPEC-1030.md:§0`: the tripwire "convicts a document when a shape of
the source box's size exists *anywhere* on the render — including **at the source box's own position**",
and adding a position term plus the dead `_same_object` test "clears **2 of the 45** documents … the number
of documents that go **CLEAN** from this change is **0 or 1**". `HANDOFF.md:19` reads "Do NOT open 59-C as
written - falsified 29 Nov."
*Discriminating test:* on the three solo-59 documents, monkey-patch `_box_moved` to also require
`|a.x0-b.x0|<=2 and |a.y0-b.y0|<=2`; re-score the **stored** export. No `.docx` change, no Drive call —
under a minute. If the check flips to pass, the class is a check defect, not an engine defect.

**M3 — `lost`: the outline is gone from the render. [rank 3]**
Header names the known source: "the rotated-CTM drop, `PdfToWord.java:4231`".
*Discriminating test:* on a stamp document (`01_stamp_rotated_15deg_upright`), count `lost` runs and check
whether the source's enclosing rect still exists in the render's `get_drawings()`. If not, the shape was
dropped, not misplaced — and that is `14_filled_shapes`' construct too.

**Refuted, do not test:** `relativeFrom` wrong; missing `wp:wrap*`; `behindDoc`/`relativeHeight` (§2.1).
The three engine probes already run on 59 are inert or destructive: `w:hRule atLeast→exact` on all 6 rows
gave a **byte-identical render** (59 source=18 render=15, unchanged); `w:lineRule exact→atLeast` on 37
paragraphs **destroyed the document** (2 pages instead of 1, `23_line_pitch` 17.0→23.0).

### 60_text_column_right_edge

**M1 — face substitution: the declared family has no metric twin in Google. [rank 1, measured]**
Direction depends on the substitute: DejaVu → ArialMT is **15.2 % narrower** → `under`;
a wider substitute → `over` because `w:pgMar w:right="0"` leaves nothing to wrap at.
*Discriminating test (already run twice, reproducible in ~2 min of local work plus one upload):*
`313_power_of_attorney` and `321_*` with `DejaVuSerif` renamed to `Libre Baskerville` in
`word/document.xml` only — measured in Google: **41/42 → 42/42 both**, widest right edge
**480.1 → 544.8 pt** and **538.7 pt**, 30/30 and 34/34 line texts identical (ATTEMPTS 2 Dec 14:48;
`FINDINGS/DEJAVU-SERIF-RENAMED-LIBRE-BASKERVILLE-5-CLEAN-IN-GOOGLE-01DEC-fixer.md`).
Note the probe also measured `DejaVuSans` and a name-matched embedded `odttf`: both **no-ops in Google**
(right edge 400.0 pt in every arm) — so embedding is refuted, renaming is not.

**M2 — `w:pgMar w:right="0"` + `w:ind w:right="0"`: nothing constrains the right edge, so an overrun never wraps. [rank 2]**
This is the construct the check's own comment names: "the .docx carries `w:pgMar right="0"`
(`DocxWriter.java:1610`) and `w:ind … right="0"` (`DocxWriter.java:2607`), so a left-aligned paragraph has
no right constraint at all and its text area is the whole 595 pt paper while the source's column ended at
539. 57 documents in the corpus overrun the right edge and 52 of them still pass `45_char_accuracy` — the
text is not garbled, it is unwrapped."
*Discriminating test:* on one overrun document, write `w:ind w:right` = (page width − source column edge)
in twips for the body paragraphs only and re-render. If the widest line stops at the source edge and
`45_char_accuracy`/`17_matched_runs` do not regress, this is a live lever. **Risk:** a right indent that
is 1 twip too tight re-breaks a line and trades 60 for `23_line_pitch` + `07_table_rows` — the corpus has
been burned by exactly that on `52_one_cm_margin_wide_body`. Test on one document before any batch.

**M3 — the estimator, not the document. [rank 3, check-side]**
`edge()` returns the **widest line**, so a single long token, a caption or a merged table row sets the
column edge. The check has already been fixed four times for this (`:2700–2712`, fixes (a)–(d)).
*Discriminating test:* on one failing document, print `rs`, `rg`, `slack` and the text of the line that
produced each. If `rg` comes from a line whose text is identical to the source's and whose left edge is
identical, the residual is pure advance width → M1.

**Refuted, do not test:** `w:cols w:w` (never emitted, and the check ignores it); `w:jc` (`distribute` is
normalised to `both` by Google and is inert; a right-tab pin was measured **worse**: 41/42 → 39/42, body
edge 478.1 → 440.4 pt, ATTEMPTS 29 Nov 18:12); trailing space (no ink).

---

## 4. Which is cheaper, and the minimal patch

**60 is cheaper, by a wide margin.** 59 has no measured engine lever: its convictions are a 0.2–0.65 pt
overshoot of a 3.0 pt tolerance (M1), its one hard tripwire is a check-side defect the repo has already
falsified with a written "do not open" (M2), and its only remaining engine story is a dropped rotated CTM
(M3) that is `14_filled_shapes`' construct as much as its own.

### Recommended patch — 60, `DocxWriter.faceName`

**File:** `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`
**Function:** `static String faceName(String font)` (`:7534`), one insertion point.

After the `BASE14` lookup and the style-suffix strip, before the final `return f;`, add a metric-twin
lookup on the resolved family:

```java
    // A family Google Docs does not carry is substituted by the reader, and the substitute's
    // advances are not the page's: DejaVu Serif comes back as ArialMT, 15.2 % narrower, on
    // 68 of 214 source PDFs. The words and the break points survive and the column's right
    // edge does not, which is 60_text_column_right_edge. A twin is a family whose prose width
    // matches the source face, so the line the page drew still ends where the page ended it.
    String twin = METRIC_TWIN.get(base.toLowerCase(Locale.ROOT));   // base = pre-BASE14 name
    if (twin != null) return twin;
```

with the table (widths from `FINDINGS/DEJAVU-SERIF-RENAMED-LIBRE-BASKERVILLE-…-01DEC-fixer.md`:
prose-width match **+0.00 %** vs Arial's **−13.06 %**):

```java
    private static final Map<String, String> METRIC_TWIN = new HashMap<>();
    static { METRIC_TWIN.put("dejavuserif", "Libre Baskerville");
             /* dejavusans twin: not established — no Google family measured within 13 % */ }
```

**Predicted effect, stated as measured vs inferred:**

* **Measured** (live Google, two arms): `313_power_of_attorney` 41/42 → **42/42**,
  `321_*` 41/42 → **42/42**; widest right edge 480.1 → 544.8 / 538.7 pt against a source 538.6;
  30/30 and 34/34 line texts identical. A five-document solo-60 run went "41/42→42/42 and 46/47→47/47".
* **Inferred:** 29 of 60's 48 corpus-wide failures are inside the 68 DejaVu documents
  (`FINDINGS/DEJAVU-FACE-GOOGLE-SUBSTITUTES-02DEC-relay.md`), so the ceiling for this one line is
  **~29 documents moved, of which the clean count is smaller** — `classpick.py --leverage`'s 18.1 is a
  *share*, not a count. Expect a floor of **+2 to +5 clean**, with the rest blocked by 18_displacement,
  which travels with 60 on 8 documents.
* **Two caveats, both measured:** (i) the patch **trades against `53_embedded_faces`**, which requires the
  `.docx` to declare the family the PDF drew — renaming DejaVu Serif to Libre Baskerville removes a face
  from the declared set and can fail 53 (`FINDINGS/60_text_column_right_edge-vs-53_embedded_faces-DEJAVU-UNSATISFIABLE-01DEC-fixer.md`;
  the `SAME_FACE` admission in the 01 Dec attempt exists to pay this). Check `regress.py --check` in both
  formats before keeping it. (ii) The rename **must be committed** — ATTEMPTS 2 Dec 02:01 records the fix
  being applied and the build compiling from the committed tree, leaving `DejaVuSerif` in the output and
  **0 documents moved**.

**Do not** spend the slot on 59. If 59 must be touched, the cheapest live move is check-side (M2's
position term on `_box_moved`, a sub-minute re-score against stored exports) and the repo already records
its ceiling as **0 or 1 clean documents**.

---

## 5. Measured vs inferred — one table

| claim | status |
|---|---|
| 59 compares text offset to box centre in points, tol 3.0, budget 5 %, `hard_out` unbudgeted | measured (code, `:2374–2377`, `:2581–2589`, `:2635`) |
| shape XML is `wp:anchor relativeFrom="page"` + `<wp:wrapNone/>` + `behindDoc="1"` | measured-XML (`marksheet-subject-left-marks-right.docx`), 10 anchors |
| 59 convictions are same-box `dy +3.2 … +3.65 pt` | measured (`ATTEMPTS.json` 26 Nov 01:45, `52_one_cm_margin_wide_body`) |
| 59 has no engine lever (3 probes inert/destructive) | measured (`ATTEMPTS.json` 26 Nov 01:45–01:48) |
| 59-C check-side ceiling is 0–1 clean | measured (`FINDINGS/59-C-SPEC-1030.md:§0`, 24 Nov census) |
| 60 compares widest body line's right edge, `over` at +6.0+slack, `under` at −8.0−slack | measured (code `:2713–2718`, `:2811`, `:2965`) |
| section is `w:pgMar right="0"`, body `w:ind w:right="0"`, `w:cols w:space="0"` (single column) | measured-XML |
| DejaVu absent from Google → ArialMT 15.2 % narrower → `under` | measured (`ATTEMPTS.json` 2 Dec 13:34; `313` 538.6 vs 480.1 pt) |
| rename to Libre Baskerville gives 42/42 on 313 and 321 | measured (Google, `ATTEMPTS.json` 2 Dec 14:48) |
| embedding `odttf` and `w:spacing` compensation are no-ops in Google | measured (`ATTEMPTS.json` 29 Nov, 2 Dec) |
| `w:cols`/`w:jc`/trailing space cannot move `rg` | inferred from check code + XML, with `w:jc` corroborated by the distribute probe |
| ceiling ≈ 29 documents for the rename; floor +2–5 clean | **inferred** — the 29 is from the finding's own count, the clean yield is not in the store |
| corpus `.docx` for these documents | **not in the clone** — 4 `.docx` only, under `benchmarks/gverify-stage/`; the store is 244 verdict JSONs |

## Open questions

1. No shipped `.docx` for `313_power_of_attorney`, `302_radiology_report`, `52_one_cm_margin_wide_body`
   or any of the three solo-59 documents exists in the clone, so the DejaVu `w:rFonts` snippet and the
   59 `dy` block are quoted from the engine and the store rather than from those files. A corpus snapshot
   (`benchmarks/corpus-extra/` or an S3 key) would let the exact `w:rFonts`/`w:spacing` of those
   documents be quoted directly.
2. Whether the `SAME_FACE` admission that lets the DejaVu rename pass `53_embedded_faces` is present at
   HEAD: the ATTEMPTS log names it, the grep for `SAME_FACE` in `DocxWriter.java` returns nothing — it
   may live in `PdfToWord.java` or have been reverted with the fix. This decides whether the patch is one
   insertion or two.
3. `DejaVuSans` (not Serif) has no measured twin within 13 % of its width
   (`FINDINGS/ExplA-01-…-NO-GOOGLE-FAMILY-IS-WITHIN-13-6-PERCENT-OF-DEJAVU-03DEC-fixer.md`); how many of
   the 68 DejaVu documents are Sans rather than Serif is not stated in what I read, so the patch's true
   corpus reach is bounded above by 68 and below by the Serif share, which I could not measure here.
