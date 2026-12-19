# 66 PERCENT OF THE PENDING LIST IS ONE COMMIT'S DEBT: `e46dc8b21` COST 114 DOCUMENTS AND GAINED 3

**19 Dec 2026, fixer slot. Read from git, not from memory: `benchmarks/RANKING.csv` at
`e46dc8b21^` against `e46dc8b21` (`p2w fixer 10dec 06:1x: the page-count lever LANDS - 7 of 8
documents stop being refused in Google`). Nothing was changed; this is a measurement of history.**

---

## 1. The number

    243 documents ranked on both sides of the commit

    WORSE     : 114     median damage +13.79 share@5     total share@5 added: 2712.5
    BETTER    :   3     363_warranty_card 10.58 -> 7.63, 330_cad_drawing_sheet 7.63 -> 7.08,
                        price-list-right-aligned-amounts 2.72 -> 2.08
    UNCHANGED : 126

The ten largest losses, all in one commit:

    legal-indian-court-03                       0.01 ->  94.04
    newsletter-3col-header-footer               0.05 ->  90.37
    newspaper-2col-fullwidth-headline           0.42 ->  89.20
    script-tamil-01                             4.26 ->  75.64
    product-catalogue-code-left-price-right     0.47 ->  70.44
    77_arabic_rtl_document                     11.57 ->  79.59
    78_mixed_english_devanagari_line            1.73 ->  68.11
    legal-pleading-us-02                        0.04 ->  64.03
    itr-computation-with-slab-table            17.08 ->  80.81
    312_affidavit_stamp_paper                   1.07 ->  64.13

That commit is the landing of the 1.18 em line charge (`GOOGLE_LINE_EM`, introduced in
`e3d0ac784`). It bought the page-count lever: 7 of 8 refused documents stopped being refused in
Google. It paid for that with 114 documents on the LibreOffice measurement.

## 2. What it means for the pending list

`pending.py` today holds **195 rows**. Cross-referenced against the 114 documents this commit made
worse:

    regression rows (89 of the 195) on a document this commit worsened : 59   (66 percent)
    ALL 195 rows on a document this commit worsened                   : 69   (35 percent)

Rows 1 through 6 of the pending list - `eq-fraction-03`, `gst-invoice-multipage-item-table`,
`59_landscape_mixed_portrait`, `mutual-fund-statement`, `payslip-label-left-amount-right`,
`06_rect_paid_stamp_red_transparent` - are **all** in that set.

So the head of the queue is not 89 independent document defects. It is one construct's price, and
working the rows one document at a time is the long way round: a document fixed by a local rule is
still paying the charge, and the next document inherits the same debt.

## 3. What does NOT follow

* **It is not a revert.** The commit bought 7 of 8 Google refusals. `fa45d2bad` is the standing
  example of why a wholesale revert is refused by this pipeline, and the same applies here: putting
  the charge back to nothing puts 114 documents back into the state that produced them, and
  `THE-1-18EM-LINE-CHARGE-IS-NOT-ONE-NUMBER-37-BETTER-8-WORSE-13DEC-agent.md` measured the removal
  itself at 37 better / 8 worse. 8 worse is not landable under §4d either.
* **It is not a scoping exercise either.** Measured this run in
  `THE-1-18EM-CHARGE-CANNOT-BE-SCOPED-ON-A-PAGE-PROPERTY-3-ARMS-MEASURED-19DEC-agent.md`: three
  page-property scopes were built, converted over all 244 and scored, and all three are trades.
  Table growth does not separate the two populations (the six documents attempt 1 broke carry pinned
  growth of 0-888 twips) and the charge/written ratio does not either
  (`newsletter-3col-header-footer` is 1.18 and needs the charge; `eq-fraction-03` is 1.06 and does
  not).

## 4. What the next run should do instead of row 1

The discriminator has to be **Google's own vertical growth on the page**, which the pipeline already
measures for all 244 documents: `benchmarks/gverify/*.json` carries `displacement.med_dy` and
`worst_dy` per document - the real number of points Google's render grew against the source. The
charge is a guess at exactly that quantity.

The engine cannot read the store, so the work is one of:

1. **Fit a per-face charge** and validate it against `med_dy` across all 244 before it is built. The
   per-face ratios are already measured (12 Dec: NotoSerifDevanagari 1.5550, NotoSansTelugu 1.3520,
   NotoSans 1.3620, NotoSansDevanagari 1.3040, NotoSansTamil 1.2400, Arial 1.1500, and the two
   substitutions Google makes: NotoSerif -> ArialMT 1.200, CMR10 -> OldStandardTT 1.236). A
   name-keyed table was warned against on 17 Dec for the deva/telugu *line-count* deficit; that
   warning is about the deficit being in LINES, and this use is the box ratio itself. **Untested -
   check it against `med_dy` first, on paper, for all 244, and only build it if the fitted charge
   predicts `med_dy` better than 1.18 em on the 114.**
2. **Find an engine-computable quantity that correlates with `med_dy`** - the page's own pitch against
   the size of the type is the obvious candidate, since `eq-fraction-03` is 8-10.9 pt math on a page
   that draws a full pitch per line while `newsletter-3col-header-footer` is 11 pt body text.

Either way the test is the same one this run used: build, convert all 244, score both legs, and
refuse anything that worsens one document.

## 5. Why this is recorded rather than acted on

The engine change that would follow from §4 is a charge model, not a document fix, and it needs the
`med_dy` fit to be done before a build - which is analysis, not a build. Landing a fourth guess at
the constant in one run, with three already refuted, would be the trade §4d forbids.

## 6. Addendum, measured: the charge is ~30x Google's real growth, and `med_dy` sees the two populations

`benchmarks/gverify/*.json` carries `displacement.med_dy` / `worst_dy` for all 244 documents - the
points Google's render actually moved against the source. Split by the 114 documents `e46dc8b21`
worsened:

    population                        med_dy median   mean   worst_dy median
    the 114 the charge worsened              6.25     4.52        47.50
    the other 130                           15.40    34.19        52.50

Two things follow, and both are quantitative rather than arguments:

1. **The scale is wrong by an order of magnitude.** The charge is **12.3 pt per LINE** (246 twips at
   11 pt type) - 430 pt over a 35-line page. Google's real page growth, median, is **6.25 pt on the
   population the charge hurts** and 15.40 pt on the population it serves. A per-line charge cannot
   model a per-page quantity.
2. **`med_dy` does see the split** - the population that got worse is the low-growth one, 6.25 against
   15.40, which is the direction the argument needs: the charge was being applied where Google did
   not grow. The overlap is real, so `med_dy` alone is a discriminator with a rate, not a clean cut;
   any fitted charge must be validated document by document over all 244 before it is built.
