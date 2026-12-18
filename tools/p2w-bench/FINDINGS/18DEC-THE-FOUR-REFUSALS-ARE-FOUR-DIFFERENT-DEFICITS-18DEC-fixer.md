# THE FOUR GOOGLE REFUSALS ARE FOUR DIFFERENT DEFICITS, AND THE MODEL IS BLIND TO ~200 PT ON THE LARGEST

18 Dec 2026, fixer. Stage A. Google refused 4 of 244, LibreOffice refused 0 of 244 at the time of
this run (`gverify.py --report`). Everything below is measured, not reasoned.

    python3 tools/p2w-bench/gverify.py --report | head -4
      244 verified | 13 pass every check offered | 227 fail at least one | 4 refused (page count)
      refused (page count), both gates: google 4 of 244, libreoffice 0 of 244
        Google refused: 041122-Account_Opening_Form              renders 12, source 9
        Google refused: Account_Opening_Form_Fillable_filled     renders 12, source 9
        Google refused: Prakashan_Print_Fidelity_Handbook        renders 12, source 10
        Google refused: eq-matrix-05                             renders 2, source 1

All four were re-measured LIVE this run through `gpage-local.py`, on the corpus `.docx` the tree's
own engine emitted (`corpus-convert.py --status`: 244 cached, engine `d68eac4fcd2fedff` = the tree).
They came back 12 / 12 / 12 / 2. The stored verdicts are current, not stale.

---

## 1. `eq-matrix-05` — 2 for 1: the anchored fragment cluster, not the text

36 `wp:anchor` drawings hang off three zero-height carrier paragraphs written
`w:line="1" w:lineRule="exact"` (0.05 pt). LibreOffice honours `exact` and renders the file as **1
page, last ink 496.60 pt against the source's 496.81**. Google does not implement `exact`, lays the
carrier's boxes in the flow, and the trailing 17-fragment block (page 2 carries **17 images, 53
characters, 0 words**) is the first thing past the sheet edge. Google page 1's text ends at 801.0 of
842; the block needs 116 pt.

The engine's own ledger calls this page **75 twips over** (`written 8447 + extra 4560 + pinned 3904 =
16911` against a 16836 budget) and the 17 Dec arm that paid its own 75-twip overrun in full still
rendered 2 pages. **The page is ~75 pt over and the model says 3.75 pt.** Every `w:before`-shave arm
failed by dose (1 200 tw = 60 pt still 2 pages) for exactly this reason.

## 2. `041122-Account_Opening_Form` and `Account_Opening_Form_Fillable_filled` — 12 for 9: the same form, twice

The filled twin is the blank form: same 8 page breaks, same 9 sections, same 2653/2656 anchors, and
the stored `extra_pages` census is identical to the byte (p10 143 w, p11 125 w / 665 img, p12 **0 w /
1 draw / 15 img**). Sections 2–9 are identical in LibreOffice to 0.1 pt. It is one defect, not two.

Source pages 7, 8 and 9 each split into two sheets. Source page 7 is **one 815 pt table on an 841.9
pt sheet** — the table IS the page — and it declares `Σ trHeight = 16303 tw = 815 pt` in 24 rows.

**The model is 209 pt short on this page.** Measured this run:

* `-Dp2w.debugBudget=1` page 7: `written=16922 flow=17041 extra=0 pinned=1335 cellGrow=4108
  budget=16841` — the engine believes the page is 4 pt over.
* Google's own render of the same bytes: rows 0..21 occupy **773.9 − 22.6 = 751 pt** where they
  declare **542 pt**. The table is laid **209 pt taller than it is written**, and the last band (row
  22, declared `trHeight=4630` = 231.5 pt) then cannot fit in the 68 pt left and is pushed whole to
  the next sheet by its own `cantSplit`.

So the deficit is **row height Google adds and the model does not count**, per row, on a table whose
rows are 17.3 pt pitch. That is the same shape as the deva finding ("257 pt is missing from the model
and it is LINES, not boxes") and it is NOT a charge on `written` — `written` already contains the
17.3 pt pitch and Google lays ~34 pt.

### The duplicate-cell defect, measured and REFUTED as the cause

The same row carries its text in **two cells**: the 10 636-twip body column and a **456-twip (22.8 pt)
tail column**. Seven cells are exact duplicates of the cell to their left, modulo spaces (row 1: 224
chars vs 224; row 22, the Verification block: 1 329 vs 1 329). Under `w:lineRule="exact"` the narrow
one costs 0.05 pt a line; under Google's reader it costs a line box a glyph, and the probe that
emptied all seven moved Google's page 7 from **686.6 to 770.9 pt** — 84 pt of real cost.

**It is not the refusal.** That probe still rendered **12 pages** (page 8 shrank 489.6 → 68.2). The
duplicate is a genuine fidelity defect worth fixing on its own (`invent5`: the page draws the glyphs
once) but it does not clear the count.

## 3. `Prakashan_Print_Fidelity_Handbook` — 12 for 10

Runs are real size (6.5–9 pt) inside `w:line="1" exact` boxes, so Google's per-line charge is ~1.18 em
against the writer's 0.05 pt on every line of every page. Six of its ten sections sit at 14.5 pt of
LibreOffice room. Ledger: `p8 written=16386 extra=1860 pinned=4710 cellGrow=7269` and `p10 written=
15252 extra=1376 pinned=2113`; the CELLGAP shave paid **0** on both (the gaps could not hold it).
Page 12 of the Google render is **0 words, 1 drawing, 22 images** — a colophon paragraph that is
nothing but anchored shapes, alone on a sheet.

---

## What this run measured and could not land

Attempt 143 changed the CELLGAP guard at `DocxWriter.java:2545` so a page the model already places
past the paper pays its own pinned table growth whatever its size (the 1500-twip floor's evidence is
all from pages that FIT). It fires and pays in full — `CELLGAP grow=1335 paid=1335`, `grow=1013
paid=1013` on 041122 — and moves Google's layout the right way (page 7 686.6 → 661.1, page 9 733.1 →
726.0). **It cleared no refusal** (12/12/12/2 before and after), because the page is 209 pt over and
the arm can only give back 66.8. Reverted; the relay's arm 2b measured the same relaxation costing
LibreOffice two page counts (9/9/10/1/1 → 10/10/10/1/1), so it is now refuted on both legs.

## What the next run should do, in order

1. **Count Google's row height.** Take `041122` source page 7 and compare the engine's declared
   `Σ trHeight` (542 pt for rows 0..21) with Google's laid extent (751 pt) row by row. The 209 pt is
   distributed over 22 rows at ~9.5 pt a row on a 17.3 pt pitch — that is a per-row line-box term,
   not a table term, and it is the same deficit the deva page carries. Do not spend another run on a
   `w:before` shave, a dose, a scope or a floor: a charge added on top of `written` cannot find a
   deficit `written` does not contain.
2. **The duplicate cell is a separate, cheap, provable fix**: a row must not carry the same text in
   two cells. Worth 84 pt on Google's page 7 of `041122` and nothing on its page count.
3. `eq-matrix-05` and `Prakashan` both end on a **shapes-only carrier paragraph** (0 words, 1 drawing,
   15/22 images) alone on a sheet. That is one mechanism with two documents, and it is the smallest
   of the three to attack.

---

## WHAT MAKES SECTION 7 SPILL — NARROWED, AND ONE HYPOTHESIS REFUTED

Measured on `041122` with four probes, each a real Drive render of the same bytes with one thing
changed:

| probe | what changed | Google page 7 ink bottom | page 8 |
|:--|:--|--:|--:|
| HEAD | - | 686.6 | 489.6 pt, 21 blocks |
| 4 | row heights x 0.95 | 677.5 | 489.6 pt, 21 blocks |
| 2 | the 7 duplicate cells emptied | **773.9** | 68.4 pt, 4 blocks |
| 5 | duplicates emptied **and** rows x 0.945 | 755.9 | 68.4 pt, 4 blocks |

So the **duplicate cells are the dominant term** (84 pt of page 7, and they move 421 pt of content off
page 8), and the row heights are not: scaling every row 5.5 % moves page 7 by 18 pt and changes no
page count. After both, **86 pt of room remain on page 7 and the row that spills needs 41.4 pt** — and
it spills anyway.

**What that row is, measured, and my first answer was wrong.** It is the table's last row and it holds
the page number `7` as **plain text — the row contains zero `<w:drawing>` elements**. I had
hypothesised it carried a page-relative anchored box that Google bills to its host row (a real
mechanism this engine already documents at `DocxWriter.java:8471`: "Google bills the row the box sits
in for the box's whole page offset", measured on `401_trifold_brochure`, where moving the same five
boxes out of the cells into the page's carrier took the document from 2 pages to 1). That hypothesis
does not apply to this row and is **refuted for it**. The mechanism that pushes a 41.4 pt row off a
page with 86 pt of room is **not determined**.

The one thing that IS measured and general: the engine already routes anchored boxes out of
`columnPage` cells into the page's carrier (`ctx.inColumn`, `anchorShape:8488`), and it does **not** do
so for a **ruled-table** cell. `041122`'s section 7 is a ruled table, and its rows do hold anchored
boxes (row 22, the Verification band, is the densest). That asymmetry is untested and is the first
thing to measure: set the carrier route for ruled-table cells and see whether section 7's split moves.
`relativeFrom="paragraph"` is NOT the lever — the engine already measured it, and
`relativeFrom="column"`, `layoutInCell="0"` and `behindDoc="0"` with it, all still 2 pages on
`401_trifold`.

**The other two shape-only sheets are still the same signature.** Page 12 of `041122` is **0 words, 1
drawing, 15 images**; page 12 of `Prakashan` is **0 words, 1 drawing, 22 images**; `eq-matrix-05`'s
page 2 is 17 images and 53 characters. Those three ARE carrier paragraphs that hold nothing but
anchored boxes, alone on a sheet, and the `401_trifold` measurement says the carrier route is what
clears that shape.
