# 26 DEC — the `defect-group-big:field` row: 51_field_values on 3 documents, no lever (sub-agent read, Explore)

Read-only. Question: is there an untried engine lever that clears `51_field_values` on the 3 of 244
documents it fails today - 601_fillable_admission_form (38/42), checkbox-acroform-08 (39/42),
Account_Opening_Form_Fillable_filled (24/47)?

## What the check measures (verify_google.py:1879, predicate :2060-2123)

Per source widget that the page draws: (i) the Google render carries >= 30 % of the source's dark
pixels inside the source's own ink bbox, and (ii) every source word containing a letter appears as a
substring of some render word inside the widget rectangle. It reads the render, not the .docx.

## Answer: no lever

* 601 and checkbox-acroform-08 - the value is in the .docx text and in the render; the page's line
  pitch is wrong (601 source 26.0 pt/line against a 34.6 pt render; checkbox one box lower). That is
  the `w:before` + hairline-exact construct (DocxWriter.java:314-425) whose corpus-wide forms
  (lineRule=auto, autoflow, autoEm) were all measured and refused for losing documents.
* Account_Opening_Form_Fillable_filled - the values are present and fragmented across grid cells
  under 1,585 `w:sz w:val="2"` runs (the 1-pt floor, DocxWriter.java:11129-11132). Both font arms
  were measured and refused (LO refusals 0 -> 2; Google refusals 0 -> 2).
* Nothing is lost to put back: the row's own last finding says the same
  (FINDINGS/26DEC-FIELD-51-FIELD-VALUES-THREE-FAILURES-ARE-DISPLACEMENT-NOT-LOST-VALUES-26DEC-fixer.md).
* Attempts: defect-group-big:field 3/10 (7 left). None of the three documents is one check from
  clean (601 fails 4 checks, checkbox 3, Account 23).
