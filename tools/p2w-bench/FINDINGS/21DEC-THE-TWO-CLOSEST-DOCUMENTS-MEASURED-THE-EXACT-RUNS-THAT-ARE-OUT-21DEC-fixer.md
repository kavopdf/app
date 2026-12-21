# 21DEC - THE TWO CLOSEST DOCUMENTS, MEASURED: THE EXACT RUNS THAT ARE OUT AND BY HOW MUCH

**Run:** fixer slot 21 Dec 2026. **Engine in the tree:** `52aee07e3fb0f26f`. Both documents were
converted with `measure1.py`, rendered live in Google through Drive, and scored with
`verify_google.py`. Both are **42/42 in LibreOffice** already, so neither carries an LO trade.

These two are the top of `FINDINGS/21DEC-THE-CLOSEST-FIVE-OF-THE-47-...-21DEC-agent.md`'s ranking,
which was built from committed records. This file is the same two documents measured on the live
renderer, and it is the first time the exact out-runs of either are on record.

## 1. `63_three_column_brochure` - 4 runs out, in two blocks moving in OPPOSITE directions

    41/42 FAIL, 18_displacement only
    page 1: runs 45, budget 3, n_out 4, every_run_out false, worst 4.89 pt, worst_over_tolerance 1.75
    med_dy +1.4

| run | size | tolerance | dy | verdict |
|---|---:|---:|---:|---|
| `MALNAD ESTATES` | 20.0 | 4.50 | **-4.54** | out by **0.04 pt** |
| `CROP 2024-25` | 10.0 | 3.50 | -4.54 | out by 1.04 |
| `Malnad Estates Private Limited • Sakleshpur` | 8.0 | 2.80 | **+4.89** | out by 2.09 |
| `Three columns on a landscape page` | 8.0 | 2.80 | +4.89 | out by 2.09 |

Everything else on the page is between +1.35 and +1.52. So the page is **two blocks wrong in opposite
directions**: the title is 4.54 pt too HIGH and the footer line 4.89 pt too LOW, with 41 runs between
them sitting at +1.4.

**That is why this document is not the cheap pass the ranking called it.** A single gap change cannot
fix both ends - adding 4.54 pt above the title moves every run below it from +1.4 to +5.9 and takes
41 passing runs out. The title is the FIRST body paragraph
(`<w:spacing w:before="0" w:after="0" w:line="240" w:lineRule="auto"/>`, `w:sz="40"`, no `w:framePr`
anywhere in the document), so its own line box and the paragraph after it have to be measured as a
pair before anything is changed. The 0.04 pt margin on `MALNAD ESTATES` is not headroom: it is the
same defect as the other three runs, seen from the other side.

## 2. `31_times_body_arial_headings` - 10 runs out, all one tail block at +3.9 to +4.8 pt

    41/42 FAIL, 18_displacement only
    page 1: runs 29, budget 2, n_out 10, every_run_out false, worst 4.82 pt, worst_over_tolerance 1.53
    med_dy +1.1

| run | size | dy |
|---|---:|---:|
| `Note: Members are requested to bring the` | 9.0 | +4.82 |
| `Company Secretary` | 10.0 | +4.66 |
| `Bengaluru, 28 August 2025` | 10.0 | +4.65 |
| `S. Vedavathi` | 10.5 | +4.55 |
| `By order of the Board` | 10.5 | +4.52 |
| `commencement of the meeting.` | 10.5 | +4.48 |
| `stamped and signed, must be deposited at` | 10.5 | +4.45 |
| `himself, and such proxy need not be a me...` | 10.5 | +4.40 |
| `A member entitled to attend and vote at` | 10.5 | +4.37 |
| `4.` | 10.5 | **+3.88** |

Every out-run is in the **closing block** - the numbered item `4.` and the seven paragraphs under it.
The document above them sits at +1.1. So **one step of about 3.3 pt enters at item 4** and everything
below inherits it: `4.` is +3.88 and the block after it is +4.4 to +4.8, a spread of 0.94 pt across
nine lines, which is the ordinary residual, not a second defect.

This is the cleanest single-defect specimen in the 47 that this run measured: **one boundary, one
step, ten runs, one page.** The measurement that decides it is the `w:before` of the `4.` paragraph
and the `w:after` of the paragraph above it, read out of the .docx - the render says the gap is there,
the XML says whether the engine put it there.

## 3. What this changes about the ranking

The ranking ordered the 47 by `n_out - budget` from the committed CSV, and on that arithmetic
`63_three_column_brochure` (overshoot +1) is the cheapest. Measured, its two blocks move in opposite
directions and it needs two changes, not one. **`31_times_body_arial_headings` (overshoot +2) is the
cheaper document in practice: one boundary, one direction, ten runs.** Neither is closed here - this
run made no engine change for either - and the next run should take `31` first.

## 4. Reproduction

    python3 tools/p2w-bench/measure1.py 31_times_body_arial_headings --keep-docx /tmp/r2
    # upload /tmp/r2/31_times_body_arial_headings.docx with the platform upload tool, then
    python3 tools/p2w-bench/gmeasure.py --drive <docx> <s3key>
    python3 tools/p2w-bench/verify_google.py \
        /scratch/work/p2w/corpus/31_times_body_arial_headings.pdf \
        /scratch/work/exp/<render>.pdf --json /tmp/31.json
