# ROW 1 IS A RIGID ~2 pt SHIFT, AND A GLOBAL OFFSET IS MEASURED AND REFUSED

Relay run, 20 Dec 04:16 IST. Slot claimed after a forced release of the :50 run (heartbeat 64.6 min
old against `CLAIM_STALE_MIN["fixer"] = 45`).

**Stage: B. Google refused 0 of 244 and LibreOffice refused 0 of 244, so Stage A is closed and the
pending list is the work.** `pending.py` prints 194 rows; row 1 is `regression:mutual-fund-statement`.
This is attempt 3 on that row, recorded `lead`. **No change was landed and none was committed.**

## What the row says, and what HEAD actually produces

The row reads `share5 12.05 -> 19.50 (+7.45)` against `RANKING-BASELINE.csv` (15 Nov) and
`Google on this engine 42/47`.

    python3 tools/p2w-bench/measure1.py mutual-fund-statement
    mutual-fund-statement   share5 19.50  share10 0.03  median 1.92  max 5.76
                            displacement/content-present-wholly-displaced  recall 100.00

Reproduced exactly. **The shape of the number is the finding**: `share10` is 0.03 and `max` is
5.76 pt. Every source ink pixel is within 10 px of our ink and none is further than 5.76 pt. That is
not scattered damage; it is one rigid offset sitting just past the 5 px threshold. The 15 Nov
baseline decays smoothly (33.32 -> 11.87 across share1..share10), i.e. scattered error, and scores
12.05. **The current document is geometrically tighter than the baseline and scores worse, because
share5's threshold lands in the middle of a uniform shift.**

## The shift, measured

Rendered our `.docx` and the source PDF at 150 dpi and searched every rigid `dy` in −12..+12 px:

| page | share5 at dy=0 | best dy | share5 after |
|---|---|---|---|
| 1 | 23.84 | +4 px (1.92 pt) | **0.42** |
| 2 | 5.13 | +5 px | **0.27** |

Ink extent, page 1: top src **89 px**, ours **84 px**; bottom src **1038 px**, ours **1030 px**. The
whole page is laid ~2.4 pt too high, uniformly. One 48-twip error in the first line's placement
would account for it, and would take this document from 19.50 to about 0.4.

## The two levers in the tree are inert on this document

    P2W_JAVA_OPTS="-Dp2w.autoFirst=0" measure1.py mutual-fund-statement   -> share5 19.50
    P2W_JAVA_OPTS="-Dp2w.autoFirst=1" measure1.py mutual-fund-statement   -> share5 19.50

Byte-for-byte the same verdict, because the first paragraph is written in the **auto branch with
`w:line="240"`** (`boxTw` = 1.15 x 10.5 x 20 = 242). The page-first correction there is
`(1 - 0.8) * (242 - 240) = 0.4 twips`. The 48-twip term the code comments describe belongs to the
hairline variant, which this document does not use. So `p2w.autoFirst` cannot reach this defect and
toggling it proves nothing either way about the document.

## A global vertical-offset change is MEASURED AND REFUSED

The obvious general fix — move every page down by the 2.4 pt — was tested on the data before it was
tested on the engine. 19 documents rendered (`soffice`, the tree's own `out/*.docx`): the 14 worst by
share5 plus 5 clean controls (share5 0.00).

| document | share5 | best global dy | after |
|---|---|---|---|
| Account_Opening_Form_Fillable_filled | 98.71 | −5 | 98.71 |
| 041122-Account_Opening_Form | 98.71 | −5 | 98.71 |
| Prakashan_Print_Fidelity_Handbook | 81.38 | +5 | 81.07 |
| itr-computation-with-slab-table | 79.41 | −8 | 71.80 |
| 66_two_col_footnotes_bottom | 78.19 | −1 | 78.17 |
| 77_arabic_rtl_document | 74.77 | −5 | 74.20 |
| legal-indian-court-03 | 73.54 | +4 | 71.20 |
| eq-mixed-06 | 72.49 | +3 | 71.59 |
| product-catalogue-code-left-price-right | 72.42 | +5 | 70.17 |

**The winning `dy` scatters across the whole −8..+8 range and disagrees page-to-page inside one
document** — `Account_Opening_Form`'s nine pages win at `[4, −5, −5, −5, 0, 0, 7, −5, 0]`. Histogram
of document-best `dy`: −8:1, −5:4, −4:4, −3:2, −1:1, +3:1, +4:2, +5:3, +8:1. And the documents that
carry the worst share5 do not move at all (98.71 -> 98.71 twice). So there is no corpus-wide offset
to correct: `mutual-fund-statement` is the exception that has one, and a global shift would move 244
documents to fix one. **Refused on the measurement, not on a preference.**

## Why the page-first construct is not rebuilt

Adding the missing ~48 twips to each page's first line is precisely the `pageFirst` term
`DocxWriter.spacing()` already carries, and the brief already measured its cost: with it,
`Prakashan_Print_Fidelity_Handbook` goes **10 -> 11 sheets** in LibreOffice. Google page count is the
primary gate and refusals are at zero on both renderers; rebuilding a construct with a measured
page-count cost to chase a LibreOffice proxy number is the trade `OWNERSHIP.md` forbids. This row
stays open as a `lead` with the mechanism named, not closed.

## What the next run should do with this row

The defect is the **baseline, not the document**. `share5 12.05` is a 15 Nov number from a build
`RENDERER-REBASELINE.json` records as `unrecorded`, and the same file lists four documents whose
*identical `.docx` bytes* score 5.82 -> 15.51, 8.10 -> 12.47, 2.80 -> 6.39, 5.23 -> 8.47 across that
boundary. A `share5` rise across it is not attributable to the engine. `pending.py:_regressions()`
compares the two CSVs with no renderer test at all — `RANKING-BASELINE.csv` has no `renderer` column
(it stops at `pages`) — so all 86 `regression` rows in the queue rest on a comparison the repo's own
evidence says is not a measurement of the engine.

The honest next step is **not** to delete those rows and **not** to re-sort `pending.py`: it is to
give the comparison the stamp it is missing, so a row can say "rise, instrument unattributable" and
the run stops spending slots on rises that no engine change can lower. That is a change to the
instrument with a proof behind it, and it needs its own run.
