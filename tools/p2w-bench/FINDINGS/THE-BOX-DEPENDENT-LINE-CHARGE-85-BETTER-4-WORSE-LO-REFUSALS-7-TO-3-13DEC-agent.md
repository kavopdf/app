# THE BOX-DEPENDENT LINE CHARGE IMPROVES 85 DOCUMENTS, TAKES LIBREOFFICE REFUSALS 7 → 3, AND LOSES 4

**13 Dec 2026, fixer slot, engine `a8562a56bb5e7cb3` + the box-charge variant. 163 of 244 documents
change `word/document.xml`; all 244 rendered with `soffice`, 163 scored with
`benchmarks/p2w.py::measure_doc` against `benchmarks/RANKING.csv`. Not landed: 4 documents lose ink
and the gate refuses a trade. Patch `PATCHES/13DEC-BOX-DEPENDENT-LINE-CHARGE-85-BETTER-4-WORSE.patch`,
full table `PATCHES/13DEC-BOX-CHARGE-SCORES.csv`.**

---

## 0. What changed, and why it is not a constant

`googleLineExcessTw(size)` charged `1.18 em − hairline` on every flow line whatever box the line was
written with. Google reads `w:line` as a **multiple** (`L/240`) of the face's line height, so what it
lays is `max((L/240)·r·size, 0.069·size)` and what the writer charged is `(L/240)·size`. The excess
is therefore a function of the **declared box** as much as of the size:

    per line, twips:
      L        = the w:line written on that line
      declared = (L/240)·size          (AUTO_LINE_EM·size when the line is written auto)
      laid     = max((L/240)·1.18·size, 0.069·size)
      charge   = max(0, laid − declared)·20

At 11 pt this is **3 twips on a hairline line** and **40 twips on an auto line**, where the constant
form charged **246 twips for both**. That 80× spread is the whole finding: one constant cannot be
right for a hairline line and for a line declared two lines tall, and the corpus writes both.

The two flow-line call sites (`paragraphXml` at :5461 and `flowParagraph` at :6392) were switched.
The two **table-cell** call sites were deliberately left on the constant form — that is the "flow
only" build below, and it matters, see §3.

## 1. The measurement

    documents whose document.xml changed : 163
    unchanged (|delta| < 0.5)            :  74
    BETTER                               :  85
    WORSE                                :   4

The 15 largest movements:

    BETTER  legal-indian-court-03                    94.04 ->  0.01   (-94.03)
    BETTER  newspaper-2col-fullwidth-headline        89.20 ->  0.42   (-88.78)
    BETTER  script-tamil-01                          75.64 ->  4.26   (-71.38)
    BETTER  product-catalogue-code-left-price-right  70.44 ->  0.47   (-69.97)
    BETTER  78_mixed_english_devanagari_line         68.11 ->  1.73   (-66.38)
    BETTER  legal-pleading-us-02                     64.03 ->  0.04   (-63.99)
    BETTER  312_affidavit_stamp_paper                64.13 ->  1.07   (-63.06)
    BETTER  eq-mixed-06                              70.67 ->  8.25   (-62.42)
    BETTER  77_arabic_rtl_document                   73.70 -> 11.57   (-62.13)
    BETTER  table-of-contents-dot-leaders            63.93 ->  4.97   (-58.96)
    BETTER  eq-display-02                            59.82 ->  2.35   (-57.47)
    BETTER  39_small_caps_letter_spacing             57.37 ->  0.70   (-56.67)
    BETTER  12_stamp_across_page_break               62.76 ->  6.75   (-56.01)
    BETTER  checkbox-mixed-07                        50.91 ->  0.00   (-50.91)
    WORSE   64_newspaper_uneven_columns_ad_boxes      5.67 -> 18.81   (+13.14)
    WORSE   363_warranty_card                         7.63 -> 10.58   (+2.95)
    WORSE   370_offer_letter                          6.14 ->  8.58   (+2.44)
    WORSE   salary-slip-factory-wages                34.21 -> 35.15   (+0.94)

## 2. The Stage A number moves

LibreOffice page counts against the sources, all 244 rendered:

    LibreOffice refusals at HEAD          : 7
    LibreOffice refusals under the variant : 3
    NEW refusals                          : 0

Cleared: `legal-indian-court-03` (3 -> 2), `newspaper-2col-fullwidth-headline` (2 -> 1),
`script-tamil-01` (2 -> 1), `78_mixed_english_devanagari_line` (2 -> 1). Still refused:
`041122-Account_Opening_Form` (9 -> 10), `Account_Opening_Form_Fillable_filled` (9 -> 10),
`newsletter-3col-header-footer` (1 -> 2).

No Google page count was re-measured on this variant except the one below, so the Google refusal
count (16) is unchanged by this run.

## 3. The cell call sites must stay on the constant form — measured, not assumed

The first build switched all four call sites. It scored **119 better / 6 worse**, and one of the six
was `Prakashan_Print_Fidelity_Handbook`, whose LibreOffice page count went **10 -> 11**: a document
that was NOT refused became refused. Measured in Google too (`probe-docx.sh`): **19 pages for 10,
unchanged from HEAD**, and 24 of 47 checks. So the cell charge bought nothing in Google and cost the
LibreOffice leg a refusal, and the cell sites were put back on the constant form, which is the build
measured in §1 and §2.

That is the same lesson the 10 Dec `FOOTER_SHAVE_MIN_TW` comment records from the other side: the
table-row growth is a different mechanism from the line pitch, and `benchmarks/DISP-TABLE.csv`
attributes 75 of 213 rows to `table-row` and not to the line.

## 4. Why it cannot land

`regress.py`'s rule is that a document at or above its 15 Nov baseline keeps that absolute floor and
any rise is refused, and a debt document may not get worse than its last measurement. The 4 documents
above rise, so the gate refuses the commit, and there is no scope in the model that separates them:
under the variant **none of the 4 fires any arm at all** (`debugFlow`, all four documents), while at
HEAD each of them did. The 85 that improve are documents where the arm that fired was doing harm; the
4 are documents where it was doing good, and the writer cannot tell which is which — that is a
per-document measurement and the writer does not have one.

## 5. What the next run should do

The lever is now measured at 85 better / 4 worse with LibreOffice refusals 7 → 3 and no new refusal.
Two things narrow it:

1. Recover the 4 by keeping the constant charge **only on the page** where the box charge would stop
   an arm that is doing good. That needs a discriminator, and the honest one is Google's measured
   growth per document — `benchmarks/gverify/*.json` `displacement.med_dy` — which is not available
   inside the writer. If the engine cannot have it, the gate cannot either, and the alternative is a
   recorded justification for 4 documents against 85, which is a decision to make on the evidence in
   this table and not a patch.
2. `Prakashan_Print_Fidelity_Handbook` (10 source pages, Google renders 19, `share5` 68.53) is the
   document that decides whether the cell charge can ever move: it needs a charge LARGER than the
   constant form, which no box formula produces. It is a table-row mechanism.
