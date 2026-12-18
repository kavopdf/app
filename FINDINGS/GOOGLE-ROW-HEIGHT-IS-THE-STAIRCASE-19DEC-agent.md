# WHY GOOGLE LAYS EVERY TABLE ROW 0.4-0.6 pt TALLER THAN LIBREOFFICE, AND THE ONE CHANGE THAT STOPS IT

Read-only diagnosis, 19 Dec 2026. Tree `320ce63` (clone of kavopdf/app). No engine edit, no commit,
no Drive call. Every number below is either quoted from `DocxWriter.java` at that tree, read out of
the shipped `.docx` bytes in `probe-docx/041122-HEAD-268e6cef.docx`, or taken from the measurement in
`FINDINGS/THE-THREE-SURPLUS-PAGES-ARE-THE-TABLES-19DEC-agent.md`.

---

## 1. The code that writes tables

Two writers exist. `041122` uses the second one (88/88 rows `hRule="atLeast"` in the bytes).

### 1a. The band / layout-table writer (`w:tbl` at :4501, rows at :4610, `hRule="exact"`)

    4501  sb.append("<w:tbl><w:tblPr>")
    4502          .append("<w:tblW w:w=\"").append(totalTw).append("\" w:type=\"dxa\"/>")
    4503          .append("<w:tblInd w:w=\"").append(indTw).append("\" w:type=\"dxa\"/>")
    4504          .append("<w:tblBorders>").append(noBorder).append("</w:tblBorders>")
    4505          .append("<w:tblLayout w:type=\"fixed\"/>")
    4506          .append("<w:tblCellMar><w:top w:w=\"0\" w:type=\"dxa\"/>")
    ...
    4610      sb.append("<w:tr><w:trPr><w:cantSplit/>")
    4611              .append("<w:trHeight w:val=\"").append(rowTw)
    4612              .append("\" w:hRule=\"exact\"/></w:trPr>");
    4614          sb.append("<w:tc><w:tcPr><w:tcW w:w=\"").append(gridTw[c])
    4615                  .append("\" w:type=\"dxa\"/><w:vAlign w:val=\"top\"/></w:tcPr>")
    4616                  .append(cellXml[c]).append("</w:tc>");

### 1b. The ruled / whitespace-table writer - the one this document is written by

`w:tblPr` (no table-level vertical spacing of any kind is emitted):

    9106  inner.append("<w:tbl><w:tblPr>")
    9107          .append("<w:tblW w:w=\"").append(totalTw).append("\" w:type=\"dxa\"/>")
    9121          .append("<w:tblStyle w:val=\"KavoTable\"/>")
    9128          .append(borders(sideSz, sideColour, sideDrawn))
    9129          .append("<w:tblLayout w:type=\"fixed\"/>")
    9133          .append("<w:tblCellMar><w:top w:w=\"0\" w:type=\"dxa\"/>")
    ...
    9137          .append("</w:tblPr><w:tblGrid>");

The row's declared height is the page's own rule-to-rule pitch, in twips:

    9427  int rowTwHere = rowTw;
    9430      if (exactRows) {
    9431          float pitchPt = rowEdge[r + 1] - rowEdge[r];
    9432          if (pitchPt > 0.5f && pitchPt < 2000f) {
    9433              rowTwHere = (int) Math.round(pitchPt * TWIPS_PER_PT);

    9458  int pitchTwHere = rowTwHere;
    9459  int contentTwHere = rowTwHere > 0 && ruleTwHere > 0
    9460          ? Math.max(1, rowTwHere - ruleTwHere) : rowTwHere;
    9463  int cellLineHere = contentTwHere > 0 ? contentTwHere : 200;

    9559  boolean pitchBinds = rowLineTw <= rowTwHere;
    9560  int rowHeightTw = Math.max(rowTwHere, rowLineTw);

The rung - the only place the declaration is ever moved off the pitch:

    9643  if (pitchBinds && footRoom && rowHeightTw > ROW_RUNG_UNDER_TW
    9644          && keepRows <= ROW_RUNG_MAX_ROWS
    9645          && (!rungGridRows || rungRepairs(rowHeightTw, pitchTwHere)))
    9646      rowHeightTw -= ROW_RUNG_UNDER_TW;

with `ROW_RUNG_UNDER_TW = 10` (:76), `ROW_RUNG_MAX_ROWS = 10` (:94), and the law it is aiming at:

    109  private static int laidTw(int declaredTw) {
    110      return (Math.round(declaredTw / 15f) + 1) * 15;
    111  }

    132  private static boolean rungRepairs(int rowHeightTw, float pitchTw) {
    133      if (!(pitchTw > 0f)) return false;
    134      return laidTw(rowHeightTw) > pitchTw
    135              && laidTw(rowHeightTw - ROW_RUNG_UNDER_TW) <= pitchTw;

Emission of `w:tr`, `w:trHeight`, `w:tc`:

    9777  inner.append("<w:tr>");
    9778  if (rowTwHere > 0) {
    9779      inner.append("<w:trPr><w:trHeight w:val=\"").append(rowHeightTw)
    9780           .append("\" w:hRule=\"atLeast\"/><w:cantSplit/></w:trPr>");
    9781  }
    ...
    9877  inner.append("<w:tc><w:tcPr><w:tcW w:w=\"").append(spanTw)
    9878          .append("\" w:type=\"dxa\"/>");
    9879  if (span > 1) inner.append("<w:gridSpan w:val=\"").append(span).append("\"/>");
    9881  if (vRestart) inner.append("<w:vMerge w:val=\"restart\"/>");
    9882  else if (vCont) inner.append("<w:vMerge/>");

Cell paragraph spacing - the exact-mode form of `spacing()`:

    305  return "<w:spacing w:beforeAutospacing=\"0\" w:afterAutospacing=\"0\" w:before=\""
    306          + beforeTw + "\" w:after=\"0\" w:line=\"" + lineTw
    307          + "\" w:lineRule=\"exact\"/>";

Post-table carrier paragraph (4 pt, after every table):

    10484  sb.append("<w:p><w:pPr><w:snapToGrid w:val=\"0\"/>")
    10485          .append("<w:spacing ... w:before=\"0\" w:after=\"0\" w:line=\"")
    10486          .append(carrierTw).append("\" w:lineRule=\"exact\"/>")

### 1c. What the shipped bytes actually contain (table 18, the 24-row Annexure)

    <w:tr><w:trPr><w:trHeight w:val="346" w:hRule="atLeast"/><w:cantSplit/></w:trPr>
      <w:tc><w:tcPr><w:tcW w:w="363" w:type="dxa"/></w:tcPr>
        <w:p><w:pPr><w:pStyle w:val="TableText"/><w:snapToGrid w:val="0"/>
          <w:spacing ... w:before="1" w:after="0" w:line="345" w:lineRule="exact"/>
          <w:ind w:left="109"/></w:pPr>
          <w:r>...<w:t>2</w:t></w:r></w:p></w:tc>
      <w:tc><w:tcPr><w:tcW w:w="10636" w:type="dxa"/></w:tcPr>
        <w:p><w:pPr>...<w:spacing ... w:before="219" w:after="0" w:line="1"
          w:lineRule="exact"/><w:ind w:left="30"/></w:pPr>
          <w:r>...<w:sz w:val="2"/>...<w:t>Date of Birth / Incorporation of declarant</w:t></w:r></w:p></w:tc>
      <w:tc>... w:before="0" ... w:line="1" ... empty ...</w:tc>
    </w:tr>

`TableText` is 10 pt (`<w:sz w:val="20"/>`). No `w:jc` on any cell. No `w:tblCellSpacing`
anywhere in the package. 88 `w:trHeight`, 88 `atLeast`, 0 `exact`.

---

## 2. What height the writer declares, and what it expects

It declares the page's own row pitch: `rowTwHere = round((rowEdge[r+1] - rowEdge[r]) * 20)` twips,
then `rowHeightTw = max(rowTwHere, rowLineTw)` where `rowLineTw` is the cell box the row must hold.
`hRule="atLeast"`, plus `w:cantSplit`.

What it expects: a row laid at exactly that number, unless a cell's content is taller, in which case
the row grows to the content. `libreoffice` does exactly this: it honours the declaration literally
(measured in the tree's own notes at :9160-9176: "trHeight=260 -> 13.0 pt either way") and lays the
Annexure rows at their declared 17.2-17.4 pt.

Google does not. Google lays a declared `w:trHeight` at

    laidTw(d) = (round(d / 15) + 1) * 15 twips        [DocxWriter:109-110]

i.e. **rounded to the nearest 0.75 pt pixel and then charged one pixel of its own.** The excess is

    laidTw(d) - d = 15 - (d mod 15) twips  in (0, 0.75] pt, median 0.375 pt

so Google **never** lays a row at or below its declaration. It is always 0.4-0.75 pt over.

On table 18 the bytes declare 344-348 tw per 17 pt row. `laidTw(344..348) = 360 tw = 18.00 pt` for
every one of them. The finding measured Google's page-7 gaps at exactly **18.0**. The two agree to
the pixel. That is the 0.4-0.6 pt.

Whole document, from the bytes: declared 1,961.30 pt; laid by the staircase 2,024.25 pt; **excess
+62.95 pt over 88 rows.** Declared segment 7 has 5.4 pt of room and segment 8 has 41.8 pt
(47.2 pt together). 63 pt of growth on 47.2 pt of room is two sheets.

---

## 3. Ranked candidates

| # | candidate | verdict |
|:--|:--|:--|
| 1 | **Google's `w:trHeight` staircase (`laidTw`)** | **RULED IN.** Explains 24 of 24 Annexure rows and 79 of 88 rows document-wide exactly. 344-348 tw -> 360 tw = 18.00 pt = the measured gap. |
| 2 | **The cell paragraph's own line box** | Ruled OUT as the cause of the 0.4-0.6. Content is 11.0 pt in a 17.3 pt row (before 219 tw + a 1 tw hairline), so the declaration binds. Live only on the 9 of 88 rows whose cell box is written at the full pitch (`cellLineHere`, run 10 pt), where Google would charge 18.36 pt at r=1.277 - and the measured 18.00 says r <~ 1.25, so it does not bind here. |
| 3 | **The row's `w:before`** | Ruled OUT for the Annexure rows (10.95 pt against a 17.3 pt declaration). Ruled IN as the cause of exactly the one page arm G removed: rows elsewhere in the document carry up to 27.4 pt of `w:before` and there content does exceed the declaration. |
| 4 | **The paragraph mark's `w:sz`** | Ruled OUT. Already measured (`FINDINGS/16DEC-COLLAPSED-PARAGRAPH-MARK-SIZE-IS-NOT-WHAT-GOOGLE-CHARGES-0-OF-9-16DEC-relay.md`), and arithmetically it cannot reach 0.4 pt: the mark's box is at most 0.069 em. |
| 5 | **Table-level `w:tblPr` spacing** | Ruled OUT. There is no such element in OOXML; the writer emits none (9106-9137), `tblCellSpacing` count in the package is 0, and `tblCellMar` is 0 on all four sides of all 26 tables. |
| 6 | **`w:jc`** | Ruled OUT on mechanism (horizontal) and on the bytes (one `w:jc` in the package, in `styles.xml`; none on a cell). |
| 7 | **A minimum row height Google enforces** | Ruled OUT as a separate cause. Indistinguishable from the staircase at 17.3 pt, but the 04 Dec six-arm sweep on `320_balance_sheet_statutory` (declared 240 -> laid 12.75, 250/260 -> 13.50, 270 -> 14.25, 280/290 -> 15.00) walks the declaration all the way down to 12.75 pt with no floor. The staircase subsumes it and predicts the bucket pairs the floor cannot. |

---

## 4. The one general engine change

**Declare a table's rows on Google's 0.75 pt lattice with the rounding error DIFFUSED down the
table, instead of declaring every row at the page's pitch and letting Google round each one up.**

For each row r of a table with measured row edges, the writer already knows the page's own edge
`rowEdge[r]`. Instead of `rowHeightTw = rowTwHere`, pick the lattice height L (a multiple of 15 tw)
that keeps the running total of laid heights on the running total of the page's edges, and declare
`d = L - 8` (the largest declaration whose laid height is exactly L). Concretely, at :9560 replace
the flat declaration and at :9643-9646 replace the flat `-= ROW_RUNG_UNDER_TW`:

    running page edge   E(r) = round((rowEdge[r+1] - rowEdge[0]) * 20)
    running laid height A(r) = sum of laidTw(d_i) for i <= r
    choose d_r so that |A(r) - E(r)| is minimised, among the declarations whose laid height is
    within one bucket of the row's own pitch.

Computed on the shipped bytes of this document:

| | table 18 (24 rows) | whole document (88 rows) |
|:--|--:|--:|
| declared | 832.45 pt | 1,961.30 pt |
| today, laid by Google | 850.50 pt (+18.05) | 2,024.25 pt (+62.95) |
| diffused, laid by Google | 832.50 pt (+0.05) | 1,959.75 pt (-1.55) |
| worst single-row LibreOffice deviation | 1.05 pt | 1.05 pt |
| worst cumulative LibreOffice deviation | 0.35 pt | 0.35 pt |

The table's total then matches the writer's own page model to 0.05 pt instead of overshooting it by
18 pt, and the LibreOffice error becomes a bounded 1 pt wiggle that **cannot accumulate** - which is
precisely what the `ROW_RUNG_MAX_ROWS = 10` cap exists to prevent and why it is withholding the
repair on this table today.

Why this one and not the three that are already in the tree:

* **Lift the row cap on the existing flat rung.** On this table the rung *would* fire - `pitchBinds`
  is true, `footRoom` is true (baseline 11.0 pt against a 12.3 pt limit) and
  `rungRepairs(346, 346)` is true - and the only thing stopping it is `keepRows (24) <= 10`. But a
  flat 10 tw rung lays LibreOffice 0.5 pt short on *every* row, 12 pt by the foot of the table. That
  is the drift measured on 09 Dec (`311_fir_police_form` 0.00 -> 5.59, `404_sudoku_grid` 0.27 ->
  3.63, `372_timesheet_grid` 0.00 -> 0.22). Lifting the cap alone re-buys that.
* **Declare at the bucket floor uniformly.** Built and measured 04 Dec
  (`FINDINGS/BUCKET-RULE-04DEC-REFUTED-LO-AND-GOOGLE-MOVE-OPPOSITE-WAYS.md`): LibreOffice -8.99
  share5 but Google `table-with-no-header-row` 47/47 -> 46/47 **FAIL**. It shifts every row the same
  way, so it under-shoots where the pitch is not a lattice point (375 against a 380 pitch).
* **`hRule="exact"`.** Measured inert (arm C, 12 -> 12). Google does not act on it.
* **Diffusion is not the refuted dither.** `FINDINGS/18-DITHER-HAS-NO-ROOM-UNDER-THE-DECLARATION-FLOOR-01DEC-fixer.md`
  found the dither blocked by the declaration floor (`rowHeightTw = max(rowTwHere, rowLineTw)`, and
  `rowLineTw` is the full pitch for a one-line cell). That floor is real and this change must pay it:
  the row's cell box has to give up what the declaration gives up (shorten `w:line`/`w:before` so
  `before + box` falls by the same delta and the baseline stays where the page drew it), or the
  content holds the row at its old height and nothing moves. That is the two-part change the 01 Dec
  finding itself prescribes - the new part is that the delta is diffused per row rather than a flat
  constant, so the table's total is preserved and the error cannot accumulate.

### Blast radius

* **152 of 244 corpus documents contain a top-level table** (308 tables, 2,425 rows) -
  `tools/p2w-bench/18DEC-ingap-per-document.csv`. Every one of their row declarations changes.
* Every other document (92) is untouched: the code path is reached only from the table writers.
* `regress.py --check` gates on `share5`, a **soffice** render, and this construct is one where the
  two renderers have moved in opposite directions before. The Google leg has to be measured through
  Drive, not inferred.
* The regression set to watch is the one the 04 Dec bucket rule broke: `table-with-no-header-row`
  (Google 47/47), `320_balance_sheet_statutory`, `30_mixed_font_sizes_one_baseline_txtpos`
  (0.00 -> 4.44), `306_clinical_protocol_synopsis` (1.11 -> 4.87), `342_packing_list` (0.00 -> 2.08).
  Diffusion should be strictly better than the floor rule on all five - it does not shift a row more
  than half a bucket - but that is a prediction, not a measurement.
* What can break: a row whose cell content is written at the full pitch (the `cellLineHere` rows, 9
  of 88 here) will not shorten unless its box is shortened too; a row whose text sits at its foot
  (`footRoom` false) must keep its declaration; and the row that straddles the paper's bottom edge
  (`rowCapTw`, :9438-9441) must be diffused against the cap, not against the pitch.

---

## 5. What I could not determine

* Whether Google also lattice-quantises a row height that is set by its **content** rather than by
  `w:trHeight`. No render was made (read-only brief). The tree's own record says content-driven rows
  are continuous (`GOOGLE_LINE_EM`, :192-226, measured 15 Dec), which is what the diffusion relies on.
* Google's substitute face for `Effra` and its line-height ratio. The measured 18.00 gaps bound it at
  r <~ 1.25; my content model was run at 1.20 and 1.277 and both leave the declaration binding on
  the Annexure rows.
* Whether the two surplus pages are *exactly* the table growth. The growth is 62.95 pt against
  47.2 pt of declared slack on the two segments - consistent with two sheets - but only a render
  closes it.
* Provenance: `probe-docx/041122-HEAD-268e6cef.docx` is a HEAD probe, not proven byte-identical to
  the corpus `.docx` (`docxml eb49bacc`) the finding measured. Its table population matches the
  finding's census to the digit (26 tables, 88 rows, 88 `atLeast`, 632 cells, 1,961.3 pt declared),
  so the row arithmetic holds; a page-level conclusion would need the corpus file.
* The finding reports LibreOffice's Annexure gaps as 17.6 pt; the bytes declare 17.2-17.4 pt. Either
  the PDF gap measurement includes ~0.2-0.4 pt of rule stroke or 17.6 is a rounded median - not
  stated. Google's 18.00 is exact either way and is what the diagnosis rests on.
