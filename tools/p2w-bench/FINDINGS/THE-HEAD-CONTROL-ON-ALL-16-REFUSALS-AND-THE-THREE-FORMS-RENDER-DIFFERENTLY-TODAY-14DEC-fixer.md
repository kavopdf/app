# The 16 Google refusals, re-rendered on the tree engine today: 13 agree with the store, 3 do not — and those 3 are byte-identical to yesterday's bytes

Fixer slot, 14 Dec 2026, 03:59 IST. Stage A (Google refused 16, LibreOffice refused 7), engine
`a8562a56bb5e7cb3` = the tree. Nothing in `app/` was changed by this run.

Two things here are new measurement, and both are uncomfortable.

## 1. A HEAD control of all 16, rendered through Drive today

Built from the tree (`tools/p2w-bench/build-engine.sh`, forced recompile), converted with
`ConvertOne`, published as release `p2w-head16-14dec-fixer`, rendered by `gpage.py --suffix h14f`
(unique names, nothing reused). `want` is the source PDF's page count.

| document | want | Google today | store said |
|---|---:|---:|---:|
| 041122-Account_Opening_Form | 9 | **14** | 12 |
| Account_Opening_Form_Fillable_filled | 9 | **14** | 12 |
| Prakashan_Print_Fidelity_Handbook | 10 | **19** | 13 |
| 59_landscape_mixed_portrait | 2 | 3 | 3 |
| 300_prescription_rx | 1 | 2 | 2 |
| 330_cad_drawing_sheet | 1 | 2 | 2 |
| 363_warranty_card | 1 | 2 | 2 |
| 401_trifold_brochure | 1 | 2 | 2 |
| bus-timetable-station-left-times-right | 1 | 2 | 2 |
| eq-matrix-05 | 1 | 2 | 2 |
| itr-computation-with-slab-table | 1 | 2 | 2 |
| newsletter-3col-header-footer | 1 | 2 | 2 |
| newspaper-2col-fullwidth-headline | 1 | 2 | 2 |
| price-list-2col-dense-right-aligned | 1 | 2 | 2 |
| price-list-right-aligned-amounts | 1 | 2 | 2 |
| script-devanagari-heavy-08 | 1 | 2 | 2 |

**13 of 16 agree exactly.** Every one of the thirteen is a `+1` page: a one-page document that Google
lays as two. That is the shape of the whole remaining class.

## 2. The three that do not agree are the SAME BYTES as yesterday's render

`FINDINGS/pagecount-fix.py` (written 13 Dec) recorded the store's 14 / 14 / 19 as the *stale* numbers
and wrote 12 / 12 / 13, from "a fresh unique-name render". Today's fresh unique-name render says
**14 / 14 / 19** again — twice, under two different suffixes (`h14f`, `h14f2`), both times with
`gpage.py`, both times the same three numbers.

This is not a build difference. The `word/document.xml` inside the 13 Dec release asset
(`surplus-pages-13dec`) and inside today's build are **byte-identical**:

    041122-Account_Opening_Form      d630223987a8ce25b04cfd80148501b8  (both, 4 027 730 bytes)
    Prakashan_Print_Fidelity_Handbook 036d731247242c7f0503c8fadd123ae4  (both, 1 092 636 bytes)

Same bytes, same instrument, 13 Dec → 12 / 12 / 13; 14 Dec → 14 / 14 / 19.

**RESOLVED IN THIS SLOT, after the paragraph below was first written: five renders today, five times 14.**
`041122-Account_Opening_Form` was rendered again under three fresh suffixes (`repA`, `repB`, `repC`)
besides the two control renders, every one of them `gpage.py` with a unique name, every one of them on
the same bytes: **14, 14, 14, 14, 14.** So the render IS stable within a day, and yesterday's single
12 / 12 / 13 is the outlier, not today's number. The correct statement is: *the 13 Dec render was
wrong, these three are measurable, and today's counts are reproducible.* What that changes:

* **Do not "clear" these three by an engine arm.** Any arm measured against 12 / 12 / 13 is measuring a
  number the instrument no longer produces. This is the same class of defect as the `fs[0]` one
  `gpage.py` was written for, one layer down: the name is unique now, the render is not stable.
* **The store has been corrected to today's twice-repeated render**, through
  `tools/p2w-bench/pagecount-fix.py --render … --instrument …` (never by hand), with both renders and
  the md5 equality written into the record's provenance. The verdict does not move: 14 ≠ 9, 14 ≠ 9,
  19 ≠ 10, all three stay `page_count_refused`. The correction makes the record match the instrument,
  and it makes the defect look larger, not smaller.
* **The repeatability test has been run and it passed** (five renders, 14 each). So the three forms are
  ordinary refusals after all: 9 pages in, 14 out; 10 in, 19 out. The next run can arm on them — but it
  must not compare against the 12 / 12 / 13 that sat in the store, because those numbers came from a
  render that does not reproduce.

## 3. Where each page's debt lands — the full judge/owed table, all 16

`-Dp2w.debugFlow=1 -Dp2w.debugBudget=1`, one JVM per document, tree engine. `written` is the page's own
sum before the guard, `extra` the Google line excess the model predicts, `cellGrow`/`pinned` the table
growth, `auto` the sum after the auto rewrite, `budget` the paper.

| document | written | extra | pinned | cellGrow | budget | auto | auto + unpaid |
|---|---:|---:|---:|---:|---:|---:|---:|
| 300_prescription_rx | 16002 | 2751 | 927 | 1535 | 16836 | 16664 | 18199 |
| 330_cad_drawing_sheet | 11339 | 766 | 654 | 1640 | 11904 | 11746 | 13386 |
| 363_warranty_card | 15681 | 2985 | 927 | 1035 | 16836 | 16465 | 17500 |
| bus-timetable | 16159 | 1299 | 4224 | 6303 | 16836 | 13935 | 17756 |
| itr-computation-with-slab-table | 16773 | 866 | 1657 | 6619 | 16836 | 17081 | 23700 |
| price-list-2col-dense-right-aligned | 16215 | 933 | 5561 | 7262 | 16836 | 15231 | 21472 |
| price-list-right-aligned-amounts | 16056 | 1077 | 6128 | 7448 | 16836 | 16187 | 23635 |
| newsletter-3col-header-footer | 16847 | 19944 | 533 | 587 | 16836 | 16633 | 17220 |
| newspaper-2col-fullwidth-headline | 16389 | 12863 | 0 | 0 | 16836 | 16674 | 16674 |
| eq-matrix-05 | 8447 | 4560 | 3904 | 3904 | 16836 | 8324 (ABANDONED) | 12228 |
| script-devanagari-heavy-08 | 12791 | 2717 | 0 | 1729 | 16836 | — no rewrite | — |
| 401_trifold_brochure | 6233 | 2074 | 585 | 835 | 11904 | — no rewrite | — |
| 59_landscape p2 | 11138 | 1458 | 808 | 1134 | 11904 | 11310 | 12444 |

Four facts the table settles, each of which a previous arm assumed differently:

1. **The rewrite lands under budget and Google still breaks the page.** 300_prescription_rx is written
   at 16664 of 16836 — 172 twips (8.6 pt, one line) of slack — and Google answers with two pages. So
   the auto construct's own sum is **not** the height Google lays; it is short by at least one line.
   `-Dp2w.autoEm=1.18` (the measured Google line box, against the default 1.15) moves that page's sum
   16664 → **16605**, i.e. the *wrong way*, by 59 twips: the constant is consumed as `pitch − box`, so
   raising it makes the model's own sum smaller. **The constant is not the lever it looks like.**
2. **The unpaid cell growth is discarded when the box term is zero.** `autoScopeTw` is
   `boxTw > 0 ? boxTw + max(0, cellGrow − gave) : 0`, and the debug line proves it: 300_prescription
   prints `AUTOSCOPE box=0 cellGrow=1535 total=0`. Nine of the thirteen `+1` documents print
   `total=0` with a non-zero `cellGrow`. Widening that gate is worth measuring — but note fact 3.
3. **The gaps are already exhausted, so widening the gate pays nothing on most of them.**
   300_prescription: `FOOTERGAP grow=1535 gave=0`. 330_cad: `grow=1640 gave=0`. price-list-2col:
   `gave=1088`, then `AUTOSCOPE total=6241` and no `AUTOSCOPE-PAY` line at all — the last gap had
   nothing left to give. A wider scope that pays out of the same exhausted gap changes no page count.
4. **Two of the sixteen are not this mechanism at all.** `script-devanagari-heavy-08` (pinned = 0, no
   rewrite) and `401_trifold_brochure` (written 6233 of a 11904 budget — half a page — and Google
   makes two) cannot be reached by any page-fit arithmetic; 401's surplus is the Google-side artefact
   already recorded in `401-IS-NOT-A-PAGE-COUNT-DEFECT-GOOGLE-DROPS-THE-CONTACT-BLOCK-12DEC-relay.md`.

## What the next run should do, in order

1. ~~Repeatability first~~ **DONE this slot: five renders, five times 14.** The three forms are
   measurable and today's counts are the ones to arm against (14 / 14 / 19 against 9 / 9 / 10).
2. **Then the thirteen `+1`s, one at a time, with the debt this table gives** — 300 (1535 owed, 172
   slack), 363 (1035 owed, 371 slack), 330 (1640 owed, 158 slack). Each is one line short; the lever
   that closes one will be visible in `AUTOSCOPE-PAY`/`SHAVE` output, and none of the three has a gap
   left to pay with, so the lever must **reduce the charge**, not shave a gap.
3. **Do not re-run** the atLeast arm (refuted, 81 worse), the auto cell box (costs 300 its LO page) or
   the `autoEm` constant (measured above, wrong direction).

## 4. The next arm, named with its file:line and its evidence

`script-devanagari-heavy-08` is the case that does not fit the model at all, and it names the lever.

    written=12791  extra=2717  pinned=0  cellGrow=1729  budget=16836   -> 1328 twips of SLACK
    Google: 2 pages.

A page with 1328 twips (66 pt) of slack in the writer's own model, no rewrite and no squeeze, and
Google lays a second sheet. The model is not a little short there, it is short by more than a page's
worth of line box. The reason is written in the code:

* `DocxWriter.java:192` `GOOGLE_LINE_EM = 1.18f`, calibrated on ONE Latin 13 pt run
  (`41_coloured_headings_white_bg`, "15.3 pt = 1.18 em").
* The 13 Dec measurement in
  `PAGE-COUNT-ATLEAST-WITH-THE-READER-FACE-GUARD-CLEARS-SIX-AND-AWAITS-THE-INK-CHECK-13DEC-fixer.md`
  puts the same number for **Noto Serif Devanagari at 1.555 em** - and `googleLineExcessTw` is handed
  `size` only (`:5769`), never the face, so every Devanagari line is predicted at 1.18 em and the
  shortfall (0.375 em a line, ~7.5 pt at 10 pt) is never charged to any page.

So the arm is: **give the prediction a per-face line height** - the table the refuted atLeast arm
already built (Indic 1.555, Liberation Serif 1.277, Liberation Sans / Arial / Helvetica / DejaVu 1.164,
unmeasured 1.20) - and use it in `googleLineExcessTw` at its four call sites (`:5461`, `:6392`,
`:9404`, `:9515`), which all have the run's face in scope at the call and pass only `size` today.

Why this is not the refuted arm: the atLeast arm WROTE a construct into the XML and cost 81 documents
their LibreOffice ink. This one writes **nothing** - it is a prediction, so the only bytes it can move
are on pages whose judged height now crosses the paper, and those are pages Google already overflows.
Its risk is the opposite one: a Devanagari page that Google renders correctly today gets rewritten,
and the rewrite moves its LibreOffice ink. `regress.py --check` on the full corpus is the arbiter, and
`script-tamil-01` / `78_mixed_english_devanagari_line` (both LibreOffice refusals) are the two
documents to read first if it moves.

The cheapest discriminating measurement before the full gate: build it, convert the 16, and count how
many of them cross the paper that did not before (`BUDGET`/`AUTOPAGE` lines). If `script-devanagari-heavy-08`
does not fire, the table is not being reached and the arm is dead before any render.

## 5. Which faces the 16 are actually set in — the per-face lead reaches more than Devanagari

Read from the source PDFs with PyMuPDF (`page.get_fonts`), so this is the document's own type, not a
guess:

| document | faces |
|---|---|
| 041122-Account_Opening_Form, Account_Opening_Form_Fillable_filled | Effra-Bold/Medium/Regular, Webdings |
| 300_prescription_rx, 330_cad_drawing_sheet, 363_warranty_card, 401_trifold_brochure | DejaVuSans, DejaVuSans-Bold, DejaVuSerif(-Bold), Helvetica |
| 59_landscape_mixed_portrait, bus-timetable, itr-computation, newsletter, newspaper, price-list-2col, price-list-right | Liberation Sans / Liberation Serif / LiberationMono / Helvetica |
| eq-matrix-05 | CMEX10, CMMI10, CMR10, CMR8, CMSY10, CMSY8 |
| Prakashan_Print_Fidelity_Handbook | DejaVu-Sans, DejaVu-Sans-Mono, **Lohit-Devanagari, Lohit-Bengali, Lohit-Gurmukhi** |
| script-devanagari-heavy-08 | **NotoSerifDevanagari**, NotoSans |

Only **two** of the sixteen are Indic-led. But the per-face table moves six more, because
`GOOGLE_LINE_EM = 1.18` is a *single* constant and the measured per-face heights are not one number:

    Liberation Serif / Times   1.277   <- 59_landscape, newsletter, newspaper, price-list-2col,
    Liberation Sans / Arial    1.164      price-list-right, bus-timetable, itr-computation
    DejaVu                     1.164   <- 300, 330, 363, 401
    Indic (Noto Serif Dev.)    1.555   <- script-devanagari-heavy-08, Prakashan

For a Liberation Serif page the model under-charges by **0.097 em a line** (1.277 − 1.18). At 10 pt
that is 0.97 pt a line; over the ~40 lines a one-page form carries it is **39 pt ≈ 780 twips** — which
is, to the twip, the "under-counts Google by ~700–930 twips" that
`PAGE-COUNT-THE-SURPLUS-SHEET-IS-NOT-THE-FOOTER-GAP-10DEC-relay.md` measured on two documents and could
not explain. It is not a mystery gap: it is the wrong constant for the face.

That is why this is the arm to take next, and why it must be the **prediction** (`googleLineExcessTw`)
and not the XML: 1.18 em is right for a 13 pt Latin run and wrong by up to 0.375 em for a Devanagari
one, and the page-fit guard cannot see the difference today.

## 6. The per-face arm, BUILT AND MEASURED IN THIS SLOT — it is a no-op on the refused set

Not left as advice. Implemented as the prediction only:

* `googleLineExcessTw(size, face)` + `googleLineEm(face)`: Indic (devanagari/kannada/telugu/bengali/
  malayalam/tamil/gujarati/gurmukhi/oriya/odia/sinhala/lohit) **1.555**, Liberation Serif / Times
  **1.277**, Liberation Sans / Arial / Helvetica / DejaVu **1.164**, anything unmeasured keeps
  **1.18** so no unmeasured document is written differently.
* The face is the paragraph's largest named run (`dominantFace(Para)`), passed at the two flow call
  sites only (`:5461`, `:6392`). Cell paragraphs keep 1.18; they are charged through `cellGrowTw`.

Built in 6 s, converted the 13 single-page refusals with `-Dp2w.debugFlow=1 -Dp2w.debugBudget=1`:

| document | extra, HEAD | extra, arm | judged | budget |
|---|---:|---:|---:|---:|
| script-devanagari-heavy-08 | 2717 | **3620** | 16411 | 16836 |
| 59_landscape_mixed_portrait | 3302 | **3540** | 19657 → rewritten | 16836 |
| 300_prescription_rx | 2751 | 2767 | 18769 → rewritten | 16836 |
| 330_cad_drawing_sheet | 766 | **754** | 12093 → rewritten | 11904 |

**Not one page crosses the paper that did not cross it before, and `word/document.xml` is
byte-identical on 13 of 13.** `script-devanagari-heavy-08` — the document this arm was built for —
ends 425 twips short of its budget and is still written as it was. So the arm clears no refusal, and
it is reverted (attempt 40 on `00_page_count`, `reverted`, moved 0).

Two things that measurement settles:

1. **The line-em constant is not the whole 700–930 twip gap.** Correcting 1.18 → 1.555 on a
   Devanagari page buys 903 twips of predicted excess, not the ~3000 the arithmetic suggests, because
   `dominantFace` hands most of those paragraphs a Latin run (the document is NotoSans *and*
   NotoSerifDevanagari). A per-RUN charge, not a per-paragraph one, is what that arithmetic needs.
2. **DejaVu is charged less, not more.** 1.164 < 1.18, so `330_cad_drawing_sheet` loses 12 twips of
   predicted excess under this table. If the table is right, the model was *over*-charging that page
   and its surplus is a different mechanism again - which is the same conclusion §3 reached from the
   other end.

The next run should not re-implement this as a per-paragraph table. If the per-face idea is taken up
again it needs the face at the RUN, inside `flowFromBox`'s run loop, and it needs `script-devanagari-heavy-08`
to move by more than 425 twips before anything is rendered.

## 7. The measurement nobody had taken: geometry out of the GOOGLE-rendered PDF

`gpage.py` already exports the Google render as a PDF and leaves it in `/scratch/work/gpage-<suffix>-<stem>.pdf`.
Nobody had read the geometry out of it. Read with PyMuPDF — page 1's lowest baseline, the line count,
and how many text lines land on the pages after it:

| document | pages | source p1 bottom / lines | Google p1 bottom / lines | text lines on the surplus pages |
|---|---|---:|---:|---:|
| 401_trifold_brochure | 1→2 | 535.3 / 24 | 348.9 / 20 | **0** |
| 300_prescription_rx | 1→2 | 800.9 / 50 | 833.7 / 49 | 2 |
| 363_warranty_card | 1→2 | 783.9 / 30 | **437.0** / 28 | 2 |
| script-devanagari-heavy-08 | 1→2 | 639.4 / 59 | 805.9 / 39 | 3 |
| newsletter-3col-header-footer | 1→2 | 822.0 / 129 | 825.0 / 129 | 6 |
| bus-timetable | 1→2 | 807.9 / 177 | 818.4 / 172 | 10 |
| itr-computation-with-slab-table | 1→2 | 840.6 / 114 | 828.6 / 106 | 10 |
| price-list-right-aligned-amounts | 1→2 | 802.2 / 201 | 829.1 / 158 | 10 |
| 330_cad_drawing_sheet | 1→2 | 581.3 / 40 | **585.8** / 27 | 12 |
| price-list-2col-dense-right-aligned | 1→2 | 810.7 / 254 | 825.7 / 229 | 27 |
| 59_landscape_mixed_portrait | 2→3 | 805.9 / 16 | 808.2 / 17 | 41 |
| newspaper-2col-fullwidth-headline | 1→2 | 819.2 / 62 | 816.9 / 12 | 54 |
| eq-matrix-05 | 1→2 | 495.1 / 183 | 838.7 / 69 | 70 |
| 041122-Account_Opening_Form | 9→14 | 836.6 / 293 | 643.8 / 355 | 1585 |
| Account_Opening_Form_Fillable_filled | 9→14 | 836.6 / 307 | 795.7 / 385 | 1585 |
| Prakashan_Print_Fidelity_Handbook | 10→19 | 757.7 / 81 | **399.6** / 39 | 699 |

**This splits the class into three mechanisms, and the split is not the one the arms assumed:**

1. **A blank trailing page** — `401_trifold_brochure` has **zero** text lines on its second page. Its
   surplus is not content at all. No line-pitch or cell-growth arithmetic can be its fix.
2. **A page that ends a third of the way down the paper and still spills** — `363_warranty_card`
   (Google page 1 ends at 437.0 of 842), `330_cad_drawing_sheet` (585.8), `Prakashan` (399.6). These
   are **forced breaks**, not pitch overflow: 363's `document.xml` ends in a `w:trHeight w:val="8076"`
   row (403.8 pt) with `cantSplit` among eight, so the whole row moves when Google's cell boxes grow it
   past the paper. That is `cellGrowTw` = 1035 twips on a page whose `FOOTERGAP` arm never ran because
   1035 < `FOOTER_SHAVE_MIN_TW` = 1500.
3. **A genuine one-to-three-line spill** — 300 (2 lines), script-devanagari (3), newsletter (6),
   bus-timetable (10), itr (10), price-list-right (10). Here the page really is full and the residue is
   one line of Google's own box, which is the case §3's arithmetic covers.

So: **the fifteen documents are at least three defects**, and the three `cantSplit` cases and the blank
page are reachable by construct-level work that no previous arm on this class tried. That is the next
run's work, in this order: (a) `401_trifold_brochure`'s blank sheet, (b) the `cantSplit` row on 363 /
330 / Prakashan, (c) only then the one-line spills.

**The instrument for all of it now exists and costs one render per document**: `gpage.py` leaves the
Google PDF on disk, and the four numbers above (page 1's bottom, its line count, the surplus pages'
line count, and the source's own geometry) separate the mechanisms without an engine build.

## 8. `401_trifold_brochure`: the blank sheet is 23 EMPTY anchored boxes off the paper — located, not landed

This is the cleanest single refusal in the set and the next run should take it first.

**The measurement.** From the Google-rendered PDF (`/scratch/work/gpage-h14f-401_trifold_brochure.pdf`):
page 1 ends its text at y = 348.9 of 595.3 (it is landscape), and **page 2 carries zero text lines**.
The docx's own `document.xml` then gives the cause:

    26 <wp:anchor> boxes
    23 of them at <wp:positionV><wp:posOffset> beyond 7 560 309 EMU  (595.3 pt, the sheet height)
       the largest at 10 404 134 EMU = 819 pt on a 595.3 pt page
     0 of those 23 carry a character - <a:t> is absent from every one

The source page is `Rect(0, 0, 841.9, 595.3)` and cannot show a box at y = 819. So the surplus sheet is
those boxes: Google gives an anchored box that sits below the paper a page of its own, and LibreOffice
clips it (which is why the LibreOffice page count is right and Google's is not).

**The fix, and where it is not.** The rule is the vertical analogue of the horizontal clamp that
already exists at `DocxWriter.java:7691` ("THE BOX HAS TO LAND ON THE PAPER"), with one difference that
matters: **drop, do not clamp** - these are the brochure's filled colour panels, and clamping a filled
box onto the sheet paints over the page. A box that is entirely off the paper and carries no text can
be dropped without losing anything visible, which is exactly what the horizontal clamp's own comment
establishes ("123 characters the .docx carried and the page never drew").

**Tried in this slot and it did not fire.** The guard was added to `anchorShape` (`:7649`/`:7664`) and
then to `shapeRun` (`:4647`): `if (s.topPt >= ctx.pageHeightPt || s.topPt + s.hPt <= 0f) return;`.
Built twice, converted 401 twice, and the drop fired **0 times** while all 23 offsets were still in the
output - so the boxes are written by a third path. The candidates, all of which write
`<wp:positionV relativeFrom="page">`:

    :4287  anchoredPicture(...)   offY = p.topPt
    :4659  shapeRun(...)          offY = s.topPt      <- patched, did not fire
    :7691  anchorShape(...)       offY = offYpt       <- patched, did not fire

The next run should print `offY` at each of the three emitters for this one document (one build, one
conversion, no render) and put the guard where the number actually comes from. Then one Drive render
answers whether 401 becomes one page. Its LibreOffice page count is already correct, so the only leg at
risk is Google's, and the boxes carry no ink on the source page.
