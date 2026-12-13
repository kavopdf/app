# THE 1.18 em LINE CHARGE IS NOT ONE NUMBER: REMOVING IT IMPROVES 37 DOCUMENTS AND WORSENS 8

**13 Dec 2026, fixer slot, engine `a8562a56bb5e7cb3` + the `-Dp2w.gxfloor=1` variant. 125 of 244
documents change `word/document.xml` under the variant; all 125 were rendered with `soffice` and
scored with `benchmarks/p2w.py::measure_doc` against the committed `benchmarks/RANKING.csv`.
Nothing landed: 8 documents get worse and the gate refuses a trade. The full table is
`PATCHES/13DEC-GXFLOOR-SCORES.csv` and the patch is
`PATCHES/13DEC-GXFLOOR-CHARGE-37-BETTER-8-WORSE.patch`.**

---

## 0. What was wrong with the charge

`googleLineExcessTw(size)` charges `(1.18*size - hairline) * 20` twips per flow line: **246 twips
(12.3 pt) on 11 pt type**. It is the trigger of every page-count arm in `DocxWriter` — BODYGAP,
EVENSHAVE, the pinned-cell rewrite, the auto page rewrite. It is ~100x too big on one document and
1.7x too big on another, which is the whole finding.

Two store verdicts say Google does not lay that:

| document | Google verdict | model's charge on its page |
|:--|:--|--:|
| `54_two_column_body_full_width_header_footer` | 42/42 pass, `med_dy` -2.2, `worst_dy` 2.5 | 5365 tw = 268 pt |
| `300_prescription_rx` | refused 2 pages for 1 | 2751 tw = 138 pt; Google's measured growth on it is 82 pt |

## 1. The variant

The 1.18 em is the FACE's line ratio, and the face is a substitute the writer cannot name. What is
left when it is taken away is Google's documented FLOOR: it lays at least 0.069 em of the run.
`hairlinePt()` already clamps the declared box to that floor up to 9.4 pt of type; above it the
declaration is below the floor and the difference is `0.069*size - 0.6485` pt a line — **0.11 pt on
11 pt type, 3.9 pt over a 35-line page**, which is the size of the residual the two documents above
actually show.

    -Dp2w.gxfloor=1  ->  googleLineExcessTw() = max(0, 0.069*size - hairlinePt(size))

The variant only changes the model's arithmetic; no construct is written differently.

## 2. The measurement

125 of 244 documents emit different `word/document.xml`. All 244 were rendered
(`soffice --headless`, one batch) and the 125 scored:

    unchanged (|delta| < 0.5) : 80
    BETTER                    : 37
    WORSE                     :  8

The 15 largest movements:

    BETTER  script-tamil-01                        75.64 ->  4.26   (-71.38)
    BETTER  78_mixed_english_devanagari_line       68.11 ->  1.73   (-66.38)
    BETTER  eq-mixed-06                            70.67 ->  8.25   (-62.42)
    BETTER  77_arabic_rtl_document                 73.70 -> 11.57   (-62.13)
    BETTER  eq-display-02                          59.82 ->  2.35   (-57.47)
    BETTER  eq-fraction-03                         57.10 ->  2.75   (-54.35)
    BETTER  checkbox-mixed-07                      50.91 ->  0.00   (-50.91)
    BETTER  eq-integral-04                         58.77 -> 10.52   (-48.25)
    BETTER  checkbox-ticked-06                     34.88 ->  1.02   (-33.86)
    BETTER  electricity-bill                       28.83 ->  6.32   (-22.51)
    BETTER  391_survey_questionnaire_grid          17.98 ->  0.11   (-17.87)
    BETTER  59_landscape_mixed_portrait            14.67 ->  0.01   (-14.66)
    WORSE   purchase-order                         18.44 -> 51.42   (+32.98)
    WORSE   form16-part-b                           3.74 -> 33.85   (+30.11)
    WORSE   gst-invoice-3line-items                13.19 -> 26.74   (+13.55)
    WORSE   invoice-line-items-qty-rate-amount     11.52 -> 24.33   (+12.81)
    WORSE   374_org_chart                           5.47 -> 15.51   (+10.04)

Page counts on the LibreOffice leg, all 125: unchanged from HEAD except that every document keeps
the page count it had. `300_prescription_rx` stays 1 page, `59_landscape_mixed_portrait` stays 2.

## 3. The two populations are the same trade the 10 Dec measurement recorded

The 8 that get worse are exactly the documents the 1.18 em charge was LANDED for. From the
`FOOTER_SHAVE_MIN_TW` comment: *"purchase-order 51.42 -> 18.44 at 1872, boq 31.51 -> 2.01 at 4056,
balance-sheet-and-profit-loss 22.60 -> 2.79 at 4000"*. `purchase-order` is now 18.44 -> 51.42: the
variant gives that gain back exactly, because with the charge gone the footer shave that produced it
never fires.

The 37 that get better are the opposite population: documents whose pages were being shaved or
rewritten by a 246-twip-a-line debt that Google does not owe them. `77_arabic_rtl_document` is the
document the EVENSHAVE arm was written for, and it improves 62 points when the arm stops firing.

So the charge is not one number: it is right on 8 documents and wrong on 37, and the difference is
the substitute face's own line ratio — 1.30 for Devanagari, 1.73 for the Arabic Naskh face
(measured 12 Dec), about 1.0 for the Latin faces the 8 are set in. A single constant cannot be both,
which is why this is a finding and not a patch.

## 4. What the next run should do

The discriminator has to be measured per document, and the pipeline already holds the measurement:
`benchmarks/gverify/*.json` carries `displacement.med_dy` / `worst_dy` for all 244 Google renders,
which is Google's real vertical growth on the page. Fit the charge to that instead of assuming
1.18 em, then re-run this exact comparison — the harness is
`PATCHES/13DEC-GXFLOOR-SCORES.csv` plus `score3.py`'s method (pre-render all 244 once with
`soffice --outdir`, then patch `p2w.conv` to return the pre-rendered path; that is what makes a
125-document before/after fit in one call).

If a per-face charge cannot be derived, the fallback that is strictly better than HEAD is the floor
charge plus a gate on the 8: the footer-shave arms may keep the 1.18 em debt ONLY on pages where the
floor charge would not clear the overrun at all. That is not proven yet and this run did not build
it.

## 5. The LibreOffice refusal count moves, and the 8 are not separable by which arm fires

All 244 documents were rendered under the variant and their page counts compared with their
sources:

    LibreOffice refusals at HEAD      : 7
    LibreOffice refusals under the variant : 5

Two clear and none added: `script-tamil-01` 2 -> 1 and `78_mixed_english_devanagari_line` 2 -> 1,
both share5 down by 66-71 points. Still refused under the variant:
`Account_Opening_Form_Fillable_filled`, `legal-indian-court-03`, `041122-Account_Opening_Form`,
`newspaper-2col-fullwidth-headline`, `newsletter-3col-header-footer`.

So the variant is a real Stage A lever on the secondary gate (LibreOffice 7 -> 5) and a real
improvement on 37 documents, and it still cannot land because 8 documents lose ink.

The 8 are NOT separable by which arm they depend on. `debugFlow` on HEAD, per document:

    WORSE  purchase-order                      FOOTERGAP grow=1872 gave=1872 + AUTOPAGE
    WORSE  form16-part-b                       FOOTERGAP grow=2560 + AUTOPAGE
    WORSE  gst-invoice-3line-items             FOOTERGAP grow=1971 gave=1398 + AUTOPAGE
    WORSE  invoice-line-items-qty-rate-amount   FOOTERGAP grow=2028 gave=2028 + AUTOPAGE
    WORSE  374_org_chart                       AUTOPAGE only (extra=1459)
    WORSE  370_offer_letter                    AUTOPAGE only (extra=4585)
    BETTER electricity-bill                    FOOTERGAP grow=3700 gave=3700 + AUTOPAGE
    BETTER 360_restaurant_menu                 FOOTERGAP grow=2336 gave=2336 + AUTOPAGE
    BETTER mutual-fund-statement               FOOTERGAP grow=3087 gave=3087 + AUTOPAGE
    BETTER 391_survey_questionnaire_grid       AUTOPAGE only (extra=2239)
    BETTER checkbox-ticked-06                  AUTOPAGE only (extra=6237)

Both arms appear on both sides, and both arms appear on both sides with and without a full payment.
So "keep 1.18 em for the shave and the floor for the rewrite" does not separate them either - that
was the next hypothesis and this table refutes it before it was built.
