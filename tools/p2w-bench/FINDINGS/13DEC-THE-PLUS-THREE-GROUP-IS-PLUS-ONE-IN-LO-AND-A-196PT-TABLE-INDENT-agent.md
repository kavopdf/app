# The +3 group: what actually costs the pages

Measured 13 Dec on a fresh clone of `kavopdf/app`: engine built with `build-engine.sh`,
converted with `ConvertAll`, rendered with LibreOffice 7.4.7.2. Nothing under `app/` or
`tools/` was touched.

## Headline

**LibreOffice does not reproduce Google's +3.** At HEAD LO renders the group at
**+1, +1 and 0** pages; no shipped construct yields three extra pages under LO. LO's surplus
is one page — a spilled table row, not a construct. The two pages per document Google adds
beyond LO's count are **not measured** here.

| document | source | LO @HEAD | Δ | Google | first divergent LO page |
|---|---|---|---|---|---|
| 041122-Account_Opening_Form | 9 | 10 | +1 | 12 | **p7** |
| Account_Opening_Form_Fillable_filled | 9 | 10 | +1 | 12 | **p7** |
| Prakashan_Print_Fidelity_Handbook | 10 | 10 | 0 | 13 | p8 (content only) |

Word counts agree through p6 in both forms (602/602, 545/545, 1635/1635); p7 diverges
(540 source vs 475) and LO p8 holds 518 words in 326 pt of ink — a spill, not a page.

## Height accounting on the divergent page (forms)

From `word/document.xml`: `w:pgSz 11906×16838` (595.3 × 841.9 pt), `w:pgMar` top=**0**,
bottom=**0** → usable **841.89 pt**. Eight `<w:br w:type="page"/>` → 9 segments.

Segment 7 (source page 7) = 3 top-level paragraphs charging **4.1 pt** + one table
(`tbl19`, 24 rows, Σ `w:trHeight` **832.5 pt**) = **836.6 pt**; slack **5.3 pt**. LO needs
**1050 pt** of ink for it (p7 23–747 = 724 pt, plus p8 0–326 = 326 pt), 198 pt over →
one extra page. The docx's own page number `7` prints at y=326 on **LO page 8** — segment
7, not a later one, spilled.

## Byte-level bisection (one construct at a time, `document.xml` rewritten in a copy)

| variant | instances f1/f2/hb | LO pages | Δ pages | Δ seg-7 height |
|---|---|---|---|---|
| V0 shipped | — | 10/10/10 | — | 1050 pt |
| V1 strip `<w:drawing>`/`<wp:anchor>` | 2653/2656/502 | 10/10/10 | **0/0/0** | 0 pt |
| V2 remove `<w:tbl>` | 26/28/14 | 9/9/10 | −1/−1/**0** | content deleted |
| V3 `w:lineRule` exact→auto | 1103/1148/1175 | 10/10/**11** | 0/0/**+1** | +66 pt |
| V4 every `w:before`→0 | 1452/1488/1273 | 10/10/10 | **0/0/0** | −9 pt |
| V5 remove page breaks | 8 / 8 / 9 | 6/6/7 | −4/−4/−3 | definitional |
| V6 every `w:ind w:left`→0 | many | 10/10/10 | **0/0/0** | **−249 pt** |

V2 lowers it only by deleting the body (the handbook's 14 tables include a nested one, so
that variant needed nesting-aware removal — and it left the count at 10), V5 only by deleting
the boundaries. V3
*raises* the handbook's count by one: `exact` line rules hold height down. **No construct
removal recovers the page.** Drawings are the biggest ink carrier and cost nothing —
stripping them takes form p3 from 805 pt of ink to 275 (handbook p2, 827 → 211), page count
unchanged; all are `<wp:anchor>` floats (0 `<wp:inline>`), so they consume no flow height.

## The construct that costs height, and its per-instance price

Two `tbl19` paragraphs carry a `w:ind w:left` leaving almost no cell width, so the `atLeast`
row height is exceeded:

| instance | indent/cell | residual | chars | allowance | LO | cost |
|---|---|---|---|---|---|---|
| row 1, "Annexure-1 Income-tax Rules, 1962 FORM NO.60 …" | 472.6/531.8 pt | **59.2 pt** | 271 | 84.1 pt | 280 pt | **+196 pt** |
| row 22, "Verification I, ____ …" | 230.5/531.8 pt | **301.3 pt** | 1587 | 231.5 pt | 290 pt | **+39 pt** |

Isolated by zeroing each indent value alone (each unique in the file): row 1 moves p7's
last ink from y=747 to 551 (−196 pt); row 22 moves p8's from 326 to 287 (−39 pt). **Both
still render 10 pages**, and both zeroed together still render 10 (p8 keeps a 10 pt remnant
— the final 41.4 pt row no longer fits). The page is lost to the pair plus zero slack: 196
or 39 pt of growth against 5.3 pt of headroom.

## Handbook

Source 10 → LO 10; every segment fits, widest `tbl9` (one row, 450.3 pt). Nothing removed
reduced the count; only V3 moved it, upward, to 11. **No surplus here to attribute.**

## Not measured

Google's 12/12/13 — not reachable here; no LO-visible construct accounts for the two pages
per document separating it from LO's count.
