# 26 DEC — `51_field_values` fails on 3 documents and on none of them is a field value lost: the value is in the render, displaced

26 Dec 2026, fixer (01:55 IST slot). Stage B, frozen row `defect-group-big:field`.
This is a MEASUREMENT (no engine change), taken to find out whether the group's own check can be
cleared by a field-level change. It cannot.

## Why this was measured

`defect-group-big:field` is 3 of 10 attempts. Its own check - the only Google check its finding
files name that carries the group key - is `51_field_values`, and it fails on 3 of the 244 Google
records on the engine in the tree (`108b18688a15b3fc`):

    601_fillable_admission_form              38/42  fail 17_matched_runs, 18_displacement, 23_line_pitch, 51_field_values
    checkbox-acroform-08                     39/42  fail 17_matched_runs, 18_displacement, 51_field_values
    Account_Opening_Form_Fillable_filled     24/47  fail (23 checks incl. 51_field_values)

Three documents is the smallest own-check set of the twelve open frozen rows (next: font 10,
table 15, header-footer 29, colour 34, margin 43, column 56, chars-missing 61). So this row is the
nearest to a measurement-closure of the `annotation` kind - if the check could be made to pass on
those three, `51_field_values` would be 0 of 244.

## What was run

Release `p2w-fieldprobe-26dec` holds the three `.docx` from the corpus build at HEAD
(`/scratch/work/p2w/out`, engine `108b18688a15b3fc`).

    python3 tools/p2w-bench/gcheck.py --tag p2w-fieldprobe-26dec --suffix fp26 \
        --stems "601_fillable_admission_form,Account_Opening_Form_Fillable_filled,checkbox-acroform-08" --jobs 2

    601_fillable_admission_form              GOOGLE 38/42  fail: 17_matched_runs,18_displacement,23_line_pitch,51_field_values
                                             LIBRE  42/42
    checkbox-acroform-08                     GOOGLE 39/42  fail: 17_matched_runs,18_displacement,51_field_values
                                             LIBRE  41/42   LO fail: 14_filled_shapes
    Account_Opening_Form_Fillable_filled     GOOGLE 24/47  fail: (23 checks, 51_field_values among them)
                                             LIBRE  28/47
    measured 3 of 3 (0 not measured, 0 refused-or-failed)

The three verdicts are unchanged from the store (same `passed`/`total`/`failed`), so nothing moved:
the re-measure was for the check's own stderr detail, which the record does not keep.

    verify_google.py <src.pdf> <export.pdf> --docx <docx>

    601_fillable_admission_form
      51_field_values: 2 of 3 answers are not inside their field's rectangle (state=asked):
          category (ink=False text=False); enclosed_1 (ink=False text=True)
    checkbox-acroform-08
      51_field_values: 2 of 6 answers are not inside their field's rectangle (state=asked):
          member_name (ink=False text=False); membership_no (ink=False text=False)
    Account_Opening_Form_Fillable_filled
      51_field_values: 28 of 142 answers are not inside their field's rectangle (state=asked):
          txt_p1_Date (ink=True text=False); txt_p1_Branch_Name (ink=True text=False); ...

## What the detail says when it is read against the two PDFs

**601_fillable_admission_form — the value is in the render, 96.7 pt lower.**
The widget `category` has rect (258.0, 249.0)-(539.0, 264.0) and the source draws `General` at
y 244.9-265.5 inside it. The Google export carries `General` at y **341.6-358.4** - present, and
outside the source rectangle. The page's line pitch is the whole of it: source lines at y
121.4 / 147.4 / 173.4 / 199.4 / 225.4 (pitch **26.0 pt**), render lines at 168.2 / 202.9 / 237.5 /
272.2 / 306.8 (pitch **34.6 pt**). Same on `checkbox-acroform-08`: the render's
`Sundar V. Raghavan` (the `member_name` value) sits at the `membership_no` rect, i.e. one box
lower, and the render's words inside the `member_name` rect are `MEMBER DETAILS` only.

**Why the pitch is 34.6 pt on 601.** Its paragraphs are written
`<w:spacing w:before="509" w:line="11" w:lineRule="exact"/>` - the flow-paragraph "pitch in
`w:before` + hairline in `w:line`" construct of `FINDINGS/20DEC-18DISPLACEMENT-THREE-CLUSTERS-
PARTITION-217-agent.md` cluster 3 (63 documents, med_dy +50.2 pt, co-fails `23_line_pitch` in 34 of
63). The hairline is 0.55 pt; Google does not lay a sub-point exact line as 0.55 pt, it lays a full
line box, and 25.45 + that box is the 34.6 pt the render shows. LibreOffice honours the exact
value, which is why the same document is 42/42 there.

**Account_Opening_Form_Fillable_filled — the values are the 1-pt font defect.** Its `.docx` carries
`w:sz w:val="2"` 1,585 times (the `sizePt`/`size` split of the 041122 pair) and its render splits
and shifts the values (`hsj`, `w`, `862` where the source has `hsjw862`). That is the same
document pair whose two font arms were built and measured on the `defect-group-big:font` row and
REFUSED in both renderers: emission half alone (attempt 2, 25 Dec) takes LO refusals 0 -> 2, hunk 1
alone (attempt 3, 26 Dec) takes Google refusals 0 -> 2 (12 pages against 9).

## Verdict for the row

**`51_field_values` is not a field-value defect on any of its three documents.** All three also
fail `18_displacement`, and in each the value text is present in the render at the wrong place:

* 601 and checkbox-acroform-08: the flow-paragraph hairline construct (cluster 3). The one
  measured fix for that construct is the `w:line="240" w:lineRule="auto"` + top-margin probe
  (`FINDINGS/24DEC-415-EXACT-HAIRLINE-PROBE-SAYS-LINE-AUTO-AND-TOP-MARGIN-24DEC-fixer.md`,
  415_inline_images 41/42 -> 42/42 on one hand-edited .docx), and its corpus-wide forms were
  measured and lost documents: autoEm-120 cost 20 clean documents (24 Dec), autoflow on the 44
  cleared 8 and lost 12 (25 Dec), the pitch-scoped autoflow was inert (25 Dec).
* Account_Opening_Form_Fillable_filled: the 1-pt `w:sz` split, refused in both renderers at every
  dose tried (font row attempts 2 and 3).

So the field row cannot be closed by a field-level change: its own check is downstream of
`18_displacement` (skipped at 10/10) and of the 041122 font defect (refused). The next run should
not spend an attempt looking for a field-value lever - there is no value missing to put back.
The row closes the only way left: its attempt limit (10), or a change to cluster 3 that does not
lose the documents the auto-box arms lost.

## State after this measurement

Engine unchanged at `108b18688a15b3fc`; the three Google and three LibreOffice records were
re-measured at HEAD and carry the same verdicts (`passed`/`total`/`failed` identical), now with
fresh `at` stamps. `gverify.py --report`: 244 verified, 28 pass every check offered, 0 refused
Google, 0 refused LibreOffice; clean on Google 28, clean on LibreOffice 75.
`defect-group-big:field` is 3 of 10 attempts, still open. No attempt was recorded on the row for
this measurement - a measurement is not an attempt.
