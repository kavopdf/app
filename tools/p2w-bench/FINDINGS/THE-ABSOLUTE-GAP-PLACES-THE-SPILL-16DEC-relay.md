# THE ABSOLUTE GAP PLACES THE SPILL ON ONE OF THE NINE. ON THE OTHER EIGHT IT IS IN THE WRONG PLACE, THE WRONG SIZE, OR NOT THERE AT ALL

**16 Dec 2026 · audit sub-agent of the 16 Dec relay · engine `7cef7b3b4a2da27c` · audit only: no engine
change, nothing built into the tree, nothing committed**

Stage A. The nine documents LibreOffice lays at the source page count and Google does not:

    041122-Account_Opening_Form 9/12 · 300_prescription_rx 1/2 · 330_cad_drawing_sheet 1/2 ·
    Account_Opening_Form_Fillable_filled 9/12 · Prakashan_Print_Fidelity_Handbook 10/12 ·
    eq-matrix-05 1/2 · itr-computation-with-slab-table 1/2 · price-list-right-aligned-amounts 1/2 ·
    script-devanagari-heavy-08 1/2            (source pages / Google pages)

The mechanism named for this audit is the one `price-list-right-aligned-amounts` carries: a trailing
paragraph after a table whose `w:spacing w:before` is an **absolute gap** — the source's drawn
distance between the table's last row and the note, written back as spacing. The question was whether
the other eight are the same thing. **One is. Two are the same shape with the gap too small or in
the wrong place. Six have no gap on the element that spills at all.**

## Method, and its one honest limit

The nine built `.docx` were read out of `benchmarks/gv-auto/` (all nine carry the `7cef7b3b4a2da27c`
stamp in `benchmarks/gverify/*.json`), `word/document.xml` was walked in body order, and the element
that spills to the extra Google sheet was identified by matching it against Google's own per-sheet
census in `benchmarks/gverify/*.json` — `extra_pages[]` carries words, chars, drawings and images for
every surplus sheet. Where a sheet's word count **and** its drawing count match one body element
exactly (`script-devanagari-heavy-08` 13 words = the trailing sentence; `Prakashan` 22 images = the
COLOPHON paragraph's 22 drawings; `041122`/`Fillable` 15 images = the footnote paragraph's 15
drawings; `eq-matrix-05` 17 images = the last equation's 17 drawings), that element is the one that
spilled and no other reading is consistent. The engine's declared gap was then compared with the
source's **drawn** gap, measured off the corpus PDF with PyMuPDF (`/scratch/work/p2w/corpus/`, fetched
this run by `corpus-fetch.sh`, 244 of 244).

**The limit, stated first: this audit took no Google render.** The only Google geometry in this file
is what the 16 Dec relay and the 15 Dec dose run already measured and recorded — the 6.7 pt overrun on
`price-list`, the 1580 tw drift on `300`, the bisection (200 tw clears `price-list`, 380 tw does not
clear `itr`), and the dose table in `SPILL-DOSE.json`. Everything else is the XML on one side and
LibreOffice on the other, and the distance between those two is precisely what this class is about. So
"the shave needed" is **measured** for `price-list` and `300`, is a **bound** for the five that carry a
recorded clearing dose, and is **not stated** for the three that plateau.

A second limit, smaller and mechanical: this pod's LibreOffice is not the harness's. It lays **10, 10
and 11** pages for the three multi-sheet documents the harness records at 9, 9 and 10, and **2** pages
for `300_prescription_rx` where the harness records 1 — the pod is missing Effra, the Computer Modern
faces and several Noto text faces, so it substitutes. LibreOffice geometry is therefore quoted only for
the five documents where this pod's render agrees with the harness's recorded verdict
(`benchmarks/gverify-lo/*.json`, `01_page_count`), and the three multi-sheet documents are reported
from the XML and Google's per-sheet census only.

## 1. The construct that places the spill, per document

| document | src→Google | element on the surplus sheet | the construct that places it | absolute gap |
|:--|:--:|:--|:--|--:|
| price-list-right-aligned-amounts | 1→2 | the trailing note (16 words, 102 chars) + part of the "For orders" line | **trailing paragraph after a table, placed by `w:before`** — body child 6, `w:spacing w:before="1898" w:line="240" w:lineRule="auto" w:ind w:left="1020"`, after a 38-row table | **1898 tw / 94.90 pt** |
| 300_prescription_rx | 1→2 | the two-line disclaimer (22 words) + the trailing empty paragraph with 1 drawing | **trailing paragraph after content, placed by `w:before`** — body child 15, `w:before="1371" w:line="240" auto`; a second, larger gap at body child 13, `w:before="7754"` | **1371 tw / 68.55 pt** (and 7754 tw / 387.7 pt upstream) |
| script-devanagari-heavy-08 | 1→2 | the trailing practice sentence, 13 words — **exact match** | **trailing paragraph after a table, placed by `w:before`** — body child 12, `w:before="119" w:line="240" auto`, after a 7-row table (`trHeight 580 atLeast`) | **119 tw / 5.95 pt** |
| 330_cad_drawing_sheet | 1→2 | the title block's last row ("CHECKED BY R. IYER", 3 words) + the trailing note (11 words) = 14 words | **nothing places it by a gap** — the note is body child 10, `w:before="0" w:line="1" w:lineRule="exact"`, with 1 drawing. The document's gap is body child 6, an empty paragraph `w:before="2015" w:line="865" exact` (100.75 pt) **before** the 4-row title block | **0 tw** on the spilling element |
| itr-computation-with-slab-table | 1→2 | rows 7–8 of the 9-row last table (15 + 5 words) | **nothing places it by a gap** — the last body paragraph (child 13) is empty: `w:before="0" w:line="80" w:lineRule="exact"`, `<w:rPr><w:sz w:val="2"/></w:rPr>`. The rows are `w:trHeight w:hRule="atLeast"` + `w:cantSplit` (341 / 232 tw) | **0 tw** on the spilling element |
| eq-matrix-05 | 1→2 | the last 4-row table (12 words) + the last equation paragraph, 17 drawings — **exact match** | **nothing places it by a gap** — body child 26, `w:before="0" w:line="1" w:lineRule="exact"`, 17 drawings. The only pure spacers above are body child 21 (`w:before="1469"`, 73.45 pt) and child 24 (`w:before="590"`, 29.5 pt) | **0 tw** on the spilling element |
| 041122-Account_Opening_Form | 9→12 | sheet 12: **0 words, 15 images** — the last body paragraph (child 429, 15 drawings, 489 chars) | **an empty fixed-height paragraph carrying an absolute gap, with a table after it** — body child 427: `<w:p><w:pPr><w:spacing w:before="1819" w:line="781" w:lineRule="exact"/></w:pPr></w:p>`, between the Name*/Citizenship* block (14 drawings) and a 4-row title table (child 428). 8 hard page breaks (`w:br w:type="page"`) in the body | **1819 tw / 90.95 pt** (+ a 39.05 pt fixed empty line) |
| Account_Opening_Form_Fillable_filled | 9→12 | sheet 12: **0 words, 15 images** — same footnote paragraph (child 423) | identical construct at body child 421 (`w:before="1819" w:line="781" exact`), 4-row table at child 422, 8 hard page breaks | **1819 tw / 90.95 pt** |
| Prakashan_Print_Fidelity_Handbook | 10→12 | sheet 12: **0 words, 22 images** — the COLOPHON paragraph (child 151, 22 drawings, 911 chars) — **exact match** | **an empty fixed-height paragraph carrying an absolute gap, with a table after it** — body child 149, `w:before="2015" w:line="865" w:lineRule="exact"`, after the AUTHORISATION block (12 drawings) and before a 4-row registry table (child 150). 9 hard page breaks | **2015 tw / 100.75 pt** (+ a 43.25 pt fixed empty line) |

### The XML evidence, verbatim, per document

    price-list-right-aligned-amounts  body child 6 (after the 38-row tbl at child 5):
      <w:p><w:pPr><w:snapToGrid w:val="0"/>
        <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0"
                   w:before="1898" w:after="0" w:line="240" w:lineRule="auto"/>
        <w:ind w:left="1020" w:right="0" w:firstLine="0"/></w:pPr>
        <w:r>…<w:t>Prices ex-works Pune, exclusive of 18% GST. Freight and insurance extra.
                     Payment 30 days from invoice.</w:t></w:r></w:p>
      body child 7 (the last text on the sheet): <w:spacing w:before="0" w:line="10" w:lineRule="auto"/>

    script-devanagari-heavy-08  body child 12 (after the 7-row tbl at child 11):
      <w:spacing w:before="119" w:after="0" w:line="240" w:lineRule="auto"/> <w:ind w:left="1136"/>
      text: अभ्यास: उपर्युक्त शब्दों को तीन बार लिखिए और प्रत्येक का एक वाक्य बनाइए।   (13 words)

    300_prescription_rx  body child 15: <w:spacing w:before="1371" w:after="0" w:line="240" w:lineRule="auto"/>
      text: "Not valid for medico-legal purposes. Please carry this prescription to the pharmacy…" (74 chars)
      body child 16: w:before="31"   body child 17: w:before="0" w:line="1" w:lineRule="exact", 1 drawing
      body child 13: <w:spacing w:before="7754" w:line="240" auto/> on "Dr. Meera Krishnan"

    330_cad_drawing_sheet  body child 10: <w:spacing w:before="0" w:after="0" w:line="1" w:lineRule="exact"/>
      text: "ALL DIMENSIONS IN MILLIMETRES UNLESS NOTED. DO NOT SCALE THIS DRAWING." (11 words, 1 drawing)
      body child 6: <w:p><w:pPr><w:spacing w:before="2015" w:line="865" w:lineRule="exact"/></w:pPr></w:p>

    itr-computation-with-slab-table  body child 13 (the last element before sectPr):
      <w:p><w:pPr><w:spacing w:before="0" w:after="0" w:line="80" w:lineRule="exact"/>
                 <w:rPr><w:sz w:val="2"/></w:rPr></w:pPr></w:p>          — empty, no gap
      last table (child 12) row 7: <w:trHeight w:val="341" w:hRule="atLeast"/><w:cantSplit/>
                                   row 8: <w:trHeight w:val="232" w:hRule="atLeast"/><w:cantSplit/>

    eq-matrix-05  body child 26 (the last element before sectPr):
      <w:spacing w:before="0" w:after="0" w:line="1" w:lineRule="exact"/> + 17 <w:drawing> — no gap
      body child 21: w:before="1469";  body child 24: w:before="590"   (the only pure spacers)

    041122-Account_Opening_Form  body child 427:
      <w:p><w:pPr><w:snapToGrid w:val="0"/><w:spacing w:before="1819" w:after="0"
              w:line="781" w:lineRule="exact"/></w:pPr></w:p>              — empty, 90.95 pt + 39.05 pt
    Account_Opening_Form_Fillable_filled  body child 421: the same element, the same numbers.

    Prakashan_Print_Fidelity_Handbook  body child 149:
      <w:p><w:pPr><w:snapToGrid w:val="0"/><w:spacing w:before="2015" w:after="0"
              w:line="865" w:lineRule="exact"/></w:pPr></w:p>              — empty, 100.75 pt + 43.25 pt

### The gap is the source's own paper, not an invention of the engine

Measured against the corpus PDF (PyMuPDF, the note's top against the bottom of the last ink above it):

| document | engine `w:before` | source's drawn gap | engine − source |
|:--|--:|--:|--:|
| price-list-right-aligned-amounts | 1898 tw (94.90 pt) | **1969 tw (98.46 pt)** | −71 tw (−3.6 pt) |
| 300_prescription_rx | 1371 tw (68.55 pt) | **1390 tw (69.50 pt)** | −19 tw (−1.0 pt) |
| eq-matrix-05 | 0 tw | 359 tw (17.97 pt) | −359 tw — the gap is not written at all |
| 330_cad_drawing_sheet | 0 tw | 105 tw (5.26 pt) | −105 tw — not written |
| itr-computation-with-slab-table | 0 tw | 220 tw (11.00 pt) | −220 tw — not written |
| 041122 / Fillable (footnote) | 0 tw | 819 tw (40.96 pt) | −819 tw — the gap sits at child 427 instead |
| Prakashan (COLOPHON) | 0 tw | 116 tw (5.80 pt) | the gap sits at child 149 instead |

Where the engine writes the gap it writes it **slightly under** the source's drawn distance (1–3.6 pt),
so shaving it is shaving paper the source actually drew. Where the spilling element carries
`w:before="0"` the source's gap was either not written (six documents) or written on a different
element.

## 2. How many twips would have to be shaved, and what the shave costs

| document | gap on the placing element | shave needed to fit | what pays the rest | pixel cost |
|:--|--:|:--|:--|:--|
| **price-list-right-aligned-amounts** | 1898 tw | **134 tw (6.7 pt)** measured overrun; **200 tw (10 pt) clears** (bisection); 400 tw (20 pt dose) also cleared | nothing — **100 % inside its own gap** | **zero.** In LO, 1898→1698 moves the note exactly **−10.00 pt** and moves nothing else (the table's last row stays at y1 693.70 in both arms; 1 page in both). In Google the note's own drift is ≈44 pt — 848.7 against this pod's LibreOffice last ink of 804.7, corroborating the growth audit's 32 rows × 1.40 pt — so a 6.7–10 pt shave moves the note **toward** the source, not away |
| **300_prescription_rx** | 1371 tw | **1580 tw (79.1 pt)** — measured, by finding the shave that clears | 209 tw from body child 13's 7754 tw gap | **zero at 1580 tw.** Measured: `Dr. Meera Krishnan` 699.9 against the source's 699.8 — the shave is a correction. At the dose table's 120 pt (2400 tw) the shave overshoots by 820 tw and costs share@5 4.76 → 6.74 |
| **script-devanagari-heavy-08** | 119 tw | **≤400 tw (20 pt)** — cleared at the smallest dose tried, exact minimum not found | 281 tw from the three gaps above the table (357 / 361 / 367 tw = 17.85 / 18.05 / 18.35 pt) | **119 tw available = 6 % of the requirement.** Shaving it to 0 moves the sentence exactly **−6.00 pt** in LO (measured) and does not clear. The rest displaces the table: measured share@5 **1.69 → 47.36** |
| **330_cad_drawing_sheet** | **0 tw** | ≤2400 tw (120 pt cleared; 60 pt did not) | body child 6's 2015 tw + others inside the document's 7589 tw (379.4 pt) of `w:before` | share@5 **7.08 → 12.94**. The note's own last ink sits at 582.4 pt of 595.3, its drawing at 585.3 — **10.0 pt of slack**, not the 31.4 pt the growth audit recorded (that number is the table's last row at 565.0, not the note below it) |
| **itr-computation-with-slab-table** | **0 tw** | **>380 tw (19 pt)** — 380 tw does NOT clear (given) — and **≤4800 tw** (240 pt cleared) | every gap in the document: 4800 of 5639 tw (281.9 pt), i.e. **85 %** of all `w:before`, across 142 attributes | share@5 **80.12 → 67.86** — the one document of the nine where the shave *helps* |
| **eq-matrix-05** | **0 tw** | **>3000 tw (150 pt did not clear), ≤4800 tw (240 pt cleared)** — and 4800 tw is **more than the document's entire 2987 tw (149.3 pt)** of `w:before`, so the dose saturates: every gap must go | all of it | share@5 **23.67 → 38.79** |
| **041122-Account_Opening_Form** | 1819 tw (on child 427, not on the spilling element) | **not stated — no shave clears it.** 240 pt (4800 tw) buys one of the three surplus sheets; 480 pt buys nothing over 240 pt | — | 12 → **11** sheets, 1 sheet paid, 2 left |
| **Account_Opening_Form_Fillable_filled** | 1819 tw | **not stated — no shave clears it.** Same plateau | — | 12 → **11**, 1 paid, 2 left |
| **Prakashan_Print_Fidelity_Handbook** | 2015 tw | **not stated — no shave clears it.** Same plateau | — | 12 → **11**, 1 paid, 1 left |

Reading the table: **the shave needed exceeds the gap on the placing element in seven of the nine.**
On `price-list` the requirement (134–200 tw) is 7–11 % of the gap (1898 tw). On `300` it is 115 % of
the gap. On `script-devanagari` it is 336 % of it. On the other six the gap is **0**.

## 3. Which share the price-list shape

**The shape, stated so it can be tested: a single trailing paragraph, after a table, alone on the
surplus sheet, whose `w:spacing w:before` is an absolute gap that is the source's own drawn distance,
with no hard page break in the body and no second gap upstream of it.**

| | documents | verdict |
|:--|:--|:--|
| **Shares the shape and is clearable from its own gap** | `price-list-right-aligned-amounts` | **1 of 9.** One general rule reaches it: shave the absolute gap that places the last paragraph, capped at that gap. 134–200 tw needed, 1898 tw available, measured −10.00 pt on one paragraph and nothing else moves |
| **Shares the shape, needs a companion clause** | `300_prescription_rx` | **1 of 9.** Its own gap is 209 tw short of the measured 1580 tw drift, so the rule needs the second clause "then take the remainder from the page's largest gap". With it the page clears **at zero pixel cost** (699.9 vs 699.8, measured) |
| **Shares the shape but the gap is an order of magnitude too small** | `script-devanagari-heavy-08` | **1 of 9.** 119 tw against a ≤400 tw requirement. The shape is right and the dose is not there; clearing it means displacing the table 14 pt, measured at share@5 1.69 → 47.36 |
| **Does not share the shape — the spilling element carries `w:before="0"`** | `330_cad_drawing_sheet`, `itr-computation-with-slab-table`, `eq-matrix-05` | **3 of 9.** No gap shave reaches the element that spills. What clears them is a document-wide shave that exhausts 30–100 % of every gap in the document, and it moves the ink that the source drew |
| **Does not share the shape — hard page breaks and 2–3 surplus sheets** | `041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`, `Prakashan_Print_Fidelity_Handbook` | **3 of 9.** 8, 8 and 9 `w:br w:type="page"` in the body; the surplus is spread over the last three segments, so a single global dose pays exactly one sheet and plateaus |

So: **one of nine can be cleared by one general rule, a second joins it with one companion clause, and
seven cannot be reached by any rule of this family** — three because the gap is not on the element that
spills, three because the surplus is one sheet per segment and there are three segments, and one
because the gap is 6 % of the requirement.

## 4. What this changes for the next run

1. **The trailing-absolute-gap rule is still unbuilt, and this audit says why.** The 15 Dec ink-free
   arm (`shaveTrailingGapThatCanPay()`) required a gap with **nothing drawn after it**; on `price-list`
   the gap has the note after it, so the only document that can pay was excluded by the guard
   (`THE-AUTOSLACK-ARM-FIRES-ON-ONE-DOCUMENT-…-15DEC-fixer.md` §3). The guard to build is the
   opposite one: **a gap that has exactly one trailing paragraph after it, and nothing after that** —
   which is `price-list` body child 6, and only that, in this corpus.
2. **Do not shave a gap proportionally when the requirement is one paragraph.** The dose table's
   proportional shave is the crudest form: on `price-list` it needs 6.7 pt and takes 20 pt
   document-wide; on `300` it takes 2400 tw where 1580 tw is exact and turns a zero-cost correction
   into a 41 pt overshoot (4.76 → 6.74). **The measured requirement, not the ladder rung, is the
   dose.** For `300` the exact dose is already measured: `w:before` 7754 → 6174.
3. **`price-list` is the cheapest page-count row in the corpus and it is now fully specified:** body
   child 6, `w:before` 1898 → 1698 (200 tw, 10 pt), which is 10 pt against a 44 pt drift, moves one
   paragraph up 10.00 pt, moves nothing else, and leaves LO at 1 page. It needs a Google render and a
   `regress.py --check`, and it is small enough to land in one slot.
4. **`330_cad_drawing_sheet` has 10.0 pt of slack, not 31.4.** The growth audit's "last ink at 563.9"
   is the title block's last row (measured 565.0 this run); the note below it reaches 582.4 and its
   drawing 585.3 on a 595.3 pt page. Any arm that reasons from 31 pt of room is reasoning from 3x the
   room that exists.
5. **Stop treating the nine as one class.** They are five different constructs: one trailing absolute
   gap that can pay, one that nearly can, one hairline gap with no dose behind it, three elements with
   no gap at all, and three multi-segment documents where the surplus is one sheet per segment. The
   register's rule — "every arm that MOVES a page pays on the LibreOffice leg" — is not violated by
   arm 1 or arm 2 above, because both move **one paragraph toward the source's own coordinate** and
   LibreOffice's page count and geometry are unmoved on both. That is the distinction the shave family
   was refused for missing, and it is measurable per document.

## 5. What was not done

* **No Google render was taken.** The requirement for the seven documents that carry a dose ladder is a
  bound between the rung that failed and the rung that cleared, not a measurement of the minimum.
* **The three plateau documents were not bisected.** Their surplus is 2–3 sheets over three segments;
  which of the three segments overflows first was not measured, and the sheet census alone cannot say.
* **The per-sheet drawing counts on `041122`, `Fillable` and `Prakashan` were matched to a body element
  by count, not by identity.** 15, 15 and 22 images against 15, 15 and 22 `<w:drawing>` in the last
  paragraph is a strong match, but Google's export does not label which object is which.
* **`300_prescription_rx`'s empty second sheet was not reproduced.** The dose run records that at 60 pt
  page 2 carries no text block at all; this pod's LibreOffice lays 2 pages for that document on a font
  substitution the harness does not have, so the empty-sheet construct was not isolated here.
* **No engine file was modified, no build was made, nothing was committed.** The only write is this
  file.

## 6. Files

    benchmarks/gv-auto/<stem>.docx                 the nine built documents this audit read
    benchmarks/gverify/<stem>.json                 Google's per-sheet census (extra_pages[])
    benchmarks/gverify-lo/<stem>.json              the harness's LibreOffice verdict (01_page_count)
    /scratch/work/p2w/corpus/                      the 244 source PDFs, fetched this run
    /scratch/work/an/lo/*.pdf                      this pod's LibreOffice renders
    /scratch/work/an/pl-shave200.pdf               price-list at w:before 1898 → 1698, the −10.00 pt arm
    /scratch/work/an/sd-shave119.pdf               script-devanagari at w:before 119 → 0, the −6.00 pt arm
