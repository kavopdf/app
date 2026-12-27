# 27 DEC — `defect-group-big:field` (3/10): no lever left, the row is attempt-limit work

Read-only audit. No engine rebuild, no corpus conversion, no Google re-measure: every number is read
from `benchmarks/gverify/*.json` (records stamped 27 Dec) and `ATTEMPTS.json`.

## What the group still fails

The only Google check id carrying the key `field` is `51_field_values`, failing on 3 of 244:

| document | score | fails |
|---|---:|---|
| Account_Opening_Form_Fillable_filled | 24/47 | 23 checks incl. 51_field_values |
| 601_fillable_admission_form | 38/42 | 17_matched_runs, 18_displacement, 23_line_pitch, 51_field_values |
| checkbox-acroform-08 | 39/42 | 17_matched_runs, 18_displacement, 51_field_values |

Of the 31 documents the group's 41 files name, 26 exist in the store and 26 of 26 fail
`18_displacement` (then 23_line_pitch 10, 59_shape_anchor 7, 04_chars_missing 5, 47_margins 5).

## Mechanism, and why nothing is untried

Engine emits the value, the renderer mislays it: `DocxWriter.java:349-370` writes flow lines as
`w:before=pitch` + `w:line=hairline(11 tw)` with `w:lineRule="exact"`, which Google Docs does not
implement (`DocxWriter.java:247-263`, `374-417`) — render pitch 34.6 pt against source 26.0 pt.
`Account_Opening_Form_Fillable_filled` is the 1-pt `w:sz w:val="2"` split (`DocxWriter.java:1551-1566`).

Both halves of the class fix are already measured and refused: autoflow (`p2w.lineRule=autoflow`,
25 Dec: 8 clean gained, 12 lost a check), first-line ink ascent (attempt 6, refuted), `autoEm=1.20`
(20 clean lost), `autoEmFace` (5 refusals), 1.18-em line box (LO-refuted), pitch-scoped autoflow
(inert). All 6 group patches are spent: 4 already in the tree, `TXT-P4-INSTRUMENT` is a
`verify_txt.py` instrument, `TXT-P3-JUSTIFIED` was attempt 3 (reverted 26 Dec: 20 Google checks lost,
checkbox-mixed-07 42 -> 40).

**Verdict: no lever. Attempt 4 is attempt-limit work.**
