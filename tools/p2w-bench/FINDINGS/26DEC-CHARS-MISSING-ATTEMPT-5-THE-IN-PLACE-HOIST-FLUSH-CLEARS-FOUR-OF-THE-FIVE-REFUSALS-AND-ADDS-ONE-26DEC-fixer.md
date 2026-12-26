# 26 DEC — `defect-group-big:chars-missing` attempt 5/10: the in-place hoist flush

26 Dec 2026, fixer (08:0x IST slot). Stage B, frozen row `defect-group-big:chars-missing`
(4/10 -> 5/10). Engine at HEAD: `108b18688a15b3fc`.

## The arm this run carried

Attempt 4 (`26DEC-CHARS-MISSING-ATTEMPT-4-...-26DEC-fixer.md`) hoisted the text-box lines into the
flow and flushed them at the END of `pageBody`, after every block: 8 documents gained, one went
clean, and **5 page-count-clean documents became Google refusals**. Its own finding and the two
agent reads it left named the cause and the next arm: the hoisted lines are charged, the defect is
PLACEMENT — a line flushed after the page's last block gets a negative pitch, `w:before` clamps to
0, and its whole Google height lands on a full page.

Built this run on top of attempt 4's base (the 07 Dec port + the `Ctx.inStamp` scope):

1. **in-place flush** — inside the block loop, before `emitBlock`:

       if (!ctx.hoistB.isEmpty() && blockTop(block) >= 0f
               && hoistTopY(ctx) < blockTop(block)
               && hoistTopY(ctx) >= flowTopPt(ctx)) {
           flushHoist(sb, ctx);
       }

   with `hoistTopY(ctx)` = the top of the highest held line's box (the held `ctx.hoistY` values are
   BASELINES, `blockTop` is a box top — the 26 Dec agent read caught that they are 0.8 em apart).
2. **`&& !ctx.inHoist` on the four gap-cap anchor branches** (`flowFromBox` x2, `flowRow` x2) —
   without it the first mid-page flushed line measures a gap wider than `gapCapTw` from the frozen
   flow and `anchorBox` turns it straight back into a `wps:txbx`, undoing the hoist.

Built (engine `4f82ace98bf65da7`), corpus converted 244/244 (3.8 min), `corpus-changed.py
--record`: **32 of 244** `word/document.xml` moved — the same 32 attempt 4 moved.

## Measured, Google (primary), all 32 moved documents

`gh release create p2w-hoistinplace-26dec`, the 32 `.docx` uploaded as assets,
`gcheck.py --tag p2w-hoistinplace-26dec --suffix hip26 --stems-from <32 stems>` — **32 of 32
measured** (the first pass was killed at the 300 s call limit with 31 written; the 32nd,
`Account_Opening_Form_Fillable_filled`, was measured on its own).

    document                                HEAD     arm A      delta
    20_numbered_list_separate_column_txtpos  36/42 -> 42/42   +6  CLEAN
    322_mutual_fund_factsheet                35/47 -> 40/47   +5
    gst-invoice-horizontal-rules-only        32/42 -> 37/42   +5
    69_two_col_legal_numbered_clauses        31/42 -> 35/42   +4
    323_credit_card_statement                36/47 -> 40/47   +4
    66_two_col_footnotes_bottom              35/42 -> 38/42   +3
    311_fir_police_form                      42/47 -> 44/47   +2
    80_gstin_pan_cin_ifsc_table              35/42 -> 37/42   +2
    magazine-2col-pullquote-spanning         33/42 -> 35/42   +2
    330_cad_drawing_sheet                    43/47 -> 44/47   +1
    331_pid_diagram                          33/42 -> 31/42   -2
    eq-matrix-05                             31/42 -> 29/42   -2
    400_comic_page_speech_bubbles            35/42 -> 34/42   -1
    65_two_col_full_width_figure_caption     34/42 -> 33/42   -1
    legal-lineno-table-04                    39/47 -> 38/47   -1
    Prakashan_Print_Fidelity_Handbook        29/47 -> REFUSED  11 pages for 10
    (the other 16 documents byte-identical score: 041122 26, 05_round 37, 305 39, 312 37,
     318 40, 352 37, 353 42, 371 36, 60 39, Fillable 24, academic 38, admit-card 42,
     eq-inline 32, legal-pleading 39, newspaper 39, policy-2col 32)

**Google clean 28 -> 29.** **Google refused 0 -> 1** (Prakashan only; attempt 4 had taken it to 5:
`322`, `330`, `331`, `eq-matrix-05`, `magazine-2col-pullquote-spanning` are all 1 page again and
scored).

Ten documents gain, five lose. The refusal is the whole verdict: **a change that makes a
page-count-clean document refused cannot land.** Engine reverted, corpus reconverted 244/244 on
`108b18688a15b3fc`, `corpus-changed.py --record` 0 changed, `benchmarks/` restored to HEAD,
`regress.py --check` PASS.

## The two narrowed forms, both measured, both refused — do not re-run them

**B — the in-place flush with the cap guard REMOVED** (engine `225dc2db4a069169`, the 6 documents
of interest re-measured through `gcheck.py --tag p2w-hoistinplaceB-26dec --suffix hipB26`):

    330_cad_drawing_sheet              REFUSED 2 pages for 1
    331_pid_diagram                    REFUSED
    magazine-2col-pullquote-spanning   REFUSED 2 pages for 1
    eq-matrix-05                       29/42  scored
    322_mutual_fund_factsheet          scored
    Prakashan_Print_Fidelity_Handbook  29/47, 10 pages  scored   <- the one refusal A has, B does not

So `!ctx.inHoist` on the gap-cap branches is load-bearing: without it a hoisted line is re-anchored
into a box and the refusals come back. **3 refused against A's 1.**

**C — A plus a flow-gap scope on the hoist** (engine `f6bf8ca434a9ed07`): leave a box a box when
its top sits further below the flow than `gapCapTw` (196 of Prakashan's hoisted lines, 22 of them
more than 120 pt below the flow; the 26 Dec agent read predicted the fix would only work where the
line sits within the cap):

    330_cad_drawing_sheet   REFUSED 2 pages for 1
    Prakashan               10 pages, 29/47  scored
    the other four          scored

Prakashan clears and `330` is refused instead — the guard trades one refusal for another.
**1 refused against A's 1, on a different document.** Not a fix either.

## What this proves and what is left

* The placement diagnosis was right: the in-place flush takes the five attempt-4 refusals to one,
  and it makes `20_numbered_list_separate_column_txtpos` clean (36 -> 42/42).
* The last refusal is `Prakashan_Print_Fidelity_Handbook` (10 pages, 196 hoisted lines, 335
  paragraphs, 33 images). Its 11th page exists only with the cap guard on; with the guard off it is
  10 pages and three other documents refuse. So the next arm on this row is not another dose of the
  guard — it is what makes the cap-guarded flow spend a page more on Prakashan than the unguarded
  one: the 22 hoisted lines whose gap exceeds `gapCapTw` carry their whole gap as `w:before` where
  the anchored form cost nothing, and the fit budget gives it back.
* The two named next arms from the agent reads — "in-place flush" (tried here) and "hoist into real
  `PdfToWord.Para` blocks in a per-page copy of `page.blocks`" (which would also let `pageFits`
  see them; not tried, and the `.txt` writer walks the same list) — the second is what is left.

## The other measurement the row's next run should take

`-Dp2w.hoistDbg=1` per document: Prakashan hoists 196 lines, `330` 5, `331` 2, `eq-matrix-05` 10,
`322` 4, `magazine` 145. The count separates nothing (as attempt 4 found); the per-flush GAP does
not either — the gaps run 3.9..236 pt on Prakashan and 160..199 pt on `330`.

Row: `defect-group-big:chars-missing`, **attempt 5/10**, outcome `reverted`.
