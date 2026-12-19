# Row 1 is not the post-passes, and Google's displacement data does not exist to fit the charge to

19 Dec 2026, relay run. Row 1 of `pending.py`: `gst-invoice-multipage-item-table`,
`share5 10.44 -> 28.55`, Google 43/47. This run took it after landing the page-fit gate and found
two things the next arm needs.

## 1. The post-passes are innocent on this document

Measured on the **real** conversion path (`corpus-convert.py::convert_one`, post-passes
monkey-patched to no-ops), one document, same instrument (`benchmarks/p2w.py::measure_doc`):

    real path, no post-passes    share5 28.55   median_pt 2.88
    real path, all three passes  share5 28.55   median_pt 2.88
    15 Nov baseline              share5 10.44

Identical. The 18.11-point deficit is in the **writer**, not in `_merge_carriers`,
`_merge_baselines` or `_page_fit`, so no post-pass gate can close this row and the next attempt on
it must bisect engine commits between 15 Nov and HEAD.

**A probe harness measured 17.25 for the same document and was wrong.** The harness reproduced the
three post-passes but not `ReadingOrder.apply()`, which the corpus path runs. Written down because
the same harness produced a second plausible wrong number earlier in this run (the "the cache key
does not cover the post-pass code" claim in
`19DEC-PAGE-FIT-IS-GATED-ON-ITS-OWN-MEASUREMENT-19DEC-relay.md`, corrected there). **Any "the
engine's own output" measurement must go through `convert_one` or `corpus-convert.py --force`; a
harness that rebuilds the pipeline by hand is not the pipeline.**

## 2. Google has no displacement data at all, and the reason is a key collision

`report.py`'s next-run line asks the next arm to "fit the charge to `benchmarks/gverify/*.json`
displacement.med_dy for all 244". **That data does not exist.** Measured this run over the whole
store:

    libreoffice records with 18_displacement.detail.med_dy : 244 of 244
    google     records with 18_displacement.detail.med_dy :   0 of 244

The cause is a key collision in `gverify.py`. `checks` means **a dict of per-check results** in the
LibreOffice store and **a size-mtime fingerprint of `verify_google.py`** in the Google store
(`gverify.py:80 _checks_now()` writes `"%d-%d" % (st_size, st_mtime)` under the same key at line
920). A Google record therefore reads `"checks": "410325-1797661692"`. Everything that treats
`checks` as a dict is blind on the primary renderer:

* `18_displacement`'s per-page detail - the displacement data the next arm is told to fit against;
* `01_page_count`'s `source`/`render` pair - which is why `gverify.py --report` prints `google: 0 of
  244 row(s) carry a page number at all`, and why the refusal count rests on the status field alone.

The fix is small and is the next run's to make: write the fingerprint under its own key
(`checks_stamp`), keep `checks` for the results, and read both from the readers that need the stamp
(`stale_by_check`, `_record_current`). It changes no verdict - it restores the evidence a verdict is
supposed to carry.

## 3. The displacement direction does not separate the regression rows

Fitting a charge to `med_dy` assumes the error is one-directional. It is not. Over the 244
LibreOffice records:

    median med_dy                        +0.00 pt
    ink displaced UP   (med_dy > 0)       83 documents
    ink displaced DOWN (med_dy < 0)      117 documents
    of the 78 regression rows measured    49 down, 29 up

29 of the 78 regression rows are displaced **upward**, so no downward charge can be the single payer
for that population and a fit to `med_dy` has to be per-document, not one constant. That is worth
knowing before a fifth constant is tried on `GOOGLE_LINE_EM`.
