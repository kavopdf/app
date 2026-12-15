# The cell-block arm clears both Account Opening Forms in LibreOffice (10 → 9) and costs them two Google sheets (12 → 14). Refused.

**15 Dec 2026, fixer/relay slot 20:20 IST · STAGE A (`[page-count]` only) · engine `cfc62ded2403cb34`**

Everything below is measured in this run on the engine in the tree, both renderers, with the arm's
own docx hash recorded. Nothing is quoted from another run. The arm is **reverted**; the patch is
kept at `PATCHES/cellblock-inset-and-sub2pt-box-15DEC-relay.patch`.

---

## 1. Why these two documents

STAGE A holds while either refusal count is above zero. Read from the tools in this run:

    gverify.py --report   146 verified | 11 pass every check | 9 refused (page count)
                          google 9 of 146, libreoffice 3 of 244

The three LibreOffice refusals are `041122-Account_Opening_Form` (10 for 9),
`Account_Opening_Form_Fillable_filled` (10 for 9) and `78_mixed_english_devanagari_line` (2 for 1).
The first two are also Google refusals (12 for 9). They are one defect in one construct, so they are
the widest legal row in the stage.

## 2. The construct, and where it is emitted

A page block of many short lines is merged by the reader into **one** `PdfToWord.Table.CellPara` per
cell, and the cell paragraph is then written with the **first line's** indent:

    <w:tr><w:trPr><w:trHeight w:val="4630" w:hRule="atLeast"/><w:cantSplit/></w:trPr>
      <w:tc><w:tcPr><w:tcW w:w="10636" w:type="dxa"/></w:tcPr>
        <w:p><w:pPr><w:spacing … w:line="200" w:lineRule="exact"/>
          <w:ind w:left="4610"/></w:pPr>
          <w:r>…<w:t>… the whole block of the page's lines …</w:t></w:r>

`DocxWriter.java:9537` is the guard that exists for exactly this defect, and it asks `textR` — the
extent of the **first** line, 58 pt for `Annexure-1` — so it passes. The engine charges the paragraph
as one 10 pt line box; the reader wraps it into 27 and 29 lines. Row 1 lands at **280.2 pt against a
declared 84.1**, row 22 at **325.3 against 231.5**, and `cantSplit` moves the grown row to the next
sheet. That is the surplus page.

## 3. The arm, in two clauses

1. **Inset** — the guard at `:9537` and the per-paragraph inset at `:9950` ask the merged block's own
   width (the `cellWrapLines` bound, 0.5 em per character) instead of its first line's.
2. **Sub-2 pt box** — a cell paragraph below 2 pt is a carried text layer, not a line of type, so it
   is charged a 1-twip box instead of 1.2 em. `041122`'s Annexure-1 row 22 has a 456-twip cell holding
   the 17-line duplicate layer at `w:sz=2`; at 22.8 pt of width each paragraph wraps ~3 times and the
   cell lays 251.5 pt where 17 lines are charged.

**Both are needed.** Measured on `041122` one at a time, `soffice`, page count:

| arm | LO pages |
|---|---:|
| HEAD | 10 |
| sub-2 pt box only | 10 |
| inset only | 10 |
| inset + sub-2 pt box | **9** |
| inset + sub-2 pt box + `w:noWrap` on the 456-twip cells | 9 (noWrap adds nothing) |

## 4. The measurement that refuses it

| document | source | LO HEAD | LO arm | Google HEAD | Google arm |
|---|---:|---:|---:|---:|---:|
| `041122-Account_Opening_Form` | 9 | 10 | **9** | 12 | **14** |
| `Account_Opening_Form_Fillable_filled` | 9 | 10 | **9** | 12 | **14** |

LO numbers: `soffice --headless`, PyMuPDF page count, this pod.
Google numbers: `gpage.py --tag p2w-fixer15dec-2020-cellblock --suffix cellblock`, which uploads the
arm's own docx bytes, exports them, counts the export's pages and records each docx's sha256; the HEAD
numbers are the store's records on the same engine (`benchmarks/gverify/`, 146 of 244 measured).

**Google is primary, and the arm makes Google two sheets worse on both documents.** A change that
clears LO and adds Google ones is not a fix. Reverted.

## 5. What this proves, and the next arm

* The **inset** half is right and is not the thing that costs Google — without it the document is 10
  in LO, so it is load-bearing for the LO leg.
* The **sub-2 pt box** half is the one to suspect on the Google leg: Google charges
  `max((w:line/240) * lineHeight(face, size), 0.069 * size)` (`HAIRLINE_EM`, `DocxWriter.java:226`),
  so at `w:sz=2` the hairline moves its charge from `1.2 pt` to `0.069 pt` — 17 paragraphs in a cell
  the reader also wraps. A next arm should build **inset only, sub-2 pt box kept at HEAD's 1.2 em**,
  and measure Google: if that is 12 or better in Google and 10 in LO it is the floored-line trade
  again (LO gains, Google flat), and the third clause to try is the one this run did not: make the
  reader stop **merging** a multi-line block into one `CellPara`, so no inset clamp is needed at all.
* The last row of the Annexure-1 table (`w:trHeight 827 atLeast`, `cantSplit`, content `7`) is what
  spills after the inset correction: the table is laid **855.6 pt against an 842.05 pt sheet** and
  this row needs 41.35 pt where 27.8 remain. Any future arm on this class should read that number
  first — it is 13.6 pt, and the sub-2 pt box is 20 pt of it.

## 6. What would refute this

A Google measurement of the same docx bytes returning 12 (the store's number) rather than 14 would
make the refusal of this arm a measurement error rather than a result. The provenance file
`/scratch/work/gpage-cellblock.json.provenance.json` carries the docx sha256 and the export's
sha256, so the arm's bytes can be re-measured by anyone. The arm's docx is still on release
`p2w-fixer15dec-2020-cellblock`; the patch is in `PATCHES/`.
