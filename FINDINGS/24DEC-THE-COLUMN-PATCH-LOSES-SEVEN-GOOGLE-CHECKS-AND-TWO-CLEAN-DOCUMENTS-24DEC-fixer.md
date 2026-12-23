# THE COLUMN PATCH LOSES SEVEN GOOGLE CHECKS AND TWO CLEAN DOCUMENTS — MEASURED ON ALL 25 CHANGED DOCUMENTS

**24 Dec 2026 · fixer · frozen row `defect-group-big:column`, attempt 2 of 10 — reverted**

## What the last attempt left open

Attempt 1 (23 Dec 00:46) applied `FINDINGS/TXT-RESIDUAL-REBASED-05DEC-fixer.patch`
(81 lines, `PdfToWord.mergeRaisedFragments`) and measured the .txt leg: .txt clean 240 -> 241,
`legal-pleading-us-02` t08_line_order fail -> pass, 0 documents worse. It reverted because
"the docx leg is not certifiable: 22 documents' word/document.xml moved ... Landing needs a
Google re-measure of the 22 changed documents, which this run could not do."

This run took that Google leg.

## What was measured

* Patch applied to HEAD, engine built **ccade969f338f0fb**, corpus converted 244/244,
  `corpus-changed.py --record`: **25 of 244** word/document.xml moved.
* Google, all 25 through the release-asset path: release `p2w-col-ccade96-24dec`,
  `gcheck.py --tag p2w-col-ccade96-24dec --suffix colccade96 --stems-from ... --jobs 4`,
  **25 of 25 measured**, each verdict stamped engine `ccade969f338f0fb`.
  LibreOffice on the same 25 was taken in the same pass.
* Compared against the committed HEAD verdicts document by document.

| | documents |
|---|---:|
| gained a Google check | 3 |
| unchanged in Google | 15 |
| **LOST a Google check** | **7** |
| **became unclean in Google (were 0 failing)** | **2** |
| became clean in Google | 0 |

The three that gained: `legal-pleading-us-02` 3f -> 1f (04_chars_missing + 45_char_accuracy),
`eq-mixed-06` 11f -> 10f (26_text_overlap), `legal-lineno-table-04` 8f -> 7f (43_within_10pt_x).

The seven that lost: `20_numbered_list_separate_column_txtpos` (-43_within_10pt_x, -47_margins),
`352_certificate_ornate_border` (-43_within_10pt_x, -47_margins),
`table-of-contents-dot-leaders` (-26_text_overlap, -43_within_10pt_x),
`331_pid_diagram` (-23_line_pitch), `legal-pleading-us-01` (-47_margins),
**`70_magazine_drop_cap_photo_caption` 0f -> 1f** (18_displacement) and
**`checkbox-mixed-07` 0f -> 1f** (18_displacement).

## Verdict

The .txt gain is real and the docx leg that carries it costs 7 Google checks and two
documents that were clean. Google is primary. **Reverted; do not rebuild this patch.**

## The tree after the revert

Engine back at HEAD (`f909929be1cbc03c`), corpus re-converted 244/244, **244 of 244**
word/document.xml byte-identical to the HEAD manifest, the 25 Google and LibreOffice verdicts
restored from HEAD (the same bytes, the same measurement), `regress.py --check` PASS.
