# THE MODEL'S GOOGLE OVERRUN IS THE EXACT SHAVE ON ONE PAGE AND A FALSE ALARM ON THE REST

**13 Dec 2026, relay slot 16:19 IST, engine `a8562a56bb5e7cb3`. One arm, measured on the bytes and
through Drive, REVERTED. Google 16 refused and LibreOffice 7 refused, unchanged.**

The arm: when a page's own Google height (`writtenTw + googleExtraTwSeen`) overruns the paper, pay
that overrun out of the band's placement gap - the first top-level `w:before` after the page's last
`</w:tbl>` that can hold the whole of it. This is the "place the band from the paper's bottom, in
Google's flow" rule, and on `300_prescription_rx` it is exactly right. Corpus-wide it is a trade the
gate must refuse, and the numbers below are why.

---

## 1. The number that works, measured by sweeping the real bytes

`300_prescription_rx`: source 1 page, Google 2. Its last table is followed by a Heading3
(`w:before="168"`), then the band's placement gap `w:before="7754"` (387.7 pt), then a 1371 gap.

    debugFlow: exact=16002 google=18753 extra=2751 budget=16836 auto=16664
               FOOTERGAP grow=1535 gave=0        <- the 13 Dec chain gave up NOTHING

Six variants of the built .docx, each its own upload under its own name (`gpage.py`, suffix
`gap1`), band gap reduced by X twips:

    X =  200  400  800 1200 1535 1917
    pages 2    2    2   2    2    1

The page clears at **1917 twips, which is `google - budget` to the twip**, and not at the 1535 the
`cellGrowTw` term owed. So the model already holds the number Google is short by; it simply never
acts on it.

With the arm in the engine (pay `googleTw - pageBudgetTw` out of the band gap, refusing a partial
payment), `300_prescription_rx` renders **1 page in Google** - re-measured through Drive on the
arm's own bytes, suffix `arm1`.

## 2. What the same rule does to the other nine pages it touches

Ten documents change at `word/document.xml` (244 converted, hashed against a HEAD control build).
`share@5` measured same-pod, both legs, `measure1.py`, HEAD and arm:

| document | HEAD share5 | arm share5 | delta |
|---|---:|---:|---:|
| 300_prescription_rx | 4.76 | 4.76 | 0 - Google 2 -> 1 page |
| price-list-right-aligned-amounts | 2.08 | 2.08 | 0 - still 2 pages in Google |
| 301_lab_report_panel | 1.11 | 1.11 | 0 |
| 40_devanagari_shaping_font | 55.65 | 55.65 | 0 |
| mutual-fund-statement | 19.50 | 19.50 | 0 |
| purchase-order | 18.44 | 18.44 | 0 |
| **04_stamp_180deg_upside_down** | 3.28 | **4.83** | **+1.55** |
| **56_table_indented_from_margin** | 12.08 | **14.12** | **+2.04** |
| **gst-invoice-3line-items** | 13.19 | **19.17** | **+5.98** |
| **42_table_coloured_header_alternating_rows** | 0.00 | **0.56** | **+0.56 - a clean document made not clean** |

The HEAD column is not taken from `RANKING.csv` on trust: it was re-measured in this pod with the
same instrument and reproduced the committed row for all four (3.28 / 0.00 / 12.08 / 13.19).

**Four documents worse, one of them clean, for one refusal cleared.** `regress.py --check` refuses
that, correctly. The four that get worse are pages Google ALREADY renders at the source page count:
their `googleOverTw` is 1600-2900 twips and Google does not overflow at all. On those pages the
model's Google estimate is a false alarm, and a shave that trusts it moves the band up 80-145 pt for
nothing.

## 3. The structural discriminator does not exist, so the arm cannot be scoped honestly

The obvious hope was that `300_prescription_rx` is a "band anchored at the foot of the sheet" and the
four regressions are ordinary spacing. Measured on the source PDFs (lowest ink, first page):

    300_prescription_rx      95.3 % of the sheet   39.4 pt from the bottom   <- the win
    04_stamp_180deg          95.9 %                34.3 pt                   <- a regression
    42_table_coloured        95.9 %                34.3 pt                   <- a regression
    56_table_indented        95.9 %                34.3 pt                   <- a regression
    gst-invoice-3line        97.1 %                24.1 pt                   <- a regression

The regressions are MORE foot-anchored than the win. Every other separator that was tried on the ten
changed documents is a fitted threshold with no margin: the overrun / cell-growth ratio is 1.25 on
the win and 1.01-1.10 on the regressions (a 1.15 line would split them with 13 % of margin), and the
gap's share of the sheet is 46 % on the win against 33 % on `gst-invoice` (a 40 % line would split
them with 6 %). A rule whose whole discrimination is a 6 % margin is a rule for one document, and
this repo does not write those.

## 4. What the next attempt on this class should do instead

* **Do not shave by `googleOverTw`.** It is exact where Google overflows and 1600-2900 twips of
  fiction where it does not. The predictor, not the shave, is the defect.
* The predictor can be tested for free before any shave: `-Dp2w.debugFlow` prints
  `exact / google / extra / budget` per page. A rule that fires only when the page's Google height
  overruns is already available and already fires on all five of these pages.
* `300_prescription_rx` is worth exactly one document and its own gap is 46 % of the sheet. If it is
  to be fixed, fix the CONSTRUCT - a band anchored to the paper's bottom is a footer (or a
  bottom-aligned table row), not a 387.7 pt space-before. `PATCHES/10DEC-FOOTER-PART-V5-20-REFUSALS-
  MEASURED-GATE-BLOCKED.patch` is that construct, written against `dfddf5798` and never built on
  this tree; its 20-refusal measurement is from engine `fd52b32025558764` and cannot be cited as a
  number for today's engine.
* The arm's diff is at `/tmp/arm-bandgap-overrun.patch` in this pod and is reproduced in §5 so a
  later run does not have to re-derive it.

## 5. The diff (reverted, kept for the record)

Two pieces: `shaveBandGapBy(pg, wantTw)`, which pays the first top-level `w:before` after the last
`</w:tbl>` that can hold the whole debt (skipping a heading's 168-twip gap, which is what defeated
`shaveBandGap` on `300_prescription_rx`); and, in the page-fit block after the existing shave chain,

```java
int googleOverTw = googleTw - pageBudgetTw;
if (autoTw <= pageBudgetTw && googleOverTw > gaveTw) {
    int moreTw = shaveBandGapBy(pg, googleOverTw - gaveTw);
    gaveTw += moreTw;
    autoTw -= moreTw;
}
```

## 6. A number from this run that was wrong, and how it was caught

A sub-agent measured the 16 refused documents through Drive and reported `041122-Account_Opening_Form`
at 14 pages and `Prakashan_Print_Fidelity_Handbook` at 19, i.e. "the store's 12 and 13 are stale and
the brief is three to six pages optimistic". Re-rendered in this run from the tree's own build
(`gpage.py`, suffix `relay1`, HEAD bytes): **12 and 13**. The store was right and the sub-agent was
wrong, and the only thing that separated them was re-running the measurement on bytes this run built
itself. Two of the three documents it flagged would have been "corrected" into a false number.

## 7. Two more attempts on the same chain, both reverted, one with a lead in it

**Attempt 2 - `shaveBandGap` pays the first gap that can HOLD the debt, not the first gap it meets.**
2 of 244 change (`300_prescription_rx`, `301_lab_report_panel`), LO `share5` identical on both
(4.76, 1.11), and the sweep in §1 already read 2 Google pages at the 1535 twips this pays: **0
refusals cleared**, a byte change with no number behind it. Reverted.

**Attempt 3 - `shaveLastGap` takes the last `w:before` that HOLDS something, not the last one in the
string.** On `300_prescription_rx` the page's last `w:before` is a trailing `0`, which is why the
landed chain gave up nothing there. 11 of 244 change, 5 of them refused documents:

    Google (gpage.py, suffix a3)   300_rx 2   bus-timetable 2   newsletter 2
                                   price-list-right 2   Prakashan 13 -> 12   -> 0 refusals cleared
    LibreOffice share5, same pod   newsletter        90.37 ->  7.02   better by 83
                                   property-tax-receipt 32.49 -> 4.95 better by 27
                                   admit-card        31.93 -> 12.66  better by 19
                                   80_gstin_pan_cin_ifsc_table 5.41 -> 12.99  worse
                                   Prakashan         68.53 -> 68.95  worse
                                   350_question_paper 58.96 -> 59.07 worse

Reverted: it clears no Google refusal and costs three documents. **But the LO payoff on three
documents is the largest single movement this class has produced**, and it says the trailing-zero
read in `shaveLastGap` is a real defect, not a scoping choice. A future arm should take the fix and
scope it away from the three it damages - `80_gstin` (12.99) is the one to study first, because its
HEAD 5.41 means the gap it finds is not the foot's.

**Attempt 4 - the foot-band guard, and why a position test cannot be built out of the XML's own
sum.** The natural way to keep attempt 3's trailing-zero fix away from `80_gstin` is to pay only a
gap whose paragraph lands in the foot band (0.90 of the sheet, the same test `inFootBand` uses):
`spacingTw(prefix) + gap >= 0.90 * pageBudget`. Measured: **0 of 244 documents change** - and the
guard also blocks the four wins the landed 13 Dec arm is built on. The reason is the same defect the
whole class is about: `spacingTw()` over the page's prefix is the writer's own flow sum, and that sum
cannot see a table's real row height, so no paying gap ever reads as landing in the band. **A
position test computed from a sum that is wrong about position cannot work.** The next run needs a
position measured from the source page (`ctx.footBottomPt`, which the V5 footer patch already
records in `recordBaseline`) or not at all.
