# The duplicated right-margin column

Engine build `4c4ab5349244b4f2`; 244 .docx in `/scratch/work/p2w/out/`; LibreOffice 7.4.

## 1. The construct

Not a second table, a text box, an indented paragraph, nor runs emitted twice in the body: it is
the **third column of the page's own layout table** — a 22.8 pt cell between the table's right
border and the paper edge holding a **line-by-line duplicate of the body column's text at
`w:sz=2` (1 pt)**, one paragraph per source line.

Table: `w:body` child index **400** (401st of 430), table **#18 of 26**, 24 rows.

```xml
<w:tblPr><w:tblW w:w="11455" w:type="dxa"/><w:tblInd w:w="456" w:type="dxa"/><w:tblLayout w:type="fixed"/></w:tblPr>
<w:tblGrid><w:gridCol w:w="363"/><w:gridCol w:w="10636"/><w:gridCol w:w="456"/></w:tblGrid>
<w:tr> <!-- rows 1,15,18,19,20,21,22 carry this cell -->
 <w:tc><w:tcPr><w:tcW w:w="456" w:type="dxa"/><w:vAlign w:val="top"/></w:tcPr>
  <w:p><w:pPr><w:pStyle w:val="TableText"/><w:snapToGrid w:val="0"/>
    <w:spacing w:before="0" w:after="0" w:line="24" w:lineRule="exact"/></w:pPr>
   <w:r><w:rPr><w:rFonts w:ascii="Effra"/><w:b/><w:color w:val="2A2076"/>
     <w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr>
    <w:t xml:space="preserve">Annexure-1</w:t></w:r></w:p>
  <w:p>… <w:spacing w:before="246" w:line="24" w:lineRule="exact"/> … <w:sz w:val="2"/>
    <w:t>Income-tax Rules, 1962</w:t></w:p>  <!-- 5 more such <w:p> in this cell -->
 </w:tc>
```

Geometry: `tblInd` 456 + 363 + 10636 tw puts the cell's left edge at **573.0 pt**; `tcW` 456 tw =
**22.8 pt**, right edge 595.5 = paper edge. Measured: ink **x0 573.1**, widest line 588.7 (one to
595.6), **80 lines on page 7 only** of 9.

Mechanism (engine model): the page is one `PdfToWord.Table` of 3 columns; the third cell's
`CellPara`s carry the *source* x of the body lines (46.3–567.0 pt) and `size=1.00`.

## 2. Proof by neutralisation

Copy of the docx with **only the 37 `w:sz=2` paragraphs deleted** from those 7 cells (each emptied
cell refilled with the engine's own empty 1 pt paragraph, keeping the cell valid), re-rendered:

| | original | neutralised |
|---|---|---|
| pages | 9 | **9** |
| lines at x>560, page 7 | 80 | **1** (page number "7") |
| pages 1–6, 8, 9 | — | **identical line for line** |
| table bottom, page-7 last line | y 800.4, 829.5 | **800.4, 829.5 (unchanged)** |

Deleting the whole third `w:tc` column (24 cells, `gridCol`, `tblW` 11455→10999) gives the same
outcome but also drops the page number. The column is **not** the largest consumer of vertical
space on this build: removing it moves nothing else and changes no page count.

## 3. Census, 244 documents (XML only, no rendering)

Predicate: a `<w:tc>` whose left edge (`tblInd` + preceding `gridCol`s) ≥ 560 pt, width ≤ 30 pt,
with a `<w:p>` whose runs are all `w:sz=2` and whose text is non-empty.

* **2 of 244 documents** carry it.
* **14 cells, 74 paragraphs** total (7 cells / 37 paragraphs each).
* 14/14 cells duplicate text already present in another cell of the same row.

Ranked (only two qualify): `041122-Account_Opening_Form` 37 paragraphs / 7 cells / 1 table;
`Account_Opening_Form_Fillable_filled` 37 / 7 / 1. Third place: 0.

## 4. The three Google-refused documents (Google counts as given, not measured here)

| document | carries it? | cells / paragraphs | rendered far-right lines | pages render / source |
|---|---|---|---|---|
| 041122-Account_Opening_Form | yes | 7 / 37 | 80 (page 7) | 9 / 9 |
| Account_Opening_Form_Fillable_filled | yes | 7 / 37 | 80 (page 7) | 9 / 9 |
| Prakashan_Print_Fidelity_Handbook | **no** | 0 / 0 | 0 | 10 / 10 |

## 5. Is removal faithful?

Yes — a duplicate that should not be emitted. The source draws the text once, in the body: every
span on source page 7 is Effra 10 pt ending at x ≤ 568.8; the table border is at 572.7 and the
only ink between 572.7 and the edge is the page number "7" at 584.1–589.5. Its text matches the
middle cell's in 7/7 rows. The one genuine item is the page number in row 23, so remove the 37
1 pt paragraphs, not the cell.

**Verdict:** a 1 pt line-by-line duplicate of the body column emitted into a phantom 22.8 pt
table column ending at the paper edge, in 2 of 244 documents, costing 0 pages in LibreOffice —
safe to delete, and not the cause of the Google page-count refusals.

## Note on the brief's figures

"Pages 9 and 10, 219 + 253 = ~480 lines, 22.6 pt wide" did **not** reproduce at this build
(measured: 80 lines, page 7 only, cell 22.8 pt, ink 573.1–588.7). Same construct, different
counts; those figures are not restated as measured facts.
