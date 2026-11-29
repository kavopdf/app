# The residual 8, measured in Google at HEAD — 7 of 8 really fail, 1 is clean

**29 Nov 2026, 23:45 IST. Relay run.** The open question this closes, quoted from
`FINDINGS/DOCS-ROOT-CAUSES-24NOV.md`:

> For the 8 residual documents, whether the check fails them on the tolerance clause or on `if not ds`
> needs one `verify_google.py --json` per document with the Google side available.

The Google side was not available to that investigation. It is available now: `probe-docx.sh` (committed
29 Nov) takes a locally built `.docx` to Drive through a public probe branch, converts it to a Google
Doc, exports the PDF and runs `verify_google.py` on it — no `s3key`, no `upload` tool. **This run ran it
eight times, end to end, from this sandbox.** Each document took 13-28 s; the whole set took under three
minutes.

## What was measured

Engine at HEAD (`engine fingerprint 94a1bbbf417eb7d0`), every `.docx` converted by this run with
`ConvertOne` on this engine, every render produced by Google Docs.

| document | Google | failing checks | 18_displacement med_dy / worst_dy (pt) |
|---|---:|---|---|
| `31_times_body_arial_headings` | **42/42 PASS** | — | 0.9 / 2.1 |
| `601_fillable_admission_form` | 37/42 | 04_chars_missing, 18_displacement, 51_field_values, 53_embedded_faces, 59_shape_anchor | 25.9 / 238.3 |
| `64_newspaper_uneven_columns_ad_boxes` | 39/42 | 18_displacement, 23_line_pitch, 26_text_overlap | -23.7 / 58.6 |
| `70_magazine_drop_cap_photo_caption` | 41/42 | 18_displacement | 2.9 / 3.1 |
| `78_mixed_english_devanagari_line` | 35/42 | 05_chars_extra, 17_matched_runs, 18_displacement, 26_text_overlap, 43_within_10pt_x, 47_margins, 60_text_column_right_edge | 4.2 / 8.0 |
| `brochure-3col-with-sidebar-box` | 40/42 | 18_displacement, 59_shape_anchor | 0.9 / 4.1 |
| `gst-invoice-horizontal-rules-only` | 36/42 | 04_chars_missing, 18_displacement, 26_text_overlap, 44_header_footer, 45_char_accuracy, 60_text_column_right_edge | 4.3 / 6.9 |
| `newspaper-2col-fullwidth-headline` | 38/42 | 04_chars_missing, 18_displacement, 26_text_overlap, 45_char_accuracy | 4.6 / 5.1 |

## What it says

1. **The check is not at fault for 7 of the 8.** They fail with a measured, one-signed vertical error
   that is 2.9 to 238 pt deep, and six of them fail two to seven other checks besides. This population
   is not "a check reading the paper"; the 24 Nov census was right to exclude them from the three
   constructs and right to leave the check alone.
2. **One of the 8 is clean at HEAD, and the store does not know it.** `31_times_body_arial_headings`
   scores **42/42** on this engine with a worst offset of 2.1 pt. Its stored verdict has it failing
   `18_displacement`. So at least one document in the "48 clean" count is being counted as open when
   the renderer the user opens says otherwise — the count is a floor, not a ceiling. That document
   needs its row refreshed, not a fix.
3. **Two of the 8 are inside 5 pt** (`70_magazine_drop_cap_photo_caption` 2.9/3.1,
   `brochure-3col-with-sidebar-box` 0.9/4.1). They are not a tolerance question — `31` passes at
   2.1/2.1 and `70` fails at 2.9/3.1 — they are small real offsets, and the cheapest of the class to
   chase because one document fails nothing else.

## What it does not say

- No engine change was built this run, so nothing here is an after-number. These are before-numbers
  taken with the Google route the pipeline did not have yesterday.
- The store was not updated with these eight verdicts (no collector for `probe-docx.sh` output exists
  yet — see `GATE-PRODUCER-LEG-29NOV.md` for the same shape of gap on the docx table). The `.json`
  records are the evidence; `verify_google.py --json` on each probe export reproduces them.

## Reproduction

    bash tools/p2w-bench/probe-docx.sh <name> --docx /scratch/work/p2w/out/<name>.docx --json /tmp/<name>.json

`probe-docx.sh` never deletes: each run keeps its Drive Doc in the verify subfolder, named
`<name>__probe-<content8>`, and adds one commit to the `probe-docx` branch.

## Follow-up, measured in the same slot: refreshing the verdict is not enough

I collected `31_times_body_arial_headings`'s probe render into the verdict store with
`gverify.py --collect 31_times_body_arial_headings <export.pdf>`: the record now reads **GOOGLE 42/42**
(`benchmarks/gverify/31_times_body_arial_headings.json`, changed in this run's commit).

**The headline number did not move.** `report.py` still prints "Fixed - Google, every applicable check
**48** of the **206**", because that count reads `benchmarks/RANKING.csv`, not the gverify records — and
`RANKING.csv` is only rewritten by `rank.py`, which nothing calls from the gate path
(`FINDINGS/GATE-PRODUCER-LEG-29NOV.md`). So a document can be clean in Google, have a correct verdict on
disk, and still be counted open until a 43-minute `score-slice` pass plus `rank.py` runs.

That is the same missing caller, seen from the other end: it is not only what stops a fix landing, it is
what stops a correct verdict reaching the number the goal is stated in.
