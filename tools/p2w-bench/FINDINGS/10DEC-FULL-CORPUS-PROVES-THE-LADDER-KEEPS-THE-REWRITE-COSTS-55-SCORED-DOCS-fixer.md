# The kept rewrite is a 55-document regression, measured on the full corpus; the patch in hand cannot land

**10 Dec 2026 · fixer run 01:5x IST · attempt 5 of 6 on `defect-group:page-count`**

This run found a patch in hand: `09DEC-THE-LADDER-KEEPS-THE-REWRITE.patch`, which a previous run had
saved but never measured against the corpus. Hard Rule 1 says a patch in hand is the only job. So I
applied it, rebuilt the engine, reconverted all 244 documents with the rebuilt binary and scored all
243 non-exempt documents with the pipeline's own scorer. The measurement refuses it.

**It makes 125 of the 243 scored documents worse, and only 6 better.** 45 documents that scored at or
below 1.0 share5 on the committed table score above it, and not one document newly crosses into
≤ 1.0. The net corpus-wide change is **+2,148.6 share5 points** (HEAD 995.4 → 3,144.0). In addition,
**70 of the 121 documents Google already refuses** score worse on the LibreOffice leg.

This is a fixed, reproducible property of the patch, not noise: these numbers are compared document
by document against the table produced by the same scorer.

## The change under test

The patch edits `DocxWriter.java` in two places, exactly as described by the finding that saved it:
`ctx.autoPage = keepAuto` inside the shortest-page ladder so a page already rewritten into the
Google-safe construct is not replaced by the shorter original, plus
`fitReserveTw = keepAuto ? 300 : 96`, so a rewritten page pays a 300-twip reserve. The intent was to
make `353_admit_card` fit in Google (it had gone from 2 pages refused to 1 page, 41/47 checks
passing). The 46-line diff is preserved in this directory.

## What it actually does to the corpus

All 243 scored documents re-scored in LibreOffice on the patched engine `b636a5bde9b607be`,
compared per document with the committed `benchmarks/RANKING.csv` produced on engine `0ef903d28c9bf6dd`:

```
documents scored            243     (both)
share5 lower  (better)        6
share5 higher (worse)       125
share5 unchanged            112
documents <= 1.0 share5     102     (was 147)
documents newly <= 1.0        0
documents lost from <= 1.0   45     of which 19 were not Google-refused
```

The largest movers:

| document | HEAD share5 | kept-rewrite share5 | delta |
|---|---:|---:|---:|
| `legal-indian-court-03` | 0.01 | 94.04 | +94.03 |
| `newsletter-3col-header-footer` | 0.05 | 90.37 | +90.32 |
| `newspaper-2col-fullwidth-headline` | 0.42 | 89.20 | +88.78 |
| `script-tamil-01` | 4.26 | 75.64 | +71.38 |
| `77_arabic_rtl_document` | 11.57 | 79.59 | +68.02 |
| `78_mixed_english_devanagari_line` | 1.73 | 68.11 | +66.38 |
| `312_affidavit_stamp_paper` | 1.07 | 64.13 | +63.06 |
| `12_stamp_across_page_break` | 0.04 | 62.76 | +62.72 |
| `eq-mixed-06` | 8.25 | 70.67 | +62.42 |
| `table-of-contents-dot-leaders` | 4.97 | 64.09 | +59.12 |

The six that improve are `363_warranty_card` 10.58→7.63, `price-list-right-aligned-amounts` 2.72→2.08,
`330_cad_drawing_sheet` 7.63→7.08, `381_incident_report_timeline` 1.79→1.49, `314_tender_rfp_boq`
2.53→2.37, `26_footnote_marker_bottom_note_txtpos` 0.01→0.00. 26_footnote was already ≤ 1.0. In
summary: **six documents get slightly better, 55 scored documents get dramatically worse**, including
`32_serif_nondefault_body`, one of the ten documents Google currently passes every check on (LO
0.00 → 1.06).

The full per-document table is saved beside this file as
`LADDER-KEEPS-THE-REWRITE-FULL-CORPUS-10DEC.csv` so the claim can be checked line by line.

## Why it cannot be committed

The publisher `rank.py` refuses this measurement on its own ratchet. This run's dry run printed:

```
rank.py: 243 rows, 243 scored
rank.py: STATE.json engine e3d0ac784+550a9e1b9d, verdict 'REGRESSION: 59 document(s) worse than baseline'
```

and a non-dry run returns 4 with "do not commit - the table got worse and the gate will refuse it".
The engine change itself is also refused by the commit gate, because the measured table is not the
table the tree carries:

```
rank.py: engine docx b636a5bde9b607be, expecting 243 document(s), 1 exempt
```

against the committed stamp (`0ef903d28c9bf6dd`), the commit gate prints:

```
ENGINE CHANGED (docx): table measured on 0ef903d28c9bf6dd, the tree is b636a5bde9b607be
          An unmeasured change is not a pass. Re-measure, then --stamp.
google-leg : BLIND - no Google result is newer than the engine source
lo-leg     : BLIND - no LibreOffice result carries the engine in the tree
REFUSED. This commit would land a regression or an unmeasured engine.
There is no override. Fix the change or revert it.
```

(`google-leg` and `lo-leg` are blind because this pod produced no new Google or committed LibreOffice
verdict for engine b636. The 244 Google results in the store still describe engine 0ef903, and the
committed `benchmarks/RANKING.csv` still has the old engine's scores. A hand-copied measured table can
never be stamped: the stamp needs a table measured on the engine, and if it is published, the
publisher refuses it on the ratchet because documents move above frozen debt. And the LibreOffice
regression cannot be excused by Google: that rule requires Google to fail strictly fewer checks on the
same document, impossible for `32_serif_nondefault_body`, which failed 0 of 42 at HEAD.)

Neither of the tables can meet at a stamp, so the patch is dropped and the tree returned to HEAD, as
the gate itself instructs. No stamp file was written and the committed `benchmarks/RANKING.csv` is
untouched by this run (git status shows it unmodified).

## What the next attempt must solve

The engine change in the saved patch is refuted. The reserve that makes 353 fit in Google
(`300` rather than `96`) is exactly what squeezes the other 55 in LibreOffice — and at `96` 353 is
back to 2 pages, so widening or narrowing the constant cannot separate them. Any future attempt needs
a per-page geometric discriminator that identifies a page Google would turn and LibreOffice would not,
and it must be proven against `LADDER-KEEPS-THE-REWRITE-FULL-CORPUS-10DEC.csv` so the 55 named
documents are not moved. The 55 documents are named in that file; a change that moves one of them is
already measurable in 6 seconds of comparison, before any expensive score.

Two facts about the current pipeline, verified this run and worth recording:

- The gate cannot currently be stamped without a measured, no-worse table — the 08 Dec and 09 Dec
  cycles' blind spots (a stamp certifying an unmeasured engine) are closed and the guard fired.
- A saved patch file is not a measured patch. This one had been saved by a prior run together with a
  Google probe on two documents; at 243-document scale it is a regression. A patch file should not
  be assumed to be a fix until the scorer has seen it on the whole corpus, however plausible it
  looked at low sample size.
