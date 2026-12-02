# The prerender cache is the reason a slice measures 28 documents and not 59

**02 Dec 2026 · fixer slot 11:56– IST · HEAD `cbf3083d` · engine arm C `d4b5adcfa329eeff`**

## What I believed, and what is now true

**Believed** (from `FINDINGS/SCORER-BUILT-COMMITTED-HEAD-NOT-WORKING-TREE-FIXED-02DEC-fixer.md`): the reason a
corpus pass stalls below 212 is that `p2w.py` rebuilds the engine inside its own pass, so every `.docx`
looks stale and the slice re-converts instead of measuring.

**Measured**: that defect is fixed and is no longer the one that bites. The one that bites is
**`prerender()`**: it converts `.docx` → PDF into `/scratch/work/p2w/pre` **inside the same 245 s budget
the measurement needs**, twelve documents per soffice launch, and a cold cache spends most of a slice on
soffice. The measurement therefore only ever sees the tail of the corpus.

## The measurement

Four consecutive `score-slice.py --budget 245 --outer 280` calls on engine `d4b5adcfa329eeff`, same tree,
same corpus, nothing else changed:

| slice | prerender cache before | documents measured | cumulative |
|:--|:--|--:|--:|
| 1 | 0 PDFs | 48 | 48/213 |
| 2 | 120 PDFs | 36 | 84/213 |
| 3 | 132 PDFs | 28 | 112/213 |
| — | **cache filled to 214/214 outside the budget** | — | 112/213 |
| 4 | 214 PDFs | **59** | 171/213 |
| 5 | 214 PDFs | 33 | **204/213** |

Two slices with a full cache measured 92 documents; three slices with a filling cache measured 112.
The rate does not fall because the documents get harder — it falls because each slice is paying for the
cache the previous one did not finish.

## The tool

`tools/p2w-bench/prefill.py` does exactly what `prerender()` does — same binary, same
`--convert-to pdf`, same outdir, one `-env:UserInstallation` profile per process, twelve documents per
launch — outside the scoring budget. It writes only PDFs into `p2w/pre`, deletes nothing, and takes a
list of `.docx` with no cached PDF from the corpus itself.

    # after corpus-convert.py --ensure, before the first score-slice.py
    python3 tools/p2w-bench/prefill.py 250      # repeat until it says TOTAL n of n
    python3 tools/p2w-bench/score-slice.py --budget 245 --outer 280

82 documents filled in 4 min 4 s + 2 min 42 s (the first launch pays a 235 s profile warm-up; every
later launch of the same profile converts twelve documents in 9 s). Those 82 documents cost the scorer
about three slices of measurement to reach.

## The 10 documents this does not rescue

After 204/213 the same 10 are unmeasured on every pass, and they are not a budget artefact:

    041122-Account_Opening_Form            412_page_labels_roman
    324_loan_amortisation_schedule         416_many_tiny_pages
    Account_Opening_Form_Fillable_filled   bank-statement-5-pages
    Prakashan_Print_Fidelity_Handbook      gst-invoice-multipage-item-table
    table-across-page-break-repeated-header  very-long-single-column-table

Five of them lost their cached PDF to a prerender retry that deleted the target and then failed to
re-convert it. A prefill of the four missing ones converted **1 of 4 in 200 s** — the other three are
genuinely long soffice conversions, not launches that never got a chance (`mobile-bill.docx`, one of the
ten named in the run log, converts by hand in **16 s**, so "no render" there was the budget-exhausted
path, not the document).

`rank.py:189` will not publish below 212 scored (`gate._expected_docs()`, `rank.py:249`), so these three
documents are the whole distance between a measured corpus and a published table.

## What would prove this wrong

A run that fills the cache to 214/214 first and still measures fewer than 50 documents in a 245 s slice;
or a document from the ten that converts in under 30 s by hand and still fails inside a slice.
