# The duplicate cell is an untrimmed paragraph model — and removing it does not move the page count

19 Dec 2026, fixer run. Row: `page-count:041122-Account_Opening_Form` (STAGE A, Google refused 3,
LibreOffice refused 0). Attempt 24 on the row.

This finding does two things. It names the mechanical cause of the duplicated text in the two
Account Opening Form tables, which four previous runs treated as legitimate content. And it
**refutes, by measurement, the diagnosis this repo has recorded for that text** — the claim that the
1 pt paragraphs in the 456-twip sliver are what grows the row and spills the sheet. They are not.

## 1. What the document contains

`041122-Account_Opening_Form` and `Account_Opening_Form_Fillable_filled` each render 12 pages in
Google against a 9-page source. Table 18 (FORM NO.60) is 24 rows, grid
`[363, 10636, 456]` twips, `tblInd 456`.

Seven rows carry the same words **twice**:

| row | column 1 (10636 tw) | column 2 (456 tw = 22.8 pt) |
|---|---|---|
| 1 | 271 chars, one welded run, default size | 266 chars, 6 paragraphs, `w:sz 2` |
| 15 | 87 chars | 85 chars, 3 paragraphs |
| 18 | 230 chars | 229 chars, 2 paragraphs |
| 19 | 337 chars | 335 chars, 3 paragraphs |
| 20 | 201 chars | 198 chars, 3 paragraphs |
| 21 | 207 chars | 204 chars, 3 paragraphs |
| 22 | 1587 chars | 1571 chars, **17** paragraphs |

The sliver's copy differs from the wide column's only by the spaces at line boundaries — the
signature of the same glyphs grouped two ways. The source page draws `Annexure-1` **once**
(`page 7, x0=513.6`), so this is not in the document.

## 2. The cause

`PdfToWord`, the ruled-table pass. The page's grid is found with four columns —
`xs = [0.0, 22.802, 40.9421, 572.723, 595.4]`. Column 0 (0.0–22.8 pt) holds no text, so the
all-empty-column guard drops it: `keep = [1, 2, 3]`, `cols` becomes 3.

Five arrays are trimmed with `keep` — `cells`, `faces`, `firstX`, `firstY`, `colours`. The sixth is
not:

```java
t.shapeParas(rows, cols);                                  // cols is now 3
for (int rr = 0; rr < rows; rr++)
    for (int cc = 0; cc < cols; cc++) {
        List<Table.CellPara> cp = parasOfLines(pieces.get(rr).get(cc));   // pieces still has 4
        if (cp.size() >= 2) t.paras.get(rr).get(cc).addAll(cp);
    }
```

`pieces` keeps its **4** entries. So `cc = 2` reads the ORIGINAL column 2 — the text column — and
writes those paragraphs into the TRIMMED column 2, the 22.8 pt sliver. Every multi-line cell's
paragraph list lands one column to the right of the text it belongs to.

Proved by probe, not by reading:

```
RULEDPASS top=0.0 rows=24 cols=3 xsOrig=[0.0, 22.802, 40.9421, 572.723, 595.4]
          keep=[1,2,3,] piecesCols=4
RULEDPARA r=1  c=2 n=6  text=Annexure-1 ...                          cellText=<null>
RULEDPARA r=15 c=2 n=3  text=14 In case of transaction in joint names cellText=<null>
RULEDPARA r=22 c=2 n=17 text=Veri�cation ...                          cellText=<null>
```

`cellText=<null>` on every one: the cell the paragraphs are written into holds no text at all. A
second table on the same page shows the same shift with a *populated* target —
`RULEDPARA r=1 c=5 text=Proof of ... cellText=Proof of Address` — so the defect is not only
"empty cell gets text", it is "cell gets the paragraphs of its left neighbour".

The instrument is `tools/engine-verify/TableDump.java` (new, committed with this finding):
`java -Dp2w.cellDbg=1 com.kavopdf.app.engine.TableDump x libs/aar/assets <pdf> <page>`.

## 3. The fix that was measured, and what it proved

Trimming `pieces` with `keep`, exactly as the five other arrays are trimmed:

```java
List<List<List<Line>>> trimmedPieces = new ArrayList<>();
for (int r = 0; r < rows; r++) {
    List<List<Line>> prow = new ArrayList<>();
    for (int k = 0; k < keep.size(); k++) prow.add(pieces.get(r).get(keep.get(k)));
    trimmedPieces.add(prow);
}
pieces = trimmedPieces;
```

Measured, built, both renderers, before and after:

| | before | after |
|---|---|---|
| adjacent duplicate cells, 041122 | 7 | **0** |
| adjacent duplicate cells, Fillable | 7 | **0** |
| LibreOffice pages, both forms | 9 / 9 | 9 / 9 |
| **Google pages, 041122** | **12** | **12** |
| text recall, 041122 | 99.68 | 99.64 |

The structural result is right: the text column now carries its own source lines as 6 / 3 / 17
paragraphs at the page's own sizes, and the sliver is empty.

**Google did not move.** That is the finding.

## 4. What that refutes

`DocxWriter.java` around :10278–10300 records the opposite as measured fact:

> "Measured on Account_Opening_Form page 7 row 22: cell 2 is 456 tw (22.8 pt) wide and holds the
> row's text as seventeen 1 pt paragraphs whose w:before sums to 4016 tw (200.8 pt) ... the
> renderer lays those paragraphs on 2.5 lines each and the row comes out 251.5 pt. The 20 pt is
> what put the page-number row - and the whole of the following page - onto a tenth sheet."

The 17 paragraphs were removed from that cell, in the bytes, and Google still renders 12 pages.
So the 20 pt is not what carries the tenth sheet, and the `wrapDeficitTw` shaving built on that
premise is shaving a cell that no longer exists in the form it describes. The comment is not a
description of the engine — it is a description of a **defect** the engine was producing, read as
intent.

**The comment itself is left in place.** `engine_now()` fingerprints the engine SOURCE TEXT, so
editing that comment moves the engine fingerprint and invalidates all 244 measurements — a doc-only
correction would cost a 35-minute re-score. This finding is the correction, and it names the lines.
Any run that next edits `DocxWriter.java` for another reason should fix the sentence in the same
commit, when the re-measure is being paid for anyway.

## 5. Why the fix was still not landed

The full corpus, on the rebuilt engine, 243 of 243 scored:

```
15 documents WORSE, 0 better
  66_two_col_footnotes_bottom            2.92 -> 78.06
  gst-invoice-horizontal-rules-only      0.38 -> 46.21
  eq-inline-01                           6.16 -> 38.86
  600_reviewed_invoice_with_annotations  8.22 -> 38.53
  eq-matrix-05                          23.67 -> 32.78
  69_two_col_legal_numbered_clauses      2.53 -> 17.71
  magazine-2col-pullquote-spanning       2.58 -> 12.72
  322_mutual_fund_factsheet              0.00 ->  7.04
  script-mixed-indian-07                 6.39 -> 13.37
  ... 6 more
```

The trimmed model gives *every* affected cell its own line structure, so 24 documents change shape
and 15 of them get worse. The correct narrowing is not "trim everything": it is **refuse to write a
paragraph list into a cell whose own text is empty** — the sliver case — and leave every populated
cell on its welded string exactly as it is. That variant was not measured this run; it is the next
attempt, and it must be measured the same way: duplicates to 0, Google before/after, full corpus.

Reverted. `regress.py --check` PASS on the reverted tree, engine `4c4ab5349244b4f2`.

## 6. Two pipeline facts found on the way, which cost this run real time

1. **`corpus-changed.py --record` and `grestamp.py --stamp` are not enough on their own.** After an
   engine change and a revert inside one run, `score-slice.py` reported `DONE - 243/243 scored`
   without re-measuring, and `rank.py` published a table carrying the *other* engine's scores
   (`66_two_col_footnotes_bottom` 78.06 against a direct measurement of **2.92**). The freshness key
   survived a byte change. A direct `measure1.py` run on the reverted tree is what settled it.
   **`regress.py --check` is not a measurement — it compares a table to a table.** Before trusting
   a published RANKING.csv after any engine round-trip, measure one document by hand.

2. **The commit gate works.** It refused every push while the tree carried an unmeasured engine,
   and it refused the worse table. That is the gate doing its job, and it is why this run ends with
   a reverted tree and a measured finding rather than a landed regression.
