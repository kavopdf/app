# 18_dA-12 (31 Dec 2026) — is there a document-visible predicate separating attempt 86's two losers from the other 34?

Question asked of sub-agent A this run. Read-only; it rebuilt the 36-document set itself (diffed
`word/document.xml` HEAD vs the attempt-86 arm: exactly 36 moved; every document the attempt-86
finding names is in the set; all 36 carry `relativeFrom="page"` anchors only, 0 `w:txbxContent`,
0 `wp:inline`).

Measured 25 features over the 36 and swept 912 distinct atomic threshold predicates (all cut-points
of all features, >=/<=/>/<) plus every 2-term AND and 2-term OR.

**Verdict: no predicate.** No single feature and no 2-term combination separates
{300_prescription_rx, 334_patent_document} from the other 34. The only zero-false-positive atom is
`max w:sz >= 52 half-points` (26 pt), which catches 300 alone (300's 26 pt "Rx"); the only 2-term
with recall 2/2 is `bold runs in 11-12` (4 documents, precision 2/4, incidental).

Other measured rows (positives = 300, 334; n = 36): source pages == 1: 36; has w:tbl >= 1: 29;
w:tbl == 0: 7; anchored shapes >= 43: 21; DejaVuSans auto paragraphs >= 12: 14; paragraphs changed
by the arm >= 12: 12; source min DejaVuSans span == 6.0 pt: 7; page fill >= 95 %: 9; bottom slack
<= 40 pt: 11; any w:before >= 300 pt: 13; distinct w:sz values >= 6: 23.

Note: the two costs have different mechanisms (300: Google page count 1 -> 2; 334: 59_shape_anchor),
so one scoping predicate would have to predict two unrelated outcomes.
