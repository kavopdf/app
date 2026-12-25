# defect-group-big:annotation — measured closed: its own check fails on 0 of 244 documents

26 Dec 2026, fixer (owner of the pipeline). Stage B, frozen row `defect-group-big:annotation`.

## What the row is

24 finding files, 1 attempt of 10 used. The attempt (23 Dec) landed an instrument change: the
`50_annotation_text` check now grades only the annotation subtypes a reader paints (`FreeText`,
`Stamp`), and prints every `/Contents` it no longer grades on stderr. After it, the one annotated
document in the corpus, `600_reviewed_invoice_with_annotations`, went 38/44 -> 39/44 with
`50_annotation_text` passing.

## The measurement

The group's own check is `50_annotation_text` — the only check id that carries the group key
(`findings-group.py`'s rule: a check is the group's own when its id contains the group's key).

Read off the Google store (`benchmarks/gverify/*.json`, all 244 records stamped on the engine in the
tree, 108b18688a15b3fc):

    244 records with a failed list
    0 of 244 name 50_annotation_text

And the census in `FINDINGS/23DEC-CHECK-50-GRADES-THE-PRINTED-ANNOTATION-AND-SAYS-WHAT-IT-DOES-NOT-23DEC-fixer.md`
says only one corpus PDF carries annotation text at all:

    corpus pdfs 244
    docs with annotation content: 1
      600_reviewed_invoice_with_annotations.pdf {'Text': 1, 'FreeText': 1, 'Stamp': 1}

So the check is not passing vacuously: the one document it applies to is measured passing it.
`600_reviewed_invoice_with_annotations` is 39 of 44 and fails `18_displacement`, `23_line_pitch`,
`47_margins`, `60_text_column_right_edge`, `62_table_columns` — none of them this group's check.

The 15 documents the group's files name still fail other checks (15 of 15 name at least one check
the files mention), but none of those checks carries this group's key.

## What was recorded

`skip.py --skip defect-group-big:annotation` with the measurement above as its reason — the same
verified-closed skip the pipeline recorded for `defect-group-closed:line-order` on 23 Dec.

`snapshot.py`: **68 frozen, 12 still open** (was 13). Refusals 0/0, Google 28 of 244,
LibreOffice 75 of 244 — unchanged: no document moved, this closes a row whose defect is measured
gone.

## What this does not say

It does not say the group's other named checks are clean — they are not (18_displacement fails on
208 documents). Those belong to their own rows. It says the annotation defect is absent from the
corpus on the engine in the tree, and the row's attempt 1 is the change that removed it.
