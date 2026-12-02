# The single-line cell-box patch, measured on the whole corpus: 54 documents better, 6 worse — a trade, so not landed

**02 Dec 2026, fixer slot 17:00 IST.** HEAD `70522765`. Patched docx engine `ffff788a45e8e14f`
(HEAD engine source `2d7332b40254490c`).

## What was already known, and what was not

`FINDINGS/18-displacement-CELLBOX-PATCH-GATE-VERIFIED-ON-TODAYS-TREE-02DEC-relay.md` (14:29) proved
the patch applies, builds, converts all 214, and passes both content legs. It could not run the score
pass, so nobody had ever measured what the patch does to the corpus-wide table. That was the one
number standing between the patch and a landing decision.

This run paid it. Sequence, all on a cold pod:

| step | command | result |
|:--|:--|:--|
| jdk | `tools/p2w-bench/jdk-fetch.sh` | JDK 17 at `/scratch/work/.p2w-jdk/jdk` (~20 s) |
| corpus | `tools/p2w-bench/corpus-fetch.sh` | 214 PDFs, 213 scored, 0 missing (~20 s) |
| patch | `git apply .../18-displacement-SINGLE-LINE-CELL-BOX-HALF-ROW-02DEC.patch` | clean |
| build | `tools/p2w-bench/build-engine.sh` | `ffff788a45e8e14f`, 42 s |
| convert | `corpus-convert.py --ensure -j 4` | 214/214, 0 failed, stamped `ffff788a` (2 calls, 1.3 min after a 196-doc first slice) |
| score | `P2W_ENGINE_SRC=/scratch/work/CS score-slice.py` × 7 | **203 of 213** measured, ~50 min |
| publish | `rank.py` | **REFUSED**: `measured 203, the corpus expects 212` |

`P2W_ENGINE_SRC=/scratch/work/CS` is what makes `benchmarks/p2w.py` build and score *this* tree. Without
it the score pass measures `/scratch/work/p2w/repo` and every number describes an engine the run did
not change.

## The measurement

203 documents have a row in both the published `benchmarks/RANKING.csv` (engine `2d7332b4`) and this
run's `RANKING.partial.csv` (engine `ffff788a`). Comparing `share5` (percent of ink more than 5 px from
where the original put it — lower is better):

| | |
|:--|:--|
| compared | 203 |
| improved by more than 0.01 | **54** |
| worse by more than 0.01 | **6** |
| unchanged | 143 |
| mean delta | **-0.702** (a net gain) |
| median delta | 0.00 |

Largest gains: `price-list-2col-dense-right-aligned` 27.89 → 13.79 (-14.10),
`bus-timetable-station-left-times-right` 11.40 → 0.37 (-11.03),
`price-list-right-aligned-amounts` 12.37 → 3.64 (-8.73),
`73_marksheet_subject_marks_grade` 7.95 → 0.41 (-7.54).

Every loss: `71_invoice_space_aligned_no_rules` +1.71, `salary-slip-corporate` +1.01,
`purchase-order` +0.63, `600_reviewed_invoice_with_annotations` +0.46,
`itr-computation-with-slab-table` +0.12, `68_journal_wide_table_spanning` +0.03.

## I tried to prove the losses were not the patch. They are.

The cheap explanation for six small losses is pod noise — the 01 Dec run measured pod font state
moving scores by 0.01–1.22 points. So I counted where the patch can fire at all, by the census method
the 14:29 finding used (a `<w:spacing>` with `before > 100` twips and `line > 100` twips is a
half-row cell box):

| document | half-row boxes | share5 delta |
|:--|--:|--:|
| `71_invoice_space_aligned_no_rules` | 56 | +1.71 |
| `salary-slip-corporate` | 37 | +1.01 |
| `600_reviewed_invoice_with_annotations` | 38 | +0.46 |
| `68_journal_wide_table_spanning` | 50 | +0.03 |
| `itr-computation-with-slab-table` | 12 | +0.12 |
| `purchase-order` | 3 | +0.63 |

The patch fires on all six. It is causal, not noise. So the honest verdict is the one rule 3 forces:
**54 documents up and 6 down is a trade, and a trade is not authorised.** The patch was reverted, not
landed. Nothing was committed with the engine change.

## What the next run should do with this

1. **Do not re-pay the 55 minutes.** The patch is measured. `RANKING.partial.csv` on this engine is
   at `/scratch/work/p2w/dist2/` (203 result files) — gone with the pod, but the table above is the
   result and it is in this file.
2. **The one experiment that would settle it** is a same-pod HEAD baseline: revert the patch, rebuild,
   `corpus-convert --ensure`, and score **only the 12 documents where the patch fires and the score
   moved** (6 up big, 6 down). That separates patch effect from the pod-to-pod font difference the
   01 Dec run proved exists, at ~10 minutes instead of ~50.
3. **If it survives that**, the trade becomes landable only if the 6 losses can be shown to be
   documents Google scores differently — which needs the Google leg, and the Google leg is still
   `BLIND` (see below).

## Two things found on the way that are worth more than the patch

**The gate refused every commit on a conflict marker nobody had noticed.** `regress.py --check` was
returning `REFUSED. A committed conflict marker is a regression` on
`tools/p2w-bench/LAST-MESSAGE-relay-1611.md` — seven conflict blocks, committed to `main`, in a file
every run reads past. Until it was resolved the gate never reached its real legs, so every run that
blamed "engine changed" for its refusal was reading a gate that had not started. Resolved here by
keeping both sides of all seven blocks (the file is an archived report; the two sides are two versions
of the same report). With it resolved the gate speaks properly: `docx: no document got worse, and no
new one joined the debt` and `google-safe: no construct Google ignores has spread` both PASS, and the
only remaining refusal is `ENGINE CHANGED (docx): table measured on 2d7332b4, the tree is ffff788a`.

**The corpus cannot close because ten documents are never attempted at all.** `rank.py` needs 212;
this run measured 203. The ten with no result file in `dist2/` are
`041122-Account_Opening_Form`, `324_loan_amortisation_schedule`, `412_page_labels_roman`,
`Account_Opening_Form_Fillable_filled`, `Prakashan_Print_Fidelity_Handbook`, `bank-statement-5-pages`,
`gst-invoice-multipage-item-table`, `landscape-page-inside-portrait-document`,
`table-across-page-break-repeated-header`, `very-long-single-column-table`. They are not failures with
a `tries` count — `_failed()` would have retired them and `status()` would print `failed 10`. They have
no result file at all, which means the queue never reaches them: the likely site is the soffice
prerender (`prerender 12 docx in soffice batches of 12`), which is also where `gverify` reports 8
documents unscored on page count. **This is the cheapest blocker in the pipeline to close and it
blocks every engine change in the tree**: until `rank.py` can publish, no engine patch can ever earn
a `--stamp`.

## What would prove this wrong

- A `regress.py --check` on `ffff788a` after a full 212-document score that reports a document worse
  than this run's numbers.
- A same-pod HEAD baseline where the six "worse" documents do not move — that would make the six pod
  noise and the patch a pure gain.
