# The six LibreOffice refusals, audited; and the floored-line unit fix narrowed to six documents

**15 Dec 2026 · measurement run · engine `d7195d02345f1a1a` (tree HEAD `daf991ac2428a2`) · nothing
landed, no engine file edited, nothing reverted because nothing was changed**

This run measured the six LibreOffice page-count refusals on the current engine, named for each one
the construct that places the surplus page with file:line evidence, and then measured a narrowing of
the floored-line unit fix (`DocxWriter.java:313`, written at `317-318`) that fires on **6 of 244**
documents instead of 53.

Two CSVs come with it:

    lo-refusals-audit.csv              the six, one row each, with the construct and the file:line
    floored-line-narrowing-set.csv     all 68 documents that have a floored paragraph, with the two
                                       clauses evaluated and the resulting selection (6 rows =1)

---

## 0. What was run, in order

```
git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS
bash tools/p2w-bench/corpus-fetch.sh
  -> "corpus: 244 PDFs, 244 scored in RANKING.csv, 0 missing"
bash tools/p2w-bench/build-engine.sh
  -> "engine built - ConvertAll ready (7s)"   (no javac on the image; the script fetched a JDK)
python3 -c "... corpus-convert.engine_now()"
  -> d7195d02345f1a1a        <- the engine fingerprint every number below belongs to
```

Conversion of the six, with the engine's own per-page charge:

```
cd tools/engine-verify
CP="out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar"
java -Dp2w.debugFlow=1 -cp "$CP" ConvertOne /scratch/work/p2w/corpus/<doc>.pdf /scratch/work/out6
```

Render and page count:

```
soffice --headless --convert-to pdf --outdir /scratch/work/out6/pdf <doc>.docx
python3 -c "import pymupdf; print(pymupdf.open(p).page_count)"
```

Whole corpus, one JVM (this is what the narrowing set is computed on):

```
java -cp "$CP" ConvertAll /scratch/work/p2w/corpus /scratch/work/corpus244
  -> "done: 244 files, 0 failed"   (real 0m34.9s)
```

Every number in this file comes from one of those commands. The two numbers I quote from the 14 Dec
finding (the 15 pixel regressions, and the 23 documents it improved) are labelled as that finding's
and are not mine.

---

## 1. The six, reproduced

| document | LO pages (my render) | `benchmarks/gverify-lo/*.json` | source pages |
|---|---|---|---|
| 041122-Account_Opening_Form | 10 | 10 | 9 |
| Account_Opening_Form_Fillable_filled | 10 | 10 | 9 |
| 78_mixed_english_devanagari_line | 2 | 2 | 1 |
| legal-indian-court-03 | 3 | 3 | 2 |
| newspaper-2col-fullwidth-headline | 2 | 2 | 1 |
| script-tamil-01 | 2 | 2 | 1 |

The store's `01_page_count` rows for all six carry `"engine": "d7195d02345f1a1a"`, i.e. they are
measurements of the engine in the tree, and my own renders reproduce them exactly.

---

## 2. The audit table

| document | LO | src | page that overflows | the construct that places the surplus | file:line |
|---|---|---|---|---|---|
| 041122-Account_Opening_Form | 10 | 9 | **p8** — rows 22–23 of the 24-row Annexure-1 table (the tail of source page 7) | the form table's rows are declared `w:trHeight … w:hRule="atLeast"` + `w:cantSplit`. LO lays each row at max(declared, its wrapped content); the table then needs ~1072 pt on an 842 pt sheet and row 22 spills to a new sheet | `DocxWriter.java:9059-9060` |
| Account_Opening_Form_Fillable_filled | 10 | 9 | **p8** — same table, same rows | same | `DocxWriter.java:9059-9060` |
| 78_mixed_english_devanagari_line | 2 | 1 | **p2** — one line, the last (`कर्नाटक राज्य अनुवाद विभाग, बेंगलुरु ५६० ००९`); p1 ends at y=815.3 of 841.9 | the floored line: 10 paragraphs written `w:line="13" w:lineRule="auto"`. LO clamps a proportional spacing to half a line — 7.50 pt where the pitch is 0.65 pt — +6.85 pt each, 68.5 pt in all | `DocxWriter.java:313` (the twip count) / `317-318` (written under `lineRule="auto"`) |
| legal-indian-court-03 | 3 | 2 | **p2** — 3 lines of source page 1 ("present suit.", "7. The suit is within the period of limitation…", "8. No part of the claim has been satisfied…"), the first placed at y=**-3.9**, above the sheet | the floored line: 24 paragraphs at `w:line="13" lineRule="auto"`, +6.85 pt each = 164.2 pt | `DocxWriter.java:313`, `317-318` |
| newspaper-2col-fullwidth-headline | 2 | 1 | **p2** — the whole two-column body block | the single-row two-cell layout table written `w:cantSplit` + `w:trHeight="11667" w:hRule="exact"` (583.35 pt). Page 1 carries only the masthead band down to y=343.5, leaving 498.4 pt; the row cannot split, so LO moves it whole to page 2, where the cell's first paragraph `w:before="3821"` (191.05 pt) puts the first line at y=229.6 | `DocxWriter.java:3973-3975` |
| script-tamil-01 | 2 | 1 | **p2** — 13 lines (a totals row and a note); p1 ends at y=799.6 | the floored line: 25 paragraphs at `w:line="13" lineRule="auto"`, +6.85 pt each = 171.2 pt | `DocxWriter.java:313`, `317-318` |

The engine's own charge for the page that overflows, from `-Dp2w.debugFlow=1`:

```
041122-Account_Opening_Form        page=7 flowTw=16842 budgetTw=16841 overTw=+1    writtenTw=16730
Account_Opening_Form_Fillable…     page=7 flowTw=16842 budgetTw=16841 overTw=+1    writtenTw=16730
78_mixed_english_devanagari_line   page=1 flowTw=14659 budgetTw=16836 overTw=-2177  writtenTw=14386
legal-indian-court-03              page=1 flowTw=15640 budgetTw=16836 overTw=-1196  writtenTw=16397
newspaper-2col-fullwidth-headline  page=1 flowTw=16386 budgetTw=16836 overTw=-450   writtenTw=16674
script-tamil-01                    page=1 flowTw=13805 budgetTw=16836 overTw=-3031  writtenTw=13482
```

On five of the six the engine reports the page **fits** (negative `overTw`) and the renderer
disagrees. That gap is the subject of the rest of this file.

---

## 3. How each construct was proved, not reasoned

The proof in every case is a surgical edit to a **copy** of the emitted `.docx` (never the engine),
re-rendered with `soffice`. The copies are in `/scratch/work/surg/`; the engine is untouched.

### 3a. 041122 and the Fillable form — `w:hRule="atLeast"` on the form table

The body's child 523 is a 24-row table. Its declared row heights:

```
row 22  trHeight=4630 hRule=atLeast cantSplit   'Verification I, ______…'
sum of all 24 rows' trHeight = 16649 tw = 832.5 pt
```

832.5 pt is *under* the 842 pt sheet, which is why the engine's page model is happy. What LO does
with `atLeast` is lay the row at its **content** height, and the content is taller than declared
because the cells wrap:

```
rendered, LO page 7: rows 0..21 span y=0.3 .. 747.1   (746.8 pt)
rendered, LO page 8: row 22 spans y=0.3 .. 325.6      (325.3 pt, declared 231.5 pt)
                      that cell renders 29 lines against 17 written paragraphs;
                      the next cell renders 42 lines.
table as LO lays it  ≈ 1072 pt   against an 842 pt sheet
```

Three surgeries, three answers:

```
w:hRule="atLeast" -> "exact" on all 88 rows       ->  9 pages   (source 9)
remove every <w:cantSplit/>                        -> 10 pages   (unchanged)
remove the hard page break that follows the table  -> 10 pages   (unchanged)
```

So the surplus is the row **growing to its content**, not the split rule and not the page break.
Same surgery on the Fillable variant (93 rows): **9 pages**.

### 3b. newspaper-2col-fullwidth-headline — a `cantSplit` row of declared exact height

```
body child 8: <w:tbl> 2 columns (5272 + 5839 tw)
              <w:tr><w:trPr><w:cantSplit/><w:trHeight w:val="11667" w:hRule="exact"/></w:trPr>
              first cell paragraph: w:before="3821" w:line="240" w:lineRule="auto"
11667 tw = 583.35 pt;  page 1 has 498.4 pt left when the table starts (masthead band ends y=343.5)
```

```
w:trHeight 11667 -> 9500 (475 pt)   -> 1 page
w:before 3821 -> 0 on both gaps     -> 2 pages   (unchanged)
```

The row is 583.35 pt and cannot split, so it moves whole. Zeroing the big gap does **not** fix it,
which is the measurement that rules the gap out as the cause.

### 3c. 78, legal-indian-court-03, script-tamil-01 — the floored line

```
lineRule="auto" -> "exact" on the floored paragraphs only:
  78_mixed_english_devanagari_line   2 -> 1 page
  legal-indian-court-03              3 -> 2 pages
  script-tamil-01                    2 -> 1 page
```

That is the unit correction applied to those documents and nothing else, and it clears all three.
Their floored population, counted from the emitted `word/document.xml`:

```
78_mixed_english_devanagari_line   10 floored of  31 auto paragraphs, every one at w:line="13"
legal-indian-court-03              24 floored of  96 auto paragraphs, every one at w:line="13"
script-tamil-01                    25 floored of  41 auto paragraphs, every one at w:line="13"
```

---

## 4. The unit defect, re-measured on this pod

A three-paragraph-type probe `.docx` (11 pt, `w:sz=22`), rendered by the same `soffice`:

```
w:line="13"  lineRule="auto"    -> line pitch 7.50 pt   (7.5, 7.5, 7.5, …)
w:line="13"  lineRule="exact"   -> line pitch 0.65 pt   (0.7, 0.6, 0.7, …)  = 13 twips to the twip
w:line="240" lineRule="auto"    -> line pitch 15.00 pt  = one line of this face at 11 pt
```

So on this pod, at 11 pt:

    LO charges  half a line = 7.50 pt = 150 twips  for a floored paragraph, whatever the pitch is;
    the truth is the pitch itself (0.65 pt = 13 twips);
    the surplus is 137 twips = 6.85 pt per floored paragraph.

**The clamp is a fixed half-line, not a scaled pitch.** That single fact is what makes this class
hard, and it is the reason the 14 Dec pitch cut could not exist: the damage does not depend on the
pitch at all, so no predicate on the pitch can separate the documents the fix helps from the ones it
hurts.

---

## 5. The narrowing proposal

### 5a. The condition

Evaluate once per document, on the emitted body, and rewrite only when **both** clauses hold:

    For every paragraph whose spacing is  w:line="N" w:lineRule="auto"  with N < 240:

        clampTw(size) = round( 150 * size_pt / 11 )      # measured above: half a line, 150 tw at 11 pt
        surplus      = max(0, clampTw(size) - N)

    CLAUSE 1  (the clamp's own charge is big enough to move a page)
        sum of surplus over the document  >=  1370 tw   (68.5 pt)

    CLAUSE 2  (the floors are all one kind of fragment)
        the distinct values of N among those paragraphs  ==  1

    If both hold: write those paragraphs' pitch under w:lineRule="exact" (the field that means
    twips). Everything else in the document keeps the construct it has today.

1370 tw is not a round number picked for comfort: it is **exactly the surplus of
`78_mixed_english_devanagari_line`**, the smallest of the three refusals this has to keep
(10 floors x 137 tw). The cut is placed at the smallest measured thing it must select, not in the
middle of a gap.

### 5b. The exact set it selects on the full 244

Computed from `word/document.xml` of all 244 documents converted by `ConvertAll` (command in §0),
not estimated. **6 documents of 244:**

| document | floored paragraphs | distinct pitches | surplus (tw) | surplus (pt) | LO pages now | source |
|---|---|---|---|---|---|---|
| table-of-contents-dot-leaders | 31 | 1 | 3702 | 185.1 | 1 | 1 |
| legal-indian-court-03 | 24 | 1 | 3452 | 172.6 | 3 | 2 |
| script-tamil-01 | 25 | 1 | 3418 | 170.9 | 2 | 1 |
| legal-pleading-us-02 | 19 | 1 | 2862 | 143.1 | 2 | 2 |
| bank-statement-horizontal-rules-only | 19 | 1 | 1532 | 76.6 | 1 | 1 |
| 78_mixed_english_devanagari_line | 10 | 1 | 1370 | 68.5 | 2 | 1 |

All 68 documents that carry a floored paragraph are in `floored-line-narrowing-set.csv` with both
clauses evaluated, so the cut can be re-checked line by line.

### 5c. Why each clause is needed — both are load-bearing, measured

**Clause 1 alone selects a document the whole-document arm made worse.** With the surplus test and
no uniformity test the set is 10, and it includes `350_question_paper` (35 floors, surplus 1666 tw),
which the 14 Dec full-arm measurement scored **58.96 -> 62.64** — one of the 15 regressions.

**Clause 2 alone selects four more of them.** On uniformity alone the set is 20, and it includes
`77_arabic_rtl_document` (137 tw, 73.70 -> 78.47), `30_mixed_font_sizes_one_baseline_txtpos`
(111 tw, 7.13 -> 20.75), `343_air_waybill` (67 tw, 5.95 -> 8.70) and `332_bom_on_drawing`
(20 tw, 10.67 -> 11.44) — four more of the same 15.

**Together they select none of the 15.** The surplus of all 15, from the same scan:

```
46_chart_coloured_labels_body_text      339    55_sidebar_box_beside_body            60
eq-integral-04                         1174    brochure-3col-with-sidebar-box        607
350_question_paper                     1666    marksheet-subject-left-marks-right    210
406_passport_mrz_page                    55    77_arabic_rtl_document                137
343_air_waybill                          67     journal-2col-with-footnotes            72
332_bom_on_drawing                       20     gst-invoice-with-qr-code               88
form16-part-b                            55     purchase-order                         69
30_mixed_font_sizes_one_baseline_txtpos 111
```

`eq-integral-04` (1174) sits 196 tw (14 %) under the cut and is the nearest exclusion on clause 1;
`legal-pleading-us-01` (1274 tw, 9 floors at one pitch) is 96 tw (7 %) under and is the nearest
document excluded that the full arm *improved* (44.10 -> 0.87). That is the price of the narrowing:
it gives up pixel wins on documents where the clamp is a local nudge, in exchange for touching 6
documents instead of 53.

### 5d. Where it goes

The condition is document-level, so it needs no second pass through the flow: it is a rewrite of the
finished body, exactly like the two post-passes that already exist. At `DocxWriter.java:2749-2762`,
where `String xml = sb.toString()` is handed to `foldTopGapIntoMargin` and `footPart`, add one more
post-pass:

```java
xml = narrowFloorUnit(xml);   // no-op unless clause 1 and clause 2 both hold
```

`narrowFloorUnit` scans the same `<w:spacing …/>` tokens this report counted, reads each floored
paragraph's `w:sz`, and replaces `w:lineRule="auto"` with `"exact"` on those tokens only. Note that
it must run for single-page documents too: `78_mixed_english_devanagari_line` is one source page and
`result.pages.size() == 1`, which is the branch that also runs `foldTopGapIntoMargin` and
`footPart` — so the call belongs after both, where the body is final.

---

## 6. What this does to the six refusals

| document | under the narrowed condition | LO pages |
|---|---|---|
| 78_mixed_english_devanagari_line | **selected — cleared** | 2 -> **1** (measured, §3c) |
| legal-indian-court-03 | **selected — cleared** | 3 -> **2** (measured, §3c) |
| script-tamil-01 | **selected — cleared** | 2 -> **1** (measured, §3c) |
| newspaper-2col-fullwidth-headline | not selected — **still refused** | 2 |
| 041122-Account_Opening_Form | not selected — **still refused** | 10 |
| Account_Opening_Form_Fillable_filled | not selected — **still refused** | 10 |

The three that stay refused are the three whose surplus page the floored line does **not** place
(§2, §3a, §3b). Their constructs are a table row that grows to its content and a `cantSplit` row of
declared exact height; no change to the line unit touches them, and the 14 Dec arm's own result
(LO 6 -> 3) is the same split measured the other way round.

I also rendered the arm on the three selected documents that are *not* refusals, to check that
nothing's page count rises:

```
table-of-contents-dot-leaders         1 page (unchanged)
bank-statement-horizontal-rules-only  1 page (unchanged)
legal-pleading-us-02                  2 pages (unchanged)
```

---

## 7. What is measured and what is not

Measured by this run:

* the six refusals reproduce on `d7195d02345f1a1a`, and the store agrees;
* the construct and the file:line for each of the six, each proved by a surgery that changes the
  page count and by the surgery that does **not** (so the rival explanation is excluded);
* the engine's own per-page charge for each;
* LO's clamp constant (7.50 pt at 11 pt) and the exact-tick charge (0.65 pt for 13 twips);
* the floored population of all 244 documents, and therefore the exact 6-document selection set;
* the page count of all six selected documents under the arm.

**Not measured by me:** the pixel score (`share@5x`) of `bank-statement-horizontal-rules-only` and
`script-tamil-01` under the arm. Neither is named in either list of the 14 Dec finding — the
selection set's other four are all named there (`legal-indian-court-03` 94.04 -> 0.17,
`legal-pleading-us-02` 64.03 -> 5.34, `table-of-contents-dot-leaders` 63.93 -> 23.33, and
`78_mixed_english_devanagari_line` in the cleared set). So the pixel leg of a narrowed landing is
unproven on two of six documents, and `regress.py --check` on the full corpus is the gate that has to
answer it before anything is committed. I did not run it, because it needs a full re-render of 244
documents and this run's job was the measurement and the proposal.

**Also not measured:** a page-level version of clause 1 (does *this page's* surplus exceed *this
page's* room). It would be sharper than the document-level sum, but the engine's own room is not a
usable discriminator — it under-charges every `w:line="240" auto` line too (LO lays 15.00 pt where
the model charges 12 pt), so on `78` the page's stated slack is 122.5 pt against a 68.5 pt surplus
and the page-slack test would not fire on a document LO refuses. Building that model is a separate
measurement, and I did not do it.

---

## 8. What was changed in the tree

This file, and nothing else that I chose. `git status --porcelain` in the clone:

```
?? tools/p2w-bench/FINDINGS/15DEC-LO-REFUSALS-AND-THE-NARROWED-FLOORED-LINE-Onyx-Node.md
 M tools/p2w-bench/RUN-LOG.md
 M tools/p2w-bench/TRACE.md
```

The findings file is left **uncommitted**. The other two are not my edits: `build-engine.sh` calls
`trace.py`, which appends its `build-engine` rows and rotates the oldest rows out of the file - my
two `15 Dec 06:16` rows are at the foot of `TRACE.md` and three `12 Dec` rows of `RUN-LOG.md` were
rotated away by that tool, not by me. No engine file was edited, so there is nothing to revert;
every experiment above was a rewrite of a copy of an emitted `.docx` under `/scratch/work/surg/`. No
detector was silenced and no number in this file was reasoned out.
