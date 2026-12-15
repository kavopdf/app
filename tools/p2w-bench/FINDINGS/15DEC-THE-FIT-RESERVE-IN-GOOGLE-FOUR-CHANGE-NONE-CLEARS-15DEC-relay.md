# 15 DEC (relay) — THE FIT RESERVE, MEASURED IN GOOGLE FOR THE FIRST TIME: FOUR DOCUMENTS CHANGE, NONE CLEARS.

**Stage:** A, `[page-count]`. **Engine:** `514ec5c664d0e998`. Every number printed by
`tools/p2w-bench/gpage-local.py` (Drive → copy-to-Doc → export → PyMuPDF), head and arm built and
rendered by this run in the same harness.

---

## 1. The gap this closed

`-Dp2w.fitreserve` is the reserve the writer squeezes a page against
(`DocxWriter.java:2708`, `:2754`): a page whose flow exceeds `pageBudgetTw - fitReserveTw` is shaved by
`shaveToFit()`. The default is 96 twips (4.8 pt).

The 14 Dec run measured `fitreserve=300` on the **five LibreOffice refusals** and reported
`word/document.xml` changed on 5 of 5 with the page count identical on 5 of 5 - a regression risk with
no payoff, on the wrong renderer. It had never been rendered in **Google**, which is the renderer that
decides the class, and it had never been put in front of the thirteen Google refusals.

## 2. Measured

Four of the thirteen refusals change under `fitreserve=300` (the other nine are byte-identical, so
their counts cannot move):

| document | source | head (measured here) | fitreserve=300 |
|---|---:|---:|---:|
| 041122-Account_Opening_Form | 9 | 12 | 12 |
| Account_Opening_Form_Fillable_filled | 9 | 12 | 12 |
| 300_prescription_rx | 1 | 2 | 2 |
| 330_cad_drawing_sheet | 1 | 2 | 2 |

**Zero cleared, zero broken.** The reserve moves bytes and no page count, exactly as the LO leg said,
and the Google leg now says the same thing on the renderer that matters.

## 3. What that means

The reserve is not the lever, and that is worth knowing rather than assuming: it changes the *shave
threshold*, and `shaveGapThatCanPay()` refuses every gap below `FOOTER_SHAVE_MIN_TW = 1500`
(`:1339`) - measured on the full corpus with no floor, 66 documents changed and
`363_warranty_card` went 7.63 to 38.24 on the LibreOffice leg. So on a page that owes 200-600 twips
there is nothing a larger reserve can take, and the four documents it touches are not the four that
need it.

## 4. Also converted, not measured

`-Dp2w.pitchinline=1` changes all thirteen (document-wide, as the ledger says) and the ledger already
records its price: 101 of 243 documents lost on the LibreOffice pixel leg (arm #4 in
`16DEC-PAGE-COUNT-ARMS-TRIED-AND-UNTRIED-VS-THE-15-google-refusals.md`). It was **not** put in front of
Google this run - thirteen Drive round trips to confirm a cost that already forbids landing it - and
this line is here so the next run does not read its absence as an unmeasured arm.
