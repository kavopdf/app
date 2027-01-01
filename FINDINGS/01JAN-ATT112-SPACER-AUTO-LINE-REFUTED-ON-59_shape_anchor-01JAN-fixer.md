# ATTEMPT 112 — THE TABLE SPACER'S REMAINDER IN AN AUTO LINE. REFUTED: 22 DOCUMENTS LOSE 59_shape_anchor.

**Verdict in one line:** the construct does what it was built to do — Google lays the table spacer
1.05 pt short of the gap instead of 2.54 pt over it, LibreOffice is neutral to the twip, no page
count is refused, and 2 documents go CLEAN (46 -> 48) — but 22 documents gain one failing check
(21 of them `59_shape_anchor`) so `regress.py --check` REFUSES it. Reverted.

---

## 0. What was measured, in Google, before any engine change

`tools/p2w-bench/probe-spacer-auto.py` builds one synthetic document — a marker paragraph, a spacer
(or none), a one-row table, six blocks, a control block with no spacer at all — and
`/scratch/work/gprobe.py` renders it through Drive without calling `gverify.collect`, so no
verdict is stamped. Release `p2w-probe-spacerauto-01jan`; export kept at
`/scratch/work/probe-spacer/SPACERPROBE_google.pdf`.

The charge Google lays for the spacer, against a 15.20 pt declared gap:

| form | before | w:line | rule | Google charge | error |
|---|---|---|---|---|---|
| HEAD's folded form | 303 | 1 | exact | **17.74 pt** | +2.54 |
| the same numbers, auto | 303 | 1 | auto | **15.30 pt** | +0.10 |
| attempt 99's knee | 283 | 21 | auto | 14.37 pt | -0.83 |
| attempt 99's knee, exact | 283 | 21 | exact | 16.73 pt | +1.53 |
| knee at 2.65 pt declared | 251 | 53 | exact | 18.51 pt | +3.31 |

Two laws, both new:

* an **exact** line is charged `max(2.65 pt, 2.29 x declared)`. The **2.65 pt floor is the whole
  excess** and no declaration of `w:line` under `lineRule=exact` can escape it — line=1 already
  sits on the floor, and raising it only reaches `2.29 x`.
* an **auto** line is charged `(w:line/240) x 2.65 pt` with **no floor**. w:line=21 -> 0.23 pt
  (predicted 0.232, measured 0.22), w:line=1 -> 0.15 pt.

So the remainder can be declared in an auto line for a fraction of a point.

## 1. LibreOffice does not honour w:line under lineRule=auto

It lays the run's natural line box. Measured 1.35 pt for the `sz=2` spacer paragraph, twice:

* the synthetic probe: auto w:line=1 and auto w:line=21 both charge 1.35 pt in LibreOffice;
* `362_price_list_dense`'s own spacer, rendered in LibreOffice with only that attribute changed:
  LO median dy 0.6 -> 1.9 pt (+1.3).

So the knee is declared at **27 tw = 1.35 pt**, `before = spacerTw - 27`. LibreOffice then lays
`before + 1.35 = spacerTw` **to the twip — LO-neutral by construction** — and Google lays
`before + (27/240)*2.65 = spacerTw - 1.05`.

And `before + line` still equals `spacerTw` to the twip, so `spacingTw()` — the page's own sum,
the squeeze and the shave — does not move by one twip. That is the failure attempt 111 died on
(it converted auto paragraphs to exact and the squeeze stopped firing); this construct does not
have it.

## 2. The engine change (engine b4d08bdae029e243)

`DocxWriter.java`, the table-spacer emitter: `SPACER_AUTO_KNEE_TW = Integer.getInteger("p2w.spacerauto", 27)`,
and the spacer paragraph is emitted `w:before = spacerTw - 27`, `w:line = 27`, `w:lineRule="auto"`.
131 of 244 `word/document.xml` moved; 244/244 converted in 4.8 min.

## 3. The full-corpus Google measurement (release p2w-att112-spacerauto-01jan, suffix att112spacer)

All 131 moved documents measured in Google (4 chunks), 244/244 verified on engine b4d08bdae029e243:

    Google clean  46 -> 48
    Google refused 0 -> 0
    LibreOffice clean 80 (unchanged; LO-neutral)

**GAINED clean (2):** `362_price_list_dense` 41/42 -> 42/42, `68_journal_wide_table_spanning`
40/42 -> 42/42.
**LOST clean (0).**
**11 documents gained a check**, 2 of them two checks.

**22 documents lost one check:**

    306_clinical_protocol_synopsis  46 -> 45   59_shape_anchor
    314_tender_rfp_boq              44 -> 43   59_shape_anchor
    322_mutual_fund_factsheet       40 -> 39   59_shape_anchor
    325_demat_holdings_statement    46 -> 45   59_shape_anchor
    326_itr_computation             45 -> 44   59_shape_anchor
    342_packing_list                46 -> 45   59_shape_anchor
    344_customs_declaration         43 -> 42   59_shape_anchor
    374_org_chart                   41 -> 40   59_shape_anchor
    375_attendance_register         44 -> 43   59_shape_anchor
    390_wide_data_appendix          44 -> 43   59_shape_anchor
    393_spectrum_peak_table         46 -> 45   59_shape_anchor
    404_sudoku_grid                 45 -> 44   59_shape_anchor
    boq-tender-bill-of-quantities   45 -> 44   59_shape_anchor
    bus-timetable-station-left-times-right 41 -> 40  46_text_crossing_rule
    gst-invoice-multipage-item-table 44 -> 43  59_shape_anchor
    insurance-policy-schedule       46 -> 45   59_shape_anchor
    price-list-right-aligned-amounts 41 -> 40  47_margins
    purchase-order                  46 -> 45   59_shape_anchor
    script-devanagari-heavy-08      41 -> 40   25_invisible_text
    script-tamil-01                 40 -> 39   25_invisible_text
    table-with-merged-cells         46 -> 45   59_shape_anchor
    two-tables-stacked-with-no-gap  46 -> 45   59_shape_anchor

`regress.py --check`: **REFUSED** — "22 document(s) fail MORE of Google's 42 checks".

## 4. Why it fails, and the shape of the rock

Every loser carries drawings; the two gainers carry 0 and 14. `59_shape_anchor` compares a shape
against the drawn box that encloses it, and the shapes are anchored to flow paragraphs — moving the
text up moves the anchor. The counts:

    gainers  362_price_list_dense 0 drawings, 68_journal_wide_table_spanning 14
    losers   306 95, 314 79, 322 77, 325 74, 326 88, 342 37, 344 58, 374 24, 375 456, 390 400

This is the SAME rock attempts 90 and 99 hit (both lost `59_shape_anchor` on the documents that
carry shapes), reached now from a different construct. The one narrowing that survives the data is
**zero drawings**, which retains `362_price_list_dense` alone — **+1 clean** — and excludes every
loser. Not built: it buys one document for a full build/convert/measure cycle, and the class needs
240.

## 5. What is now known that was not

1. Google charges an **auto** line `(w:line/240) x 2.65 pt`, no floor — measured, five forms.
2. LibreOffice ignores `w:line` under `lineRule=auto` and lays the natural box, **1.35 pt** for the
   `sz=2` spacer paragraph — so an auto declaration can be made LO-neutral exactly.
3. Therefore the 2.65 pt floor of an exact line is escapable, and the spacer can be made to land
   within 0.1 pt of the gap in Google with the page's own sum unchanged.
4. **The offset is not what stops these documents.** `59_shape_anchor` is. A construct that moves
   flow text relative to page-anchored shapes costs a check on every shape-carrying document, and
   22 of the 46 solo-18 documents carry shapes. Any further spacer or flow-arm work on
   `18_displacement` must be scoped to documents with **zero drawings**, or it dies on this rock.

## 6. Two sub-agents this run (both read-only)

* `ATT112-OFFSET-ORIGIN.md` — the offset is a **constant whole-page shift on 26 of the 46**, 10
  accumulate down the page. A model of Google's charge built from the docx declarations reproduces
  the measured dy *gradient* with slope 1.000, R^2 = 1.00 on four documents and R^2 >= 0.90 on 17
  of 42, but not the *level* (Pearson r = 0.30; the residual is not the chain above the first
  table, r = -0.07). The spacer was the largest single term it named.
* `ATT112-CHECK-AUDIT.md` — **the check is sound, the offset is real**: dy is baseline-to-baseline
  (`verify_google.py:277/310`, `:6528/6575`), matching is a distance-ordered 1:1 assignment, the
  tolerance reads the SOURCE span size, and the same .docx rendered by LibreOffice passes on 13 of
  the 46. One named defect at `verify_google.py:6268` (the exact-text pass has no distance ceiling)
  which cannot drive these 46.
