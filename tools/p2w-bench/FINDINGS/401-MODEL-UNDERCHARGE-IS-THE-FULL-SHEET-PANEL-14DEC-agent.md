# 401's missing 5671 twips are the page-relative panel's own extent, not the table and not the sectPr

**14 Dec 2026, agent slot · engine in the tree `157ed69361c2ed44` (today's clone) · the measurement
this answers was taken on `ee5a5b45773ee07f` and is NOT re-derived here**

`401_trifold_brochure` is landscape 16838 x 11906 twips, all four `pgMar` 0, one table laid to the
sheet. The writer's model charges the page **6233 twips of a 11904-twip budget** and therefore
believes the sheet is 5671 twips short of full; Google lays a second, empty sheet. The question was
where those 5671 twips go.

**Answer in one line.** They are not content the model forgot to sum. They are the paper the model
never spends, because the only things on the page are (i) a table, which the model charges in full
(and slightly over-charges), and (ii) 26 page-relative anchored drawings, whose geometry the model
never reads: `spacingTw` charges **1 twip** for the single paragraph that carries 21 of them, and
**0** for the objects themselves. The deepest object's bottom edge is at **11906 twips** — the sheet's
own height — so the page's ink runs to the paper's edge while the model's sum stops at 311.65 pt.

---

## 1. The model, reproduced on today's tree

    $ bash tools/p2w-bench/jdk-fetch.sh && bash tools/p2w-bench/build-engine.sh
    $ cd tools/engine-verify && java -Dp2w.debugFlow=1 -Dp2w.debugBudget=1 \
        -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
        ConvertOne /scratch/work/p2w/corpus/401_trifold_brochure.pdf /scratch/work/out401

    BUDGET written=6233 flow=4932 extra=2074 pinned=585 cellGrow=835 budget=11904
    FLOW page=1 flowTw=4932 budgetTw=11904 overTw=-6972 needTw=4932 writtenTw=6233 overheadTw=1301 f=1.0
    FLOWDOC 401_trifold_brochure.docx fitted=0 broke=0
    401_trifold_brochure	pages=1	paragraphs=13

`written=6233 budget=11904` is the same pair the ANCHORLINE probe printed on `ee5a5b45`, so the
accounting is unchanged between that engine and today's clone for this document. The `FLOW` line is
why no `AUTOPAGE` line exists: the page test compares `writtenTw + googleExtraTwSeen`
(6233 + 2074 = **8307**) against 11904 and it clears by 3597 twips, so no arm of the ladder is even
consulted.

### Where 6233 comes from, to the twip

`writtenTw` is not the writer's running total; it is read back off the page's own XML by
`spacingTw(pg)` (`DocxWriter.java:633`, called at **:2118**). That function sums exactly three
tokens and skips everything else:

* `w:before="` (`:627`) and `w:line="` (`:628`) — **only at depth 0**, i.e. outside any `<w:tbl>`
  (`:657-663`) and outside any `<w:txbxContent>` (`:645-655`);
* `w:trHeight w:val="` (`:632`) — anywhere, including nested tables.

Replaying that loop over the emitted `word/document.xml` gives **6233**, itemised:

| what | twips |
|:--|--:|
| outer table, one row, `w:trHeight w:val="4932" w:hRule="exact"` (written at `:3953`) | 4932 |
| nested spec table, five rows, `w:trHeight w:val="260" w:hRule="atLeast"` (written at `:9038`) | 1300 |
| the one depth-0 paragraph after the table — the shape carrier — `w:before="0" w:line="1"` | 1 |
| **`writtenTw`** | **6233** |

Every flowed line on the page is inside a table, so the model charges **no line height at all** — by
design (`:657-663`: "a row it sits in already carries that height as its own `w:trHeight`"). The page's
measured height is therefore 100 % table row declarations plus 1 twip of carrier.

---

## 2. The page's ink, measured

LibreOffice is the only renderer that runs here; it is a *negative* control on page count (it answers
1 page, as it has on every arm of this document), but it reports geometry faithfully:

    $ soffice --headless --convert-to pdf --outdir out401 out401/401_trifold_brochure.docx
    page 1  rect 841.89 x 595.30 pt          (= 16838 x 11906 twips, the declared sheet)
    drawings 18   draw bbox y 0.0 .. 595.4   x -0.1 .. 822.0
    flowed text (the table) ends at y = 241.5 pt
    anchored contact text drawn at y 470.3 .. 545.0 pt

The deepest mark on the sheet is a **drawing**, at y 0.0–595.4 pt: a filled rectangle
`0,0 -> 280.6,595.4` — the left panel of the trifold. The flowed table ends 354 pt above it.

In the emitted XML that rectangle is anchor #7 of 26:

    <wp:anchor ... behindDoc="1" ...><wp:positionV relativeFrom="page"><wp:posOffset>0</wp:posOffset>
    </wp:positionV><wp:extent cx="3564000" cy="7560000"/>...<wp:wrapNone/>...

`7560000 EMU = 595.28 pt = 11906 twips` — exactly the sheet height. Emitted by `shapeRun`
(**`DocxWriter.java:4706`**; `positionV`/`posOffset` at **:4716-4717**, `wp:extent` at **:4718**), as a
bare `<w:r>` appended to the page's carrier, flushed as one paragraph by `flushShapes` (**`:4680`**)
with `SHAPE_PARA_PPR` = `w:before="0" ... w:line="1" w:lineRule="exact"` (**`:4653`**).

**Nothing reads those attributes back.** `wp:extent` and `posOffset` are only ever *written*
(:4346, :4718, :7784); the page model's only readers are `spacingTw` and its siblings, whose token
lists do not include them.

### The arithmetic closes

| quantity | twips | pt |
|:--|--:|--:|
| model's charged height (`writtenTw`) | 6233 | 311.65 |
| deepest anchored object's bottom (`posOffset.y + extent.cy`, anchor #7) | 11906 | 595.30 |
| **uncharged** | **5673** | **283.65** |
| budget − written (`11904 − 6233`) | **5671** | 283.55 |

5673 vs 5671: the 2 twips are `PAGE_ROUNDING_TW` (`:527`), subtracted from the budget at `:2051`
(`budgetTw = round(ph * 20) − 2`). The gap the question asks about and the panel's bottom are the same
number.

---

## 3. Each candidate, with its twips

| candidate | measured charge / geometry | twips it accounts for |
|:--|:--|--:|
| **(a) table laid to the sheet** | Charged **6232** of the 6233 (4932 exact + 5 x 260 atLeast). Google's laid height by the engine's own staircase `laidTw` (`:109`): `laidTw(4932)=4950`, `laidTw(260)=270` -> 6300. Cell content sums 3287 and 3632 twips, both **below** the 4932 row, so no cell overflow is uncharged either. | **0** — it is charged, and over-charged by ~68 twips. **Ruled out.** |
| **(b) page-relative anchored shapes** | 26 anchors, all `relativeFrom="page"`, `behindDoc="1"`, `wrapNone`, no text in 21 of them. Deepest bottom **11906** twips (anchor #7, 280.6 x 595.3 pt at offset 0,0). Model charges 0 for the geometry + 1 twip for the carrier paragraph. | **5673** (5671 of it inside the budget). **This is the answer.** |
| **(c) content placed by absolute y** | The 5 contact-block text boxes live inside cell 0 and are placed at y 469.4–532.7 pt with extents 9.2–12.7 pt: bottom **545.4 pt = 10908 twips**, i.e. 325 pt below the row that "contains" them (the row is 246.6 pt and LibreOffice draws them outside it). | **4675** — a strict subset of (b), same construct, smaller reach. Not a separate mechanism. |
| **(d) sectPr / page-size mismatch** | `pgSz w:w="16838" w:h="11906" w:orient="landscape"`, `pgMar` all 0, `header`/`footer`/`gutter` 0. Budget = 11906 − 2. | **2** (the rounding constant). **Ruled out.** |

The engine's own documented estimate of what Google charges for this construct is a **line box**, not
an extent: `Ctx.shapeCarrier`'s comment (**`:1738-1751`**) says Google "bills the paragraph the line box
of its own `sz=2` run - about 0.83 pt", and names this very document ("`401_trifold_brochure` 21").
That is **~17 twips** for the merged carrier, and the gated-off `-Dp2w.anchorLine` probe's one-line-box
rule gave **248 twips** for this page. Against a 5671-twip gap, the model's theory of the cost is off
by a factor of ~23 to ~330.

---

## 4. The mechanism, stated plainly

The writer models a page as `sum(w:before + w:line outside tables) + sum(w:trHeight)`. On this page
that sum is the table and nothing else. The sheet is nevertheless *visually and structurally full*,
because a `wp:anchor` with `relativeFrom="page"` and `wrapNone` is placed against the paper by absolute
offset and extent, and the deepest one here is the full height of the paper.

So the two ledgers are not measuring the same object. The model measures **flow**; the page's extent is
set by **placement**. On a page with no page-relative drawing, or with drawings that sit inside the
flow's footprint, the two agree and the defect is invisible. On a page whose flow stops at 311.65 pt and
whose deepest drawing is anchored at the paper's bottom, the model reports 5671 twips of room that the
renderer does not have.

Two things are *not* established by the numbers above and must not be read into them:

1. **Which predicate Google uses to push the carrier.** Prior runs on `ee5a5b45` measured (a) all 26
   anchors stripped -> 1 page in Google, (b) the panel alone dropped -> still 2 pages, (c) the panel
   plus both fold bars dropped -> still 2 pages, (d) `relativeFrom` page -> paragraph -> still 2 pages
   (FINDINGS/401-SHAPES-CAUSE-THE-BLANK-SHEET-AND-THE-0706-CONTROL-WAS-MALFORMED-14DEC-fixer.md;
   FINDINGS/401-SURPLUS-SHEET-IS-A-DRAWING-PINNED-ROW-INNOCENT-13DEC-relay.md). Arm (c) leaves the
   carrier holding only the 18 small marks (tallest 53.3 pt, sum 253.6 pt) and Google *still* answers
   two pages — so neither "the tallest object must fit in the room left" nor "the sum must fit" is
   confirmed by the arms measured so far. What the numbers here do establish is the **size** of the
   uncharged geometry, which is set by the deepest object; not the rule Google applies to it.
2. **That any particular arm clears the document.** None has, on `ee5a5b45`, except deleting all the
   drawings.

---

## 5. The one arm the next run should implement

**`anchorFloorTw` — charge a page for the bottom edge of its page-relative anchored drawings.**

A general rule, a sibling of `spacingTw`, no document named anywhere:

    // read back off the page's own XML, like spacingTw does
    // for every  <wp:positionV relativeFrom="page"><wp:posOffset>Y</wp:posOffset>  followed by
    //            <wp:extent ... cy="H"/>          (both EMU, both written by shapeRun at :4716-4718)
    //   anchorTw = max(anchorTw, round((Y + H) / 12700 * 20))
    // return anchorTw   (0 when the page carries no page-relative anchor)

and then, in the page test at `:2216`/`:2218`, and at `:2550` (`writtenTw > pageBudgetTw`), where the arms are
gated on `writtenTw + googleExtraTwSeen > pageBudgetTw`, judge the page on

    writtenTw + googleExtraTwSeen + max(0, anchorFloorTw - writtenTw)

Why this shape of rule and not a per-shape constant:

* it is **0 twips on every page with no page-relative anchor**, so the 244-document corpus cannot move
  a byte on account of it except where a page-relative drawing already exists;
* it is the *measured* quantity on this page — 11906 — not a fitted constant, and it reproduces the
  observed 5671 gap to the twip (5673 − 2 of `PAGE_ROUNDING_TW`);
* it does not assert a predicate about which object Google pushes: it only stops the writer claiming
  room that a drawing already occupies. The judged height goes 8307 -> 11906 against a 11904 budget, so
  for the first time this page is **judged full** and the ladder is consulted.

The routing matters as much as the charge. A judged-full page must **not** be sent to the auto-line
rewrite (`:2250` onward) or the cell-gap shave: this page's lines are all inside cells, so that arm pays
nothing and today ends in `AUTOPAGE ABANDONED - the rewrite paid nothing` (`:2422`). The arm should
carry a second half, gated on the same geometric predicate and applied only when the anchor term is what
crosses the paper:

> a `wp:anchor` with `relativeFrom="page"`, `behindDoc="1"`, `wrapNone`, **no `wps:txbxContent`**, an
> offset within the sheet, and `extent.cy >= 0.90 * page height` is a **page background**, not a
> drawing. Re-emit it as cell shading (`w:shd`) on the table cells it covers instead of as an anchor.

That construct is what Word, LibreOffice and Google all lay at zero flow height, and it is the arm the
14 Dec run named as the next candidate in its own words ("A single-cell table with cell shading is the
candidate, and it is measurable in one arm"). The gate is geometric and general — a full-sheet
behindDoc panel is a full-sheet behindDoc panel in any document.

**Prediction, so the next run can be wrong in a useful way:** if the shading swap is right, 401 renders
1 page in Google and the panel's ink is still at y 0–595.3 pt. If it renders 2 pages with 20 images on
page 2, the panel was never the trigger and the per-object bisect (keep the first 1, 5, 13 anchors —
still unrun) is the only way to the predicate. Either outcome is one upload.

---

## 6. What this run did NOT verify

* **No Google render.** I could not put an arm in front of Google Docs from this sandbox:
  `GOOGLEDRIVE_UPLOAD_FILE` will only accept a file key produced by this session's own download path
  (it answered 403 "the file key does not belong to this project or session" for a local `/scratch`
  path), and `gpage.py` uploads from a **published GitHub release asset**. Publishing one would be a
  write to the repository, which this run was told not to make. So every Google number quoted in
  section 4 is *prior* measurement on `ee5a5b45`, quoted and attributed, not re-measured.
* **I did not re-derive the `ANCHORLINE tw=248 written=6233 budget=11904` line.** That debug line is
  not in the tree — it comes from the gated-off
  `PATCHES/14DEC-ANCHOR-LINE-TERM-EXACT-NOT-MODELLED-GATED-OFF.patch`. I reproduced the `written` and
  `budget` halves from the unpatched engine and took 248 as given.
* **LibreOffice is not evidence about the page count** — it answers 1 page on every arm of this
  document, including the ones Google answers 2 for. Its use here is geometry only (drawing and text
  bounding boxes on page 1).
* **Not measured:** whether Google's laid table is exactly `laidTw`'s 6300 twips on this document (the
  staircase is measured on four tables in three other documents, FINDINGS/18-...-04DEC-fixer.md); and
  whether the 2074 twips of `googleExtraTw` that the writer already knows about are realised inside the
  cells here.
* **No engine source was changed and nothing was committed or pushed.** This file is the only new file
  in the clone.

---

## 7. Reproduction, in order

    bash tools/p2w-bench/jdk-fetch.sh
    bash tools/p2w-bench/corpus-fetch.sh                 # 244 PDFs, 401_trifold_brochure included
    bash tools/p2w-bench/build-engine.sh
    cd tools/engine-verify
    java -Dp2w.debugFlow=1 -Dp2w.debugBudget=1 \
      -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
      ConvertOne /scratch/work/p2w/corpus/401_trifold_brochure.pdf /scratch/work/out401
    # written=6233 flow=4932 extra=2074 budget=11904 ; FLOW overTw=-6972

    # the twip itemisation, the anchor inventory and the drawing bbox in this file were produced by
    # replaying spacingTw's loop over out401/x/word/document.xml, by reading every wp:anchor's
    # positionV+extent, and by measuring the LibreOffice export with PyMuPDF.
