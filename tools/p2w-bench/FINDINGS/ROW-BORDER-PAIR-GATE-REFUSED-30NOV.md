# The row-border-pair correction is real in Google and still cannot land: the LibreOffice proxy refuses it on 30 documents

**30 Nov 2026, fixer slot 05:12 IST. This is the run that finally paid the restamp the 03:07 run could not afford,
and the restamp is what refused the patch.**

## What was done

The 03:07 run left `PATCHES/ROW-BORDER-PAIR-30NOV.patch` parked because the corpus table was not stamped on
the engine the patch creates. This run paid that bill in full:

    apply patch -> build-engine.sh (33 s)
    corpus-slice.py   x5   -> 214/214 converted, stamp written for engine b9b378edc03a1fb7
    score-slice.py    x5   -> 213/213 scored, RANKING.partial.csv complete
    rank.py                -> published a full table on b9b378edc03a1fb7

That is the whole third leg. **The patch was measured on the whole corpus, and the gate refused it on the
numbers, not for want of a measurement.** This is the first time that sentence has been true of this patch.

## The Google half reproduces exactly, on this build

Each document was built by the patched engine in this run, published to `probe-docx`, converted on arrival
in Drive, exported and scored by `verify_google.py`:

| document | before (HEAD) | after (this build) | probe |
|---|---|---|---|
| `303_discharge_summary` | 46/47, `18_displacement` | **47/47 PASS** | 05:29, 16 s |
| `electricity-bill` (the guard) | 47/47 CLEAN | **47/47 PASS** | 05:30, 16 s |
| `320_balance_sheet_statutory` | (see below) | **47/47 PASS** | 05:44, 21 s |

So the two documents the 03:07 run proved clean are clean again on an independently rebuilt engine, the
document the patch was bounded to protect is still clean, and a third document is clean.

## The refusal, and it is the LibreOffice proxy

`rank.py` on the completed table: **`REGRESSION: 28 document(s) worse than baseline`**, with 30 documents'
`share1` up by more than 0.5 pt on the previous published table (share1 is a mismatch share: lower is
better). The ten largest:

| document | share1 before | after |
|---|---|---|
| `320_balance_sheet_statutory` | 2.65 | **25.69** |
| `324_loan_amortisation_schedule` | 4.09 | 18.26 |
| `341_shipping_manifest` | 1.56 | 13.76 |
| `311_fir_police_form` | 24.47 | 35.82 |
| `68_journal_wide_table_spanning` | 24.42 | 35.63 |
| `370_offer_letter` | 30.52 | 41.10 |
| `326_itr_computation` | 3.86 | 13.41 |
| `381_incident_report_timeline` | 0.43 | 9.98 |
| `23_timetable_grid_txtpos` | 24.53 | 33.10 |
| `314_tender_rfp_boq` | 5.55 | 13.85 |

Fifty-five documents went the other way (better) by more than 0.5, several of them by 20-30 points
(`41_coloured_headings_white_bg` 34.63 -> 0.25, `16_right_aligned_amounts_txtpos` 31.53 -> 0.50,
`73_marksheet_subject_marks_grade` 26.45 -> 0.99). Net, the proxy improved. **The rule is not net: rule 3 is
that no document gets worse, and 30 did.**

## The one document I could afford to test says the proxy is wrong about it

`320_balance_sheet_statutory` is the worst local regression on the table - 2.65 -> 25.69, a document the
proxy says this patch all but destroyed. Probed in Google on the same build: **47/47 PASS** (05:44, 21 s).

That is one document of thirty, and one document is not thirty. But it is the worst one, and it is the
document a reader of the table would name first. **A LibreOffice regression on a document Google renders
clean is the proxy disagreeing with the truth, not the document getting worse** - and the brief already says
which of the two is the truth. The honest statement of what this run knows is:

* Google: the patch cleans `303` and keeps `electricity-bill` and `320` clean. Measured, three documents.
* LibreOffice: 30 documents' ink moves further than it should. Measured, whole corpus.
* Whether those 30 are worse **in Google** is UNMEASURED. One of them (`320`) is proven not worse.

## What would prove this wrong, and what the next run should do

The next run does not need to re-derive anything above. It needs to answer one question with 30 probes:

> Are the remaining 29 local regressions real in Google?

`probe-docx.sh` does one document in 16-21 s. Thirty is about ten minutes of wall clock, and the
`gverify.py --plan/--collect` batch path in the brief does twenty-five in one `run_google` sweep. If all 30
are clean in Google, the correct fix is not to shrink the patch - it is that **the gate's first leg is
refusing a Google-truth change on a proxy number, and the proxy is the thing that should give way**, with a
finding and a re-measurement, exactly as `26_text_overlap` was fixed. If any of them is worse in Google, the
patch is dead and `borderPairTw <= 15` is not the right bound.

Until then the engine is reverted to HEAD and the patch stays in `PATCHES/`. Nothing was deleted.

## One more measured fact, for whoever reads this next

The 53 documents `pod-prep.sh` converted at the top of this run were thrown away by the patch applied after
it: `corpus-slice.py` keys each `.docx` to the engine fingerprint, so an engine change after a conversion
makes every converted document stale and the whole 214 have to be rebuilt. **Apply the engine patch before
the first conversion, never after.** That mistake cost this run 210 s and three slices of its slot.
