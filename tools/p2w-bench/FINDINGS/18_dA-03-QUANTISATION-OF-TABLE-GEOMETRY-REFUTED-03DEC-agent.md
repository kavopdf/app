# 18_displacement: removing the whole-point quantisation of ruled-table geometry is inert

Agent measurement, 3 Dec 2026, deployed by fixer run 20:26. Hypothesis tested: `pointKey`
(`PdfToWord.java:7803`) rounds both axes to whole points for hashing, and `keyX`/`keyY` (`:7806-7808`) decode
that integer back out into the cell rectangle (`:7859`, `:7873`), so `colX`/`rowEdge` reach DocxWriter as whole
points and `w:trHeight` is a difference of two rounded edges (`DocxWriter.java:6460`). A fractional pitch would
then declare an alternating ladder of row heights.

## The change

A `meanX`/`meanY` pair that recovers the un-rounded coordinate from the edges already in the bucket
(`snapEdges` averaged them at `:7742-7743`), used for the cell rectangle while the lookup key stays on the
rounded integer. Applied in the agent's clone only; never committed.

## Measurement

The patch is real and correct at the value: on `marksheet-university-consolidated` the table's rows declared
`trHeight` 350, 370, 350, 370 ... (a 17.5/18.5 pt alternation) for a page whose own rule pitch is 18.40 pt on
every row (PyMuPDF: 21 of 27 rule gaps are 18.4 pt). After the patch: a uniform 358. Corpus-wide, of 156
documents with a baseline copy, **120 were byte-identical, 35 changed geometry, 1 unreadable in the snapshot**
(`legal-pleading-us-02`, a bad zip in the pre-patch copy, not attributable to the patch).

And it moves nothing:

| document | before (LibreOffice) | after (LibreOffice) |
|:--|:--|:--|
| marksheet-university-consolidated | 46/47, 18 FAIL, med_dy -3.5, worst 7.5, n_out 95/164 | identical |
| eway-bill | 46/47, 18 FAIL, med_dy -4.0, worst 7.1, n_out 86/129 | 46/47, med_dy -4.0, worst 7.11 |
| 306_clinical_protocol_synopsis | 45/47, med_dy -4.3, worst 4.7 | identical |
| balance-sheet-and-profit-loss | 46/47, med_dy -5.0, worst 11.5 | identical |

0 documents move toward clean, 0 move away.

## Verdict

REFUTED. The quantisation error is bounded and alternating (mean zero), and the check fails on accumulation,
so removing it is arithmetically invisible. The residual lives in the table's top offset and the ladder law,
not in the pitch. Direction not tested: the three `wp:positionV` emitters (`DocxWriter.java` ~2660, ~3023,
~5651) are `relativeFrom=page` and Google ignores them, so vertical position is decided by paragraph spacing -
that remains the live lead, and eway-bill's uniform -2.7 pt shift in Google is the document to test it on.
