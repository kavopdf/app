# The scoped auto line box closed 48 of the refusals it was aimed at; 78 still overrun

**08 Dec 2026 · gverify run 15:22 · measured, not argued**

The store's 190 `page_count_refused` records were all taken at 07:15 on engine `b9590f65`, before
`6fc88ecea` (the auto line box scoped to the page that overruns) landed at 09:09. A refusal that
predates the fix is not a measurement of the fix, so this run re-measured 180 documents on the tree
engine `8f71d2d3` through a real Drive round-trip: release asset -> `GOOGLEDRIVE_UPLOAD_FROM_URL`
(converts on arrival) -> PDF export -> `gverify.py --collect`.

## What the 180 re-measurements say

| | documents |
|:--|--:|
| refusals in the store before this run | 190 |
| refusals in the store after it | 142 |
| refusals that now score | 48 |
| refusals still refusing, on the tree engine | 78 |
| documents scored on the tree engine | 102 |
| of those, CLEAN (42/42) | 10 |

The clean count was 0 of 54 this morning. It is 10 of 102 now, and every one of the ten is a
document the fix's own commit is responsible for.

## What the 78 that still refuse look like

| overrun | extra sheet | documents |
|--:|:--|--:|
| 1 page | has text on it | 74 |
| 1 page | no text on it | 1 |
| 2 pages | has text on it | 1 |
| 8 pages | has text on it | 1 |
| 9 pages | has text on it | 1 |

**The class did not split in two; it shrank.** 74 of the 78 are still one page over with real text
on the extra sheet, which is the same shape the 31-document re-measurement reported - the line box
closes the page where it is the whole of the overrun, and these are documents where it is not.

The three that overrun by 2, 8 and 9 pages are a different failure: `041122-Account_Opening_Form`
renders 17 pages against a 9-page source, so it is not drift at all, it is a construct that does not
survive the conversion. It scored before (`verify_google.py` does not refuse) and it must not be
read as a near miss.

The stamp family is unchanged and was expected to be: `01`, `02`, `03` and `04` all render 2 pages
against a 1-page source with a drawing and a handful of words on page 2, which is the same result
the fixer's own table recorded for `365_recipe_card`.

## What this does not say

* Nothing about the 124 refusals left unmeasured. They are still stamped `b9590f65` and are the
  next run's work list.
* Nothing about LibreOffice: that leg was cleared in the same run, 244 of 244 on `8f71d2d3`, 0 failed.
* The capability table (`benchmarks/GOOGLE-VS-LIBREOFFICE.md`) is regenerated from the same results
  and is the first same-engine table since the fix: 102 pairs, both halves on `8f71d2d3`.
