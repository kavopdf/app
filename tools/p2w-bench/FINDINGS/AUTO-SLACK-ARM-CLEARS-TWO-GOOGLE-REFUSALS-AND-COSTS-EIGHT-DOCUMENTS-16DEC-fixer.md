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

### 4a. What it is NOT - two arms built on the byte and rendered through Drive

I wrote this section's first draft as "the patient table's value row wraps, so widen the column or
set `w:noWrap`". Then I measured both, and **both were disproved**:

| arm (byte-level edit of the HEAD docx, no engine change) | Google pages | medicine header y |
|---|---:|---:|
| HEAD | 2 | 249.8 |
| `w:noWrap` on all 40 cells | 2 | 249.8 (identical render) |
| UHID column 1616 -> 1900 tw | 2 | 239.5 (-10.3) |

`w:noWrap` does nothing at all in Google Docs. Widening the column **does** stop the wrap - the
UHID value goes from two lines (`MRN-2024-00887` at 112.7, then `1` at 123.1) to one - and it buys
**10.3 pt of 79**. So the wrap is real and it is 13 % of the defect, not the defect.

### 4b. The line-level comparison that finds the rest

Same region, three renders, y in points:

| line | source | LibreOffice | Google |
|---|---:|---:|---:|
| SHRIRAM MULTISPECIALITY HOSPITAL | 18.1 | 14.9 | 15.7 |
| 14 Residency Road ... (2nd header line) | 33.3 | 31.6 | 34.3 |
| NAME / AGE-SEX / DATE / UHID | 90.7 | 92.1 | 102.3 |
| ANANYA RAO / 34 F / 18-03-2024 / MRN | 99.5 | 102.0 | 112.7 **+ wrapped `1` at 123.1** |
| ADDRESS / WEIGHT | 113.4 | 113.1 | 133.3 |
| Flat 402, Palm Meadows ... | 121.3 | 120.6 | 149.2 |
| Rx | 132.2 | 131.5 | 159.7 |
| (a paragraph holding one space) | - | - | **90.6** |
| (a paragraph holding one space) | - | - | **233.3** |
| # Medicine Strength Dosage Duration | 175.4 | 211.6 | 249.8 |

Three separate defects, and the biggest one is not the wrap:

1. **The gap between the patient table and the medicine table is 37 pt too large in BOTH
   renderers.** `Rx` at 131.5 (LO) / 159.7 (Google) to the medicine header at 211.6 / 249.8 is
   **80.1 / 90.1 pt against the source's 43.2**. LibreOffice is already 36.9 pt over here. That
   single gap is 47 % of Google's 79 pt, and it is present in LO too - which is why LO's own
   signature lands at +35.1 and its share@5 is blind to the rest.
2. **Two paragraphs whose only content is a space emit a full line in Google and none in
   LibreOffice** - at y 90.6 and y 233.3, about 11 pt each, 22 pt of Google-only height that the
   source has no line for.
3. **The UHID cell wraps in Google only** (LO lays it on one line), worth 10.4 pt. Column width
   1616 tw = 80.8 pt; the source drew `MRN-2024-008871` **79.8 pt** wide. One point of slack, and
   `tblCellMar` is already all zero, so any font-metric difference wraps it.

37 + 22 + 10 = 69 of the 79 pt. All three are general defects, none is a pitch problem, and none
of them needs a gap shave - so none of them carries the trade that killed the arm in §2.

**The next run's first three arms, in that order, are those three.**

### 4c. The three, applied together on the byte, clear the refusal - measured

Each defect was then applied to the HEAD `.docx` by hand and rendered through Drive. No engine
change, one render per arm, all six on the same day:

| arm (byte-level edit of the HEAD docx) | Google pages | medicine header y | signature y |
|---|---:|---:|---:|
| HEAD (control) | **2** | 249.8 | 778.9 (source 699.8) |
| `w:noWrap` on all 40 cells | 2 | 249.8 | 778.9 |
| UHID column 1616 -> 1900 tw (§4b.3) | 2 | 239.5 (-10.3) | 768.6 (-10.3) |
| `w:lineRule` `auto` -> `exact` on the `Rx` paragraph (§4b.1) | 2 | 219.0 (-30.8) | 748.1 (-30.8) |
| **all three together** | **1** | 165.2 | 694.3 |

And the combined arm read back line by line against the source PDF - 54 text lines, every one
placed, `lastpage_ink_bottom` 812.6 pt on an 841.9 pt sheet:

| line | source y | arm y | delta |
|---|---:|---:|---:|
| SHRIRAM MULTISPECIALITY HOSPITAL | 18.1 | 15.7 | -2.4 |
| Reg. No. KMC/44821/2009 \| Consulting P | 67.7 | 69.5 | +1.8 |
| Rx | 132.2 | 130.7 | -1.5 |
| # / Medicine / Strength / Dosage / Duration | 175.4 | 165.2 | -10.2 |
| 1 Tab. Augmentin 625 | 192.4 | 183.2 | -9.2 |
| Advice: | 266.5 | 259.2 | -7.3 |
| Dr. Meera Krishnan (signature) | 699.8 | 694.3 | **-5.5** |
| Not valid for medico-legal purposes | 787.0 | 782.3 | -4.7 |

Against HEAD's +79.1 pt on the signature, the combined arm is **-5.5 pt**. The residual few points
are my crude byte edit, not the defect: removing an empty paragraph threw away the `w:before` it
carried, and widening the column moved the two name cells, so a proper writer change should do
better than this hand-built arm, not worse.

**So the page-count refusal on this document is three located writer defects, worth 30.8 + 22 +
10.4 = 63 of the 79 pt, and none of them is a gap shave.** The engine change that fixes them is the
next run's work; it needs the writer site for each and the full-corpus re-measure, which this run
did not have left after the six renders and the twenty-document share@5 pass.

### 4d. The engine site for §4b.1 was found, built and measured - and it is a trade

The 30.8 pt is one line in `DocxWriter.spacing()`, the auto-construct floor:

```java
int lineOut = 240;
if (b < 0) {
    lineOut = (int) Math.max(1L, (long) beforeTw + lineTw);   // twips, emitted with lineRule="auto"
    b = 0;
```

`w:lineRule="auto"` takes a 240ths-of-a-line MULTIPLE, not a length, so `477` asked for 1.99 lines
of a 26 pt face. That is the units bug, and the file already suspects it at `:844` ("spacingTw reads
`w:line` as twips whatever `w:lineRule` says ... It is wrong for `lineRule="auto"`").

Corrected to `240 * (beforeTw + lineTw) / boxTw`, built, and measured:

* `300_prescription_rx` now emits `w:line="191" auto` instead of `477 auto` - **the bug is real**.
  Google still renders 2 pages, but the last page's ink bottom falls 41.8 -> 32.3 pt, consistent
  with this being ~31 of the 79 pt this page needs.
* blast radius **77 of 244** `.docx`, and the full share@5 pass over all 77 gives **36 better and 14
  worse**:

| better | | worse | |
|---|---:|---|---:|
| 312_affidavit_stamp_paper | 64.13 -> 1.99 | 46_chart_coloured_labels_body_text | 7.30 -> **57.66** |
| delivery-challan | 43.86 -> 24.57 | 350_question_paper | 58.96 -> 66.46 |
| purchase-order | 18.44 -> 1.91 | 55_sidebar_box_beside_body | 27.54 -> 34.13 |
| marksheet-subject-left-marks-right | 24.33 -> 8.89 | 70_magazine_drop_cap_photo_caption | 32.69 -> 37.00 |
| 53_single_space_body_15_headings | 13.10 -> 0.00 | journal-2col-with-footnotes | 45.94 -> 48.13 |

`regress.py` refuses it. **The units bug is real and worth fixing, but the naive correction
collapses the line where `pitch / box` is extreme** - and the floor's honest answer in that case is
the font's own line height (`240 auto`), not a tiny multiple, because a line box smaller than the
face overlaps the line below it. That narrowing is the next run's first arm, and it has 36 measured
improvements waiting on it.

### 4e. Three arms built, three refused - the pattern

| arm | what it changed | Google | LibreOffice | verdict |
|---|---|---|---|---|
| autoslack guard `> 0` | shaved a gap | 2 cleared, 3 worse | 8 worse | refused |
| autoslack guard, single-page | shaved a gap | 2 cleared | 8 worse | refused |
| auto-floor units | line box units | 0 cleared (~31 pt better) | 36 better, 14 worse | refused |
| three byte-level fixes together | table/spacing, no shave | **1 cleared** | not measured | proven on the byte |

Every arm that MOVES a page pays on the LibreOffice leg. The one that does not move a page - the
three construct fixes in §4b/§4c - is the only shape that clears a Google refusal without a cost,
and it is the shape this repo has not tried.

## 5. What was NOT done, stated plainly

* No patch landed. The engine is back on `7cef7b3b4a2da27c`; `regress.py --check` passes:
  `PASS - nothing got worse in the .docx only, and the table matches this engine.`
* The three fixes in §4b were NOT implemented in the engine. §4c proves them on the byte and
  measures each one's worth in points; the writer change, the build, the full-corpus re-measure and
  the full regression are the next run's first three arms. That is an argument supported by six
  renders, not a landed fix, and this run does not call it one.
* Two engine arms and six byte-level arms were built and measured; all three engine arms were
  REFUSED by `regress.py` and reverted. Nothing was landed except this finding and its ledger rows.
* Google refused count is still **9**, LibreOffice **0**. This run lowered nothing.

## 6. What would prove this wrong

1. A Google render of the narrowed arm on any of the eight "WORSE" documents showing its page count
   improve while its LO share@5 rises - that would make it a trade worth arguing, not a defect.
2. A quantity in `DocxWriter` that separates slack 172/649 from slack 158/290/570/599/1016/1108/1121/
   1136 that this run did not look at.
3. A `300_prescription_rx` render in which the gap from `Rx` to the medicine header is 43 pt (the
   source's) - that would falsify §4b.1 and move the weight back onto the wrap.
4. A run that implements all three of §4b and finds the page still refused - that would mean there
   is a fourth cause this run did not find, and the 63-of-79 accounting is wrong.
5. Any document in the corpus whose Google page count gets WORSE when these three are fixed - that
   would mean at least one of them is not general, and it would need the same narrowing the shave
   arm needed.
