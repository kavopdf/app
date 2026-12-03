# The slot mean is right about the geometry and wrong about the repair — refuted in Google, 03 Dec

**Verdict: REFUTED.** The repair the 08:49 run's Next-run block told this slot to start at
(`PdfToWord.java:7873`, "emit the mean of each intersection slot instead") is built, measured in
Google Docs on both sides with the same instrument, and it makes the target document **eight times
worse**. Patch kept for the record as `PATCHES/SLOT-MEAN-GEOMETRY-03DEC-REFUTED.patch`. Nothing is
applied; the tree is at HEAD.

## What was measured, and how

One document, `table-with-no-header-row.pdf` (1 page, a 26-row table drawn at a uniform 18.40 pt
pitch), the class the previous run named. Both arms went through the same four steps — the loop the
previous slot documented:

    cp engine .docx to /scratch/output  ->  platform upload (s3key)
    -> GOOGLEDRIVE_CREATE_FILE as application/vnd.google-apps.document, in the corpus folder
    -> GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE to PDF  ->  dy.py <source.pdf> <export.pdf>

`dy.py` reuses `verify_google.py`'s own matcher (it intercepts `extra_checks` and reads `pairs`), so
it cannot disagree with the instrument it explains. Both arms: 215 matched upright runs, 1 page.

| arm | `w:trHeight` written | n_out of 215 | med dy | max dy | span | FIT | rms resid |
|:--|:--|--:|--:|--:|--:|:--|--:|
| **control, HEAD** | alternating 350 / 370 | **12** | +0.09 | +3.52 | 5.93 | +0.93 + 0.01022·y | 0.30 pt |
| **slot mean applied** | uniform **358** | **100** | +2.25 | +7.68 | 9.98 | +3.86 + 0.01795·y | 0.40 pt |

`verify_google.py` scores both arms `41/42 FAIL` with `18_displacement` the only failure. **The
binary check cannot tell the two apart — the per-run instrument can, and it says the patch is worse
by 88 runs.** That is the whole reason `dy.py` exists, and this is the first time it has been used to
kill a change before it cost a corpus pass.

## Why it failed, in the engine's own numbers

The patch does exactly what it was designed to do. Cell rectangles now carry the page's true
geometry instead of the whole-point keys:

    control   trHeights: 350,350,370,350,370,350,350,370,...   (the 18/19 pt quantisation)
    patched   trHeights: 358,358,358,358,358,358,358,358,...   (the page's 18.40 pt pitch, 26 times)

368 twips is the page's own 18.40 pt. `DocxWriter` then subtracts `ROW_RUNG_UNDER_TW` (10 twips,
`DocxWriter.java:53`) from every pitch-bound row and writes **358**. So the patch hands the writer a
correct pitch and the writer declares 0.5 pt short of it, 26 times, uniformly.

The alternating 350/370 was not an artefact to be cleaned up. It is the compensation the writer's own
note describes at `DocxWriter.java:6557` — *"Google lays a declared `w:trHeight` about 1.5x the
declaration's own change"* — and removing it removes the compensation. The previous run reached the
same conclusion from six uniform arms (358 → 116, 350 → 188, 370 → 28 against 28 for the alternating
form); this run reaches it from the root cause the previous run asked for, and the two agree.

## What the control says the real defect is

The control is **n_out 12 against a page budget of 11** — one run over, on 215. The residual is a
*shape*, not a pitch:

    FIT dy = +0.93 + 0.01022·y     rms_resid 0.30 pt
    top of page dy -1.36   bottom of page dy +3.52

The table starts 1.36 pt high and ends 3.52 pt low: it is **1.2 % too tall over its 26 rows**, and
the first row is short while the last is long. A uniform pitch cannot fix that, and neither can a
uniform pitch plus a rung — which is why every uniform arm, including this one, lands worse. The
lever is the *distribution* of the 26 declarations, or the table's own top edge, not their mean.

## The instrument gap this run hit

`verify_google.py --json` returns `detail["18_displacement"] == null` on this document **with and
without `--docx`**, although commit `da43e56f` added the per-page `runs / n_out / budget / worst_pt`
block at lines 6107-6120. So the number the 08:49 report is built on is not readable from the
committed instrument on this document; `dy.py` is what reads it. That is an instrument fault, not a
document fault, and it is the reason this run measured both arms rather than trusting the 28 in the
report.

## Also found, not fixed

- **Four Drive files carry the name `table-with-no-header-row`** in the corpus folder
  `1qAl4xzzU-FOl6E2nAv8PuZ6GaBpjsXCA` (created 25, 27, 27 and 30 Nov). `refresh-google.py` keys on
  name, so a name-keyed refresh can hand two documents one name. "213 distinct names, 213 files" is
  not the same statement as "213 documents".
- The 08:49 report's Next-run block names `FINDINGS/SHARE5-DIRECTION-IS-INVERTED-...`,
  `FINDINGS/GOOGLE-AFTER-NUMBER-IS-REACHABLE-IN-SLOT-...` and
  `FINDINGS/PAGE-GEOMETRY-IS-QUANTISED-TO-WHOLE-POINTS-...`; **none of the three is in the
  repository.** The report's own self-check flagged the first. The other two were reconstructed from
  the report text and re-measured here rather than trusted.
