# 302_radiology_report's stored verdict does not reproduce: 53 passes, 60 fails, on the same engine fingerprint

**01 Dec 2026, fixer slot 20:54 IST. Engine in tree `2d7332b40254490c`. One Google round trip. No engine change.**

## What was measured

`benchmarks/gverify/302_radiology_report.json` read, before this run:

    at 2026-12-01T12:07:14   engine 2d7332b40254490c   41/42   failed: 53_embedded_faces

The document was re-converted from the engine in the tree (corpus fetched, engine built from
`tools/p2w-bench/build-engine.sh`, `ConvertAll` from `tools/engine-verify`, the same classpath
`corpus-convert.py` uses), staged with `gverify.py --stage`, uploaded to Drive as
`application/vnd.google-apps.document`, exported to PDF and scored with `gverify.py --collect`.

After this run:

    at 2026-12-01T15:44:50   engine 2d7332b40254490c   41/42   failed: 60_text_column_right_edge

**The total is unchanged at 41/42, and no document moved.** What moved is *which check fails*:
`53_embedded_faces` now PASSES and `60_text_column_right_edge` now FAILS.

## Why this matters more than the one document

`53_embedded_faces` reads the `.docx`, not the render (`verify_google.py:2160-2215`: with no
`.docx` given it passes by construction; with one it compares source font families against the
family names in `word/document.xml`). It is therefore reproducible **without Google**, and it was
reproduced here from the `.docx` alone, using the instrument's own `faces()`, `docx_faces()` and
`face_bucket()`:

| document | source faces | engine `.docx` faces | 53 |
|:--|:--|:--|:--|
| 302_radiology_report | dejavusans 628, dejavuserif 567 | dejavusans 628, dejavuserif 567 | **PASS** |
| 601_fillable_admission_form | helvetica 537, zapfdingbats 2 | calibri 7, arial 530 | FAIL, zapfdingbats 0.00 |
| payslip-label-left-amount-right | liberationsans 1354, dejavusans 25, liberationmono 20 | arial 1378, dejavusans 1, couriernew 20 | FAIL, dejavusans 0.04 |
| price-list-right-aligned-amounts | liberationsans 321, liberationserif 1609, liberationmono 342, dejavusans 38 | arial 321, timesnewroman 1647, couriernew 342 | FAIL, dejavusans 0.00 |
| salary-slip-corporate | liberationsans 1653, dejavusans 17 | arial 1669, dejavusans 1 | FAIL, dejavusans 0.059 |

The four failures reproduce the check's own comment block exactly (`zapfdingbats` 0.000; the rupee
sign at 0.040 and 0.059). **The instrument is sound. 302 is the outlier, and the store's row for it
was wrong.**

## What is NOT established

The two rows carry the same engine fingerprint, so the ordinary explanation — an older engine — is
excluded by the store's own field. The remaining candidates, none tested:

1. the `.docx` the 12:07 run scored was not the one this engine produces (a stale conversion read
   under a key that had not moved), or
2. the two face-name sides of 53 changed in a file the engine fingerprint does not hash.

**Either way the consequence is the same and it is the reason this is written down: a class table
built from the store has been filing 302 under `53_embedded_faces` when it belongs under
`60_text_column_right_edge`.** The charter's own warning — "re-measure the old rows rather than
trusting their total" — is not a caution here, it is a measured defect in one row.

## 302 is a face trade, not a fix

The agent on this slot measured the one candidate change for 302: rename `DejaVuSerif` to a face
Google has (`Noto Serif`), which makes the widest body line land at 510.55 pt inside the column
slack. It makes 60 pass and **53 fail** (`dejavuserif kept 0% of 567 chars`), because 53 forbids
the rename and 60 requires it. 302 scores 41/42 either way.

That is worth carrying to the four documents that fail 60 and nothing else
(`313_power_of_attorney`, `316_contract_with_schedules`, `321_auditors_report`,
`370_offer_letter`): **before renaming a face to fix 60, check that the document does not fail 53
afterwards.** A rename that trades one check for another moves no document.

## What this slot did not do

No engine change. The corpus was fetched and the engine built, but the slot went to the round trip
and the two agent reports; the remaining time was not enough for a change, a corpus conversion and
a ratchet.
