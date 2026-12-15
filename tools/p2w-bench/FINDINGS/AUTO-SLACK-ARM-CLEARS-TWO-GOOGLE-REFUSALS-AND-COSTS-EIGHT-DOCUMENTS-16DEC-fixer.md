# THE AUTO-SLACK ARM CLEARS TWO GOOGLE REFUSALS AND COSTS EIGHT DOCUMENTS

**16 Dec 2026 · fixer run 01:51-02:2x IST · engine 7cef7b3b4a2da27c (unchanged; the arm was built,
measured and reverted)**

STAGE A. Measured at the start of this run, not from memory:

    python3 tools/p2w-bench/gverify.py --report | head -4
      244 verified | 13 pass every check offered | 222 fail at least one | 9 refused (page count)
      refused (page count), both gates: google 9 of 244, libreoffice 0 of 244

So the only legal row was `[page-count]`, and the nine were the nine.

---

## 1. The guard that could not fire - measured, not reasoned

`DocxWriter.java:2665` read

```java
if (autoRewrote && googleExtraTwSeen > pageBudgetTw
        && !"0".equals(System.getProperty("p2w.autoSlack", "1"))) {
```

`googleExtraTwSeen` is a sum of per-line excess (`googleLineExcessTw`), and `pageBudgetTw` is the
SHEET HEIGHT. The comparison can only be true on a page carrying about 213 flow lines of excess,
so the arm could never fire on the single-sheet pages it was written for. The arm's own comment
above it says its scope is "a page that lands inside that band", and the inner test already encodes
that exactly (`wantTw = GOOGLE_UNDERCOUNT_TW - autoSlackTw` is positive only when the rewritten
page's slack is below the undercount).

Measured on the tree engine, `300_prescription_rx`, `-Dp2w.debugFlow=1 -Dp2w.debugBudget=1`:

```
BUDGET written=16002 flow=16071 extra=2751 pinned=927 cellGrow=1535 budget=16836
FOOTERGAP grow=1535 gave=0 auto=16664 budget=16836
AUTOSCOPE box=0 cellGrow=1535 total=0
AUTOPAGE exact=16002 google=18753 extra=2751 budget=16836 auto=16664
```

`extra=2751` against a bar of `16836`. The rewrite fires, lands the page at 16664 of 16836 (172
slack), and the arm that exists to close the last 1531 twips of slack never runs.

**This is the hole the 16 Dec finding "the dose that clears a Google refusal is the drift, not a
shave" was describing from the outside.** It is not a dose problem. The arm was dead.

## 2. Opening it - the arm works, and it is a trade

The guard was replaced with the idiom the other two arms in the same method use
(`googleExtraTwSeen > 0`), built, and measured on `300_prescription_rx`:

```
AUTOSLACK slack=172 want=1359 gave=1359
FLOW page=1 flowTw=14712 budgetTw=16836 overTw=-2124 needTw=16071 writtenTw=15305
AUTOPAGE-FINAL spacing=15041
```

The emitted gap went 7754 -> 6395 tw, which is the 1359 the arm asked for and no more.

### 2a. Through Google Docs - all nine refusals, one render each

Rendered with `gpage-local.py --keys` (platform `upload` -> s3key -> Drive -> export PDF -> page
count). Control first: HEAD `300_prescription_rx` = **2 pages**, reproducing the stored refusal.

| document | want | HEAD | arm (`> 0`) | verdict |
|---|---:|---:|---:|---|
| 300_prescription_rx | 1 | 2 | **1** | CLEARED |
| price-list-right-aligned-amounts | 1 | 2 | **1** | CLEARED |
| 330_cad_drawing_sheet | 1 | 2 | 2 | no change |
| eq-matrix-05 | 1 | 2 | 2 | no change |
| itr-computation-with-slab-table | 1 | 2 | 2 | no change |
| script-devanagari-heavy-08 | 1 | 2 | 2 | no change |
| 041122-Account_Opening_Form | 9 | 12 | 14 | **WORSE** |
| Account_Opening_Form_Fillable_filled | 9 | 12 | 14 | **WORSE** |
| Prakashan_Print_Fidelity_Handbook | 10 | 12 | 19 | **WORSE** |

And the position improved, not just the count. `300_prescription_rx`, block y in points against the
source PDF:

| block | source | HEAD (Google) | arm (Google) |
|---|---:|---:|---:|
| Dr. Meera Krishnan | 699.8 | 778.9 (+79.1) | 711.0 (+11.2) |
| MBBS, MD - Reg. KMC/44821/2009 | 711.0 | 790.4 (+79.4) | 722.5 (+11.5) |
| Not valid for medico-legal purposes | 787.0 | page 2 | 798.9 (+11.9) |

Every one-page document is cleared or untouched; every multi-page document gets worse. So the arm
was narrowed to `result.pages.size() == 1` - the writer's own existing boundary for this class of
edit (`foldTopGapIntoMargin`, `DocxWriter.java:3062`: `if (result.pages.size() != 1) return xml;`).

### 2b. With that narrowing - the full corpus, not a sample

The narrowed arm changes **20 of 244** `.docx` (byte-diff of `word/document.xml` against a fresh
HEAD build of the same corpus). The three multi-page refusals are byte-IDENTICAL to HEAD, so they
cannot be worse. Measured share@5 on the LibreOffice leg for all twenty:

| document | HEAD | arm | delta | |
|---|---:|---:|---:|---|
| 302_radiology_report | 0.00 | 6.08 | +6.08 | **WORSE** |
| 330_cad_drawing_sheet | 7.08 | 10.83 | +3.75 | **WORSE** |
| 342_packing_list | 0.27 | 0.58 | +0.31 | **WORSE** |
| 352_certificate_ornate_border | 6.32 | 8.21 | +1.89 | **WORSE** |
| 371_experience_certificate | 0.00 | 2.56 | +2.56 | **WORSE** |
| 374_org_chart | 5.47 | 15.16 | +9.69 | **WORSE** |
| 375_attendance_register | 2.03 | 2.40 | +0.37 | **WORSE** |
| gst-invoice-3line-items | 13.32 | 17.01 | +3.69 | **WORSE** |
| 26_footnote_marker_bottom_note_txtpos | 0.00 | 0.00 | 0.00 | same |
| 300_prescription_rx | 4.76 | 4.76 | 0.00 | same |
| 303_discharge_summary | 0.00 | 0.00 | 0.00 | same |
| 305_vaccination_certificate | 0.75 | 0.75 | 0.00 | same |
| 312_affidavit_stamp_paper | 64.13 | 64.13 | 0.00 | same |
| 315_gazette_notification | 4.23 | 4.23 | 0.00 | same |
| 344_customs_declaration | 2.07 | 2.07 | 0.00 | same |
| 361_product_catalogue_grid | 0.00 | 0.00 | 0.00 | same |
| 391_survey_questionnaire_grid | 17.98 | 17.98 | 0.00 | same |
| price-list-right-aligned-amounts | 2.08 | 2.08 | 0.00 | same |
| purchase-order | 18.44 | 18.44 | 0.00 | same |
| text-held-twice-shadow-text | 56.12 | 56.12 | 0.00 | same |

**Eight documents get worse. `regress.py` refuses it. The arm was reverted.**

## 3. Why it cannot be narrowed further - the discriminator does not exist

Every quantity the engine can see, for all twenty documents the arm touches:

| document | slack | extra | want=gave | LO share@5 |
|---|---:|---:|---:|---|
| 300_prescription_rx | 172 | 2751 | 1359 | same |
| 330_cad_drawing_sheet | 158 | 766 | 1373 | **WORSE** |
| text-held-twice-shadow-text | 214 | 3520 | 1317 | same |
| 302_radiology_report | 290 | 3820 | 1241 | **WORSE** |
| 342_packing_list | 570 | 2732 | 961 | **WORSE** |
| 391_survey_questionnaire_grid | 593 | 2239 | 938 | same |
| 375_attendance_register | 599 | 761 | 932 | **WORSE** |
| 361_product_catalogue_grid | 631 | 5603 | 900 | same |
| price-list-right-aligned-amounts | 649 | 1077 | 882 | same |
| 26_footnote_marker_bottom_note_txtpos | 710 | 4407 | 821 | same |
| 305_vaccination_certificate | 804 | 1786 | 727 | same |
| 312_affidavit_stamp_paper | 821 | 5074 | 710 | same |
| 374_org_chart | 1016 | 1459 | 515 | **WORSE** |
| 303_discharge_summary | 1105 | 3599 | 426 | same |
| gst-invoice-3line-items | 1108 | 2641 | 423 | **WORSE** |
| 352_certificate_ornate_border | 1121 | 2817 | 410 | **WORSE** |
| 371_experience_certificate | 1136 | 3427 | 395 | **WORSE** |
| purchase-order | 1212 | 3429 | 319 | same |
| 344_customs_declaration | 1258 | 1507 | 273 | same |
| 315_gazette_notification | 1495 | 5163 | 36 | same |

The two rows that clear sit at slack 172 and 649. The eight that worsen sit at 158, 290, 570, 599,
1016, 1108, 1121, 1136. **Slack, extra and want all overlap between the two groups.** There is no
threshold, no ratio and no combination of these three that separates them, so no narrowing of this
arm can be both general and safe. The same conclusion was already on record for the FOOTERGAP owed
path (`DocxWriter.java:2570`: "measured 11 Dec on 302_radiology_report, over 384, gave 0, the nudge
cost its LibreOffice share@5 1.75 -> 7.83") - and 302_radiology_report is worse again here, by
+6.08. **Every gap shave costs the LibreOffice leg, and the gate is right to refuse it.**

## 4. The thing this run found that the next run should use

The drift is NOT line pitch, and every arm the repo has tried for two weeks has been a pitch arm.

`300_prescription_rx`, per-block y against the source, Google HEAD:

| text | source y | Google y | delta |
|---|---:|---:|---:|
| SHRIRAM MULTISPECIALITY HOSPITAL | 18.1 | 15.7 | -2.4 |
| Dr. Meera Krishnan, MBBS, MD | 55.2 | 34.3 | -20.9 |
| NAME ANANYA RAO | 90.7 | 69.5 | -21.2 |
| AGE / SEX 34 / F DATE 18-03-2024 | 90.7 | 102.3 | +11.6 |
| ADDRESS Flat 402, Palm Meadows | 113.4 | 133.3 | +19.9 |
| WEIGHT 62 kg Rx | 113.4 | 149.2 | +35.8 |
| # Medicine Strength Dosage Duration | 175.4 | 249.8 | **+74.4** |
| 1 Tab. Augmentin 625 | 192.4 | 267.8 | +75.4 |
| 2 Tab. Paracetamol 650 | 209.4 | 285.8 | +76.4 |
| Dr. Meera Krishnan (signature) | 699.8 | 778.9 | +79.1 |

Read the pitch column: 192.4 -> 209.4 is 17.0 pt in the source and 267.8 -> 285.8 is 18.0 pt in
Google. **The line pitch is right.** The whole +79 pt is introduced ONCE, between the top of the
page and the medicine table header, and from there the page is a rigid translation of the source.

Inside that band:

* the patient-details table is a `tblLayout=fixed` 4-column table, columns 3280 / 1600 / 1800 / 1616
  tw = 164 / 80 / 90 / 81 pt. The source drew `NAME ANANYA RAO`, `AGE / SEX 34 / F DATE
  18-03-2024 UHID ...`, `ADDRESS ...`, `WEIGHT 62 kg Rx` as four single lines. Google lays the
  value row in **two** lines (block 102.3-134.1 = 31.8 pt for one source line of 17.3 pt).
* the gap from the patient block to the medicine table header is 17.2 pt in the source and 61.0 pt
  in Google.
* `w:noWrap` appears **0** times in the document. Nothing stops a cell wrapping.

LibreOffice does the same thing more mildly - it puts the signature at 734.9, +35.1 pt - which is
why LO renders this page at the right count and Google does not, and why LO's share@5 cannot see
this defect (its own render is already 35 pt out, so a 68 pt shave looks like no change).

**So the page-count class on the single-sheet documents is a CELL-WRAPPING class, not a pitch class
and not a shave class.** The fix has to make the cell lay the line the source drew: widen the column
to the drawn text width, or set `w:noWrap` where the source drew one line, or shrink the cell font
to the drawn width. Any of those changes the bytes the same way in both renderers, so it does not
have the trade this arm has.

## 5. What was NOT done, stated plainly

* No patch landed. The engine is back on `7cef7b3b4a2da27c`; `regress.py --check` passes:
  `PASS - nothing got worse in the .docx only, and the table matches this engine.`
* The cell-wrapping fix in §4 was NOT attempted. It needs the column-width or no-wrap construct in
  the table writer, a build, a full-corpus re-measure and the full regression - and the arm above
  had already spent the run's measurement budget. It is the next run's first arm.
* Google refused count is still **9**, LibreOffice **0**. This run lowered nothing.

## 6. What would prove this wrong

1. A Google render of the narrowed arm on any of the eight "WORSE" documents showing its page count
   improve while its LO share@5 rises - that would make it a trade worth arguing, not a defect.
2. A quantity in `DocxWriter` that separates slack 172/649 from slack 158/290/570/599/1016/1108/1121/
   1136 that this run did not look at.
3. A `300_prescription_rx` Google render in which the patient-details value row lays ONE line -
   that would falsify §4 and put the drift back on pitch.
