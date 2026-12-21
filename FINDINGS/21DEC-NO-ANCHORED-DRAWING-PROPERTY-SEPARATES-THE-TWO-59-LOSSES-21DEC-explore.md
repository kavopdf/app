# NO ANCHORED-DRAWING PROPERTY SEPARATES THE TWO `59_shape_anchor` LOSSES

**Gate answer for the reverted arm "the pre-table spacer's `w:line` set to 1 twip"
(release `arm-spacerline21`, measured 21 Dec 2026, WORSE 2 / BETTER 5 / SAME 137, reverted under OWNERSHIP 4d).**

**Read-only.** Nothing in the repo was modified. The `.docx` bytes read are the arm's own published
244-document corpus (release `arm-spacerline21`, engine `52aee07e3fb0f26f`); the only files written
are the working scripts in `/scratch/work` and this document.

---

## 0. The answer

**There is no general, computable property of the anchored-drawing construct that is true on the two
documents that got worse and false on the five that improved. A negative answer, with the evidence
below.**

Both candidate properties named in the request fail outright, and they fail in opposite directions:

| candidate property | newsletter | 314 | 73 | payslip | salary | gst | 80 |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| an anchored drawing whose **vertical position is relative to a paragraph** | **F** | **F** | F | F | F | F | F |
| an anchored drawing **precedes the first table** | **F** | T | T | T | T | T | T |

*Worse = newsletter-3col-header-footer, 314_tender_rfp_boq. Better = the other five.*

- **"Vertical position relative to a paragraph" is false on all seven, and on all 244 documents in the
  corpus.** Every `wp:anchor` in this corpus is `wp:positionV relativeFrom="page"` with an absolute
  `wp:posOffset`. There are **0** documents in the 244 with a paragraph-, line-, or margin-relative
  vertical anchor. The property cannot separate anything because it is never true.
- **"An anchored drawing precedes the first table" is true on six of the seven — including all five
  that improved — and false on `newsletter-3col-header-footer`, which is one of the two that got
  worse.** Used as a gate it would refuse the change on the five documents it helped and still admit
  one of the two losses. It is not merely non-separating; it is inverted.

And the same is true of the phrasing the previous run wrote into its own finding ("withhold the change
where an anchored drawing sits on the same page as the table"): it holds on **127 of the 133**
documents in the corpus that carry a pre-table spacer, so it is the normal case, not the exception.

---

## 1. What was read, and how "page" was obtained

- **Bytes:** `word/document.xml` of the seven documents, from release `arm-spacerline21`
  (244 assets, the exact bytes the arm measured). The 244-document output directory the brief refers
  to (`/scratch/work/p2w/out`) is not in the repository and not on this pod — `corpus-convert.py:55`
  writes it there, and `corpus-fetch.sh` rebuilds the *PDFs* from the `corpus-v1` release assets. The
  release carries the same 244 documents, so the arm's bytes were read directly instead of rebuilding
  an engine (no JDK, no Android SDK, no corpus PDFs on this pod).
- **Parts checked:** `word/document.xml` for all seven; `word/footer1.xml` additionally for
  `314_tender_rfp_boq`, `73_marksheet_subject_marks_grade`, `salary-slip-corporate`. No drawing exists
  in any footer part. `newsletter-3col-header-footer` has no header/footer part at all, despite its
  name — its header and footer furniture is six floating shapes in the body.
- **Document order** = index of the element among the direct children of `w:body`.
- **"Page" is a proxy and cannot be anything else.** `word/document.xml` carries no pagination. The
  only page boundaries in the XML are explicit `w:br w:type="page"`, `w:lastRenderedPageBreak`, and
  `w:pageBreakBefore`. Where a document declares none, every element is on the document's single
  page. Six of the seven declare none (`gst-invoice-multipage-item-table` declares 3, and its four
  pages are used below).
- **The pre-table spacer** was identified by the construct `DocxWriter.java:9184-9200` emits — a `w:p`
  with `w:snapToGrid w:val="0"`, `w:spacing ... w:lineRule="exact"`, `w:rPr/w:sz w:val="2"`, and no
  runs — whose next sibling is a `w:tbl`.
- **The check that was lost:** `59_shape_anchor` asks *"does text stay in the same place inside the
  outline that encloses it?"* (`verify_google.py:2346`, per `FINDINGS/59-C-SPEC-1030.md`). It is a
  text-against-outline question, not an "is there an anchor" question. That distinction is the reason
  a construct gate cannot work here, and section 5 returns to it.

---

## 2. Question 1 — what anchored drawing sits on the same page as a pre-table spacer

### 2.1 `newsletter-3col-header-footer` — WORSE, 40 → 39, gains `59_shape_anchor`

Body, in document order (12 children, one page):

```
0 p   1 p   2 p   3 p   4 p   5 TBL(1 row)   6 TBL(3 rows)   7 SPACER   8 p   9 p   10 SPACER  11 sectPr
```

- **There is no pre-table spacer in this document.** Both spacer paragraphs (index 7 and index 10)
  are followed by a paragraph and by `sectPr` respectively — neither precedes a table. Both tables
  (index 5, index 6) are preceded by an ordinary paragraph (index 4) and by each other.
- **All six anchored drawings sit in body child 10 — below both tables** in document order, in the
  last body paragraph before `sectPr`.
- **Body child 10 is itself one of the two spacer-shaped paragraphs**, and it holds nothing but the
  six drawings (six `w:r`, each with a `w:drawing`, no text).
- Every one of the six is a `wp:anchor` with `behindDoc="1"`, `layoutInCell="1"`, `allowOverlap="1"`,
  `simplePos="0"`, `wrapNone`, and **both axes `relativeFrom="page"` with an absolute `wp:posOffset`**:

```
<w:p>
  <w:pPr>
    <w:snapToGrid w:val="0"/>
    <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="0" w:after="0" w:line="1" w:lineRule="exact"/>
    <w:rPr>
      <w:sz w:val="2"/>
      <w:szCs w:val="2"/>
    </w:rPr>
  </w:pPr>
  <w:r>
    <w:drawing>
      <wp:anchor distT="0" distB="0" distL="0" distR="0" simplePos="0" relativeHeight="100034465" behindDoc="1" locked="0" layoutInCell="1" allowOverlap="1">
        <wp:simplePos x="0" y="0"/>
        <wp:positionH relativeFrom="page">
          <wp:posOffset>0</wp:posOffset>
        </wp:positionH>
        <wp:positionV relativeFrom="page">
          <wp:posOffset>540000</wp:posOffset>
        </wp:positionV>
        <wp:extent cx="7560000" cy="1440000"/>
        <wp:effectExtent l="0" t="0" r="0" b="0"/>
        <wp:wrapNone/>
        <wp:docPr id="100001" name="Shape 100001"/>
        <a:graphic>
          <a:graphicData uri="http://schemas.microsoft.com/office/word/2010/wordprocessingShape">
            <wps:wsp>
              <wps:spPr>
                <a:xfrm><a:off x="0" y="0"/><a:ext cx="7560000" cy="1440000"/></a:xfrm>
                <a:custGeom>...</a:custGeom>
```

The six shapes, in EMU converted to points (page = 595.28 x 841.89 pt, A4):

| # | `wp:positionV` posOffset | `wp:positionH` posOffset | extent | what it is |
|--:|--:|--:|:--|:--|
| 1 | 540000 = **42.52 pt** | 0 | 595.28 x 113.39 pt | header band, full width |
| 2 | 641600 = **50.52 pt** | 540000 = 42.52 pt | 22.00 x 22.00 pt | logo |
| 3 | 2483555 = **195.56 pt** | 42.52 pt | 510.24 x 0.70 pt | hairline rule |
| 4 | 8479224 = **667.66 pt** | 42.52 pt | 510.24 x 0.50 pt | hairline rule |
| 5 | 9972000 = **785.20 pt** | 0 | 595.28 x 56.69 pt | footer band |
| 6 | 9965650 = **784.70 pt** | 0 | 595.28 x 1.00 pt | hairline rule |

**So: the element is a floating `wp:anchor` behind the text, page-relative on both axes, positioned at
an absolute y in the header and footer bands. It is below the tables, not above them, and there is no
pre-table spacer on its page — there is no pre-table spacer in the document at all.**

### 2.2 `314_tender_rfp_boq` — WORSE, 44 → 43, gains `59_shape_anchor`

Body, in document order (19 children, one page):

```
0 p[79 ANCHORS]  1 p  2 p  3 p  4 p  5 p  6 p  7 SPACER  8 TBL(6)  9 p  10 SPACER  11 TBL(8)  12 SPACER  13 TBL(3)  14 p  15 p  16 p  17 p  18 sectPr
```

- **Three pre-table spacers**, at body index 7, 10 and 12, each immediately followed by a table:
  - index 7: `w:before="132" w:line="1"`
  - index 10: `w:before="113" w:line="1"`
  - index 12: `w:before="0" w:line="1"`

```
<w:p>
  <w:pPr>
    <w:snapToGrid w:val="0"/>
    <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0" w:before="132" w:after="0" w:line="1" w:lineRule="exact"/>
    <w:rPr>
      <w:sz w:val="2"/>
    </w:rPr>
  </w:pPr>
</w:p>
```

- **All 79 anchored drawings sit in body child 0 — the first paragraph, above every table** and above
  every spacer. y offsets span 0.00 pt to 408.44 pt, extents 15.0 pt to 36.0 pt tall: a grid of
  boxed rules occupying the top half of the page.
- Every one is a `wp:anchor` with `behindDoc="1"`, `layoutInCell="1"`, `wrapNone`, **both axes
  `relativeFrom="page"` with an absolute `wp:posOffset`**:

```
<wp:anchor>
  <wp:simplePos x="0" y="0"/>
  <wp:positionH relativeFrom="page">
    <wp:posOffset>0</wp:posOffset>
  </wp:positionH>
  <wp:positionV relativeFrom="page">
    <wp:posOffset>0</wp:posOffset>
  </wp:positionV>
  <wp:extent cx="7560000" cy="457200"/>
  <wp:effectExtent l="0" t="0" r="0" b="0"/>
  <wp:wrapNone/>
  <wp:docPr id="100001" name="Shape 100001"/>
```

**So: the element is again a floating `wp:anchor`, page-relative on both axes, behind the text — but
here it is above the table, and there are 79 of them where newsletter has 6.** The two losses agree on
"there is a page-fixed floating shape" and on nothing else.

### 2.3 The two losses do not share a geometry

| | newsletter-3col-header-footer | 314_tender_rfp_boq |
|:--|:--|:--|
| pre-table spacers | **0** | 3 (idx 7, 10, 12) |
| anchors | 6 | 79 |
| anchor position in document order | body idx 10, **below both tables** | body idx 0, **above all three tables** |
| anchor paragraph is itself a spacer | **yes** (idx 10, next = `sectPr`) | no (idx 0, next = `p`) |
| y range | 42.5 – 785.2 pt (header + footer bands) | 0.0 – 408.4 pt (body grid) |
| shape heights | 0.5 – 113.4 pt (two bands, four hairlines) | 15.0 – 36.0 pt (79 boxes) |

The only row on which the two losses agree, and on which a better document does not also agree, is
absent. `80_gstin_pan_cin_ifsc_table` — which improved, 35 → 36 — also has a spacer-shaped paragraph
carrying anchors (idx 20, next = `sectPr`, three anchors, and the only document of the seven with
`wps:txbx` text boxes: `Status: VERIFIED`, `Commercial Taxes ... Batch 4471 ...`, `Page 1`).

---

## 3. Question 2 — the property matrix, all seven documents

Read off the bytes above. `T` = property true of the document, `F` = false.

| property (computable from `document.xml`) | newsletter **W** | 314 **W** | 73 B | payslip B | salary B | gst B | 80 B |
|:--|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| has any `wp:anchor` / `w:drawing` | T | T | T | T | T | T | T |
| all anchors page-relative on V | T | T | T | T | T | T | T |
| any anchor **paragraph**-relative on V | F | F | F | F | F | F | F |
| any anchor `behindDoc="1"` | T | T | T | T | T | T | T |
| anchor **precedes the first table** | **F** | T | T | T | T | T | T |
| has a **pre-table spacer** | **F** | T | T | T | T | T | T |
| anchor on the **same page as a pre-table spacer** | **F** | T | T | T | T | T | T |
| a **spacer paragraph itself carries an anchor** | T | F | F | F | F | F | **T** |
| 10 or more anchors | F | T | F | F | T | T | T |
| an anchor taller than 20 pt (can enclose a line) | T | T | **F** | T | T | T | T |
| 3 or more pre-table spacers | F | T | F | T | T | T | T |
| any `wps:txbx` / `w:txbxContent` text box | F | F | F | F | F | F | **T** |

**Test applied:** a property qualifies as a gate only if it is true on *both* worse documents and
false on *all five* better ones. **No property in the table qualifies.** Nor does the reverse
condition (true on all five better, false on both worse) hold for any of them.

Every property that is true on both losses is also true on at least one gain, and the two properties
that look most like a gate are each true on **all five gains**:

- "anchor precedes the first table": T on 314 (worse) and on 73, payslip, salary, gst, 80 (all
  better); F on newsletter (worse).
- "anchor on the same page as a pre-table spacer": same shape — F on newsletter only.

---

## 4. Corpus context — the property is the normal case, not the exception

Measured over all 244 documents of `arm-spacerline21`:

| | |
|:--|--:|
| documents | 244 |
| documents with at least one `wp:anchor` | **228** |
| documents with any **non-page-relative** vertical anchor | **0** |
| documents with an anchor before their first table | 130 |
| documents with a body-level pre-table spacer | 133 (282 spacer paragraphs) |
| ... counting spacers nested in table cells as well | 134 (283 paragraphs) |
| of those 133: with at least one `wp:anchor` | **131** |
| of those 133: with an anchor before the first table | **127** |
| of those 133: with no explicit page break in the body (so all on one page) | 119 |
| documents where a spacer paragraph itself carries an anchor | 96 |
| documents with `w:txbxContent` text boxes | 52 |

A gate phrased as "an anchored drawing on the same page as the pre-table spacer" would therefore
withhold the transform on **127 of the 133** documents that have one — 95 % of the population — to
avoid two losses, while still not covering `newsletter-3col-header-footer`, which has no pre-table
spacer at all and is one of the two losses.

**The count does not match the arm's own and that is stated rather than smoothed:** the arm's finding
records "313 paragraphs in 138 of 244"; this structural definition finds 282 in 133 (283/134 with
in-cell spacers). The difference is a definition question (which paragraphs the transform's selector
actually matched), and it is not resolved here — see section 6.

---

## 5. Why no construct property can do this job

1. **The check is not about anchors.** `59_shape_anchor` convicts when text does not stay in the same
   place inside the outline that encloses it. The writer emits a page-fixed floating shape for every
   rule, band and box the source page draws — 228 of 244 documents carry at least one, and all of them
   are page-relative with an absolute offset. A shape whose y is fixed to the page does not move when
   a paragraph above it shrinks; the text around it does. So the condition that makes the check
   *possible* is "a page-fixed outline with text near it", which is the corpus's normal state, not a
   marker for the two documents where the arm tipped a check over.
2. **"Same page" is not in the document.** There is no page number in `word/document.xml`. The only
   boundaries are explicit breaks, and six of the seven documents here declare none — so "the same
   page as the spacer" reduces to "the same page as everything", which is why the property is true on
   127 of 133. A gate that needs the renderer's pagination is not computable from the construct.
3. **The two losses are different events.** In `newsletter-3col-header-footer` the shapes are header
   and footer furniture *below* the tables and the spacer paragraph *is* their carrier; in
   `314_tender_rfp_boq` they are a 79-box grid *above* all three tables. One mechanism cannot produce
   both, and the bytes show no common marker.
4. **The gain the gate would throw away is the one that also fixes `59`.** `gst-invoice-multipage-item-table`
   has one anchor group on each of its four pages and one pre-table spacer on each of its four pages —
   the exact configuration the proposed gate refuses — and it **dropped `59_shape_anchor`** in the arm
   (43 → 44). Refusing it to protect the other two would have cost the arm a document that moved the
   same check in the right direction.

**What the evidence does support, stated as a limit rather than a gate:** the arm's own record shows
the change is safe on 137 of 144 documents and worth a check on 5, so the discriminating test is a
per-document measurement (measure, keep where no check is lost), not a construct predicate. This
document does not propose a replacement gate; it establishes that the one named in the request does
not exist in the bytes.

---

## 6. What is not established here

- **Not stated / not available:** the 244-document corpus directory `/scratch/work/p2w/out` does not
  exist on this pod, and the corpus PDFs are release assets that would have to be re-converted by an
  engine that is not built here (no JDK, no Android SDK). The arm's published `.docx` were read
  instead — the same 244 documents, post-transform.
- **The bytes are the arm's, not HEAD's.** The transform only sets `w:line` to `1`, so the anchor
  construct is identical either way, but a controlled HEAD-vs-arm diff was possible only for
  `newsletter-3col-header-footer` and `payslip-label-left-amount-right`, and even there the committed
  copy in `benchmarks/gv-auto/` was written by a different engine build (paragraph spacing differs
  throughout), so it is not a controlled diff either. Which paragraphs the transform actually matched
  in each of the five documents without a committed copy was therefore **not** established — the
  spacer set here is the structural one, not the transform's own changed-list.
- **No re-measurement in Google.** The WORSE/BETTER verdicts are the arm's own record
  (`FINDINGS/21DEC-THE-PRE-TABLE-SPACERS-LINE-IS-A-FULL-LINE-IN-GOOGLE-AND-ONE-TWIP-CLEARS-ONE-DOCUMENT-BUT-TWO-LOSE-59-21DEC-fixer.md`),
  not re-derived here.
- **The 282/133 vs 313/138 gap** between this structural count and the arm's own count is unresolved.
