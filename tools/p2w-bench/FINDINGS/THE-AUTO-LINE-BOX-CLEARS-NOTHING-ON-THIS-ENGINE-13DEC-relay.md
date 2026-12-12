# THE AUTO LINE BOX CLEARS NOTHING ON THIS ENGINE, AND IT MAKES FIVE DOCUMENTS WORSE

**13 Dec 2026, relay slot. Two arms measured through Drive, 20 Google page-count refusals, engine
`30b5fab92ee3657c`. Both arms refuted. Nothing landed. Google refusals stayed at 20.**

Read this before spending an upload on the `-Dp2w.lineRule=auto` construct. The brief has pointed
every run at it since 11 Dec, on a measurement taken on a different engine (`fd52b32025558764`).
On the engine in the tree it does not reproduce.

## What was measured

The 20 documents Google refuses on page count today (store, all 20 on `30b5fab92ee3657c`,
`gverify.py --report`: 13 pass, 211 fail, 20 refused). Each arm was converted, uploaded as a
converted Google Doc through a release asset, rendered, exported and counted — the same protocol the
11 Dec run used, on the same 20 documents.

### Arm 1 — cells follow the page rewrite (code change, reverted)

The per-page rewrite (`ctx.autoPage`) writes a rewritten page's FLOW paragraphs with
`lineRule="auto"` but left its TABLE CELLS on the hairline `lineRule="exact"`. Two emitters did
that: `cellParaXml()` and the string-cell branch of `table()`, both calling
`spacing(..., autoCellBoxes(), ...)`, which only reads the global `-Dp2w.lineRule=2` flag.
The change was `autoCellBoxes() || ctx.autoPage`, plus not charging `ctx.cellGrowTw` on a rewritten
page (there is no growth left to charge once the cells are auto).

Rationale, from the engine's own numbers: on `320_balance_sheet_statutory` the page read
`cellGrow=3308` twips (165 pt) against a sheet `googleExtra=1271` twips over — the cell growth WAS
the two-page refusal, and 2082 twips of it went unpaid against a `FOOT_NUDGE_MAX_TW` of 400.

    docx after the change: 320 auto-in-cell 86 / exact 2 / tbl 2;  341 303/1/1
    debugFlow:            320 exact=15640 google=16911 extra=1271 budget=16836 auto=16008 cellGrow=0

The page's own sum then fitted the sheet with 828 twips to spare. Google still answered 2 pages.

### Arm 2 — the global construct, exactly as the brief names it

    P2W_PROPS="-Dp2w.lineRule=auto -Dp2w.autoEm=1.18"

No code change. Same 20 documents, same protocol.

## Result — both arms, page counts through Drive

`base` = the store's verdict on the engine in the tree. `arm` = the same document after the arm.

| document | base | arm 1 | arm 2 | want |
|---|---:|---:|---:|---:|
| 041122-Account_Opening_Form | 14 | **19** | **19** | 9 |
| Account_Opening_Form_Fillable_filled | 14 | **21** | **21** | 9 |
| 59_landscape_mixed_portrait | 3 | **4** | **4** | 2 |
| newsletter-3col-header-footer | 2 | **3** | **3** | 1 |
| newspaper-2col-fullwidth-headline | 2 | **3** | **3** | 1 |
| 300_prescription_rx | 2 | 2 | 2 | 1 |
| 320_balance_sheet_statutory | 2 | 2 | 2 | 1 |
| 330_cad_drawing_sheet | 2 | 2 | 2 | 1 |
| 341_shipping_manifest | 2 | 2 | 2 | 1 |
| 360_restaurant_menu | 2 | 2 | 2 | 1 |
| 363_warranty_card | 2 | 2 | 2 | 1 |
| 390_wide_data_appendix | 2 | 2 | 2 | 1 |
| 401_trifold_brochure | 2 | 2 | 2 | 1 |
| bus-timetable-station-left-times-right | 2 | 2 | 2 | 1 |
| eq-matrix-05 | 2 | 2 | 2 | 1 |
| itr-computation-with-slab-table | 2 | 2 | 2 | 1 |
| price-list-2col-dense-right-aligned | 2 | 2 | 2 | 1 |
| price-list-right-aligned-amounts | 2 | 2 | 2 | 1 |
| script-devanagari-heavy-08 | 2 | 2 | 2 | 1 |
| Prakashan_Print_Fidelity_Handbook | 19 | 19 | 19 | 10 |

    0 cleared.  5 worse.  15 unchanged.  both arms, identically.

## What this overturns

The brief's 12 Dec block claims the construct "cleared 10 of 23" and names ten documents —
`320`, `363`, `390`, `59`, `bus-timetable`, `price-list-2col`, `price-list-right`,
`script-devanagari` among them. On this engine every one of those eight is still 2 pages (or 4 for
`59`) under both arms. The three it called regressions are worse than it said: 19, 21 and 19, not
14, 14 and 19.

The likely cause of the discrepancy: the finding's "base" column (12/12/13) does not match the store
either — the store already read 14/14/19 on the previous engine, which is what the finding called
the CONSTRUCT's column. The 11 Dec numbers are therefore not a clean before/after, and nothing in
them is usable as a target on today's tree.

## Why the construct cannot work on a table page

Measured, not argued. A cell's paragraph box is not what places the line: the row is written
`w:trHeight w:hRule="atLeast"` at the PAGE's own pitch, and a cell line shorter than that cannot
shrink it. Making the cell's box auto (arm 1) removes the growth the engine charges
(`cellGrow` 3308 -> 0) and changes Google's page count by nothing at all, which is the proof that
the row height, not the cell box, is the constraint.

So on this corpus — where nearly every refusal carries a table — the line box is the wrong lever,
and the arms that can move a row are the `w:trHeight` arms, which the LibreOffice leg has already
refuted (`LO-TRHEIGHT-EXACT-IS-A-HARD-CLIP-AND-KILLS-THE-ROW-ARM-12DEC-fixer.md`).

## What a next run should NOT do

* Do not apply `-Dp2w.lineRule=auto`, at any `autoEm`, to these 20. Two arms, one run, both worse.
* Do not re-add the cell-auto box to the page rewrite. It is refuted with the same numbers.
* Do not read the 11 Dec clears as available wins. They are not there on this engine.

## What is still open, and is where the work actually is

The engine's model says these pages FIT after its own rewrite (`auto` 15809 of a 16836 budget on
`320`) while Google answers 2 pages. That gap is the real defect: the writer's Google height model
under-counts a page whose rows are pinned by `atLeast` and whose cell lines Google lays at the
substitute face's height. The next attempt on this class should instrument that gap — per page, the
written height against Google's rendered height — before choosing a lever.
