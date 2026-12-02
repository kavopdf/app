# The 68-document face construct: the engine names a font Google does not have

02 Dec 2026, relay run (claimed 13:16 IST). Class taken: none - this is an instrument/corpus measurement
that came out of `classpick.py --leverage` refusing a new class and pointing at the 5 solo-60 documents.

## The measurement

Every source PDF in the corpus was read with PyMuPDF (`/scratch/work/dejavu-census.json`), counting
characters by face:

| population | documents |
|:--|--:|
| 100 % DejaVu faces (`DejaVuSerif`, `DejaVuSans`, `*-Bold`) | **68** |
| partly DejaVu | 8 |
| no DejaVu | 138 |

Cross-tabbed against the committed Google store (`benchmarks/gverify/*.json`, 214 records):

| population | n | clean in Google | failing |
|:--|--:|--:|--:|
| 100 % DejaVu | 68 | **11** | **57** |
| partial | 8 | 3 | 5 |
| no DejaVu | 138 | 46 | 92 |

The 57 failing DejaVu documents carry: `18_displacement` 38, **`60_text_column_right_edge` 29**,
`59_shape_anchor` 21, `04_chars_missing` 16, `47_margins` 14, `45_char_accuracy` 12, `13_text_colours` 10,
`17_matched_runs` 9. **29 of the 48 corpus-wide 60_text_column_right_edge failures - 60 % - are in this
68-document population, which is 32 % of the corpus.** The 11 that are clean are grids, catalogues and
diagrams (`361_product_catalogue_grid`, `391_survey_questionnaire_grid`, `402_calendar_month_grid`): text
whose line width does not decide the verdict.

## The mechanism, measured on one document end to end

`313_power_of_attorney` is one of the five documents whose ONLY failing Google check is
`60_text_column_right_edge`. Measured today through Drive (not LibreOffice, not a stored row):

    gverify.py --collect 313_power_of_attorney   ->  GOOGLE 41/42  fail: 60_text_column_right_edge

Source PDF vs Google export, page 1, independent of `verify_google.py`:

    source  max right edge 538.6 pt   face DejaVuSerif 10 pt
    Google  max right edge 480.1 pt   face ArialMT 10 pt
    line texts identical: 30 of 30

All thirty line texts are identical, so this is **not a re-break**: Google renders the same words with the
same breaks, 15.2 % narrower (538.6 / 467.5 = 1.152 on the first line). The .docx declares the face
faithfully:

    word/document.xml: <w:rFonts w:ascii="DejaVuSerif" w:hAnsi="DejaVuSerif" w:cs="DejaVuSerif"/>
    (30 runs, all DejaVuSerif)

Google Docs does not have DejaVu Serif, so it substitutes Arial, whose advance widths are ~13-15 % smaller
at the same size. **`60_text_column_right_edge` is right, not a false positive** - the rendered column
really is 58-71 pt short of the source's on every line.

All five solo-60 documents are in this population (source faces, then what the .docx declares):

    302_radiology_report          DejaVuSerif 567 / DejaVuSans 491 / DejaVuSans-Bold 137
    313_power_of_attorney         DejaVuSerif 1577 / DejaVuSerif-Bold 61
    316_contract_with_schedules   DejaVuSerif 1452 / DejaVuSans 145 / DejaVuSerif-Bold 139
    321_auditors_report           DejaVuSerif 1561 / DejaVuSerif-Bold 151
    370_offer_letter              DejaVuSerif 612 / DejaVuSans 285 / DejaVuSerif-Bold 55

## The compensation route is REFUTED, and cheaply

Hypothesis: widen each run's character spacing by the measured ratio (15.2 %; 0.75 pt per character on a
10 pt line) and the right edge lands back on the source's.

Test: `313_power_of_attorney.docx` copied, `<w:spacing w:val="15"/>` added to all 30 `w:rPr` (15 twips =
0.75 pt), pushed through the same three Drive calls, exported, and measured:

    base  max right 480.1   x0 225.3 / 57.0 / 57.0   (identical to the unpatched export)
    sp15  max right 480.1   x0 225.3 / 57.0 / 57.0   (identical, byte for byte)

Google ignores `w:spacing`. `google_safe.py:78` already records this as `w:spacing-letter`, measured
before, quoted at 132 documents; this run re-confirms it on a live Google render rather than a stored one,
and it means the gate would have refused that route anyway. **Do not spend a slot re-testing it.**

## What is left to try (in this order, each on ONE document, ~4 minutes each)

1. **A metric twin.** Name a face Google has whose advance widths match DejaVu Serif at the same size.
   `w:spacing` and `w:w` are both ignored, so the width has to come from the face itself. Candidates to
   measure, cheapest first: `Georgia` / `Gelasio`, `Noto Serif`, `Tinos`, `Verdana`. Any of them that lands
   the max right edge within `RIGHT_UNDERRUN` of 538.6 on 313 acquits 60 there, and the ratio generalises.
   **Test it on 313 and read the right edge, not the check id** - a face that passes 60 by over-widening
   into `26_text_overlap` has fixed nothing.
2. **An embedded font.** `google_safe.py:116` already detects `word/fonts/*` as `embedded-font` and does
   not list it as ignored, so nobody has measured whether Google honours an embedded face on import. That
   is a single-document question with a single-document answer.
3. If neither works, this is a corpus-level limit, not an engine defect: the source PDFs were produced with
   a face Google Docs does not carry, and no `.docx` construct reaches it. Record it as such and stop
   spending runs on `60` for the DejaVu population.

## The frame, which is not this finding's but should not be lost

`BLOCKERS.md` has carried "cannot reach drive for a NEW engine output: the upload call needs an s3key"
since 28 Nov. **It is stale.** The three-call flow in `GVERIFY-BRIEF.md` works today, measured in this run:

    upload(path=/scratch/output/gv/<n>.docx, tool_slug="GOOGLEDRIVE_CREATE_FILE", toolkit="googledrive")
      -> s3key
    GOOGLEDRIVE_CREATE_FILE(name, mimeType="application/vnd.google-apps.document",
                            file_to_upload={name, mimetype, s3key}, parents=[<folder>])
      -> id
    GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE(fileId=id, mimeType="application/pdf")
      -> artifacts[0].workspace_path = a local PDF

Two probes were created and are recorded by exact id: `14v7L0E1y7307F_5kfCXforJL0dlhkX4lFsaOto4EsDc`
(313_power_of_attorney) and `1iXoBm0vsGG2-N_jTPN7iFDfpOH6fvVaLFens6ECtudI` (313_spacing15). No name query
was used and none should be.
