# 60_text_column_right_edge — the pending decision, decided: the face rename is a regression

**Run:** fixer, 04 Dec 2026, slot 04:59. **Class:** 60_text_column_right_edge (carry-over decision).
**Question carried in:** *is a face change that gains 11.7 points of share@5px in Google and loses
~8% of width in the LibreOffice proxy a regression at all?* (PENDING-NOW item 1, FINDINGS/FACE-SUBSTITUTION-AND-60-04DEC-fixer.md §4)

**Answer: yes, it is a regression — and not for the LibreOffice reason the previous run expected.**

---

## 1. What was measured

The candidate was built exactly as the previous run specified: `BASE14.put("dejavuserif","Verdana")`
and `BASE14.put("dejavusans","Verdana")` in `DocxWriter.java` (same shape as the Liberation entries),
engine recompiled, every document converted by `ConvertOne` and scored in **Google Docs** through
`probe-docx.sh` (publish to `probe-docx` branch → Drive `google-apps.document` → export PDF →
`verify_google.py`). 11 complete before/after pairs, one before-only.

| document | before | after | share@5px before → after |
|:--|:--|:--|--:|
| 302_radiology_report | 41/42, 60 | 41/42, **53** | 93.02 → 98.42 |
| 313_power_of_attorney | 41/42, 60 | 41/42, **53** | 83.41 → 94.54 |
| 316_contract_with_schedules | 46/47, 60 | 46/47, **53** | 84.35 → 95.41 |
| 321_auditors_report | 41/42, 60 | 41/42, **53** | 83.19 → 95.53 |
| 370_offer_letter | 46/47, 60 | 46/47, **53** | 85.53 → 94.82 |
| 304_package_insert_small_print | **42/42 clean** | 41/42, **53** | 96.82 → 96.82 |
| 315_gazette_notification | **42/42 clean** | 41/42, **53** | 88.00 → 96.73 |
| 334_patent_document | **42/42 clean** | 41/42, **53** | 90.06 → 99.05 |
| 361_product_catalogue_grid | **42/42 clean** | 41/42, **53** | 98.65 → 98.65 |
| 320_balance_sheet_statutory | 46/47, 18 | 45/47, 18 + **53** | 91.08 → 91.27 |
| 390_wide_data_appendix | 44/47, 47/59/66 | 43/47, 47/**53**/59/66 | 98.57 → 98.57 |
| 324_loan_amortisation_schedule | 44/47, 18/27/59 | 43/47, 18/27/**53**/59 | 99.81 → 99.81 |

**Score in Google: 0 documents gain a check, 7 documents lose one.** The five documents the change
was aimed at do not move — the failure changes name from `60_text_column_right_edge` to
`53_embedded_faces`, 41/42 either way.

## 2. Why: check 53 reads the declared name, not the render

`verify_google.py:2171-2172` says it in its own comment: *"The .docx side is NOT grouped - a name is
taken for what it says."* So declaring `Verdana` where the source drew `DejaVu Serif` is a 53 failure
**by construction**, whatever Google then draws.

This was checked against the picture, not only the score. The 150 dpi grayscale pixels of the two
Google exports were hashed: `304`, `361` and `390` are **pixel-identical before and after**, and
`324` differs. Three of the seven regressions therefore lost a check on a render that did not change
by one pixel. That is the proof that the loss is the name comparison, not the drawing.

## 3. What this closes

* **The face-rename family is closed, all of it.** Any rename that improves the Google *render* pays
  check 53, because 53 compares the declared family to the source family. It does not matter which
  family is chosen, or how metric-close it is to DejaVu Serif. The engine cannot emit a name that is
  both truthful to the source and legible to Google, and the score is charged for the name.
* **60 is parked with numbers.** 58 documents fail 60; 5 are blocked by 60 alone; this run confirms
  that the one candidate mechanism costs more than it buys. The class is worth 5 clean documents and
  its remaining route is closed by a check that measures a name.
* **The LibreOffice 8%-width argument was not the deciding one.** It was never measured here — the
  score above is Google, per non-negotiable 1. The change fails on the Google score alone.

## 4. What would prove this wrong

* A document that gains 60 and keeps 53 under the rename. None in 12 measured.
* A 53 whose .docx side is bucketed by reader-family like its source side (`face_bucket` applied to
  the declared name too). That is an instrument change, not an engine change, and it is not this
  class's work — but it is the reason the rename looks attractive and the reason it must not be
  committed. Recorded, not taken.
