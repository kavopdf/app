# Prakashan_Print_Fidelity_Handbook — why Google adds a page

18 Dec 2026. Read-only diagnosis. Nothing in the repository was modified, no engine source touched, no
check or detector weakened or edited, no file deleted.

**Headline.** The page Google adds is **not** the page the refusal census names. Google inserts it at
**page 9**, where the tail of **source page 8** (the last two rows of the *Script and face register*
table plus the closing note) is pushed onto a sheet of its own. Google's page 11 is source page 10,
rendered on its own page exactly as the source draws it. Every page after source page 8 shifts down by
one, which is why the store records "got 11, want 10, extra page 11".

**The construct.** A `w:cantSplit` table row whose cell holds text set in a face with a large natural
line height (**Noto-Nastaliq-Urdu**, measured here at ≈ 2.3–2.6 em), written as several paragraphs each
carrying a sub-point `w:line` under `lineRule="exact"`. LibreOffice and Word honour those exact lines
and the row stays at the pitch the page drew. Google lays **one natural line box per paragraph**,
whatever `w:line` says, so the cell is 2.2× taller in Google than in the file — and because the row is
`cantSplit` the growth cannot be absorbed or split: the row grows in place and everything below it
moves down by the growth. On source page 8 that growth is **145 pt** on a page the writer's own model
believes has **85.75 pt** of slack. The page goes over by ~59 pt and Google breaks it.

---

## (a) Evidence gathered

### a.1 Which .docx the pipeline actually measured — verified

The store record for this document carries a `docxml` hash:

    benchmarks/gverify/Prakashan_Print_Fidelity_Handbook.json
      {"status":"page_count_refused","pages":11,"want":10,"at":"2026-12-18T11:50:42",
       "extra_pages":[{"page":11,"words":170,"chars":852,"drawings":23,"images":41}],
       "export":"Prakashan_Print_Fidelity_Handbook.refused.pdf",
       "docxml":"e26d74a2601b269a19efcbf3bb3a8cc487ba5aa4ab48422d0ce1e0f108fae8b2",
       "engine":"4c4ab5349244b4f2"}

`benchmarks/DOCX-HASHES.json` carries the same value for this stem, so the store's `docxml` is also the
tree's recorded hash.

I hashed `word/document.xml` for **every** `.docx` in the clone (60 files, including `benchmarks/gv-auto/`,
`benchmarks/gverify-stage-12dec-bodgap/`, `probe-docx/`, `tools/p2w-bench/PROBE-03DEC/` and the
`FINDINGS/evidence-*` probes). **No file in the repository matches.** In particular:

    benchmarks/gv-auto/Prakashan_Print_Fidelity_Handbook.docx
        file 4,281,672 bytes   word/document.xml sha256 204573ac9b714b4c…   NOT the measured build

The build directory the pipeline uses (`/scratch/work/p2w/out`, `gverify.OUT`) does not exist on a fresh
pod, and the engine cannot be rebuilt here (no JVM in this sandbox; the app is a Gradle/Android project),
so I could not regenerate the bytes.

**I found the measured bytes on the release the store's own run published.** `gpage.py` uploads the exact
`.docx` it measured to a GitHub release and records its hash; the run that wrote this store record used
tag `base-18dec-fixer` (created 2026-12-18T11:43:40Z, seven minutes before the record at 11:50:42):

    $ gh release download base-18dec-fixer --repo kavopdf/app \
          --pattern Prakashan_Print_Fidelity_Handbook.docx
    file 4,281,835 bytes
    word/document.xml sha256 = e26d74a2601b269a19efcbf3bb3a8cc487ba5aa4ab48422d0ce1e0f108fae8b2   MATCH
    word/document.xml length  = 1,012,239 bytes

**Verified file: the release asset `Prakashan_Print_Fidelity_Handbook.docx` on tag `base-18dec-fixer`.**
It is the measured build because its `word/document.xml` sha256 equals the store record's `docxml`
character for character. (Verification is by `word/document.xml` only, which is the identity the pipeline
itself uses — `gstamp-docxml.py`: *"`word/document.xml` is deterministic for a given engine"*.)

### a.2 The render was reproduced, and it is the store's render

I put that exact file through the same path `gpage.py` uses (Drive import converted to a Google Doc, then
export to PDF; `GOOGLEDRIVE_UPLOAD_FROM_URL` with `mime_type=application/vnd.google-apps.document`, then
`GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` → PDF), into the pipeline's own staging folder
`1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA`, under a name nobody else uses (`…__diag18dec`). PyMuPDF on the export:

| | pages | page 11 chars | words | drawings | images |
|:--|--:|--:|--:|--:|--:|
| store record (11:50:42) | 11 | 852 | **170** | **23** | **41** |
| my export of the same bytes | 11 | 1086 | **170** | **23** | **41** |

Words, drawings and images are identical; the char count differs only because the two instruments count
whitespace/zero-width differently. **The 11 pages reproduce on the measured bytes.**

LibreOffice on the same file: **10 pages** (`soffice --headless --convert-to pdf`). Source PDF: **10 pages**
(595.3 × 841.9 pt). So the defect is Google-only, as the brief says.

### a.3 Where the extra page actually is — the folio test

Each source page except the first carries a folio (`n / 10`). Reading the folios out of the two renders:

    SRC  pages 2..10 carry folios 2..10
    GOOG  page 7 → "7 / 10"   page 9 → "8 / 10"   page 10 → "9 / 10"   page 11 → (folio "10 / 10", rasterised)

Word-set matching per page agrees:

    GOOG p7  → src p8? no: src p7 (Jaccard 1.00)     GOOG p10 → src p9 (0.93)
    GOOG p8  → src p8 (0.76)                          GOOG p11 → src p10 (0.48)
    GOOG p9  → src p8 (0.34)

So: source pages 1–8 occupy Google pages 1–8 and 9; **Google page 9 is the page that should not exist**,
and source pages 9 and 10 are pushed to Google pages 10 and 11. The refusal census names "page 11"
because its instrument describes the *last* page of a render whose count is wrong — the added sheet is
page 9, and it holds the tail of **source page 8**, not the tail of source page 10.

### a.4 What is on the added page, and what it costs

Source page 8 draws a 6-row, 3-column card grid (18 language cards) and then a 9-row
*Script and face register*. In Google the same page ends two rows early:

    GOOG p8  last row  "Gujarati, Gurmukhi, Odia · LTR"   y = 807.3 .. 817.3   (text bottom 817.3)
    GOOG p9  "Arabic · RTL"  y=6.1 | "Cyrillic, Greek, Latin · LTR" y=25.9 | closing note y=58.6 | folio "8 / 10" y=77.8

Measuring the same three card labels in both renders gives the growth directly (the labels are identical
text, so the rows can be paired):

| card row | source y | Google y | row pitch in source | row pitch in Google | growth |
|:--|--:|--:|--:|--:|--:|
| PUNJABI / ODIA / **URDU** (trHeight 1270 tw = 63.5 pt) | 345.2 | 298.9 | 63.9 | **162.9** | **+99.0** |
| ARABIC / RUSSIAN / GREEK (trHeight 1270 tw = 63.5 pt) | 409.1 | 461.8 | 63.9 | **136.6** | **+72.7** |
| FRENCH / GERMAN / SPANISH (trHeight 1170 tw = 58.5 pt) | 473.0 | 598.4 | 63.9 | 42.4 | — |

Total growth of the card table: **+171.7 pt**. The whole page above it sits 46.3 pt higher in Google, so
the net shift at the *Script and face register* heading is +125.4 pt (measured +119.7).

### a.5 The XML of the two cells that grow

`word/document.xml` of the verified file, the card table, row 3 (the row with URDU in it):

    <w:trPr><w:trHeight w:val="1270" w:hRule="atLeast"/><w:cantSplit/></w:trPr>
    cell 2 (URDU), 9 paragraphs, every one w:lineRule="exact":
      p0 before=118 line=146  Noto-Sans           sz=12  'URDU'
      p1 before=0   line=264  Noto-Nastaliq-Urdu  sz=21  'اداب'
      p2 before=0   line=254  Noto-Nastaliq-Urdu  sz=21  'آ'
      p3 before=0   line=55   Noto-Nastaliq-Urdu  sz=13  'سض'
      p4 before=0   line=168  Noto-Nastaliq-Urdu  sz=13  'طوط یں وا ح ہے۔'
      p5 before=0   line=34   Noto-Nastaliq-Urdu  sz=13  'ض'
      p6 before=0   line=40   Noto-Nastaliq-Urdu  sz=13  'ہ د اوی ئی ر م ا'
      p7 before=0   line=190  Noto-Nastaliq-Urdu  sz=13  'یتض'
      p8 before=0   line=142  Noto-Sans           sz=11  'ودرا · Nastaliq · RTL'
      declared cell height = 70.55 pt

Row 4's ARABIC cell is the same shape: 8 paragraphs, all exact, `Noto-Nastaliq-Urdu`, declared 58.65 pt.
Note the paragraph pitches: **1.7 pt, 2.0 pt, 2.75 pt, 4.2 pt, 9.5 pt** — the writer has split one drawn
Nastaliq line into six fragments and given each fragment a sub-point exact line, which is how it keeps
LibreOffice faithful to a 6.5 pt face at a 2.4 em line height.

What Google lays for those same paragraphs, read off the export (the advance between consecutive text
lines inside that cell, `before` is 0 on p3–p7 so the advance is the line box alone):

    p1 → p2   27.3 pt     (declared 13.2)
    p2 → p3   26.6 pt     (declared 12.7)
    p3 → p4   16.2 pt     (declared  2.75)
    p4 → p5   17.9 pt     (declared  8.4)
    p5 → p6   15.3 pt     (declared  1.7)
    p6 → p7   14.7 pt     (declared  2.0)

A paragraph declared at **1.7 pt** is laid at **15.3 pt**. The ratio for a 6.5 pt Nastaliq run is
2.3–2.5 em; for a 10.5 pt run it is ≈ 2.6 em. The cell Google lays is **157.8 pt tall where the document
declares 70.55 pt** (2.24×), and the row Google lays is **162.9 pt where `w:trHeight` says 63.5 pt**.

### a.6 Full construct census of the verified file (every candidate in the brief)

`word/document.xml`, 1,012,239 bytes, 903 `w:p`, 12 `w:tbl`, 317 `w:tc`:

| construct | count in the file | note |
|:--|--:|:--|
| `w:sectPr` | **1** | `<w:pgSz w:w="11906" w:h="16838"/>` (A4) `<w:pgMar top/right/bottom/left/header/footer = 0/>` `<w:cols w:space="0"/>` `<w:docGrid w:linePitch="360"/>` |
| `w:br w:type="page"` | **9** | one per page boundary; the 10 pages are 10 explicit regions, not natural flow |
| `w:trHeight` | **80** | 79 `hRule="atLeast"`, **1** `hRule="exact"` (`w:val="9006"`, 450.3 pt) |
| `w:cantSplit` | **80** | on **every** row that declares a height — i.e. all 80 |
| `w:keepNext` | **0** | — |
| `w:keepLines` | **0** | — |
| `w:widowControl` | **0** | — |
| `w:pageBreakBefore` | **0** | — |
| `wp:anchor` | **502** | every one `simplePos`, `wrapNone`, `behindDoc`, `wp:positionH/V relativeFrom="page"` with an absolute `posOffset` |
| `wps:txbx` (textboxes) | **349** | text placed at an absolute page y, not flowed |
| `w:lineRule="exact"` paragraphs | **805** | of 903; the other **98** are `lineRule="auto"` (line=240) |
| `w:snapToGrid w:val="0"` | 903 | grid snapping is off everywhere, so `docGrid linePitch=360` cannot act |

Per-region declared flow (sum of `w:before + w:line` per paragraph and `w:trHeight` per row, the engine's
own `spacingTw` model), against the 841.9 pt A4 height:

| region (= source page) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | **8** | 9 | 10 |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| declared flow (pt) | 423.5 | 214.2 | 199.6 | 380.1 | 749.4 | 130.6 | 821.4 | **756.2** | 654.4 | 762.6 |
| slack to 841.9 | 418 | 628 | 642 | 462 | 93 | 711 | 21 | **86** | 188 | 79 |

### a.7 The engine's model, as read in the source

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` (11,226 lines):

* **`spacingTw(CharSequence xml)` (:694)** — the page's height. It walks the XML and, on `<w:tbl>`, raises
  `depth` and stops counting anything inside; a cell's `w:before`/`w:line` are skipped with the comment
  *"A cell's line is not the page's height: the row it sits in already carries that height as its own
  w:trHeight, and counting both charges a table twice."* A table therefore costs **`w:trHeight` only** —
  it does not even take `max(trHeight, declared cell content)`. `w:txbxContent` is skipped too.
* **`autoBoxDeficitTw(CharSequence xml)` (:781)** and **`autoBoxDeficitOfParagraph` (:808)** — the only
  place the writer predicts what Google charges instead of what it declared. `GOOGLE_LINE_EM = 1.18f`
  (:192), documented as *"the line box Google actually lays… Google Docs does not implement
  lineRule="exact", so a flow line written as w:before=pitch + w:line=hairline is laid by Google at
  pitch + its own line height and the page runs long"*. Three gates narrow it: it **skips `<w:tbl>`**
  (same `depth++`), it **skips text boxes**, and a paragraph is charged only if it is
  `lineRule="auto"` **and** carries more than one `w:sz`.
* **`loFaceEm(String face)` (:961)** — a measured per-face line height table
  (`NotoSansDevanagari 1.3036`, `NotoSerifTamil 1.5586`, `NotoSans 1.3636`, `Times New Roman 1.1517`,
  `Liberation Sans 1.1509`), returning **-1 for any unmeasured face**, and **`loFaceEm` has no entry for
  `Noto-Nastaliq-Urdu`**.

Consequence on this document: 805 of 903 paragraphs are `lineRule="exact"`, so
`autoBoxDeficitOfParagraph` charges **none** of them (`!auto` → return 0); every paragraph inside a table
is skipped before it is even looked at; and the face that grows is not in the face table. The writer's
page model therefore sees page 8 at **756.2 pt of 841.9** and believes it has 86 pt spare.

### a.8 Source page 10 versus the render (the brief's step 4)

Source page 10 = region 10 = 14 flow items (11 paragraphs, 3 tables) + 41 anchored drawings, declared
762.6 pt. In the render it lands on **Google page 11, intact and on a page of its own**:

* its header, section number, heading, intro, *Record of issue* table, second table and seal note all
  appear, and the change table sits at y = 750.5–818.9 where the source draws it at 614.5–657.0
  (**+136 pt**);
* the folio "10 / 10" and the whole *COLOPHON* block (heading + 1,210 characters of text) **are** drawn,
  at exactly the page-absolute y their anchors carry (683.3–791.1 in the render, 682.6–782.2 in the
  source) — Google rasterises those page-anchored text boxes into shape images, so they are images in
  the export, not missing text;
* because the flow grew 136 pt while the anchored colophon stayed at its absolute y, the change table now
  **overlaps** the colophon on that page — a separate, visible defect, not the page count;
* region 10 still fits: its Google flow ends at 818.9 pt of 841.9 (23 pt to spare). It is *nearly* the
  same defect, one page short of showing it.

So the answer to "what our render puts on page 11" is: **source page 10, and nothing that belongs to
page 9**. The +1 page is the sheet carrying the tail of source page 8.

---

## (b) Candidate constructs, ranked, with what was ruled out and how

**1. `w:cantSplit` row + sub-point `lineRule="exact"` cell paragraphs in a large-line-height face — the
cause.** Ranked first on three independent readings: it is the only construct that differs between the
page that broke and the nine that did not (39 of the document's 84 `Noto-Nastaliq-Urdu` runs are in
region 8; region 1 also carries 45 of them and does **not** break, because it has 418 pt of slack — the
same construct, no defect); the measured growth of the two rows (99.0 pt and 72.7 pt) accounts for the
measured page shift (+125.4 pt predicted from the row growths, +119.7 pt observed); and the arithmetic
closes — model 756.2 pt + cell growth 145.1 pt = **901.3 pt**, i.e. **59.4 pt over** the 841.9 pt sheet,
against a measured spill of the last two register rows plus the closing note (≈ 61–71 pt) onto the next
page.

**2. `w:trHeight` + `hRule="atLeast"` alone (the "Google moves a row whose declared height it cannot
satisfy" reading in `18DEC-A-PAGE-BOUGHT-WITH-INK…` §7).** Partly right, and ruled out as *the* cause by
arithmetic: the engine's own measured staircase `laidTw(d) = (round(d/15)+1)*15` (:109) makes a declared
row at most **0.75 pt** taller in Google. Page 8 has 15 rows → ≤ 11.3 pt, against a 59.4 pt overrun.
The `atLeast` declaration is not exceeded by the declared cell content on any of the 15 rows either
(max `cellmax − trHeight` = +7.05 pt, row 3 only), so `atLeast` growth as such is not the mechanism —
what grows is the content Google lays, not the declaration it compares against.

**3. `cantSplit` as the cause.** Ruled out as cause, kept as amplifier. It is present on all 80 rows and
all 80 are `atLeast`, so it cannot separate page 8 from pages 1–7. It decides *where* the break falls
(at a row boundary, which is why 2 whole rows + the note move rather than half a row). Prior work
(`18DEC-A-PAGE-BOUGHT-WITH-INK…` §7) recorded `cantSplit` removal making this document worse
(11 → 19 pages), i.e. removing the attribute does not repair the growth. Not re-measured here.

**4. Explicit page breaks.** Ruled out. 9 breaks, one per boundary, none inside region 8, and Google
honours them: the folios show pages 1–7 landing on Google pages 1–7. A break cannot add a page unless
the flow before it already overflows — which is what happened, and is the cause, not this construct.

**5. `sectPr` / page size / margins.** Ruled out. One section, A4 11906 × 16838 tw = 595.3 × 841.9 pt;
Google's export is 596 × 842 and draws ink at y = 0.7. Zero margins and zero header/footer cannot shrink
the sheet; if anything Google honoured them generously.

**6. Floating anchored images and text boxes at absolute page positions.** Ruled out as the cause.
502 `wp:anchor` + 349 text boxes, but they are `wrapNone` and out of flow: pages 1–7, which carry 56, 123,
97, 37, 30, 81 and 17 of them, all land on their source pages, and the colophon's 34 page-anchored boxes
appear at exactly their absolute y even on the over-full page 11. They neither create nor consume flow.
(They do explain the census's large `images` counts: Google's PDF export rasterises each shape.)

**7. Large image extents.** Ruled out. The one large row (`w:trHeight 9006 w:hRule="exact"`, 450.3 pt)
is in an earlier region with hundreds of points of slack, and region 8's 9 drawings are small.

**8. Empty trailing paragraphs.** Ruled out. The body ends with the region-10 paragraph that carries the
colophon anchors, not with an empty paragraph; region 8 ends with a `before=0 line=1` exact paragraph
whose whole Google cost, even if charged a full line box, is ≈ 7 pt of an 86 pt slack.

**9. `keepNext` / `keepLines` / `widowControl`.** Ruled out by count: **0, 0, 0** occurrences in the file.

**10. `docGrid linePitch="360"` + grid snapping.** Ruled out: all 903 paragraphs carry
`<w:snapToGrid w:val="0"/>`.

---

## (c) The single best hypothesis

> **A renderer that ignores `w:lineRule="exact"` charges one natural line box per paragraph, sized by the
> run's face. The writer splits a drawn line into several fragment paragraphs and gives each a sub-point
> exact line, which is faithful in Word/LibreOffice but free in Google only while the face's natural line
> is close to the pitch the page drew. In a `w:cantSplit` table row the difference cannot be absorbed:
> the row grows in place, every element below it moves down by the growth, and when the accumulated
> growth on a page exceeds the slack the writer's model believes it has, Google breaks the page. The
> writer's page model does not charge that difference at all — inside a table it charges `w:trHeight`
> and nothing else — so the page is written believing it has room it does not have.**
>
> For this document: Noto-Nastaliq-Urdu's natural line is ≈ 2.3–2.6 em, so six fragments declared at
> 1.7–9.5 pt cost Google 14.7–27.3 pt each; the URDU cell is laid 2.24× its declaration; the two rows
> grow 171.7 pt; the page overruns by 59.4 pt against a model slack of 85.75 pt; Google adds the page.

This is a construct class, not a document rule: *any* row that cannot split and whose cell holds
fragments of a face whose natural line exceeds the declared line — Nastaliq, Naskh, and any other face
whose metrics the engine has not measured — is the same defect. The document supplies its own control:
region 1 carries 45 Nastaliq runs inside the same kind of row and does not break, because its page has
418 pt of slack.

---

## (d) The smallest general engine change, and where it goes

**File:** `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`

**Change:** make the Google-box charge reach **inside a table cell**, and size the box from the **face**,
not from the Latin-calibrated `GOOGLE_LINE_EM`.

1. **`autoBoxDeficitTw` (:781)** — drop the `<w:tbl>` `depth++` skip so that `<w:p>` inside a `w:tc` is
   visited, and give a cell paragraph its own clause in `autoBoxDeficitOfParagraph` (:808): charge
   `max(0, faceLineBoxTw − line)` for an `lineRule="exact"` paragraph whose declared line is below the
   face's box. (The existing `auto && mixed` gate is what makes the current term free of collateral on
   Latin pages; the cell clause must not inherit it, because the cell fragments that matter are `exact`,
   not `auto`.)
2. **`loFaceEm(String face)` (:961)** — the same table the LibreOffice arm already trusts. It has no
   entry for `Noto-Nastaliq-Urdu`, and an unmeasured face returns -1, i.e. the page is left alone. That
   entry has to be **measured, not guessed**: this run's export gives ≈ 2.4 em for
   `Noto-Nastaliq-Urdu` (15.3 pt laid for a declared 1.7 pt at sz 13; 26.6 pt for 12.7 pt at sz 21), but
   one document is not a calibration, and the constant `GOOGLE_LINE_EM = 1.18f` is a *Latin* measurement
   that would under-charge Nastaliq by half.
3. Feed the result through the path that already exists: the value returned to the page guard at
   :2758 (`int boxTw = autoBoxDeficitTw(pg)`) flows into `autoScopeTw` / `googleExtraTwSeen`, and the
   arms at :2545, :2592, :2658 and :2857 already act when
   `writtenTw + googleExtraTwSeen > pageBudgetTw`. No new ladder is needed.

**Why this is the smallest change that tests the hypothesis.** It changes one function's scope and one
face-table entry; it adds no new construct and no document-specific rule; and it is falsifiable by a
number already in hand. If the hypothesis is right, the writer's page-8 total moves from 756.2 pt to
≈ 901 pt — over budget by ≈ 59 pt — and the other nine pages stay inside budget (region 10's cell growth
is 10.7 pt, region 10's 0.0 pt, region 4's 2.9 pt, region 9's 5.6 pt, and the rest 0 — the figure I
measured with `Noto-Nastaliq-Urdu` at 2.4 em and `GOOGLE_LINE_EM` 1.18 elsewhere). If the model, so
changed, does not single out
region 8, the hypothesis is wrong.

**What the change does and does not do.** It makes the writer *know* what Google charges. It does not by
itself remove the 145 pt; the emission-side arm the confirmation would license is to coalesce a cell's
consecutive exact-line fragments into one `flowRow` paragraph (the writer already has that shape — the
earlier finding names `DocxWriter.flowRow` and `isRow`; I did not re-read those two functions in this
run, so treat that line number as unverified), so Google charges one Nastaliq line instead of six. Land
the model change first: without it, that rewrite cannot be judged, because the model still thinks the
page is 86 pt under budget.

---

## (e) What would prove the hypothesis wrong

1. **The charge does not single out page 8.** If `autoBoxDeficitTw` with the cell clause and a measured
   `Noto-Nastaliq-Urdu` entry makes regions other than 8 go over budget, or leaves region 8 inside it,
   the growth is not where the page broke and the hypothesis fails.
2. **A build that keeps the row and removes the fragments does not lose the page.** Take the verified
   `.docx`, merge the URDU and ARABIC cells' fragment paragraphs into one paragraph each (an XML edit,
   no engine change), render through Drive, and if Google still makes 11 pages with the same split at
   source page 8, the line boxes are not the mechanism.
3. **A build that keeps the fragments and lifts the row.** Raise only those two `w:trHeight` values by
   the measured growth (1270 → ≈ 4530 tw). If Google's page count does not move, the row is not the unit
   the growth is charged to.
4. **The row does not actually grow.** If a direct measurement of the same rows on a second document with
   Nastaliq in a `cantSplit` cell shows the row laid at its declared height, then this document's growth
   is coming from somewhere else (e.g. Google's own substitution of a different face for
   `Noto-Nastaliq-Urdu`, which would make the defect a font-availability one, not a line-box one).
5. **The engine's own `laidTw` staircase turns out to be the whole story** on re-measurement: if the 15
   rows' staircase growth is measured at ~59 pt rather than ≤ 11 pt, the hypothesis's arithmetic is
   coincidence and the row-height staircase is the cause.

---

## Notes on method and limits

* **Read-only.** No file in the clone was modified, staged, committed or pushed; no engine source was
  touched; no check, detector or gate was edited, weakened or skipped; nothing was deleted.
* **One write, outside the repo.** To get a Google render of the *measured* bytes I created one Google
  Doc in the pipeline's own staging folder (`Prakashan_Print_Fidelity_Handbook__diag18dec`) and exported
  it to PDF; its export lives only in this sandbox. This is the same path `gpage.py` uses. I did not
  delete them, per the no-delete rule.
* **Not verified:** the per-face line height of `Noto-Nastaliq-Urdu` as a calibrated constant (one
  document only); whether `cantSplit` removal still makes this document worse on *this* build (the
  11 → 19 figure is prior work on a different build); the exact reason Google breaks before the
  *Arabic* register row when ~24 pt of the sheet appears to remain (the break lands on a row boundary
  and the spill is 2 rows + note, consistent with a 59 pt overrun, but I did not instrument Google's
  break decision); and the internal identity of the `flowRow`/`isRow` functions, which I quote from a
  repository finding rather than from the source I read.
* **Engine fingerprint.** The store's engine is `4c4ab5349244b4f2`; the release tag `base-18dec-fixer`
  is the run that published the measured bytes. Whether the tree in this clone (`b5beff1`) would emit
  the same body I could not test — there is no JVM here — so "the tree builds this body" is **not
  verified** in this run.
