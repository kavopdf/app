# ConvertOne does not run the carrier merge, so a "HEAD build" probe is not HEAD

**15 Dec 2026, fixer slot 19:59-**

## The trap

`corpus-convert.py` converts the corpus through `convert_shard()`, which runs `ConvertAll` on a shard
directory and then calls `_merge_carriers(docx)` before writing the cache key. `ConvertOne` - the
obvious tool for "convert one document and look at it" - has no merge at all, and nothing says so.

Measured on this pod, engine cfc62ded2403cb34, same source PDF:

    041122-Account_Opening_Form.docx  via ConvertOne         ebe08143a352fcfe
    041122-Account_Opening_Form.docx  via corpus-convert/out 401ed43c470cd6c2
    the merge folds 179 carrier paragraphs on that document, and 401ed43c470cd6c2 is what
    `_merge_carriers` makes of ebe08143a352fcfe

Two independent `ConvertOne` runs agreed with each other, which is exactly what makes this
dangerous: a run that probes with ConvertOne, sees two runs agree, and compares against the corpus
concludes "the pod's prebuilt out/ is not a HEAD build" - and rebuilds 244 documents to chase a
difference that is its own instrument.

## What it cost here

Nothing, because the hash was checked against the merge before it was written into anything. The
suspicion - "the stamp says cfc62ded but the bytes say another engine" - was one `_merge_carriers`
call away from being false, and it was going to be the headline of the report.

## The rule

A single-document probe must go through the same two steps the corpus does:

    ConvertOne <pdf> <outdir>   then   _merge_carriers(<outdir>/<name>.docx)

`tools/p2w-bench/gpage-local.py` and `gmeasure.py` exist because a locally built .docx needs the
Google leg too; this is the same class of defect one layer down - a probe that does not use the
pipeline's own path measures a different document.
