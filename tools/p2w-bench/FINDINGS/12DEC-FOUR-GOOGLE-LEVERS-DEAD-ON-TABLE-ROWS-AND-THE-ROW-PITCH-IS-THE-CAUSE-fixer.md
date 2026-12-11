# Four Google levers are dead, and the paragraph fragment is the defect

**12 Dec 2026 · fixer slot (01:58 IST) · STAGE A · attempt on `page-count:eq-matrix-05`**

Stage A, read live at the start of this run, in this order:

    python3 tools/p2w-bench/gverify.py --report | head -4
      244 verified | 13 pass every check offered | 208 fail at least one | 23 refused (page count)
      on the engine in the tree (fd52b32025558764): google 244 of 244, libreoffice 244 of 244
    python3 tools/p2w-bench/pagecount.py
      Google refused 23, LibreOffice refused 7, refused by both 4, Google-only 19

So the only row this run may take is `[page-count]`, and the tree is measured: the store's 244
records all carry the engine in the tree, so the 23 is a number about the bytes on disk.

## Why `eq-matrix-05`

`pagecount.py` says the same thing about it that it says about 17 of the 23: **the source is one
page and Google renders two, and the surplus page is a small tail** (43 words). But it is the one
refusal where the model's own ledger is most obviously wrong:

    -Dp2w.debugBudget=1
      BUDGET written=8447 flow=8425 extra=4560 pinned=3904 cellGrow=3904 budget=16836
      CELLGAP grow=3904 paid=3904 written=4543 extra=4560 budget=16836

The model says the page fits with **3829 twips (191 pt) of slack** after the landed CELLGAP arm has
already paid all 3904 twips of cell growth out of the table's own cell gaps. The source's lowest ink
is at 496.8 of a 841.9 pt sheet - the page is 59 % empty. A page that empty does not spill by a
hair. It spills because Google lays it twice as tall, and that is a different defect from every
"the page is a little too full" arm in the record.

## What was measured, and with what

New tool this run: `tools/p2w-bench/gmeasure.py`. It puts ONE `.docx` through Drive (upload →
copy with `mimeType=google-apps.document` → export PDF) and prints the page count, both documents'
ink extents, and the source's lines and Google's lines side by side. The upload step is the platform
`upload` tool (a program cannot mint an s3key); everything after it is the tool.

The instrument was validated before anything was concluded: the control export of the shipped
`out/eq-matrix-05.docx` renders **2 pages**, which is the recorded refusal.

    python3 tools/p2w-bench/gmeasure.py --analyze eq-matrix-05 /scratch/work/exp/exp12dec-eq-control.pdf

    pages      source 1 -> Google 2   REFUSED (page count)
    source  page 1  words 149   y  68.8 .. 496.8  (428.0 pt of content)
    Google  page 1  words 129   y  83.4 .. 815.6  (732.2 pt of content)
    Google  page 2  words  43   y  84.9 .. 163.7  ( 78.8 pt of content)

**The same 149 words occupy 428 pt in the source and 811 pt in Google.** LibreOffice, on the same
`.docx`, lands at 71.8 .. 496.6 - the source's own extent to within 0.2 pt. So the `.docx` is a
faithful description of the page and Google is not laying it that way; this is not a model error and
not a pitch error.

## The four arms, each a Drive render

Every variant is the shipped `out/eq-matrix-05.docx` with one thing changed, exported through Drive
and page-counted. The control is in the same table so nothing is compared across days.

| arm | what it changes | Google pages | layout vs control |
|:--|:--|--:|:--|
| control | nothing | **2** | - |
| `nowrap` | `<w:tcPr><w:noWrap/></w:tcPr>` added to all 92 cells | **2** | identical |
| `autofit` | `tblLayout` fixed→autofit, `tblW`→auto/0, every `tcW` and `gridCol` removed | **2** | identical |
| `exactrows` | `trHeight hRule` atLeast→exact on all 11 rows | **2** | identical |
| `noanchors` | all 36 `wp:anchor` shapes removed | **2** | identical page count |
| `notables` | both `w:tbl` removed | 1 | **not evidence** - see below |

"identical" means the export's per-page word counts and ink extents match the control to 0.1 pt:
page 1 `129 words y 83.4..815.6`, page 2 `43 words y 84.9..163.7`. **Google's layout did not move by
a single point.** That is a stronger refutation than a page count that stayed at 2: it says Google
is not reading any of these three constructs at all.

`noanchors` at 2 pages also kills the hypothesis that the anchored background shapes are what pushes
the page, which is worth recording because the refused set is anchor-heavy (43 anchors on
`300_prescription_rx`, 400 on `390_wide_data_appendix`, 2653 on `041122-Account_Opening_Form`).

**`notables` is in the table only to be retracted.** It renders 1 page, and it is not evidence: it
drops 91 of the document's 172 words (81 words remain), so it fits because it is a smaller document,
not because the tables were the cause. A run that took that row as proof would have built an arm on
nothing.

## Where the height actually comes from

The `lines` table in `gmeasure.py`'s report is the finding. Source page 1 vs Google page 1, matched
by order:

    SRC y  text                              | GOOG y text
    132.3  a11 a12                           | 161.2  [ ]
    139.1  A = (1)                           | 184.3  a
    145.9  a21 a22                           | 197.7  11
    169.7  and its determinant is            | 207.6  a
    179.9  a11 a12                           | 221.0  12
    186.7  det A = = a11a22 −a12a21. (2)     | 233.7  (1) A =

The source draws `a11 a12` as **one line**. Google lays `a`, `11`, `a`, `12` as **four successive
lines at 13.4 pt pitch** - and the same again for `a21 a22`, `det A`, and the whole of table 1.

**THE FIRST VERSION OF THIS PARAGRAPH SAID THE FRAGMENTS WERE TABLE ROWS. THAT WAS WRONG, AND THE
BYTES SAY SO.** Walked on 12 Dec: the top-level children of `eq-matrix-05`'s body are

    2 p   '[ ]'      3 p   'a'      4 p   '11'     5 p   'a'      6 p   '12'     7 p   'A = (1)'
    8 p   'a'        9 p   '21'    10 p   'a'     11 p   '22'    12 p   'and its determinant is'

- **one top-level `<w:p>` per fragment, not one table row per fragment.** Each `a`/`11`/`a`/`12`
  paragraph has no table ancestor at all. A run that built "row collapse" from the first version of
  this finding would have built the wrong arm.

So the construct is the one every page in this corpus uses: **a fragment that shares a baseline with
its neighbour is emitted as its own paragraph, carrying `w:line="1" w:lineRule="exact"` and a
`w:before` of zero.** The model charges it 0.05 pt. Google does not implement `exact`, lays a full
line box, and the page grows one line per fragment. That is the defect, and it is the same defect
`18_displacement` has been reporting on 195 documents.

The table rows are a **second, independent contributor on the same page**, and they are real:
`<w:trHeight w:val="131" w:hRule="atLeast"/>` is 6.55 pt for 10.5 pt type (`w:sz w:val="21"`), so
Google grows every such row to its content while LibreOffice/Word honour the cell's exact line box
and keep 6.55 pt - which is how LO reproduces the source to 0.2 pt. Two defects, one page: the
paragraph fragment costs a line each, the short row costs the difference between 6.55 pt and a line.

That is why the landed CELLGAP arm cannot clear this document: it paid the growth **out of the cell
gaps**, and a cell gap is inside the row. A row that is 6.55 pt because it was declared 6.55 pt does
not shrink when the gap inside it shrinks - the declared height is the floor. `paid=3904` was paid
where Google cannot follow it.

## What this closes, and what it opens

**Closed, each on a measured render:**

* `w:tcPr/w:noWrap` - Google does not implement it for cell content. Dead as a lever.
* `tblLayout` autofit / removing `tcW` + `gridCol` - Google lays the fixed grid either way. Dead.
* `trHeight w:hRule="exact"` - Google does not implement exact row height. Dead, and it also means
  "clip the row to the drawn pitch" is not available as a page-count fix in Google.
* Anchored shapes as the page-count cause - removed 36 of them, page count unchanged.
* The CELLGAP arm's reach: it pays inside the row, and the row's declared height is a floor.

**Open, and named:**

* The defect is the **row declared below the line box its own content needs**. 131 tw against
  10.5 pt of type is 6.55 pt for a ~13 pt line. Google honours `hRule="atLeast"` and grows every
  such row to its content; LibreOffice/Word honour the cell's `w:line="1" w:lineRule="exact"` and
  keep the declared height.
* **A FIFTH ARM, RUN AS THIS FINDING'S OWN FALSIFICATION, KILLS THE OBVIOUS FIX.** If the declared
  height is the floor, raising it to the content height should be free and would make both
  renderers agree. It is not free:

    | arm | trHeight | Google pages | page 1 content | page 2 content |
    |:--|:--|--:|--:|--:|
    | control | 131 tw atLeast | **2** | 732.2 pt (129 w) | 78.8 pt (43 w) |
    | `row400` | 400 tw atLeast | **2** | 673.3 pt (123 w) | 99.1 pt (49 w) |

  The layout moves, so Google does honour `atLeast` and the floor is real - but raising the row does
  not shorten the page and does not clear the refusal. **"Declare the row at max(drawn, 1.18 em)" is
  therefore not a fix and must not be attempted**; it would make LibreOffice lay the same taller rows
  and cost the LO leg for nothing.
* What is left is the construction, not the height: **the engine emits one top-level paragraph per
  sub-line fragment.** Merge the fragments that share a baseline into one paragraph and the line
  count becomes the source's line count in all three renderers, with no construct Google has to
  honour. Two design agents measured the pieces this run, on the shipped bytes:
    - the same-baseline Δy histogram for `eq-matrix-05`: same-line offsets reach **3.82 pt**, the
      first real inter-line pitch is **5.15 pt**; `isRow` already uses a 2.6 pt floor, and a 4.0 pt
      tolerance separates the two populations on this document;
    - **Google honours `w:tabs`**: paragraph P16's eight tabbed fragments all land on one Google line
      at y 393.9. So one paragraph with a `w:tabs` stop at each fragment's x and a `<w:tab/>` before
      each run is the construct that works in all three renderers. `w:framePr` and a negative
      `w:before` are not (the latter is schema-invalid: `w:before` is unsigned);
    - the machinery is already there and fires only *within* one `Para`: `DocxWriter.para()` 4494 →
      `flowFromBox()` 4538-4544, the `<w:p>` opens at 6070, `w:ind` at 6097, `isRow` 4910 /
      `flowRow` 4928, `w:tabs` at 5150-5195;
    - the first step is measurable on this one document: the page's capacity is 759.45 pt against
      824.4 pt laid - a **64.95 pt** shortfall - and merging the matrix-A block alone recovers
      **83.9 pt**, which fits with 18.9 pt of slack.
  That is a large change and it is not this run's claim. It is the next arm, and its before/after is
  one `gmeasure.py` run.
* Also found and **not** this run's claim: Google's export of `eq-matrix-05` silently drops three
  anchored text boxes ("A numerical example of the same order is", "Expanding along the first row
  gives the cofactor form", "The inverse of a non-singular matrix is"). Any word-count check on this
  document is reading a render that lost text, and that is its own defect.
* `gmeasure.py` is what makes that measurable in one slot: each arm above cost one upload and one
  export, and the `lines` diff answers "did Google move at all" without a corpus pass.

## State at the end of this run

* No engine change. The tree is HEAD `59b3ab0a6`, corpus converted and content-identical to it.
* Google 23 refused, LibreOffice 7 refused - neither count moved. No document became clean.
* `page-count:eq-matrix-05` recorded as attempt 1/5 with the four refutations and the row-pitch
  measurement.
* `tools/p2w-bench/gmeasure.py` added: the Google-render loop for one document, with the line diff
  that separates "too full" from "laid twice as tall".
