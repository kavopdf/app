# THE RUNLESS-LINE LAW CLEARS ONE GOOGLE REFUSAL AND COSTS FIVE DOCUMENTS ONE CHECK EACH

16 Dec 2026, relay run (:10 slot). STAGE A, row `[page-count]`, Google refused 9 of 244, LibreOffice
refused 0 of 244 at the start.

## What the class looks like, re-measured on the engine in the tree

The store's nine refusals were measured on `7cef7b3b4a2da27c`; the tree was `19282927258e6ed6`. Per
OWNERSHIP §4b none of those nine was current, so they were re-measured first, not assumed:

    python3 tools/p2w-bench/gpage.py --tag p2w-relay16dec-head9 --suffix head1612 --stems-from ref9.txt
    041122-Account_Opening_Form 12 | 300_prescription_rx 2 | 330_cad_drawing_sheet 2
    Account_Opening_Form_Fillable_filled 12 | Prakashan_Print_Fidelity_Handbook 12 | eq-matrix-05 2
    itr-computation-with-slab-table 2 | price-list-right-aligned-amounts 2 | script-devanagari-heavy-08 2

Nine of nine still refused, same page counts as the store. And LibreOffice, re-measured on the same
build for all 244 with `lopages.py` (batch soffice, page count against the source): **0 refusals**.

## Arm A - unscope the landed cell-box construct from `ctx.autoPage` (REFUTED AT THE SITE, no upload)

`DocxWriter.java:9983`, the condition `ctx.autoPage && rowParts <= 1 && ...` with the first conjunct
deleted. Built, corpus converted, and compared byte for byte against a HEAD build in the same pod on
sixteen table-heavy documents including all six single-sheet refusals:

    SAME 041122, 16_right_aligned, 300, 326_itr, 330, 35_four_typefaces, 362, 363, 370, 402,
         bus-timetable, eq-matrix-05, itr, price-list-2col, price-list-right, script-devanagari-heavy-08

Not one byte moved. The reason is measured, not argued: a temporary `-Dp2w.debugCell=1` print showed
the gate firing 176 times on `price-list-right-aligned-amounts` (row 5 and row 9 columns 0-3, and
every like row), and every one of those cells is then re-laid by the multi-paragraph branch at
`:10017` (`cps.size() >= 2`), which recomputes `before0` from the cell's absolute baseline
(`cellBaseY - rowTopPagePt`) and `box0` from `paraBoxTw()`. The gate's writes to `cellBeforeTw` and
`cellBoxTw` are discarded there. **The `ctx.autoPage` gate is not what stops this construct reaching
the rows it is aimed at; the multi-paragraph path is.** A run that removes the gate alone will see no
change anywhere.

## Arm B - no runless paragraph may declare its height in `w:line` (the law is real, the price is 5 documents)

Google lays a runless paragraph's `w:line` at 2.2888 x the declaration and LibreOffice at 1 x, while
`w:before` is charged 1:1 by both. The table spacer (`:8737`) writes 70 % of every table gap into
`w:before` and 30 % into `w:line`, so every table gap is Google-only growth of 0.387 G. Arm:
`spendTw = wantTw`, leaving the hairline in `w:line`, so `before + line` is unchanged to the twip.

MEASURED, all four legs:

* **Changed set**: 133 of 244 documents (`word/document.xml` hash against a HEAD build in the same pod).
* **Google, all 133 changed documents, with provenance** (`gpage.py`, release
  `p2w-relay16dec-h2full`, one render each, docx sha256 recorded per document):
  **0 new refusals**, and four documents moved:

      041122-Account_Opening_Form              12 -> 11   (source 9, still refused)
      Account_Opening_Form_Fillable_filled     12 -> 11   (source 9, still refused)
      Prakashan_Print_Fidelity_Handbook        12 -> 11   (source 10, still refused)
      script-devanagari-heavy-08                2 ->  1   (source 1, CLEARED)

  So Google refusals 9 -> 8 on the refusal axis alone.
* **LibreOffice, full corpus**: page-count refusals **0 of 244**.
* **The 42 checks, Google**: five documents each fail ONE more check than the committed result:

      373_leave_application_form   2 -> 3 failing   (+59_shape_anchor)
      390_wide_data_appendix       3 -> 4 failing   (+59_shape_anchor)
      eway-bill                    1 -> 2 failing   (+25_invisible_text)
      script-gujarati-04           9 -> 10 failing  (+25_invisible_text)
      script-tamil-01              7 -> 8 failing   (+25_invisible_text)

  Reproduced on two independent Drive renders of the same arm bytes (identical failing sets), so it
  is the arm, not render noise. `regress.py --check` therefore REFUSES the change, and there is no
  override: a document that fails more of Google's checks is a document that got worse.

## The narrowings tried, and why none of them separates the win from the cost

* **Carrier reverted** (the post-table carrier's 4 pt `w:line` left at HEAD, spacer arm kept): the
  same five documents lose the same five checks. The carrier is not the cost.
* **`roomTw == 0` only** (correct the gap only on a page the engine believes is full): the arm stops
  firing on `300`, `eq-matrix-05`, `price-list-right` and `script-devanagari-heavy-08` - their bytes
  return to HEAD - so the one cleared refusal is lost. The page the engine calls "has room" is
  exactly the page where Google's accumulated over-charge is what pushes the block off.
* **A gap threshold**: no separation exists. The five losers' spacers are 120, 294, 318, 351, 367,
  371, 399 and 557 tw; the winner's is 525 tw. Every threshold that keeps `script-devanagari-heavy-08`
  keeps at least one loser.

## What the next run should take from this

1. The law is proved at corpus scale: 133 documents, 0 new Google refusals, 0 LibreOffice page-count
   refusals, one refusal cleared. It is not a theory any more; it is a trade that the gate will not
   accept **as a whole-corpus change**.
2. The trade is 1 refusal + 3 documents one page shorter, against 5 documents losing one check. The
   way to land it is to make the five losers stop being losers, not to weaken the check: the two new
   failures are `59_shape_anchor` (2 documents) and `25_invisible_text` (3), both of which are what a
   few points of vertical shift looks like, so the next arm should pair the gap correction with the
   construct that owns those two checks rather than dosing the gap.
3. `Prakashan_Print_Fidelity_Handbook` read 12 pages on one render and 11 on two others of the SAME
   bytes (content sha256 equal). A one-page margin on that document is not evidence of anything; it
   needs a third read before any arm claims it.
4. The cell-box construct cannot be widened by deleting `ctx.autoPage` - see Arm A. Widening it means
   changing the multi-paragraph branch's `box0`/`before0`, which is a different and larger arm.

Nothing was committed to the engine. The tree is at HEAD; the store is at HEAD's measurements.
