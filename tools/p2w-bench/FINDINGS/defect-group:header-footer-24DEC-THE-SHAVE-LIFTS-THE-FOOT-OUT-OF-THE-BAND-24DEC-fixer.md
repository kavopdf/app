# 24 DEC — `defect-group:header-footer`, attempt 1: the FOOTERGAP shave lifts the foot line out of the band; the band cap clears page 1 and not page 2

**Run:** fixer, 24 Dec · **Row:** `defect-group:header-footer`, frozen, **attempt 1 of 6** (the row had
0 attempts and was the one *undecided* frozen row the gate named) · **Outcome:** reverted.
**Stage:** B (both refusal counts 0: google 0 of 244, libreoffice 0 of 244).

## What was measured, and on what

The Google leg was measured for real, on the tree's own build, through `gmeasure.py --drive`
(one Drive round trip per variant, exports kept in `/scratch/work/exp/`):

| variant | what changed | Google pages | page 1 content ends | 44_header_footer |
|---|---|---|---|---|
| HEAD build | — | 2 (matches source) | **640.8** of 842 | **FAIL** — 10 band lines, 8 repeating, **4 lost**, 0 dropped |
| shave removed (w:before 530→4530, 1294→4814) | byte arm | **3** (page 2 EMPTY) | 840.8 | — REFUSED |
| page 1 capped (530→3590), page 2 unshaved (1294→4814) | byte arm | 2 | 793.8 (page 2 ends 799.5) | **PASS** |
| engine band cap (build 3ae28551bacc7cf6) | engine | 2 | **782.0** | FAIL — **only the 2 page-2 lines lost** |

The four lost lines on HEAD are the two footer lines on each page (`Orbit Polymers Pvt. Ltd. ·
Annual report 2025-26 · Audited` and `Page N of 2`, source y **811.4**, frac 0.964) — Google lays
them at **635.8**, frac 0.75. Nothing is dropped; the page count is right.

## The mechanism

`-Dp2w.debugFlow` on the tree's build, balance-sheet-and-profit-loss:

    FOOTERGAP grow=4000 gave=4000 auto=12707 budget=16836
    FLOW page=1 flowTw=16584 budgetTw=16836 overTw=-252 f=1.0

`cellGrowTw` is 4000 tw (200 pt) and the FOOTERGAP arm gives **all of it** out of the foot band's own
placement gap — the foot paragraph's `w:before` goes 4530 → 530 tw. Google then lays the foot 175 pt
above the page's own y. The shave is not gratuitous: with it removed the document is **refused, 3
pages** (an empty page 2 — the page-break paragraph after the foot no longer fits). So the page
count and `44_header_footer` are in direct conflict at this dose.

## The engine change that was built and measured

Cap the shave at the room between the foot's own bottom and the check's own band line (the bottom
10 %, the same 0.90 `inFootBand()` and `footPart()` use), in the FOOTERGAP block of `DocxWriter.java`:

    int shaveCapTw = cellGrowTw;
    if (ctx.footBottomPt > 0f) {
        int bandFloorTw = (int) (0.90 * pageBudgetTw);
        int footBottomTw = (int) Math.round(ctx.footBottomPt * TWIPS_PER_PT);
        shaveCapTw = Math.max(0, Math.min(cellGrowTw, footBottomTw - bandFloorTw));
    }

and the three shave calls (`shaveBandGap`, `shaveLastGap`, `shaveFootRow`) take `shaveCapTw`.

Built, **244 documents converted** (engine 3ae28551bacc7cf6), **31 docx changed**. On
balance-sheet-and-profit-loss `debugFlow` reads `FOOTERGAP grow=4000 cap=1177 gave=1177
footBottom=816.46625 auto=15530 budget=16836`, `f=1.0` (no squeeze) — and Google, measured, gives
**2 pages, page 1 ends 782.0 (frac 0.929, in band): the two page-1 lines are CLEARED**, page 2 ends
740.7 (frac 0.879, **out** of band): the two page-2 lines are still lost.

**Why page 2 fails: the model carries no continuation-page top gap.** `ctx.footBottomPt` is
**816.46625 pt on both pages**, but Google lays the continuation page's foot 17 pt higher (799.5 at
zero shave) — the dropped page-top gap that the 22 Dec finding on this same document measured at
~40 pt for the body. The cap therefore over-shaves page 2 by the same amount.

## Why it is reverted

The change does not close the row, it leaves 31 documents on an engine no verdict was taken on
(`regress.py --check` REFUSED: 22 docx verdicts on document.xml hashes the build no longer emits),
and a document that gets worse is forbidden. Reverted, corpus reconverted at HEAD (engine
f909929be1cbc03c), `regress.py --check` PASS.

## What the next attempt should do

Take the same cap and subtract the continuation-page top gap from `footBottomTw` on a page that
follows a page break — 17 pt on this document, and the model must be able to see it (the page's
first paragraph's `w:before`, which Google drops at a page top). The byte arm that PASSES (page 1 at
3590, page 2 at 4814) is the target the engine must reproduce.

**Not measured by this run:** the other 30 documents' Google renders (only balance-sheet and
58_header_rule_footer_rule were exported). 58_header_rule_footer_rule was measured too and its 44
failure is a *different* mechanism: 10 band lines, 10 repeating, **2 lost** — the page-2 footer at
752.4 (frac 0.89), 36 pt high, i.e. the dropped page-top gap of a continuation page and **not** the
shave. So the class has at least two mechanisms and the shave is only one of them.

## Sub-agent 2 (read-only) — the continuation-page top gap is NOT in the model

* The page's first-paragraph gap is computed as a **local** in four writers — `flowFromBox`
  (`DocxWriter.java:7207-7218`, `:7288-7297`), `flowRow` (`:6194-6201`, `:6245-6251`) and `place()`
  (`:6799-6807`) — capped by `firstGapCapTw` (`:6635-6637`) and discarded when the paragraph is
  written. `ctx.newPage` (`:2131`) is a **boolean only**.
* The only engine comment on the drop is `foldTopGapIntoMargin`'s javadoc (`:3802-3820`), and that
  workaround is **single-page only** (`:3549-3550`: `if (result.pages.size() != 1) return xml;`).
* `ctx.footBottomPt` (`:2107`, set in `recordBaseline` `:7075-7076`) is the only per-page vertical
  number the foot path consumes; it carries no top gap.
* So a continuation-page term for the cap must be **added to the model** (or re-derived from
  `ctx.flowY`/`ctx.lastBaseline` after the page's first line, which are overwritten by every later
  line).
* Prior measurements of the lever: `topGapRow` (a 1×1 exact-height row) measured
  `bank-statement-5-pages` 42/47 → 45/47, median dy p2–p5 −59.5 → −4.0 pt, page count unchanged
  (`18_displacement-PAGETOP-ROW-BUILT-AND-MEASURED-0654-f1x.md`); the `w:pgMar w:top` fold was
  **refuted at corpus scale** (131 of 243 worse,
  `PAGE-TOP-MARGIN-IS-NOT-FREE-ON-ANCHORED-PAGES-REFUTED-AT-CORPUS-SCALE-03DEC-fixer.md`) and again
  per-section on 22 Dec (23 of 244 change, 6 gain a check, **8 lose their page count**,
  `22DEC-THE-PAGE-TOP-GAP-IN-THE-MARGIN-CHARGES-A-GAP-GOOGLE-GAVE-FREE-fixer.md`).
