# The images-only surplus sheet — spec and measurement plan
Read-only analysis of `kavopdf/app` at HEAD (cloned `--depth 1`). Nothing built, converted, uploaded
or modified. `tools/p2w-bench/OWNERSHIP.md` read first; §4b and §5 of it shape everything below.

**One correction to the brief, stated first.** "Their page 11 (and Prakashan's 11) carry hundreds of
images" is true for the two forms (665) and false for Prakashan: its surplus sheet (page 12, **22
images**) carries *more* images than the sheet before it (page 11, **19**) —
`benchmarks/gverify/Prakashan_Print_Fidelity_Handbook.json` → `extra_pages[0].images`,
`extra_pages[1].images`. §5 uses that asymmetry as a discriminator rather than hiding it.

## 1. What writes a paragraph carrying multiple anchored drawings
All paths are `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`.

**A. A shape is normally a bare run, not a paragraph.** `shape()` `:5080` appends to
`ctx.shapeCarrier` (`:1988`); `shapeRun()` `:5113` writes only `<w:r><w:drawing>` with
`positionH/V relativeFrom="page"` (`:5125-5131`). `flushShapes()` `:5091-5097` wraps whatever has
collected into **one** paragraph per page, whose properties are `SHAPE_PARA_PPR` `:5064-5069` — `w:before="0" w:after="0" w:line="1"
w:lineRule="exact"` with an `rPr` of `sz=2`: **a 0.05 pt line box**.

**B. Where the multi-drawing paragraph is emitted: `pageBody()` `:3459-3503`.** Each `Shape` block
becomes a run and is inserted **before the `</w:p>` of the last text paragraph already on the page**
(`shapeInsertPt`, `:3458`, `:3486`); with no paragraph yet it goes to `orphanShapeRuns` and is written
as its own `SHAPE_PARA_PPR` paragraph at `:3504-3507`; anything in `ctx.shapeCarrier` joins the same
paragraph at `:3496-3503`. **This is the emitter.** On 041122 the page's 680 drawings therefore inherit
the *text* paragraph's spacing, not the hairline constant — measured in the repo's build (§2b):
`w:before="1156" w:after="0" w:line="240" w:lineRule="auto"`.

**C. `anchorShape()` still writes one paragraph per box.** Overloads `:8148` and `:8163`; the emit is
`:8236-8239`, byte-identical to `SHAPE_PARA_PPR` (`w:before="0" w:line="1" lineRule="exact"`, `sz=2`).
The anchor: `behindDoc="1"` `:8250`, `positionH/V relativeFrom="page"` `:8252-8256`, `wrapNone` `:8258`.
Inside a column-page cell the run is rerouted to the page carrier (`:8235`, `:8298`) and the cell keeps
an empty paragraph (`:8299-8300`). `anchoredPicture()` `:4739-4747` is a second copy of the wrapper.

**D. Is a vertical offset clamped to the page it belongs to? No — and the code says so.**
`offYpt` is written straight through (`:8182`), consumed at `:8254`. The **only** clamp is horizontal:
`:8201-8216` (`if (rotDeg == 0f && wPt < ctx.pageWidthPt)` → `fitX = max(0, min(offXpt, pageWidthPt - wPt))`,
counter `anchorClamped++`). The vertical analogue is **declined on purpose**, `:8196-8200`:
*"HORIZONTALLY ONLY. … A box that leaves the sheet vertically is a stamp the page put outside itself."*
`shapeRun()` `:5118-5119` and `anchoredPicture()` `:4743-4744` have no clamp on either axis.
`pageBottom`, `pullBack`, `within the page`: **not found** in `DocxWriter.java`. The nearest guard is the
flow model's space-before clamp, and the repo records Google's answer at `:1266-1268`: *"LibreOffice
clamps a space-before that would overflow the sheet … Google does not clamp: it moves the paragraph to
the next sheet, which is the refusal."* So `anchorShape()` **can** emit a `posOffset` past the page's
height and nothing prevents it; on these three documents it does not (§3).

## 2. What the measurement store records
### 2a. The census, verbatim
`benchmarks/gverify/041122-Account_Opening_Form.json` and
`benchmarks/gverify/Account_Opening_Form_Fillable_filled.json` — `status: page_count_refused`,
`pages: 12`, `want: 9`, `engine: 7cef7b3b4a2da27c`, `extra_pages` identical in both:

    page 10: words 143, chars 624, drawings 5,   images 0
    page 11: words 125, chars 259, drawings 142, images 665
    page 12: words 0,   chars 0,   drawings 1,   images 15

`benchmarks/gverify/Prakashan_Print_Fidelity_Handbook.json` — `pages: 12`, `want: 10`, same engine:

    page 11: words 170, chars 852, drawings 27, images 19
    page 12: words 0,   chars 0,   drawings 1,  images 22

**Which sheets carry the 665:** sheet 11 only — the census starts at the first surplus page
(`gverify.py:445-456`, `_page_census(refused, want)` at `:645`), so the store says nothing about sheets
1–9. **Are the 15 on page 12 the same images as a subset of page 11's? The store cannot tell you that.**
It records counts only — `"images": len(pg.get_images(full=True))`, `gverify.py:456` — never xrefs, and
the export it read (`GD = "/scratch/work/p2w/gverify/gd"`, `:61`; file `<name>.refused.pdf`, `:636`) is
not in the repository. **The one measurement that settles it is a PyMuPDF image-xref dump of a Google
export**: `page.get_images(full=True)` returns `(xref, …)` per image, so sheet 11's xref set against
sheet 12's answers subset-vs-disjoint, and `page.get_image_info(xrefs=True)` gives each placement.

### 2b. What the bytes in the repo add — with a provenance caveat
`benchmarks/gv-auto/041122-Account_Opening_Form.docx` exists, but its `word/document.xml` sha256 is
`6e1e4e72…` against the store's `docxml: eb49bacc…` — **a different build from the one the store
measured**, so these are structural facts, not the measured bytes:

2653 `wp:anchor`, **all** `positionV relativeFrom="page"`; **0** with a top beyond 842 pt, **2** with a
bottom 0.14 pt past it — so the vertical-offset candidate is not the mechanism on these bytes. 2651 of
2653 sit in **18 paragraphs**, the largest holding **646** drawings, attached in **ascending y bands**:
`w:before="671"`→y 33.9–94.9, `"664"`→111.1–161.4, `"570"`→180.9–343.1, `"104"`→357.9–425.3,
`"326"`→442.3–567.5, `"1078"`→**637.1–835.7** (15 drawings, the body's last paragraph). Arithmetic:
618+4+8+13+8+14 = **665**, and the last paragraph holds exactly **15** — the store's two numbers, as the
page's shape population split at its lowest band.

## 3. The hypothesis, and the construct it implicates
**H1 (test first): the images-only sheet is the overflow of the page's *rasterised anchored shapes*,
not a misplaced box.** Google exports an anchored shape as a raster image and reads it back as an
image, not as vectors — the repo's own instrument records it, measured on four exports, at
`tools/p2w-bench/verify_google.py:3413-3416`: *"Google exports an anchored shape as a raster image at
the shape's own geometry … 5/5, 2/2 and 3/3 lost rules are present as image bands at the source
coordinates"*. The 23 Nov probe measured the same thing on `60_page_border`
(`FINDINGS/00_page_count-REFUSALS-ARE-GOOGLE-RASTERISATION-1640-relay.md` §3-§4): 62 anchors → 46
images on page 1 + **16 on page 2, page 2 with 0 characters and 1 drawing**; the same bytes with 0
shapes → **1 page**. Sheet 12's signature — `1 drawing, 15 images, 0 words, 0 chars` — is that probe's
page 2 exactly. The words are zero because every word those shapes carry is inside the raster, and
Google moves a paragraph it cannot fit to the next sheet instead of clamping it (`:1266-1268`).

**The construct it implicates: the shape *count* per page.** One `wp:anchor` per drawing, no coalescing
anywhere (`shapeRun` `:5113`, `anchorShape` `:8163`, `flushShapes` `:5091`), and no cap per page. The
count is also why the `w:before` shave plateaus at 11 — a shave removes *flow*, and the images are not
flow it can remove (`FINDINGS/15DEC-W-BEFORE-SHAVE-…-fixer.md` §3: 240 pt and 480 pt both give 11 on
all three).

**The obvious candidate is refuted before it is built.** A carrier whose `wp:anchor` has
`relativeFrom="page"` and a `posOffset` beyond the page's usable height *is* expressible (`offYpt`
`:8182`, unclamped vertically by design `:8196-8200`), but on 041122's bytes **0 of 2653** anchors sit
beyond the page and only 2 exceed it by 0.14 pt (§2b). The mechanism is not "a box off the bottom"; it is
"680 rasterised boxes on one page". Do not spend a run on the off-page clamp.

**The construct that would stop it: coalesce a page's stroke-only shapes into one anchor.** `geom()`
`:5009-5036` already writes **one `<a:path>` holding many sub-paths** (`moveTo`/`lnTo`/`close` per
member), `anchorShape()` already accepts an arbitrary `geomXml` (`:8148-8161`), and `stampBox()` uses
exactly this to draw *both* rules of a stamp as one object (`:8135`, doc comment `:7742-7745`, D-25 /
`mergedFrame`). So the construct is already honoured by both renderers on these bytes — it is not a
construct Google ignores.

## 4. The measurement plan
**4.1 What to change (one writer change, behind a property).** Add `mergePageRules(StringBuilder pg)` to
`DocxWriter`, called from `pageBody()` after the block loop and before `flushShapes()` (`:3503` /
`:5091`), so it sees the page buffer and never crosses a page:

1. Select the page's `Shape` objects that are **text-less** (no `w:t` in the anchor) and **stroke-only**
   (`fillRgb < 0`); group them by `(lineRgb, round(lineWidthPt*4)/4)`.
2. Emit **one** `anchorShape()` per group: `extent` = the union bbox of its members, `geomXml` = a
   single `<a:path w=… h=…>` carrying every member's sub-paths translated into that frame (`geom()`
   `:5009-5036` is the template), `lnXml` = the group's stroke.
3. Leave text boxes, filled shapes and `anchoredPicture()` alone — a fill cannot share an outline with a
   different fill, and the text boxes are few.
4. Property `-Dp2w.mergeRules=1`, **default off**, so the default build stays byte-identical (the
   pattern `FINDINGS/16DEC-FLOORUNIT-BEHIND-A-PROPERTY-NOT-LANDED-fixer.patch` used).

**4.2 What to build.** `tools/p2w-bench/build-engine.sh`, then the **corpus path**
`tools/p2w-bench/corpus-convert.py` (it folds the carrier paragraphs; `ConvertOne` alone does not, 16DEC
finding §4). Rebuild first: the repo's `gv-auto` build does not match the store (§2b) and
`/scratch/work/p2w/out` was stale on 9 of 244.

**4.3 The two documents to measure first.**

| # | document | why this one | Google now → want | LibreOffice must stay |
|--:|:--|:--|:--|:--|
| 1 | `041122-Account_Opening_Form` | the arithmetic match — 665 + 15 = the page's 680 anchors (§2b), largest population in the corpus | 12 → **9** | **9** (`gverify-lo/041122-….json` → `checks.01_page_count.render`) |
| 2 | `Prakashan_Print_Fidelity_Handbook` | the counter-example — its surplus sheet carries *more* images (22) than the sheet before it (19), so it tests whether the count is the payer or the band | 12 → **10** | **10** (`gverify-lo/Prakashan_….json`) |

Google leg: one Drive round trip each (`gverify.py --collect <name> <docx>`, or `gpage-local.py` with a
unique stem per arm — it keys the upload on the docx's own bytes and refuses a pair whose bytes are
equal, 16DEC finding §5). LibreOffice leg: `pixab.py` (keys the render on the docx sha256) or
`gverify.py --lo <name>`.

**4.4 The two numbers that decide it.**
1. **Google page count** of the export, read with PyMuPDF — must reach `want` (9 and 10) and the last
   sheet must stop reading `words 0 / chars 0`.
2. **LibreOffice page count** — must be **unchanged** at 9 and 10. A construct that pays Google with the
   secondary renderer is dead (`OWNERSHIP.md` §4; the negative-`w:before` arm died exactly there,
   16DEC finding §2).

**4.5 The check that would catch a regression.** **`32_stroke_lines`** (`verify_google.py:3430`,
`(source rules, rules LOST in the render, ok)`): it counts the rules the source drew that the render does
not, and it already knows how to read a rule out of a rasterised shape (`pictures=True`,
`_rules_lost_pixels`, `:3415-3425`) — so a merge that drops a sub-path, or folds two strokes of
different weight into one, fails on a count, not a threshold. Second: **`59_shape_anchor`** (`:2714`,
anchored runs *lost* or *moved* inside the same box). Corpus-wide the commit gate is
**`regress.py --check`**: `share@5px` (the share of a page's ink more than 5 px from where the source
drew it) may not rise for any of the 244, and `--stamp` may not record new debt.

## 5. What would refute H1
Any one of these and the hypothesis is abandoned, not narrowed:

1. **The merged build still opens a 0-word last sheet.** If 041122's page falls from 680 anchors to a
   handful and Google still returns 12 sheets with `words 0, chars 0`, the count is not the payer.
2. **The xref dump shows sheet 12's 15 images are the *same* xrefs as 15 of sheet 11's.** Then the sheet
   is a re-placement artefact of images already placed, not an overflow of a distinct population, and no
   coalescing of shapes removes it.
3. **The 15 xrefs map to the page's *top* shapes, not its lowest band** (§2b's 637.1–835.7 pt). Then the
   band ordering is coincidence and "the flow ran out" is not the mechanism.
4. **LibreOffice's page count moves** (9 → 10 on 041122). The construct costs the secondary renderer;
   dead on arrival.
5. **Prakashan's 12 does not move while 041122's does.** That does not refute the mechanism, but the
   construct then serves one family only, and a rule that pays one document is not landable
   (`OWNERSHIP.md` §5). Stop and re-plan; do not bank it as a partial win.

Not proposed here, and not to be rebuilt: `w:trHeight hRule="exact"`, stripping all `wp:anchor`
drawings, the floored-line unit arm, `-Dp2w.lineRule=auto` scoped to single-sheet sources, the
pitch-as-the-box rule in either form. No rule above names a document; none relies on a construct Google
ignores.

## Verdict: is this one run's work?
**No — it is two, and the second is the expensive one.** The build is small and fully specified: one
page-level pass, one property, the `geom()` template already in the tree (§4.1). What cannot fit in one
slot is what follows. Landing it changes the engine fingerprint, and `OWNERSHIP.md` §4b says a number is
only true for the engine it was measured on — so the run that flips `p2w.mergeRules` owes 244 documents
converted through `corpus-convert.py`, the affected subset re-measured on Google through Drive,
`gate.py`, `regress.py --check` on the full corpus, and a `DEBT-JUSTIFIED.json` line for anything that
deepens. The 16 Dec run measured that debt and could not pay it: `regress.py --check` exceeds the 290 s
per-command limit on this pod (`FINDINGS/16DEC-THE-FLOORED-LINE-…-fixer.md` §6). So **run 1** builds the
merge, proves it on 041122 and Prakashan with the two numbers in §4.4 and the `32_stroke_lines` verdict,
and lands nothing; **run 2** does the corpus pass, the gate, the stamp and the record. If run 1's Google
number does not move, H1 is refuted — the cheap outcome, and why 041122 goes first.
