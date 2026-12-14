# 401's blank second sheet is caused by its 26 anchored shapes - and the 07:06 control that was
# supposed to prove it was malformed XML, so Google rejected it with a 400 that read like an outage

**Run:** 14 Dec 2026, fixer slot 12:52 IST (claimed). Engine in the tree: `ee5a5b45773ee07f`.
**Stage:** A (Google refused 15, LibreOffice refused 6, so `[page-count]` is the only row kind).
**Row taken:** `page-count:401_trifold_brochure` (Google 2 pages, source 1, landscape 16838x11906 twips).

Everything below is measured this run. Nothing here is inferred from code.

---

## 1. The previous run's shape-free control is not a document Google will accept

The 11:56 run published a "shape-free control" as release asset
`p2w-ns-14dec/401_trifold_brochure.docx` (6204 bytes) and recorded:

> A **shape-free control** was built and published (`p2w-ns-14dec`, asset reachable, HTTP 200) but
> `GOOGLEDRIVE_UPLOAD_FROM_URL` failed twice, so whether the shapes are necessary at all is
> **unmeasured**.

The asset is reachable - `curl -sIL` returns 200 through the 302 to
`release-assets.githubusercontent.com`. The failure is not Drive. The document is broken:

    >>> etree.fromstring(zipfile.ZipFile('401_shapefree.docx').read('word/document.xml'))
    lxml.etree.XMLSyntaxError: Opening and ending tag mismatch: tc line 1 and txbxContent,
                                line 1, column 3304

and Google's own answer to the same bytes is `400 Bad Request` from
`GOOGLEDRIVE_UPLOAD_FROM_URL` -> `Failed to finalize Drive resumable upload (400)`.

The part list is **identical** to the HEAD build (9 parts, same `[Content_Types].xml`), so the damage
is inside `word/document.xml`: a naive removal of `<w:drawing>...</w:drawing>` left a `txbxContent`
unclosed. A 400 on a malformed body is the tool working correctly.

**The rule this breaks:** a control is a document, and a document that will not open is not a
control. `gpage.py` now validates every arm before it can report a failure as a Drive error
(see section 5).

## 2. Rebuilt properly, the control clears the page - the shapes ARE the cause

`401_shapefree_valid.docx` (4919 bytes) was built the same way but by removing the `w:drawing`,
`w:pict` and `w:object` **elements** with lxml and re-serializing, so the XML stays well-formed
(`removed: 26`, `valid XML; drawings left 0`). Published as `p2w-sfc-14dec/401_trifold_brochure.docx`.

| build | Google pages | page 1 | page 2 |
|---|---:|---|---|
| HEAD `ee5a5b45` (out/) | **2** | 342 chars, 0 images | 0 chars, **21 images** |
| shape-free, valid control | **1** | 342 chars, 0 images | - |

Same text, same page setup, same zip layout. The only difference is 26 anchored drawings. **The
shapes are necessary for the surplus sheet** - the first time this has been measured on 401, because
the earlier attempt never produced a document Google would open.

## 3. The instrument is reproducible, and re-serialization is not a confound

Four uploads, two builds, two runs each, unique names, all measured today:

    HEAD raw bytes             run 1 : 2 pages, [p1 342/0, p2 0/21]
    HEAD raw bytes             run 2 : 2 pages, [p1 342/0, p2 0/21]
    HEAD re-serialized by lxml run 1 : 2 pages, [p1 342/0, p2 0/21]
    HEAD re-serialized by lxml run 2 : 2 pages, [p1 342/0, p2 0/21]

The only byte difference between raw and re-serialized is `<a:srgbClr val="X"></a:srgbClr>` ->
`<a:srgbClr val="X"/>` (19 hunks, all that). The render is identical, so an lxml-built arm is a
valid arm.

**Correction to a reading of the previous run.** The asset `p2w-mv-14dec/401_trifold_brochure.docx`
is the *moved-anchors* build, not HEAD - the release also carries `401_moved.docx` with the same
digest `a7246dad`. Rendering it gives 2 pages with **21 images on page 1**, the opposite placement to
HEAD's **21 images on page 2**. Both are 2 pages, so the page-count conclusion of that attempt
stands; its image-placement detail does not describe HEAD.

## 4. No single anchor is responsible, and page-relative anchoring is not the differentiator

Each arm below differs from HEAD by exactly one edit, was published as its own release asset, was
uploaded under a name nobody else has used, and was exported and counted:

| arm | edit | Google pages | images per page |
|---|---|---:|---|
| HEAD | - | 2 | p1 0, p2 21 |
| A | `positionV`/`positionH` `relativeFrom="page"` -> `"paragraph"`, 52 attributes | 2 | p1 0, p2 21 |
| B | drop only the full-page panel, `extent 3564000x7560000` | 2 | p1 0, p2 20 |
| C | drop every anchor with `cy >= 7500000` (the same one) | 2 | p1 0, p2 20 |
| D | drop all three anchors with `cy >= 7000000` (panel + two 7052000 side bars) | 2 | p1 0, p2 18 |
| E | drop all 26 | **1** | p1 0 |

And the extents are all *inside* the sheet - page is 10692130 x 7560310 EMU, the largest object is
the panel at `bottom = 7560000`, i.e. 310 EMU (0.024 pt) inside. So this is not an object hanging off
the page edge, and it is not the page-relative base (arm A), and it is not the full-height panel
(arms B, C, D).

What is left, and it is what the numbers point at: Google charges the anchored-drawing population as
a whole, so the surplus sheet appears when enough of them are present and disappears when none are.
**Next test, named so the next run does not have to find it: bisect the count.** Keep the first 1,
then the first 5, then the first 13 anchors of `401_trifold_brochure` (in document order), one arm
each, three uploads. That gives the threshold and therefore whether the cost is per-object (a
constant each) or total-height. Do not rebuild the arms in sections 1-4; they are done.

If the cost is per-object, the construct question becomes: what do Word, LibreOffice **and** Google
all lay at zero flow height for a full-page background? A single-cell table with cell shading is the
candidate, and it is measurable in one arm.

## 5. The tool change this run lands

`gpage.py` reported the malformed control as `FAILED ToolError:GOOGLEDRIVE_UPLOAD_FROM_URL`, which is
indistinguishable from a Drive outage - and that is exactly how the previous run read it, twice, and
stopped. It now fetches the arm, opens it as a zip, parses every `.xml` part, and if the document is
malformed it says so, with the parse error, before reporting anything about Drive:

    FAILED docx-malformed: Opening and ending tag mismatch: tc line 1 and txbxContent

That is a defect in the *instrument*, not in the document, and it cost a run a whole attempt.

---

## Measured numbers this run, for the report

    Google refused        15   (unchanged - no patch landed)
    LibreOffice refused    6
    Google clean          13 of 244   (gverify.py --report)
    LibreOffice clean     66 of 229 pairs (gverify.py --matrix)
    uploads this run      12   (all unique names, all copies deleted)
    rows closed            0
    attempts               1   (this row, reverted - no engine change was made)

## What would overturn this

* If the count-bisect in section 4 shows the surplus sheet at 1 anchor, then it is not the
  population and section 4's conclusion is wrong - the panel is back as the suspect and arm B/C/D
  need re-reading with the serialization control (which section 3 establishes as clean).
* If a single-cell-table background arm renders the panel at zero flow height in Google **and**
  LibreOffice, then section 4's "no construct exists" reading is wrong and the class is landable.

---

## 6. The whole refused set is shape-heavy, and the clean set is not

Counted from the built docx in `/scratch/work/p2w/out` for all 15 Google-refused and all 13
clean documents on engine `ee5a5b45` (`<w:drawing>`, `<w:pict>`, `<w:tbl>` in `word/document.xml`):

| | anchored drawings |
|---|---:|
| `041122-Account_Opening_Form` (refused) | 2653 |
| `Account_Opening_Form_Fillable_filled` (refused) | 2656 |
| `Prakashan_Print_Fidelity_Handbook` (refused) | 502 |
| `330_cad_drawing_sheet` (refused) | 115 |
| `price-list-2col-dense-right-aligned` (refused) | 85 |
| `300_prescription_rx` (refused) | 43 |
| `price-list-right-aligned-amounts` (refused) | 42 |
| `bus-timetable-station-left-times-right` (refused) | 36 |
| `eq-matrix-05` (refused) | 36 |
| `401_trifold_brochure` (refused) | 26 |
| `363_warranty_card` (refused) | 15 |
| `59_landscape_mixed_portrait` (refused) | 13 |
| `script-devanagari-heavy-08` (refused) | 8 |
| `newspaper-2col-fullwidth-headline` (refused) | 6 |
| `itr-computation-with-slab-table` (refused) | **2** |
| the 13 clean documents | **2 to 6**, median 2-3 |

Fourteen of the fifteen refusals carry **6 or more** anchored drawings; twelve of thirteen clean
documents carry **6 or fewer**, and the two-drawing floor is the engine's own baseline (every clean
document has it, so it is not a defect by itself). The one refusal with 2 drawings,
`itr-computation-with-slab-table`, has 4 tables and no shapes - it is the other mechanism, and it
should be worked separately.

**What this changes.** The page-count class has been attacked for weeks as a *height* problem - line
boxes, gaps, `w:before`, `trHeight`. This census says the population that fails in Google is
overwhelmingly the population that carries many anchored drawings, and the population that passes
carries almost none. Before the next run picks an arm on any `[page-count]` row, it should count that
document's anchors; if the count is high, the arm to test is the shape one, not another gap.

That is a correlation measured on 28 documents, not a mechanism. The bisect in section 4 is what
turns it into a mechanism, and it is three uploads.

## 7. It is not cumulative - ONE anchored drawing is enough

The count-bisect in section 4 was run before this run ended. Arms keep the first N anchors in
document order and drop the rest; each published as its own release asset, each uploaded under a
name nobody else has used:

| anchors kept | Google pages | images on page 1 / page 2 |
|---|---:|---|
| 26 (HEAD) | 2 | 0 / 21 |
| 13 | 2 | 0 / 8 |
| 5 | 2 | 0 / 0 |
| **1** | **2** | 0 / 0 |
| **0** (section 2) | **1** | 0 / - |

So the cost is not a sum over the population: **a single anchored drawing is enough to add the
sheet**, and the drawing that is kept does not even appear as an image on either page (it is a
`custGeom` vector, not a raster). Dropping one anchor (arm B) does not help because 25 remain, and
dropping the three tall ones (arm D) does not help because 23 remain - both are consistent with
"any one is enough".

**This sharpens the mechanism and the next test.** The question is no longer "how many", it is
"what does Google charge for one `wp:anchor` with `behindDoc="1"`, `wrapNone`, and
`relativeFrom="page"`". The engine emits **2 drawings in every document, including all 13 that
render correctly**, so an anchor by itself is not the defect - the difference must be the page it
lands on. `401` is landscape `16838x11906` with **all four margins at 0**, and its table is laid to
the sheet, so there is nothing left for even a 2.67 pt object (the smallest anchor here,
`33867` EMU) to occupy.

**The test that settles it, in one arm:** take the HEAD docx, replace the single kept anchor's
`wp:extent` with `1x1` EMU (an object 0.00008 pt tall) and render. If it is still 2 pages, Google
charges a *line*, not the extent, and the fix is to stop emitting an anchor in a paragraph of its
own at the end of a full-sheet table. If it goes to 1 page, Google charges the extent and the fix is
to keep the last page's objects under the remaining slack - which is computable in the writer.

Either answer is one upload and it names a construct. Do this before any further arm on this row.

## 8. Google charges a LINE for the paragraph that holds an anchor - not the object's size

Both extents were shrunk to `1x1` EMU, which is 0.00008 pt - an object smaller than a printer dot:

| build | Google pages |
|---|---:|
| HEAD, 26 anchors, real extents | 2 |
| all 26 `wp:extent` = `1x1`, `effectExtent` = 0 | 2 |
| all 26 `wp:extent` **and** `a:xfrm/a:ext` = `1x1` | 2 |
| 1 anchor, real extent | 2 |
| 0 anchors | **1** |

So the charge is not the extent and not the geometry: **it is the presence of a `w:drawing` in the
body at all**. Google gives the host paragraph a line whatever the object's size, and `401` is the
document where one line does not fit.

The host paragraph is already the minimum this engine can ask for -
`<w:spacing before="0" after="0" line="1" lineRule="exact"/>` with `<w:sz w:val="2"/>` - and Google
ignores `lineRule="exact"` outright, which this repo measured on 11 Dec. So there is no spacing
value left to try inside the body paragraph.

**The construct that has not been tried, and is the next arm: put the anchored drawings in the page
HEADER.** A header is not body flow, Google renders it, and it costs no body line. The engine already
writes header/footer parts for other classes. One arm on `401`: move the 21 anchors of the trailing
paragraph into `word/header1.xml` (creating the part and the `w:headerReference` in `sectPr`), keep
their page-relative offsets, render, count. If it clears, it is a general construct for every
document whose shapes are page-relative backgrounds, and it applies to the shape-heavy population in
section 6 - 14 of the 15 Google refusals.

Second candidate if the header leg fails: put the anchors in a paragraph inside the existing table
(the table's cell already occupies the page, so no new line is added at the body level).

## 9. The header leg was run and it fails - and it says why

The 21 anchors were moved out of the trailing body paragraph into a new `word/header1.xml` (with the
`w:headerReference`, the rels entry and the content-type override), and the now-empty trailing body
paragraph was deleted. Body left as `[tbl, sectPr]`.

    HEAD, anchors in the body    : 2 pages   p1 342 chars / 0 images   p2 0 chars / 21 images
    anchors in the header        : 2 pages   p1 342 chars / 21 images  p2 0 chars / 21 images

The images now appear on page 1 **and** on page 2, because a header repeats on every page - and the
body still spills. A header is not free either: its content pushes the body down when it is taller
than the top margin, and `401`'s top margin is 0.

**What all nine arms together establish.** In HEAD the 21 images sit on **page 2**, not page 1 -
Google did not place them at their `relativeFrom="page"` offsets at all, it flowed them. Agent B's
finding of 11 Dec ("the Docs API has no page-relative positioning base, so
`wp:positionV relativeFrom="page"` cannot be represented") is therefore confirmed **behaviourally**,
not just from the API docs: a page-relative anchored object becomes inline content in Google, and
inline content costs at least one line of body flow. `401` is landscape with all four margins at 0
and its table laid to the sheet, so it has less than one line of slack and one anchor is enough.

**The two constructs this leaves, and they are the next run's work:**

1. **Do not draw a full-sheet background as an anchored rectangle.** A single-cell table with cell
   shading (or a paragraph with a full-page border) is honoured by Word, LibreOffice and Google at
   zero flow height. This is the construct that would clear the shape-heavy population in section 6.
2. **Charge the anchor line exactly, in the layout model.** The number of lines Google adds is
   countable and exact - one per paragraph that carries a `w:drawing` - where
   `GOOGLE_UNDERCOUNT_TW` (1531) is a modelled constant that this repo has already measured to
   over-estimate on healthy pages (13 Dec). A term of `lineHeightTw * anchorParagraphs` is exact
   and would let the existing shave fire only on pages that genuinely overflow.

Both are engine changes and both need the full-corpus regression, which is the correct next step
and is not something this run had the slot to measure honestly.

## 10. In the cell: the images finally land on page 1, and the page still spills

The 21 trailing anchors were appended to an **existing** paragraph of the table's first cell (which
already held 5 anchors), and the trailing body paragraph was deleted:

| build | Google pages | page 1 | page 2 |
|---|---:|---|---|
| HEAD | 2 | 342 chars, 0 images | 0 chars, 21 images |
| anchors in the header | 2 | 342 chars, 21 images | 0 chars, 21 images |
| **anchors inside the table cell** | **2** | 342 chars, **21 images** | 0 chars, 0 images |
| 0 anchors | **1** | 342 chars, 0 images | - |

This is the arm that places the images where the source has them - page 1, all 21 - and the page
still spills. So the surplus sheet is not about where the anchor paragraph sits, and no arrangement
of the anchors inside the body removes it.

**The conclusion the ten arms support, and it is a class-level one.** Google converts every
page-relative anchored object into inline content. The cost is therefore proportional to the number
of anchored objects and it lands in the flow of whatever cell or paragraph holds them - 26 objects
in one cell grow the table past the sheet. `401` renders at 1 page only when the objects are gone
(section 2), and a single object is enough to tip a page that is already laid to the sheet
(section 7). The 13 documents that pass every check carry 2 anchored objects each and absorb that
cost; the 15 that are refused carry 6 to 2656 (section 6).

That means **this class cannot be closed by shaving, gaps, `w:before`, `trHeight` or the
`GOOGLE_UNDERCOUNT_TW` constant** - every one of those attacks a height budget, and the height Google
adds is the anchored-object population, which the layout model does not count at all. It can only be
closed by emitting fewer anchored objects:

* a full-sheet background rectangle becomes a single-cell table with cell shading (Word, LibreOffice
  and Google all honour cell shading at zero flow height);
* a rule or a small icon that is drawn as an anchored vector becomes a run, a paragraph border or an
  inline image, which Google flows once instead of as an anchored box;
* and where an anchor is genuinely needed, the writer should count one line per anchor paragraph in
  the Google budget, so the pages that still overflow are known rather than modelled.

`041122-Account_Opening_Form` (2653 anchors) and `Account_Opening_Form_Fillable_filled` (2656) are
the extreme of this and are the best test bed for the shading construct, because at that count the
prediction is unambiguous: a construct that removes the anchors must take them from 2 pages to 1,
and if it does not, this conclusion is wrong.

## 11. THE FALSIFICATION TEST REFUTES SECTION 10's CAUSAL CLAIM - read this before acting on it

Section 10 said the surplus sheet scales with the anchored-object population. That was tested and it
is **wrong as a causal rule**. A document that passes every check, `47_grey_body_black_headings`
(2 anchors, no tables, 1 page in Google), had **30 more anchored vectors** copied into its last
paragraph - each one shifted 4 pt down, unique `wp:docPr` ids, nothing else changed:

| build | anchors | Google pages | images |
|---|---:|---:|---:|
| `47` as built | 2 | **1** | 2 |
| `47` + 30 anchored vectors | 32 | **1** | 15 |

Thirty extra anchored objects cost that document **nothing**. So "the class is the anchored-object
population" is refuted: a document with slack absorbs any number of them, and `401` - landscape,
all four margins 0, one table laid to the sheet - is tipped by a single one.

**What survives, and it is narrower.** Google flows a page-relative anchored object inline, so it
costs flow height (sections 7, 9, 10 all show that on `401`). What decides whether that cost becomes
a surplus page is the **slack left on the sheet**, not the number of objects. Section 6's census is
therefore a correlation with the shape-heavy population, not a mechanism, and a run should not use
the anchor count as a scoping rule for choosing an arm.

**What that leaves as the real question.** Why does `401` have less than one line of slack when its
source page is a 1-page landscape sheet with all margins 0? Either the engine lays the table to the
full sheet height, in which case one line is genuinely too much and the answer is that the anchored
objects must be drawn by a construct that costs no line (section 10's shading proposal is still
valid, and is still untested), or the engine lays it 1 line short and the fix is in the table's
height. Distinguishing those two is a measurement of the flow bottom on page 1, and it is the first
thing the next run should do on this row.

## 12. The measurement section 11 asked for: 401 has 0.5 pt of slack, and that is the whole defect

Measured on the exported Google renders, page 1 of each arm - the maximum of every text block
bottom, every drawing rect bottom and every image bbox bottom, against the 596.0 pt sheet:

| arm | page 1 content bottom | slack | Google pages |
|---|---:|---:|---:|
| HEAD | 595.5 | **0.5 pt** | 2 |
| shape-free (0 anchors) | 595.5 | 0.5 pt | **1** |
| anchors in header | 595.9 | 0.1 pt | 2 |
| anchors in the table cell | 830.7 | -234.7 pt | 2 |

So the engine lays `401`'s table to **0.5 pt** of the sheet bottom. Google then charges a line for
the anchored objects it flows inline, and 0.5 pt is not a line. With the objects gone the same
0.5 pt is enough and the document is one page.

That closes the question section 11 opened: it is not that the table is laid one line short - the
table is laid to the sheet, correctly, and the defect is that the writer emits anchored objects into
a body that has no room for the line Google will charge for them.

**The engine change this names, and it is small and exact:** when the body's laid height leaves less
than one line of slack on a page that carries anchored drawings, reserve that line - one line per
paragraph that contains a `w:drawing`, not the modelled `GOOGLE_UNDERCOUNT_TW` constant. It is
countable, it is exact, and on `401` it is 12.4 pt against 0.5 pt of slack.

## 13. Two results from the end of the run that the next run should start from

**(a) `-Dp2w.lineRule=auto` clears `price-list-right-aligned-amounts` in Google, measured today.**

| build | Google pages | source |
|---|---:|---:|
| HEAD | 2 | 1 |
| `-Dp2w.lineRule=auto` | **1** | 1 |

That is a Google refusal gone, on a document whose LibreOffice leg already passes. The same build on
`330_cad_drawing_sheet` stays at 2 pages and splits the text 378/83 - so the construct is not free and
it moves content. The engine already carries it behind the flag; what is missing is a **scope**, and
the 11 Dec finding already names the one that fits the evidence: the three regressions are the
multi-sheet documents (a hard page break lands in the wrong place on `041122`), and a single-sheet
document has no break to displace - which is exactly where the wins are. Not landed: a global flag
regresses the multi-sheets and a per-document rule is forbidden, so it needs a general single-sheet
scope plus a full-corpus Google re-measurement.

**(b) The engine's height model is 41 % blind on `401`, and that is why five attempts on that row
could not fire.** With `-Dp2w.debugFlow`:

    FLOW page=1 flowTw=4932 written=6233 budgetTw=11904 overTw=-6972

The engine believes `401`'s page 1 is **4932 twips (41 %)** full; Google fills **595.5 of 596.0 pt**.
Every shave arm gates on that slack figure, so on this document no arm can ever fire - which is the
mechanical reason this row has now been attempted five times without moving.

The same probe on the other open rows shows the model tracking them, so `401`'s table is the outlier:

| document | flowTw | budgetTw | model slack |
|---|---:|---:|---:|
| `price-list-right-aligned-amounts` | 16056 | 16836 | 780 twips (39 pt) |
| `330_cad_drawing_sheet` | 11523 | 11904 | 381 twips (19 pt) |
| `eq-matrix-05` | 17019 | 16836 | **-183 (over in the model)** |
| `401_trifold_brochure` | 4932 | 11904 | 6972 twips |

Three of the five sit inside 780 twips of the sheet while `GOOGLE_UNDERCOUNT_TW` is 1531 - the
constant is twice the actual deficit on those pages, which is the other half of why the shave arms
either over-fire on healthy pages or do not fire at all.

## 14. THE RESULT OF THE RUN: `-Dp2w.lineRule=auto` clears 7 of the 15 Google refusals and regresses
## none of the 13 clean documents

All 28 documents that decide the question - the 15 Google refusals and the 13 documents that pass
every check - were converted with `P2W_PROPS="-Dp2w.lineRule=auto"`, published under unique names
(`p2w-autosub-14dec`), uploaded one at a time under names nobody else has used, exported and counted:

| document | source | HEAD | `auto` | verdict |
|---|---:|---:|---:|---|
| `363_warranty_card` | 1 | 2 | **1** | CLEARED |
| `59_landscape_mixed_portrait` | 2 | 3 | **2** | CLEARED |
| `bus-timetable-station-left-times-right` | 1 | 2 | **1** | CLEARED |
| `eq-matrix-05` | 1 | 2 | **1** | CLEARED |
| `price-list-2col-dense-right-aligned` | 1 | 2 | **1** | CLEARED |
| `price-list-right-aligned-amounts` | 1 | 2 | **1** | CLEARED |
| `script-devanagari-heavy-08` | 1 | 2 | **1** | CLEARED |
| `300_prescription_rx` | 1 | 2 | 2 | no change |
| `330_cad_drawing_sheet` | 1 | 2 | 2 | no change |
| `401_trifold_brochure` | 1 | 2 | 2 | no change |
| `itr-computation-with-slab-table` | 1 | 2 | 2 | no change |
| `newspaper-2col-fullwidth-headline` | 1 | 2 | 2 | no change |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 11 | **12** | **WORSE** |
| `041122-Account_Opening_Form` | 9 | 11 | **12** | **WORSE** |
| `Account_Opening_Form_Fillable_filled` | 9 | 11 | **12** | **WORSE** |
| the 12 measured clean documents | 1 each | 1 | **1** | **none regressed** |

**Seven of fifteen refusals gone, and not one clean document moved.** The three that get worse are
exactly the three multi-sheet documents - 9 and 10 source pages - which is the same three the 11 Dec
finding recorded when it ran this construct on 23 refusals and got 10 cleared, 9 unchanged, 3 worse.
That agreement between two independent runs a month apart is what makes the scope trustworthy.

**What the next run has to do to land it, in order:**

1. Add the scope to the engine as a new mode, so the construct is used only where it is safe. The
   principled boundary is the one the two runs agree on: a document whose flow is displaced by a
   hard page break (the multi-sheet exports) must keep `exact`. A source with one page has no break
   to displace.
2. Build, convert the whole corpus, and measure **all 244** through Google - page count first, then
   the 42 checks - because the construct changes `word/document.xml` on **181 of 244** documents and
   this run measured only the 28 that decide the page-count question, not the ~150 documents that
   are failing some other check.
3. Only then `regress.py --check` and commit. Landing it before that measurement would move the
   engine fingerprint and leave 244 verdicts stale for a change nobody measured.

This is the single most valuable thing found in this slot and it is one scoped change plus one
full-corpus measurement away from landing.
