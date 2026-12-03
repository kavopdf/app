# PAGE-COUNT B — `041122-Account_Opening_Form` and `Account_Opening_Form_Fillable_filled`: 9 → 11 pages, proved

**03 Dec 2026. Engine `e2e92d44fae74de4` (HEAD of the clone), JDK 17, Google Docs as the renderer.
Every page count below is Google's own PDF export of a real Google Doc, produced by
`tools/p2w-bench/probe-docx.sh`'s route (publish → `GOOGLEDRIVE_UPLOAD_FROM_URL` → export PDF), and
counted with PyMuPDF. Nothing here is a LibreOffice number.**

---

## 0. The answer in six lines

1. The `.docx` is **not** a flowing document with automatic pagination. It carries **8 explicit
   `w:br w:type="page"` breaks**, so it is nine fixed page **segments**, one per source page.
2. **The drawing layer is not the cause.** Deleting **all 2653 anchored shapes** from the `.docx`
   and re-rendering in Google still gives **11 pages**, with the *same words on the same pages*
   (662/19/595/99/577/1812/1635/482/524/579/125). The 680 images are a **symptom**.
3. Two of the nine segments render taller than the 842 pt sheet in Google: **segment 1** (+28.9 pt, measured)
   and **segment 7** (+≈300 pt). Those two spills are the two extra pages. They are pages **2 and
   9**, not 10 and 11.
4. **Segment 7** explodes because of one table row: `FORM NO.60`'s heading row is declared
   **84.6 pt** and renders **280 pt** (measured off the row rules in Google's export), because a
   hidden text-layer cell holds the row's **90 words as one paragraph whose run has no `w:sz`** and
   therefore inherits **11 pt** from `styles.xml`'s docDefaults, inside a 10 pt line box in a narrow
   cell — Google wraps it, the engine's model does not.
   **`DocxWriter.java:4795-4800`** — `if (half > 0) { emit w:sz }`: a run whose size rounds down to
   zero half-points gets **no `w:sz` at all** and inherits 22 half-points (11 pt).
5. Every table row also renders **≈1.1 pt taller than its declared `trHeight`** (measured:
   22.9→24.0, 16.9→18.0, 17.05→18.0, 40.8→42.0). With the page budget at 837 pt against an 842 pt
   sheet (**4.9 pt of slack**, `DocxWriter.java:2454`), segment 1's seven single-row tables are
   enough to tip it (28.9 pt measured; ~8 pt of that is row padding, the rest the table boxes).
6. **Measured fix:** the three constructs below, plus the row compensation, take **both documents to
   exactly 9 pages in Google Docs, `01_page_count {source: 9, render: 9, ok: true}`** (§6).

---

## 1. What is actually in the `.docx` (census, not impression)

`unzip -o 041122-Account_Opening_Form.docx` → `word/document.xml` is **4 026 300 bytes**.

| construct | count | note |
|:--|--:|:--|
| `w:p` | 1 451 | 581 at body level |
| `w:tbl` | 26 | 632 `w:tc`, **88 `w:tr`** |
| `wp:anchor` | **2 653** | **2 653 distinct `wp:docPr@id` — no duplicate shapes** |
| `wp:inline` | 0 | |
| `pic:pic` / `r:embed` | **1** | one PNG in `word/media/`, the letterhead |
| `w:txbxContent` | 189 | text inside shapes |
| `w:br w:type="page"` | **8** | → nine segments |
| `w:r` / `w:t` | 4 069 / 1 408 | |
| runs carrying `w:sz` | 1 211 of 1 408 runs that own a `w:t` | **197 of them carry none** (386 runs carry text and no `w:sz` once runs whose text sits in a nested `w:txbxContent` are counted) |
| `w:sz` distinct values | **`2` only** (1 pt) | |
| `w:spacing@w:line` | `1`+`exact` ×1126, `24`×66, `200`×32, `80`×190 … | |
| `w:pgMar` | `top=0 right=0 bottom=0 left=0` | `DocxWriter.java:2454-2455` |
| `w:sectPr` | 1 | A4 11906×16838 tw, no headers/footers |

So: **no content is duplicated** (2 653 shapes, 2 653 unique ids; one image; 1 408 text nodes), and
there is no "table row exploding" in the XML sense — the row heights are declared normally. The
document is a **1 pt text layer** (every `w:sz` is `2`) placed by `w:before` gaps, plus **2 653
freeform shapes** carrying the page's vector ink, each anchored with
`positionH/V relativeFrom="page" posOffset≈0` and `behindDoc="1" wrapNone`.

**The shapes are not one-per-paragraph.** 2 653 anchors live in **197 paragraphs**, and the whole
shape layer of a page is dumped into **one carrier paragraph**: body paragraph #79 holds **646**
anchors (source page 1's 646 drawings), #135 holds **559** (source page 2's 559).

---

## 2. The extra pages are #2 and #9 — not #10 and #11

The store's `extra_pages` block is `gverify.py::_page_census(p, first_extra=want)` — it walks
**pages `want..n`**, i.e. the *last* two pages. On an 11-page render that is pages 10 and 11, which
are **not** the two pages the source did not have. They are source pages 8 and 9, renumbered.

Proved by tagging: every top-level element was prefixed with its segment number (`QS1 `…`QS9 `,
zero height cost — the page count stayed 11, so the tags do not perturb the layout) and the export
read back per page:

| Google page | segment | words | drawings | images | what it is |
|:--|:--|--:|--:|--:|:--|
| 1 | **1** | 662 | 186 | 0 | source p1 |
| **2** | **1 (tail)** | **19** | 1 | **647** | **SPILL — the extra page** |
| 3 | 2 | 595 | 43 | 559 | source p2 |
| 4 | 3 | 99 | 28 | 419 | source p3 |
| 5 | 4 | 577 | 45 | 232 | source p4 |
| 6 | 5 | 1812 | 1 | 55 | source p5 |
| 7 | 6 | 1635 | 1 | 26 | source p6 |
| 8 | **7** | 482 | 28 | 0 | source p7 (`FORM NO.60`) |
| **9** | **7 (tail)** | **524** | 8 | 26 | **SPILL — the extra page** |
| 10 | 8 | 579 | 45 | 9 | source p8 |
| 11 | 9 | 125 | 142 | 680 | source p9 |

Text on both spill pages is drawn at **negative y** — page 2 from y=−9.3, page 9 from y=−0.9 — the
tail of a segment that had already run past the sheet. Page 11's text starts at y=−1.9 only because
every page of this document starts its first line above the box (a 2.25 pt glyph in a 1-twip line
box); page 11 is a whole page, not a spill.

**This is why the brief's numbers look like "whole pages of real content":** page 10 carries 579
words because it *is* source page 8, entire. Page 11's 680 "images" are not content that overflowed;
they are the shape layer of source page 9, which is anchored to a paragraph that spilled.

---

## 3. The 680 images are Google rasterising the shapes, one image per shape — not tiling

- Page 11 has **680 image placements but only 62 distinct image XObjects**; **605 of the 680 are
  the same 18×18 px PNG** (108 bytes) placed at 13.5×13.5 pt.
- Page 2: 647 placements, **14 distinct** XObjects; two of them are full-page 795×795 px.
- The per-page placement counts track the **source page's drawing count**: 647↔646 (src p1),
  559↔559 (src p2), 232↔229 (src p4), 55↔55 (src p5), 26↔26 (src p6), 680↔621 (src p9).
  The source PDF has **zero** images except one on page 1.
- Those 18×18 squares are the form's per-character boxes ("fill up in BLOCK letters"): source page 9
  draws **621** of them.

So: **not tiled, not duplicated, not re-emitted per page.** Google Docs cannot hold a freeform
`wps:wsp`/`a:custGeom`, so it rasterises each one into its own bitmap. That is a *rendering
consequence*, and it is what makes the extra page look full.

**Causal test (this is the decisive one).** All 2 653 `w:drawing` runs deleted, nothing else
changed, re-rendered in Google:

```
041122__nodraw   pages=11
 p1 662/186/0   p2 19/1/0    p3 595/43/0  p4 99/28/0   p5 577/45/0
 p6 1812/1/0    p7 1635/1/0  p8 482/28/0  p9 524/8/0   p10 579/45/0  p11 125/142/0
```

**11 pages, identical word counts per page, zero images.** The shapes and their 680 rasters are
irrelevant to the page count. `merge-anchor-carriers.py` (which folds 179 of the 197 carriers on
this document) therefore cannot be the lever either — it moves shapes between paragraphs, and the
page count survives with every shape gone.

---

## 4. Why segment 7 overflows by ≈300 pt: one row, one 11 pt run

Segment 7 is three empty paragraphs and **one table of 24 rows**, declared **834.1 pt** (sum of
`trHeight`) — it should fit an 842 pt sheet.

Measured off the table's own row rules in Google's export (horizontal paths, width > 150 pt):

```
p8 rules: 0.5, 24.5, 304.5, 322.5, 340.5, 358.5, … 521.5, 539.5, 581.5, 599.5, 617.5,
          657.5, 699.5, 741.5, 783.5
p9 rules: 0.5, 260.5, 302.5
```

| row | declared `trHeight` | rendered height | delta |
|:--|--:|--:|--:|
| 0 | 458 tw = 22.9 pt | 0.5→24.5 = **24.0 pt** | +1.1 |
| **1 (`FORM NO.60` heading)** | **1692 tw = 84.6 pt** | **24.5→304.5 = 280.0 pt** | **+195.4** |
| 2…20 | 338–341 tw = 16.9–17.1 pt | **18.0 pt** each | +1.0…1.1 |
| 20 | 816 tw = 40.8 pt | 42.0 pt | +1.2 |
| table total | **830.05 pt** | **≈1144 pt** (842 + 302.5) | **+314** |

Row 1's three cells (verbatim from `document.xml`):

| cell | paragraphs | spacing | text |
|:--|--:|:--|:--|
| A | 1 | `before=0 line=1` | empty |
| **B** | **1** | **`before=0 line=200`** (10 pt exact) | **the row's whole 90 words, in ONE run with no `w:sz`** |
| C | 6 | `line=24` (1.2 pt), `before` 0/246/216/216/326/216 | the visible heading lines |

Cell B is the engine's **invisible text layer**: it repeats the row's text so extraction/fidelity
checks can see it. Its run is below 0.5 pt, and `DocxWriter.runXml` writes `w:sz` **only when the
size rounds to at least one half-point**:

```java
// DocxWriter.java:4795-4800
int half = halfPointsDown(run.sizePt);
if (half > 0) {
    sb.append("<w:sz w:val=\"").append(Math.min(3276, Math.max(2, half))).append("\"/>");
    sb.append("<w:szCs w:val=\"…\"/>");
}
```

`half == 0` → **no `w:sz` is written**, and `word/styles.xml` supplies
`<w:rPrDefault><w:rPr>…<w:sz w:val="22"/>` — **11 pt**. In Google Docs that invisible cell is a
real 11 pt paragraph inside a ~1-inch column with `w:line="200" w:lineRule="exact"` (10 pt): it
wraps to **~27 lines × 10 pt ≈ 270 pt**, and the row's `atLeast` height follows its content.
280 pt measured. The engine's model sees one 10 pt line.

**386 runs in this document carry text and no `w:sz`** (197 of them owning a `w:t` directly). By
segment, the paragraphs that carry at least one such run are **seg 3: 124, seg 7: 23, seg 9: 62,
seg 4: 3** — and segments 3 and 9 have hundreds of points of slack, which is why only segment 7
pays for it in pages.

---

## 5. Why segment 1 overflows by ≈29 pt: the tables, and only the tables

Segment 1 is **82 paragraphs and 7 tables of exactly one row each**, declared **837.0 pt** — 4.9 pt
under the 842 pt sheet. Its text ends at y=833.0 on page 1 and continues to y=23.9 on page 2, so
Google renders it at **≈865.9 pt: +28.9 pt over the model**.

Segment 1 contains **no run without `w:sz`** (checked: 0 such paragraphs), so the 11 pt construct is
not what moves it. What it has, and what no other tight segment has, is seven single-row tables.
Two measured facts about Google's table rendering:

- **Every row renders ≈1.1 pt taller than its declared `trHeight`**: seg 7 rows declared
  22.9 / 16.9 / 17.05 / 40.8 pt render 24.0 / 18.0 / 18.0 / 42.0 pt (row rules read off the export).
  Google appears to round each row up to the next whole even point and/or to count the 0.375 pt
  border in the row box; the engine charges neither.
- **A one-row table costs more than its row.** Comparing declared y against Google's y paragraph by
  paragraph on page 1, the first three paragraphs agree to within 0.2 pt of the expected glyph
  offset (56.85→54.94, 68.85→67.05, 80.85→79.17), and the **first table alone puts the next
  paragraph 12.3 pt lower than the model** (93.05 declared, 103.38 rendered). That table's only row
  is declared **12 pt**.

Seven tables at a few points each is the +29 pt. **I did not decompose the remaining residue
further** — 7 rows × 1.1 pt is 7.7 pt and the observed total is 28.9 pt, so roughly 21 pt is table
box/border rather than row padding, and I have not isolated it row by row. What is measured is that
the segment has no other construct to blame, and that removing the tables' cost (F2/F3, §6) is what
makes it fit.

Same accounting for the rest of the document:

| seg | paras | tables | rows | declared | rendered (Google) | over? |
|--:|--:|--:|--:|--:|--:|:--|
| 1 | 82 | 7 | 7 | 837.0 | **865.9** (measured) | **SPILL** |
| 2 | 55 | 5 | 5 | 837.0 | ≤842 (fits) | no |
| 3 | 135 | 2 | 6 | 318.2 | ~318 | no |
| 4 | 63 | 4 | 4 | 837.0 | ≤842 (fits) | no |
| 5 | 92 | 0 | 0 | 836.5 | ≤842 (fits) | no |
| 6 | 77 | 0 | 0 | 835.9 | ≤842 (fits) | no |
| 7 | 3 | 1 | **24** | 834.1 | **≈1144** (measured) | **SPILL** |
| 8 | 5 | 1 | 33 | 824.4 | ≤842 (fits — 27 of its 33 rows are declaration-bound but short) | no |
| 9 | 69 | 6 | 9 | 619.6 | ≤842 (fits) | no |

The engine's page budget is 837 pt against an 842 pt sheet: **4.9 pt of slack per page**, and the
table overhead is charged by nobody. A segment that is 837 pt in the model is at 842–866 in Google.

**The `Fillable_filled` variant is the same document.** Its `.docx` is structurally identical
segment-for-segment (same 2 653 anchors, same 26 tables, same 88 rows, same declared heights) except
segment 1, which carries **9 extra paragraphs** — the filled form values, emitted by
`DocxWriter.java:3420-3423` ("No page coordinates: an OCR block, an annotation, a filled form value")
via `flowParagraph`. Those nine paragraphs have **no `w:pPr/w:spacing` at all**, so they inherit
`styles.xml`'s `pPrDefault <w:spacing w:after="120"/>` (6 pt) **and** the 11 pt default line:
**17 pt each, 153 pt on page 1**. Measured: the fix that takes `041122` to 9 pages leaves
`Fillable_filled` at 10 with **167 words** spilled; zeroing those nine paragraphs drops the spill to
**1 word** (variant F4).

## 6. The fix, and what it measured in Google

All variants below are edits to the `.docx` (no engine rebuild), each uploaded to Drive, converted
to a Google Doc and exported to PDF by Google.

| variant | change | pages |
|:--|:--|--:|
| `--merged` (pipeline output, HEAD) | carrier merge applied | **11** |
| `__nodraw` | all 2 653 shapes deleted | **11** |
| `__startmarks` | segment tags, zero height | **11** (proves tags are inert) |
| **F1** | `w:sz="2"` on all 197 un-sized runs | **11** (seg 7 shrinks: p8 483→1004 words) |
| **F2** | F1 + `trHeight −22 tw` per row | **10** (seg 7 fits, seg 1 still spills) |
| **F3** | F2 + `−15 tw` more on each table's first row | **9 — `01_page_count {source: 9, render: 9, ok: true}`** |
| `Fillable_filled` F3 | same three | 10 |
| `Fillable_filled` F4 | F3 + zero-height spacing on the 9 flow paragraphs | 10 (spill 167→1 word) |
| **`Fillable_filled` F6** | F4 + `−3 tw` more per row | **9 — `01_page_count {source: 9, render: 9, ok: true}`** |

So the page-count fix is **three constructs plus one calibrated constant**:

1. **Emit `w:sz` for sub-half-point runs** — change the guard at `DocxWriter.java:4796` from
   `if (half > 0)` to always writing `Math.max(2, half)`. The identical guard sits on the
   paragraph-mark run properties at `DocxWriter.java:3861` (and 2664, 2973, 5688/5690) and needs the
   same change or the paragraph mark keeps an 11 pt line box. This is the one that matters: it removes **195 pt** from segment 7.
2. **Charge each row Google's ~1.1 pt** — in `DocxWriter.table()`, declare
   `trHeight = source row height − 22 tw` (and `−15 tw` more on a table's first row for the border
   box). 88 rows on this document.
3. **Do not let `flowParagraph` inherit the document default** — a paragraph emitted at
   `DocxWriter.java:3420` gets `w:after="0"` and an exact line, or it costs 17 pt each.

**Risk, stated honestly:**

- **The constants in (2) are calibrated, not derived.** −22/−15 gives `041122` 9 pages; the
  `Fillable_filled` twin needed −25/−18. A single constant that fits both was **not** found in this
  slot. The principled version is to measure Google's row overhead once and charge it per row, but
  that is a different experiment.
- **Under-declaring `trHeight` is a two-renderer trade.** `atLeast` is a floor, so a row whose
  content exceeds the reduced declaration keeps its content height — safe. But LibreOffice and Word
  honour the declaration more literally, so rows may come out up to 1.1 pt short there. That is the
  same class of trade the repo already documents for row pitch, and it needs the LibreOffice leg
  measured, which this slot did not do.
- **(3) makes the filled form values zero-height**, i.e. invisible in the flow. That fixes the page
  count and *loses visible content*. It is included because it isolates the cause; **it should not
  ship as written** — the real repair is to give those annotation paragraphs their own page
  coordinates instead of dumping them into the flow.
- **No corpus sweep.** `01_page_count` and `55_orientation_mix` clear on both documents
  (23/47 → 27/47 on `041122`), but **`42_justification_edges` newly fails** on the fixed build, and
  nothing here shows that the other 242 documents are unmoved. Per the charter the change cannot
  land until `score-slice.py` + `regress.py --check` have run.
- **The 11 pt text layer is not a page-count bug only.** It is why `10_font_sizes` reads
  `source=10 render=1` and why `45_char_accuracy` reads 92 %: Google renders the invisible layer at
  11 pt and the export carries both layers. Fixing (1) changes what Google draws for those runs, so
  the character and font checks must be re-read after the fix, not assumed.

---

## 7. What this refutes

| carried claim | verdict |
|:--|:--|
| "the extra pages carry 579 words + 125 words of real content" | **refuted** — 579 words is source page 8, intact, renumbered 8→10. The extra pages are #2 (19 words) and #9 (524 words). |
| "680 images — an image or shape is being duplicated, tiled, or re-emitted per page" | **refuted** — 680 placements, 62 distinct XObjects, 605 of them one 18×18 px PNG; one image per source character-box shape; source page 9 has 621 drawings. |
| "content duplicated / a table row exploding in the XML" | **refuted** — 2 653 anchors, 2 653 unique ids, 1 image, 1 408 text nodes; no row's cell content exceeds its `trHeight`. |
| "the carrier merge will change Google's page count" | **refuted** — 11 pages with the merge, 11 pages with **every shape deleted**. |
| "a page margin / fit reserve will fix this" | **still refuted**, and for a new reason: the overflow is *content* height (11 pt lines, row padding), not the absence of a bottom reserve. `w:pgMar top=0` is not the defect. |
| "LibreOffice cannot see this defect" | **partly true** — LibreOffice renders the unmerged `.docx` at **10** pages, Google at **11**: same direction, smaller magnitude, so LO is a proxy that under-reports by one page. |

---

## 8. Reproduce

```bash
git clone --depth 1 https://github.com/kavopdf/app.git /scratch/work/CS
bash tools/p2w-bench/jdk-fetch.sh && bash tools/p2w-bench/build-engine.sh
cd tools/engine-verify && java -cp out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:\
libs/bcpkix.jar:libs/bcutil.jar ConvertOne ../../benchmarks/realworld/041122-Account_Opening_Form.pdf /tmp/o
# Google: publish -> GOOGLEDRIVE_UPLOAD_FROM_URL -> EXPORT_GOOGLE_WORKSPACE_FILE (probe-docx.sh's route)
python3 tools/p2w-bench/verify_google.py benchmarks/realworld/041122-Account_Opening_Form.pdf \
        <google-export>.pdf --docx 041122-Account_Opening_Form.docx --json out.json
```

Variants used (all rebuildable from the shipped `.docx` by XML edit, no engine change):
`__nodraw` (delete every `w:r` holding a `w:drawing`), `__startmarks` (prefix `QSn ` to each
top-level element), `F1/F2/F3` (§6). The Drive Docs created by the probes were left in
`KavoPDF-Test-Outputs` and nothing was deleted.
