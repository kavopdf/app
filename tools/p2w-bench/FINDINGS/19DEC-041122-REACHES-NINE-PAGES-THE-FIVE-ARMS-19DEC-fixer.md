# 041122 REACHES NINE PAGES IN GOOGLE — the five arms that get there, and the one that is decisive

19 Dec 2026, fixer run that claimed at 05:55 IST. Row: `00_page_count` (STAGE A — Google refused 3,
LibreOffice refused 0, 244 of 244 current on engine `4c4ab5349244b4f2`).

**Every Google number below is Google's own export of these bytes**, measured through the documented
route (`probe-docx.sh` -> `probe-docx` branch -> `GOOGLEDRIVE_UPLOAD_FROM_URL` -> export PDF ->
PyMuPDF page count), one Drive document per arm, nothing deleted, nothing written to the Drive root.
Every LibreOffice number is this pod's `soffice` on the same bytes.

**The result: `041122-Account_Opening_Form` renders 9 pages in Google — the source's own count — for
the first time in 199 attempts on this row.** LibreOffice stays at 9. It is not landed as an engine
change; §5 says exactly why and what the next run has to do.

---

## 1. The baseline, reproduced

    probe-docx.sh 041122-Account_Opening_Form --docx /scratch/work/p2w/out/041122-Account_Opening_Form.docx
    01_page_count   source=9   render=12

The corpus `.docx` itself reproduces the store's 12, so every arm below is measured against a number
this run produced.

## 2. What the 12 pages are, page by page

    Google page   ink (pt)   what it is
    1-6           655/657/393/649/273/225   the six text segments, each fits
    7             669.3       Annexure-1 / FORM NO.60 table (24 rows)
    8             494.1       the SAME table, spilled, plus the 1 pt margin column at 2.2 pt
    9             830.9       Instruction: table (33 rows)
    10              2.2       a blank page carrying nothing but the page number
    11            836.0       Details of Related Person
    12              0.0       a blank page

The table on page 7 ends at y=819.5 and the sheet's own rules stop at y=820.0 — **the usable body of
an 842 pt sheet in Google is 820 pt**, on every page of every arm (measured from the PDF's own vector
rules, not modelled). Everything else in the surplus is a page break landing on a sheet with no room
for it: the break paragraph is laid at Google's default 11 pt line box (~14 pt) because its RUN
carries no `rPr` while its paragraph mark declares `sz=2` and `line=1 exact`, and Google ignores
`exact`.

## 3. The five arms

| # | arm | Google | LibreOffice | what it proves |
|:--|:--|--:|--:|:--|
| A | none — HEAD bytes | **12** | 9 | baseline reproduced |
| B | margin drop: the 37 duplicated 1 pt paragraphs in the 22.8 pt right-margin cells (7 cells, left edge 11455 tw, width 456 tw) | **12** | 9 | the duplicate is real (Google lays it at 2.2 pt per line) but not decisive **alone**: page 8's 42 pt table fragment disappears, the page count does not |
| C | B + row diffusion: every `w:trHeight` declared on Google's 15-tw lattice with the rounding error diffused down the table (`laidTw(d) = (round(d/15)+1)*15`), the cell's own `before`/`line` shortened by the same delta | **11** | 9 | Google's staircase is 63 pt of the document's 2,024 pt of table; the last page (blank, 6 pt of overflow) goes |
| D | C + the Annexure table (24 rows) shaved 63 pt over its **slack** rows (declaration above the cell's own `before+line`) | **10** | 9 | the Annexure fits page 7 and its spill page goes |
| E | D + the Instruction table (33 rows) shaved 25 pt over its slack rows | **9** | 9 | **the source's own count** |

Arm E's export, page by page, is the source's own structure with nothing added:

    1-6  the six text segments      7  Annexure   8  Instruction   9  Details of Related Person

`24/47` checks pass on every arm including the control — the page count is the whole difference.

## 4. What each arm costs, and why the shave is safe

The shave only ever moves a declaration **down**, only on a row whose cell content leaves slack, and
only by the segment's own overflow. A row with no slack is never touched, so no cell can clip a line
and no rule can be pulled through text. LibreOffice lays the declaration, so its page count cannot
move unless a segment was over-declared — measured 9 -> 9 on both forms.

The same recipe, run **automatically** (`tools/p2w-bench/19DEC-pagefit.py`) on
`Account_Opening_Form_Fillable_filled`: **Google 12 -> 10, LibreOffice 9 -> 9**. It stops at 10
because two of that document's segments are counted over budget by the paragraph model (939 pt of
paragraph `before+line` on a sheet of 820) while their tables carry no slack, so the fit refuses to
shave them — the model, not the construct, is what is short.

## 5. Why no engine change is landed, and exactly what the next run does

An engine implementation of arms B+C+E was written and built this run (saved as
`PATCHES/19DEC-page-fit-WIP-does-not-reach-the-goal.patch`, reverted from the tree). It fires and it
shaves, but it does **not** reach the goal, for two measured reasons:

1. **Its paragraph model over-counts.** It computes a segment's laid height as
   `sum(w:before + w:line)` over paragraphs plus `sum(laidTw)` over tables. On this document that
   makes two text pages 939 pt and 926 pt tall, which no renderer lays, so the fit asks for 2,392 tw
   that do not exist and gives up on the segments that matter.
2. **It never reaches the two tables that carry the overflow.** Its shave distributes over the
   segment's tables largest-first, and on this document the pages are 1-row layout tables whose slack
   is 3.5 pt, while the 24-row and 33-row ruled tables sit in segments the model says already fit.

Landing it would change the bytes of every document with a table on an unmeasured store
(`OWNERSHIP.md` §4b) and buy nothing. So it is a finding, not a patch.

**The next run's order, with the numbers it needs:**

1. Fix the segment height model first, from the measurement in §2: usable body = page height − 22 pt;
   a break paragraph costs 14 pt; a table costs `sum(laidTw)`; a paragraph costs `before + line`
   **only when it is not inside a table** and only down to the page's own last baseline.
2. Apply arms B, C, E in that order — they are already implemented at docx level in
   `19DEC-margindrop.py`, `19DEC-rowdiffuse.py` and `19DEC-pagefit.py`, and each number above is the
   number that file produced.
3. Measure the two Account Opening Forms in Google (9 and 10 today), then `regress.py --check` on the
   full corpus before any commit.

**What this run proved that no previous one had:** the three surplus pages on 041122 are not one
construct. They are a duplicated margin column, a staircase of 0.75 pt per table row, and two tables
whose declaration is larger than the sheet. Removing all three gives the source's page count with the
LibreOffice page count unchanged.
