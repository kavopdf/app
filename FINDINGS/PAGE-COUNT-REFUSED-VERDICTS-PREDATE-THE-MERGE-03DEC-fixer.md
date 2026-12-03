# The eight page-count refusals have never been measured on a merged .docx

03 Dec, fixer slot 15:50. Local measurements only - this pod carries no Google credential, so nothing
here is a Google verdict. It is the measurement that says what the next gverify pass must look at.

## The claim being tested

`merge-anchor-carriers.py` exists because `DocxWriter.anchorShape()` writes one carrier `<w:p>` per
anchored box and Google bills each one ~0.83 pt, so eight documents drew a blank page and were refused
before scoring (`status: page_count_refused`). The merge was wired into the path the corpus actually
takes (`convert_shard`) at **08:37:56 UTC today** (`1003ddf0`), after three earlier commits had wired it
into `convert_one`, which the corpus never calls.

## What the store says about those eight

    document                                verdict at              engine              status
    041122-Account_Opening_Form             2026-12-03T08:07:47     e2e92d44fae74de4    page_count_refused
    05_round_company_seal_curved_text       2026-12-03T08:09:37     e2e92d44fae74de4    page_count_refused
    350_question_paper                      2026-12-03T08:09:39     e2e92d44fae74de4    page_count_refused
    401_trifold_brochure                    2026-12-03T08:09:38     e2e92d44fae74de4    page_count_refused
    60_page_border                          2026-12-03T08:09:37     e2e92d44fae74de4    page_count_refused
    Account_Opening_Form_Fillable_filled    2026-12-02T22:32:19     e2e92d44fae74de4    page_count_refused
    Prakashan_Print_Fidelity_Handbook       2026-11-29T20:04:47     f4ce54f257d15f1c    page_count_refused
    itr-computation-with-slab-table         2026-11-29T20:04:38     f4ce54f257d15f1c    page_count_refused

**Every one of these verdicts predates the 08:37 merge** - five by thirty minutes, two by four days. So
the eight documents the corpus calls unscorable have never been offered a merged `.docx`.

## What the merged output does on this pod

Cold pod, `pod-prep.sh`, 244 documents converted, stamp `{"engine":"e2e92d44fae74de4","documents":244}`.
Then LibreOffice, which is a proxy and not the truth, on the eight:

    document                                carriers in out/   LO pages   source PDF pages
    041122-Account_Opening_Form                       12          10          9    differs
    05_round_company_seal_curved_text                  1           1          1    MATCH
    350_question_paper                                 0           1          1    MATCH
    401_trifold_brochure                               2           1          1    MATCH
    60_page_border                                     1           1          1    MATCH
    Account_Opening_Form_Fillable_filled              12          11          9    differs
    Prakashan_Print_Fidelity_Handbook                 15          11         10    differs
    itr-computation-with-slab-table                    1           1          1    MATCH

**Five of the eight now draw the source page count.** They were refused on a `.docx` this code never
touched. What they need is a gverify re-measure, not a fix. That is the cheapest eight documents in the
corpus: they are not "8 defects", they are 8 stale verdicts.

## The lead that was refuted, so nobody spends a slot on it

The three that still differ are exactly the three that carry 12, 12 and 15 carrier paragraphs - the
documents the consecutive-only merge cannot fold. The obvious next move is to fold them anyway. It was
prototyped and measured, and it does not work:

- A fold that replaces the span from the first carrier to the last one **destroys every paragraph in
  between**: `041122-Account_Opening_Form` went from 9 source pages to **1**, and the 4 MB handbook to 1.
  This is the shortcut to avoid; the consecutive-only rule exists because of exactly this.
- A correct fold - delete each carrier paragraph, append its runs to the first, keep everything else -
  folds 11, 11 and 14 carriers and leaves the LibreOffice page count **unchanged** at 10, 11 and 11.

So the remaining overflow on those three is not carrier-caused. Carrier folding is finished as a lead:
it has done what it can (5 of 8) and the rest is a different construct.

## What is still unexplained

Two documents still fold when the helper is called on them by hand, after a corpus conversion that runs
the same helper: `65_two_col_full_width_figure_caption` (25 carriers, folds to 1) and
`69_two_col_legal_numbered_clauses` (36 carriers, folds to 1). Called directly through
`convert_shard` - in this process and inside a `ProcessPoolExecutor` worker - both fold correctly, so the
function is right and something in the corpus run skipped or lost the write. `_merge_carriers()` catches
every exception and returns 0, so a failure here is invisible. That silent catch is where the next run
should look first. Neither document is page-count refused, so this is a cleanliness question, not a
scoring one.
